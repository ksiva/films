"""Writes index.html and one page per film. Run: python tools/build.py"""

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://ksiva.github.io/films/"

STOCK = "It is my edit of open-licence footage. I didn't film it, and it wasn't a client job."
MADE_UP = "The company in it is made up. It is my own sample, not a client job."

FILMS = [
    {
        "id": "dinner-app",
        "title": "Dinner at 7:30",
        "kind": "App film",
        "length": "20 seconds",
        "upright": None,
        "lead": "Four dishes finish at four different times and go cold. Type when you want to eat, and each dish gets its own start time.",
        "notes": [
            "I planned the sound first. It drops away one minute before dinner, then all four plates land together.",
            "Each dish keeps its own colour from the plate to the timeline.",
            "Every start time on screen adds up to 7:30.",
        ],
        "honest": "Halfseven is a made-up app and my own sample, not a client job. The music and the pictures of the food and the fork are made with AI. The rest is drawn with computer code.",
        "credits": "Sound effects from Pixabay and Sonniss.",
    },
    {
        "id": "ai-presenter",
        "title": "Nobody filmed this",
        "kind": "AI presenter film",
        "length": "65 seconds",
        "upright": None,
        "captions": True,
        "lead": "She has no camera, no studio and no take 41. She tells you what an AI presenter is good for, and when to send a real person instead.",
        "notes": [
            "Almost every sentence has its own picture, so it never turns into one long talking head.",
            "When one line is wrong, only that line is made again. The film shows how.",
            "She says she is AI, and a label says it too.",
        ],
        "honest": "This is my own sample, not a client job. The presenter, the other people, the rooms and the voice are made with AI, and none of them is a real person. The pages, the prints and the camera moves are made with computer code.",
        "credits": "Sound effects from Pixabay.",
    },
    {
        "id": "city-flat",
        "title": "From plan to home",
        "kind": "Interior film in 3D",
        "length": "19 seconds",
        "upright": None,
        "lead": "A pencil plan draws itself and grows into a furnished city flat. The camera drops into the living room, which changes style four times, then visits the bedroom, the balcony and the kitchen.",
        "notes": [
            "The same living room in minimal, warm luxury, bohemian and natural style, each change on the beat.",
            "The rooms you visit are the ones on the plan, with the same walls, windows and furniture.",
            "Daylight comes in through the windows, so the cloth and the wood look the way they do in a photo.",
        ],
        "honest": "The flat is made up. It is my own sample, not a client job. The rooms and the street outside are made in 3D in Blender. The music is made with AI.",
        "credits": "Some furniture, plants and textures from Poly Haven. Pictures on the walls from the Cleveland Museum of Art, Open Access. Sound effects from Pixabay and Sonniss.",
    },
    {
        "id": "lowsun-film",
        "title": "Pull the sun down",
        "kind": "App demo film",
        "length": "19 seconds",
        "upright": None,
        "four_three": True,
        "lead": "A hand goes through a home lights app: one lamp, one room, a record, and then the whole house goes dark when the sun is pulled down.",
        "notes": [
            "The finger lands on the real buttons, and every lamp changes the light in its room.",
            "Each room has its own colour, so you always know where you are.",
            "The app is a working web page. You can tap through it yourself.",
        ],
        "pair": ("lowsun", "Try the app"),
        "honest": "Lowsun is a made-up app and my own sample, not a client job. It controls no real lamps. The hand is stock footage, and I put the app and the phone into it with computer code. The rooms are made in 3D in Blender. The music is made with AI.",
        "credits": 'Hand by <a href="https://www.pexels.com/video/a-person-touching-a-mobile-phone-6612338/">Tima Miroshnichenko</a> on Pexels. Some furniture and textures from Poly Haven. Sound effects from Pixabay.',
    },
    {
        "id": "sports",
        "title": "Four shots, four goals",
        "kind": "Sports highlights",
        "length": "18 seconds",
        "upright": "18 seconds",
        "lead": "I tracked the ball in four penalty kicks, so the line follows the real ball and passes behind the player.",
        "notes": [
            "The ring stays on the grass under the player while the camera moves.",
            "The 1.3 m comes from the picture. A full-size goal is 2.44 m high, so the ball can be measured against it.",
            "Cuts and goals land on the music. At the end, all four shots are drawn on one goal.",
        ],
        "before": "The original clips beside the finished film",
        "honest": STOCK + " The music is made with AI, and so is the sound of the net.",
        "credits": 'Footage from <a href="https://www.pexels.com/@tima-miroshnichenko/">Tima Miroshnichenko\'s football shoot</a> on Pexels. Sound effects from Pixabay.',
    },
    {
        "id": "property",
        "title": "Come in",
        "kind": "Property film",
        "length": "30 seconds",
        "upright": "30 seconds",
        "lead": "A walk through one house: in at the front door, room by room, and out to the garden.",
        "notes": [
            "I steadied and straightened the shots.",
            "The wood and stone keep the same colour from room to room.",
            "It is cut on the music, with sound added to suit each room.",
        ],
        "before": "The clips as they came, beside my colour",
        "honest": STOCK + " The house is real but this is not a listing. The music is made with AI.",
        "credits": 'Footage by <a href="https://www.pexels.com/@alef-morais-336305364/">Alef Morais</a> (@alef.visuals) on Pexels. Sound effects from Pixabay.',
    },
    {
        "id": "travel",
        "title": "Round trip",
        "kind": "Travel film",
        "length": "30 seconds",
        "upright": "30 seconds",
        "lead": "Kyoto, Osaka and Nara, held together by one circle. A paper parasol becomes a bowl of noodles, then a parasol again.",
        "notes": [
            "The fast parts are cut on the beat, with a quiet stretch in the rain between them.",
            "Place names look printed on the parasols and plates.",
            "The upright cut has its own layout, so the circles stay whole on a phone.",
        ],
        "before": "The untouched clips beside the finished upright film",
        "honest": STOCK + " The music is made with AI.",
        "credits": 'Footage by <a href="https://www.pexels.com/@alialcantara/">Ali Alcantara</a> on Pexels. Sound effects from Pixabay.',
    },
    {
        "id": "app-advert",
        "title": "The twentieth seat",
        "kind": "App advert",
        "length": "33 seconds",
        "upright": "33 seconds",
        "lead": "A small cinema plays a film only if twenty people claim a seat. One tap takes the last one, and the film is on.",
        "notes": [
            "The tap on the phone lights a seat in the hall, so the idea is clear without sound.",
            "I built the app as a working page and recorded it being used.",
            "The cinema is 3D, made for this film.",
        ],
        "captions": True,
        "pair": ("app-dashboard", "See the same evening from the cinema owner's side"),
        "honest": "Rowlight is a made-up product and my own sample, not a client job. The voice and music are made with AI.",
        "credits": "Sound effects from Pixabay.",
    },
    {
        "id": "app-dashboard",
        "title": "Does tonight pay?",
        "kind": "Dashboard demo",
        "length": "51 seconds",
        "upright": None,
        "lead": "The same cinema from the owner's side. The dashboard shows which nights pay for themselves and which to keep closed.",
        "notes": [
            "Set how many seats make a night worth opening, and see what is left after costs.",
            "The last seat comes in from the phone, and one click tells all twenty guests.",
            "Every seat, price and total on screen adds up.",
        ],
        "captions": True,
        "pair": ("app-advert", "See the advert the guests see"),
        "honest": "Rowlight is a made-up product and my own sample, not a client job. The voice and music are made with AI.",
        "credits": "Sound effects from Pixabay.",
    },
    {
        "id": "walkthrough",
        "title": "The morning after the hail",
        "kind": "Software walkthrough",
        "length": "56 seconds",
        "upright": "15 seconds",
        "upright_is_short": True,
        "lead": "One person, one real task. A roofing office has 248 customers and a hailstorm last night. Who gets the first visit?",
        "notes": [
            "Find the worst-hit homes, plan the day, move a customer who is out, send the route to the crew.",
            "The camera goes where the next click is.",
            "The upright cut is a 15-second version for phones.",
        ],
        "transcript": [
            "It hailed last night. Dana looks after two hundred and forty-eight roofs in this town. Which ones does she visit first?",
            "Click Show storm. The darker the roof, the bigger the hail.",
            "Older roofs break more easily, so keep only those.",
            "Still too many for one day. Click Plan my day, and it picks the visits that get her home by five.",
            "Open any visit to see why. This roof is twenty-one years old, and it took hail over two inches wide.",
            "But this customer is out until two. Click After two, and the whole day rearranges itself.",
            "Then send it to the crew.",
            "Ten of the worst-hit homes, all seen in one day.",
        ],
        "honest": "Dormerly is a working page I built for this film. The company, customers and storm are made up. It is my own sample, not a client job. The voice and music are made with AI.",
        "credits": 'The streets are real: map data © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>, OpenMapTiles, OpenFreeMap. Sound effects from Pixabay.',
    },
    {
        "id": "finance",
        "title": "Free money?",
        "kind": "Drawn finance explainer",
        "length": "31 seconds",
        "upright": None,
        "lead": "The average US tax refund looks like a gift. Check the tag, and it is from you.",
        "notes": [
            "One gift box carries the whole idea, from the first second to the last.",
            "The numbers come from the IRS; the monthly one is the refund divided by twelve. The yellow marker follows the voice across a real IRS page.",
            "The drawings change on the words, so the picture and the voice make the same point.",
        ],
        "captions": True,
        "honest": "This is my own sample, not a client job, and it is not tax advice. The pictures are drawn with computer code. The voice and music are made with AI.",
        "credits": 'Sources: <a href="https://www.irs.gov/newsroom/filing-season-statistics-for-week-ending-oct-16-2026">IRS refund figures, 2026</a>, <a href="https://www.irs.gov/pub/irs-pdf/p505.pdf">IRS Publication 505</a>, <a href="https://www.irs.gov/payments/quarterly-interest-rates">IRS interest rates</a>. Sound effects from Pixabay.',
    },
    {
        "id": "app-explainer",
        "title": "Who has the key?",
        "kind": "App explainer with characters",
        "length": "43 seconds",
        "upright": None,
        "lead": "A family shares the care of one parent, and on Thursday everyone thought somebody else had the key. An app puts that right.",
        "notes": [
            "Follow the yellow key. Where it is, the room is lit, and when nobody has it, the picture goes dark.",
            "The app is shown in three steps: add your people, share out the week, pass the key.",
            "The 63 million figure is real, and its source is on screen.",
        ],
        "captions": True,
        "honest": "Sparekin is a made-up app and my own sample, not a client job. The people's heads, the voice and the music are made with AI. The rest is drawn with computer code.",
        "credits": 'Source: <a href="https://www.aarp.org/press/releases/2025-07-24-new-report-reveals-crisis-point-for-americas-63-million-family-caregivers.html">AARP and National Alliance for Caregiving, 2025</a>. Sound effects from Pixabay.',
    },
    {
        "id": "otter-phone",
        "title": "Lost in the river",
        "kind": "Talking cartoon",
        "length": "10 seconds",
        "upright": None,
        "lead": "An otter brings a dripping phone to the repair counter. The mole has one question.",
        "notes": [
            "The characters hold still, then jump to a new pose on the strong words.",
            "The mouths change shape with what is being said.",
            "The music stops dead, so the awkward pause gets the laugh.",
        ],
        "captions": True,
        "honest": "This is my own sample, not a client job. The characters, the background, the voices and the music are made with AI. The eyes, the mouths and the movement are made with computer code.",
        "credits": "Sound effects from Pixabay.",
    },
    {
        "id": "never-panic",
        "title": "Never panic",
        "kind": "Talking cartoon story",
        "length": "68 seconds",
        "upright": None,
        "lead": "An otter dropped a phone in the river. The mole at the repair counter only has two questions, and the second one is awkward.",
        "notes": [
            "Two characters on screen, a third on the phone, and one joke that comes back at the end.",
            "The characters turn their heads and change pose on the strong words, and the mouths follow the voices.",
            "The subtitles are part of the picture, so it works without sound too.",
        ],
        "honest": "This is my own sample, not a client job. The characters, the background, the voices and the music are made with AI. The eyes, the mouths and the movement are made with computer code.",
        "credits": "Sound effects from Pixabay.",
    },
    {
        "id": "dental",
        "title": "The new tooth",
        "kind": "Dental explainer in 3D",
        "length": "24 seconds",
        "upright": "24 seconds",
        "lead": "One back tooth is missing. A post in the bone, a small connector and a new crown make the row complete again.",
        "notes": [
            "It is made for patients, so there is no blood and there are no tools.",
            "The view opens to show how the three parts sit on each other, then closes for the last look.",
            "The teeth are shaped after a real mouth scan.",
        ],
        "honest": "This is my own sample, not a client job. The post, connector and crown are made up and belong to no brand. It is a simplified picture, not medical advice. I made it in 3D in Blender. The music is made with AI.",
        "credits": 'Tooth shapes from <a href="https://zenodo.org/records/11280343">Tanner et al. (2024)</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, changed. Sound effects from Pixabay.',
    },
]


def small(kind: str) -> str:
    return kind.lower().replace("3d", "3D").replace("ai presenter", "AI presenter")


def head(title: str, description: str, up: str, share: str, path: str) -> str:
    return f"""<!doctype html>
<html lang="en" data-shape="wide">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<meta name="theme-color" content="#8e8e8e">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}posters/{share}-share.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{up}fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}style.css">
<script src="{up}shape.js"></script>
<script src="{up}page.js" defer></script>
</head>
"""


def switch() -> str:
    return """<span class="switch" role="group" aria-label="Shape of the films">
<button type="button" data-set="wide" aria-pressed="true">wide</button><button type="button" data-set="upright" aria-pressed="false">upright</button>
</span>"""


def loop_video(film: dict, shape: str) -> str:
    name = f"{film['id']}-{shape}"
    return (
        f'<video class="{shape}" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1" '
        f'poster="loops/{name}.jpg" data-src="loops/{name}.mp4"></video>'
    )


def tile(film: dict) -> str:
    videos = loop_video(film, "wide") + (loop_video(film, "upright") if film["upright"] else "")
    only = "" if film["upright"] else " wide-only"
    lengths = f'<span class="wide">{film["length"]}</span>'
    if film["upright"]:
        lengths += f'<span class="upright">{film["upright"]}</span>'
    return f"""<li class="tile{only}">
<a href="{film["id"]}/">
<span class="frame" style="view-transition-name:{film["id"]}">{videos}</span>
<span class="label"><b>{film["kind"]}</b> {lengths}</span>
</a>
</li>"""


def index() -> str:
    tiles = "\n".join(tile(film) for film in FILMS)
    text = "Short films for sport, property, interiors, travel, apps, software, money and health, talking cartoons and an AI presenter. Many are cut wide and upright."
    return (
        head("Siva Kumar, short films", text, "", "sports", "")
        + f"""<body class="home">
<header>
<h1>Films, {switch()}</h1>
<p>I'm Siva Kumar, and I edit and build short films. Pick a shape, then open a film to watch it with sound.</p>
</header>
<main>
<ul class="wall">
{tiles}
</ul>
</main>
<footer>
<button type="button" class="pause" aria-pressed="false">Pause previews</button>
<p>All fifteen are my own samples. Three are edited from open-licence footage, twelve I built myself. The music is made with AI, and so are the voices, the presenter and her film, the cartoon animals, some of the drawn faces and the dinner in the app film.</p>
<a href="https://ksiva.github.io/portfolio/">More of my work</a>
</footer>
</body>
</html>
"""
    )


def player(film: dict, shape: str) -> str:
    name = f"{film['id']}-{shape}"
    track = ""
    if film.get("captions"):
        track = f'<track kind="captions" srclang="en" label="English" src="../media/{name}.vtt">'
    return (
        f'<video class="{shape}" controls playsinline preload="{"metadata" if shape == "wide" else "none"}" '
        f'poster="../posters/{name}.jpg" src="../media/{name}.mp4" '
        f'aria-label="{escape(film["title"])}, {shape} cut">{track}</video>'
    )


def film_page(position: int, film: dict) -> str:
    has_upright = bool(film["upright"])
    videos = player(film, "wide") + (player(film, "upright") if has_upright else "")
    lengths = f'<span class="wide">{film["length"]}</span>'
    if has_upright:
        lengths += f'<span class="upright">{film["upright"]}</span>'
    shape_switch = switch() if has_upright else ""
    notes = "".join(f"<li>{escape(note)}</li>" for note in film["notes"])
    extra = ""
    if film.get("before"):
        extra += f"""<section class="before">
<h2>{escape(film["before"])}</h2>
<video controls muted playsinline preload="none" poster="../posters/{film["id"]}-before-after.jpg" src="../media/{film["id"]}-before-after.mp4"></video>
</section>
"""
    if film.get("transcript"):
        lines = "".join(f"<p>{escape(line)}</p>" for line in film["transcript"])
        extra += f'<details><summary>Read what the voice says</summary>{lines}</details>\n'
    pair = ""
    if film.get("pair"):
        pair = f'<p><a href="../{film["pair"][0]}/">{escape(film["pair"][1])}</a></p>'
    following = FILMS[(position + 1) % len(FILMS)]
    only = "" if has_upright else ' data-only="wide"'
    sync = ' data-separate="true"' if film.get("upright_is_short") else ""
    return (
        head(f"{film['title']}, {small(film['kind'])}", film["lead"], "../", film["id"], f"{film['id']}/")
        + f"""<body class="film"{only}{sync}>
<nav><a href="../">All films</a>{shape_switch}<a href="../{following["id"]}/">Next<span class="next-name">: {small(following["kind"])}</span></a></nav>
<main>
<div class="stage"><div class="frame{" four-three" if film.get("four_three") else ""}" style="view-transition-name:{film["id"]}">{videos}</div></div>
<div class="about">
<h1>{escape(film["title"])}</h1>
<p class="kind">{film["kind"]}, {lengths}</p>
<p class="lead">{escape(film["lead"])}</p>
<ul>{notes}</ul>
{pair}
</div>
</main>
{extra}<footer>
<p>{escape(film["honest"])}</p>
<p>{film["credits"]}</p>
<a href="https://ksiva.github.io/portfolio/">More of my work</a>
</footer>
</body>
</html>
"""
    )


def main() -> None:
    (ROOT / "index.html").write_text(index(), encoding="utf-8", newline="\n")
    for position, film in enumerate(FILMS):
        folder = ROOT / film["id"]
        folder.mkdir(exist_ok=True)
        (folder / "index.html").write_text(film_page(position, film), encoding="utf-8", newline="\n")
    print(f"wrote {len(FILMS) + 1} pages")


if __name__ == "__main__":
    main()
