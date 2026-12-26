const root = document.documentElement;
const body = document.body;
const isHome = body.classList.contains("home");
const buttons = [...document.querySelectorAll("[data-set]")];
if (body.dataset.only) root.dataset.shape = body.dataset.only;

const store = {
  get(key) { try { return sessionStorage.getItem(key); } catch { return null; } },
  set(key, value) { try { sessionStorage.setItem(key, value); } catch {} },
};

// Someone who asks for less motion gets an instant change of shape. A mouse computer drawing about
// 30 pictures a second is a remote desktop, where Windows turns animations off by itself: full motion there.
let isGentle = matchMedia("(prefers-reduced-motion: reduce)").matches;
if (isGentle && matchMedia("(pointer: fine)").matches) {
  const times = [];
  const tick = (now) => {
    times.push(now);
    if (times.length < 24) return requestAnimationFrame(tick);
    const gaps = times.slice(1).map((time, i) => time - times[i]).sort((a, b) => a - b);
    // Steady 30 a second, not a busy moment: nearly every gap has to agree.
    isGentle = gaps.filter((gap) => gap > 28 && gap < 38).length < gaps.length * 0.8;
    root.classList.toggle("full-motion", !isGentle);
  };
  // Wait until the page has settled, or loading itself looks like a slow screen.
  addEventListener("load", () => setTimeout(() => requestAnimationFrame(tick), 600));
}

const markButtons = () => buttons.forEach((button) =>
  button.setAttribute("aria-pressed", String(button.dataset.set === root.dataset.shape)));

function changeShape(shape, onChanged) {
  if (shape === root.dataset.shape) return;
  store.set("shape", shape);
  const apply = () => { root.dataset.shape = shape; markButtons(); onChanged?.(); };
  if (isGentle || !document.startViewTransition) return apply();
  document.startViewTransition(apply);
}

markButtons();
if (isHome) startWall(); else startFilm();
addEventListener("hashchange", () => document.querySelector(`[data-set="${CSS.escape(location.hash.slice(1))}"]`)?.click());

function startWall() {
  const pause = document.querySelector(".pause");
  const videos = [...document.querySelectorAll(".wall video")];
  const seen = new Set();
  let isPaused = store.get("paused") === "yes";

  const refresh = () => {
    for (const video of videos) {
      const isActive = video.classList.contains(root.dataset.shape) && seen.has(video.closest(".tile"));
      if (!isActive || isPaused) { video.pause(); continue; }
      if (!video.src) video.src = video.dataset.src;
      video.play().catch(() => {});
    }
    pause.textContent = isPaused ? "Play previews" : "Pause previews";
  };

  const watcher = new IntersectionObserver((entries) => {
    for (const entry of entries) seen[entry.isIntersecting ? "add" : "delete"](entry.target);
    refresh();
  }, { rootMargin: "120px" });
  document.querySelectorAll(".tile").forEach((tile) => watcher.observe(tile));

  pause.addEventListener("click", () => {
    isPaused = !isPaused;
    store.set("paused", isPaused ? "yes" : "no");
    refresh();
  });
  buttons.forEach((button) => button.addEventListener("click", () => changeShape(button.dataset.set, refresh)));

  // Fetch the other shape's first pictures while nothing else is happening, so the switch never shows a gap.
  addEventListener("load", () => setTimeout(() => videos.forEach((video) => { new Image().src = video.poster; }), 400));
}

function startFilm() {
  const cuts = [...document.querySelectorAll(".stage video")];
  const current = () => cuts.find((video) => video.classList.contains(root.dataset.shape));

  // Changing shape keeps the film where it is. The walkthrough's upright cut is a shorter film, so it starts over.
  buttons.forEach((button) => button.addEventListener("click", () => {
    const from = current();
    changeShape(button.dataset.set, () => {
      const to = current();
      if (to === from) return;
      const wasPlaying = !from.paused && !from.ended;
      from.pause();
      to.volume = from.volume;
      to.muted = from.muted;
      if (from.currentTime > 0 && !from.ended && !body.dataset.separate) to.currentTime = from.currentTime;
      if (wasPlaying) to.play().catch(() => {});
    });
  }));

  // One film sounds at a time.
  document.querySelectorAll("video").forEach((video) => video.addEventListener("play", () =>
    document.querySelectorAll("video").forEach((other) => { if (other !== video) other.pause(); })));
}
