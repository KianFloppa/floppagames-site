#!/usr/bin/env python3
"""Builds floppagames.pages.dev: every KianFloppa game and where it stands.

Edit GAMES below (status, text, links), run `python3 tools/build.py`, then commit the generated files
(index.html, 404.html, sitemap.xml, llms.txt, robots.txt). Kian's order (2026-12-04): Floppa Mining first
(the finished game), Floppaland second (coming, wishlist), every other game "on hold".
Pictures: assets/games/<id>.jpg, 960x540, real in-game shots (no text cards, no "Server: offline").
"""
import datetime, html, json, os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOST = "https://floppagames.pages.dev"
CHECKED = "2026-12-04"          # the day the statuses below were last checked; change it with them
NAME = "Floppa Games"
TITLE = "Floppa Games – every KianFloppa game and where it stands"
DESC = ("Every Floppa game by KianFloppa and where it stands: Floppa Mining is out and free, Floppaland comes to "
        "Early Access on 4 January 2027, Floppa Bedwars is cancelled but still playable, the rest are on hold.")

# status: out / soon / hold / cancelled (Kian 2026-12-04: Floppa Bedwars is cancelled, still playable, servers stay online)
GAMES = [
    {"id": "mining", "name": "Floppa Mining", "status": "out", "badge": "Out now · free to play",
     "text": "Dig for treasure, upgrade your tools, hatch pets and trade with friends on multiplayer servers. "
             "Play it in your browser, on Windows with the Floppa Launcher or on Android.",
     "links": [("Play in your browser", "https://floppamining.com/play/", True),
               ("Download", "https://floppamining.com/download/", False),
               ("Website", "https://floppamining.com/", False)]},
    {"id": "floppaland", "name": "Floppaland", "status": "soon", "badge": "Coming 4 January 2027 · paid game",
     "text": "Island life and adventure: build up your village, fish, craft, explore the islands and fight their bosses. "
             "Early Access on the Epic Games Store from 4 January 2027; the full release on Epic and Steam is planned "
             "for July 2027.",
     "links": [("Wishlist on Epic", "https://store.epicgames.com/p/floppaland-e0fab9", True),
               ("Wishlist on Steam", "https://store.steampowered.com/app/5575140/Floppaland/", True),
               ("Website", "https://floppaland.com/", False)]},
    {"id": "felony", "name": "Floppa Felony", "status": "hold", "note": "Free public test",
     "text": "Cops and robbers in an open world: break out of prison, rob stores and trains, outrun the police.",
     "url": "https://felony.floppaland.com/"},
    {"id": "mystery", "name": "Floppa Mystery", "status": "hold", "note": "Free open beta",
     "text": "A murder mystery with Floppas: one murderer, one detective, everyone else innocent.",
     "url": "https://floppamystery.pages.dev/"},
    {"id": "kart", "name": "Floppa Kart", "status": "hold", "note": "Paid game, no release date",
     "text": "Arcade kart racing: drift for boosts, grab items, race alone, in split screen or online.",
     "url": "https://kart.floppaland.com/"},
    {"id": "party", "name": "Floppa Party", "status": "hold", "note": "Paid game, no release date",
     "text": "A party board game: roll the dice, collect Coins and Shrimps and play minigames with up to 4 players.",
     "url": "https://party.floppaland.com/"},
    {"id": "floppatopia", "name": "Floppatopia", "status": "hold", "note": "Paid game, no release date",
     "text": "A team RPG with a world map, an inn, real battles and your own characters.",
     "url": "https://floppatopia.floppaland.com/"},
    {"id": "odyssey", "name": "Floppa Odyssey", "status": "hold", "note": "Paid game, no release date",
     "text": "A 3D platformer with worlds behind magic paintings and Golden Shrimp to win back.",
     "url": "https://odyssey.floppaland.com/"},
    {"id": "bedwars", "name": "Floppa Bedwars", "status": "cancelled", "note": "Free · no more updates, still playable, the servers stay online",
     "text": "Blocky team battles: protect your bed, collect resources, buy gear and break the other beds.",
     "url": "https://floppabedwars.pages.dev/"},
    {"id": "aim", "name": "Floppa Aim", "status": "hold", "note": "Free in your browser",
     "text": "An aim trainer with modes like Gridshot, Flick and Tracking, scores saved on your Floppa account.",
     "url": "https://floppaaim.pages.dev/"},
    {"id": "rivals", "name": "Floppa Rivals", "status": "hold", "note": "Free in your browser",
     "text": "An arena shooter with a revolver and a knife: two hits and you're out.",
     "url": "https://flopparivals.pages.dev/"},
]

E = html.escape
BING = '<meta name="msvalidate.01" content="9A0A752A0233CA00ADC194C65C154B3F">'

FOOTER = """<footer class="kff">
<div class="kff-c">© <span>2026</span> KianFloppa · Floppa Games</div>
<div class="kff-l"><a href="https://mein.online-impressum.de/kianfloppa/" target="_blank" rel="noopener">Legal imprint</a><a href="https://floppaland.com/privacy/">Privacy policy</a><a href="https://floppaland.com/contact/">Contact</a><a href="https://floppaland.com/presskit/">Press kit</a><a href="https://floppaland.com/accessibility/">Accessibility</a><a href="https://floppaland.com/security/">Security</a></div>
<div class="kff-s"><span>My sites:</span><a href="https://kianfloppa.pages.dev" target="_blank" rel="noopener">KianFloppa</a><a href="https://floppaland.com/">Floppaland</a><a href="https://felony.floppaland.com" target="_blank" rel="noopener">Floppa Felony</a><a href="https://floppamining.com" target="_blank" rel="noopener">Floppa Mining</a></div>
<div class="kff-o">Official addresses (anything else is not me): floppaland.com · kianfloppa.pages.dev · felony.floppaland.com · floppamining.com · <a href="https://kianfloppa.pages.dev/domains/">all addresses</a></div>
</footer>"""


def head(title, desc, path, extra=""):
    url = HOST + path
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{HOST}/assets/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2b6cb0">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="stylesheet" href="/assets/site.css?v={ver('assets/site.css')}">
{BING}
{extra}</head>"""


def ver(rel):
    import hashlib
    return hashlib.sha256(open(os.path.join(HERE, rel), "rb").read()).hexdigest()[:8]


def buttons(links):
    return "".join('<a class="btn%s" href="%s" target="_blank" rel="noopener">%s</a>' % (" main" if main else "", E(u), E(t))
                   for t, u, main in links)


def feature(g):
    return f"""<article class="feature {g['status']}" id="{g['id']}">
  <img src="/assets/games/{g['id']}.jpg" width="960" height="540" alt="{E(g['name'])} screenshot" loading="eager">
  <div class="ftext">
    <p class="badge {g['status']}">{E(g['badge'])}</p>
    <h2>{E(g['name'])}</h2>
    <p>{E(g['text'])}</p>
    <div class="btns">{buttons(g['links'])}</div>
  </div>
</article>"""


def card(g, badge="On hold"):
    return f"""<article class="card" id="{g['id']}">
  <a href="{E(g['url'])}" target="_blank" rel="noopener"><img src="/assets/games/{g['id']}.jpg" width="960" height="540" alt="{E(g['name'])} screenshot" loading="lazy"></a>
  <div class="ctext">
    <p class="badge hold">{E(badge)}</p>
    <h3><a href="{E(g['url'])}" target="_blank" rel="noopener">{E(g['name'])}</a></h3>
    <p>{E(g['text'])}</p>
    <p class="note">{E(g['note'])}</p>
  </div>
</article>"""


def game_url(g):
    return g.get("url") or [u for t, u, m in g["links"] if t == "Website"][0]


def ld():
    items = []
    for i, g in enumerate(GAMES, 1):
        items.append({"@type": "ListItem", "position": i, "item": {
            "@type": "VideoGame", "name": g["name"], "url": game_url(g), "description": g["text"],
            "image": f"{HOST}/assets/games/{g['id']}.jpg", "author": {"@type": "Person", "name": "KianFloppa"}}})
    data = [{"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": HOST + "/"},
            {"@context": "https://schema.org", "@type": "ItemList", "name": "Floppa games by KianFloppa",
             "numberOfItems": len(GAMES), "itemListElement": items}]
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"


def checked_text():
    d = datetime.date.fromisoformat(CHECKED)
    return f"{d.day} {d.strftime('%B')} {d.year}"


def index():
    out = [g for g in GAMES if g["status"] in ("out", "soon")]
    hold = [g for g in GAMES if g["status"] == "hold"]
    gone = [g for g in GAMES if g["status"] == "cancelled"]
    return head(TITLE, DESC, "/", ld()) + f"""
<body>
<header class="top">
  <h1 class="logo">Floppa Games</h1>
  <p class="tag">Every game by KianFloppa and where it stands.</p>
</header>
<main>
{chr(10).join(feature(g) for g in out)}
<section class="hold" aria-labelledby="hold-h">
  <h2 id="hold-h">On hold</h2>
  <p class="lead">Work on these games is paused for now. Their websites stay up, and the free ones can still be played.</p>
  <div class="grid">
{chr(10).join(card(g) for g in hold)}
  </div>
</section>
<section class="hold" aria-labelledby="gone-h">
  <h2 id="gone-h">Cancelled</h2>
  <p class="lead">No more updates for these. They stay playable, and their servers stay online.</p>
  <div class="grid">
{chr(10).join(card(g, "Cancelled") for g in gone)}
  </div>
</section>
<p class="checked">Status checked on {checked_text()}.</p>
</main>
{FOOTER}
</body>
</html>
"""


def page404():
    return head("Page not found – Floppa Games", "This page does not exist. All Floppa games are on the start page.", "/404.html") + f"""
<body>
<header class="top">
  <p class="logo"><a href="/">Floppa Games</a></p>
  <p class="tag">This page does not exist.</p>
</header>
<main><p class="lead"><a class="btn main" href="/">All Floppa games</a></p></main>
{FOOTER}
</body>
</html>
"""


def write(rel, text):
    p = os.path.join(HERE, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main():
    write("index.html", index())
    p404 = page404().replace('<meta name="robots" content="index, follow, max-image-preview:large">',
                             '<meta name="robots" content="noindex">')
    p404 = p404.replace(f'<link rel="canonical" href="{HOST}/404.html">\n', "")
    write("404.html", p404)
    write("sitemap.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{HOST}/</loc><lastmod>{CHECKED}</lastmod><priority>1.0</priority></url>
</urlset>
""")
    write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /api/\n\nSitemap: {HOST}/sitemap.xml\n")
    lines = [f"# {NAME}", "", f"> {DESC}", "", f"Status checked on {CHECKED}.", ""]
    for g in GAMES:
        status = {"out": g.get("badge", ""), "soon": g.get("badge", ""), "hold": "On hold · " + g.get("note", ""),
                  "cancelled": "Cancelled · " + g.get("note", "")}[g["status"]]
        lines.append(f"- [{g['name']}]({game_url(g)}): {status}. {g['text']}")
    write("llms.txt", "\n".join(lines) + "\n")
    print("built: index.html, 404.html, sitemap.xml, robots.txt, llms.txt (%d games)" % len(GAMES))


if __name__ == "__main__":
    main()
