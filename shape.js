// Runs before the page is drawn, so the first picture already has the right shape.
// Order: #upright or #wide in the link, then the last choice, then the screen itself.
(() => {
  const asked = location.hash.slice(1);
  let kept = null;
  try { kept = sessionStorage.getItem("shape"); } catch {}
  const isShape = (value) => value === "wide" || value === "upright";
  const screenShape = matchMedia("(max-width: 640px) and (orientation: portrait)").matches ? "upright" : "wide";
  document.documentElement.dataset.shape = isShape(asked) ? asked : isShape(kept) ? kept : screenShape;
})();
