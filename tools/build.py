#!/usr/bin/env python3
"""Builds floppagames.pages.dev: every KianFloppa game and where it stands.

Edit GAMES below (status, text, links), run `python3 tools/build.py`, then commit the generated files
(index.html, 404.html, sitemap.xml, llms.txt, robots.txt). Kian's order (2026-12-04): Floppa Mining first
(the finished game), Floppaland second (coming, wishlist), every other game "on hold".
Pictures (redesign 2026-12-11, Kian: "minimal and dark like the others", only real promo art): Floppa Mining
shows its official key art (assets/games/mining-keyart*.jpg, from floppamining.com's press kit, the one on IGDB),
Floppaland its official logo (assets/games/floppaland-logo.png, from floppaland.com's press kit). The other games
have no promo art yet, so they are shown as text only; no in-game screenshots on this page.
"""
import datetime, html, json, os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOST = "https://floppagames.pages.dev"
CHECKED = "2026-12-11"          # the day the statuses below were last checked; change it with them
NAME = "Floppa Games"
TITLE = "Floppa Games – every KianFloppa game project and where it stands"
DESC = ("Every game project by KianFloppa and where it stands: Floppa Mining is out and free, Floppaland comes to "
        "Early Access on 4 January 2027, the rest are on hold.")

# status: out / soon / hold / cancelled (Kian 2026-12-04: Floppa Bedwars is cancelled, still playable, servers stay online)
GAMES = [
    {"id": "mining", "name": "Floppa Mining", "status": "out", "badge": "Out now, free to play",
     "text": "Dig for treasure, upgrade your tools, hatch pets and trade with friends on multiplayer servers. "
             "Play it in your browser, on Windows with the Floppa Launcher or on Android.",
     "links": [("Play in your browser", "https://floppamining.com/play/", True),
               ("Download", "https://floppamining.com/download/", False),
               ("Website", "https://floppamining.com/", False)]},
    {"id": "floppaland", "name": "Floppaland", "status": "soon", "badge": "Early Access on 4 January 2027",
     "text": "Island life at your own pace: build your village, fish, farm, craft and sail to new islands. "
             "Early Access on the Epic Games Store from 4 January 2027, the full release on Epic and Steam is "
             "planned for July 2027.",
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
<div class="kff-s"><span>My sites:</span><a href="https://kianfloppa.pages.dev" target="_blank" rel="noopener">KianFloppa</a><a href="https://floppaland.com/">Floppaland</a><a href="https://felony.floppaland.com" target="_blank" rel="noopener">Floppa Felony</a><a href="https://floppamining.com" target="_blank" rel="noopener">Floppa Mining</a><a href="https://thefinals-data.pages.dev" target="_blank" rel="noopener">FINALS DATA</a><a href="https://floppaboost.pages.dev" target="_blank" rel="noopener">Floppa Boost</a><a href="https://floppastreamchat.pages.dev" target="_blank" rel="noopener">Floppa StreamChat</a></div>
<div class="kff-o">Official addresses (anything else is not me): floppaland.com · kianfloppa.pages.dev · felony.floppaland.com · floppamining.com · thefinals-data.pages.dev · <a href="https://kianfloppa.pages.dev/domains/">all addresses</a></div>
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
<meta name="theme-color" content="#0d0e12">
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
    if g["id"] == "mining":
        art = ('<a class="art key" href="https://floppamining.com/" target="_blank" rel="noopener">'
               '<img src="/assets/games/mining-keyart.jpg" srcset="/assets/games/mining-keyart-640.jpg 640w, /assets/games/mining-keyart.jpg 1280w" '
               'sizes="(min-width: 900px) 640px, 100vw" width="1280" height="720" alt="Floppa Mining key art: the official logo over the first island" fetchpriority="high"></a>')
    else:
        art = ('<a class="art logo-art %s" href="%s" target="_blank" rel="noopener"><img src="/assets/games/%s-logo.png" width="900" height="266" alt="%s logo" loading="eager"></a>'
               % (g["id"], E(game_url(g)), g["id"], E(g["name"])))
    return f"""<article class="feature {g['status']}" id="{g['id']}">
  {art}
  <div class="ftext">
    <p class="badge {g['status']}">{E(g['badge'])}</p>
    <h2>{E(g['name'])}</h2>
    <p>{E(g['text'])}</p>
    <div class="btns">{buttons(g['links'])}</div>
  </div>
</article>"""


def card(g, badge="On hold"):
    return f"""<a class="row" id="{g['id']}" href="{E(g['url'])}" target="_blank" rel="noopener">
  <span class="rtext"><h3>{E(g['name'])}</h3><span class="desc">{E(g['text'])}</span></span>
  <span class="rnote">{E(g['note'])}</span>
</a>"""


def game_url(g):
    return g.get("url") or [u for t, u, m in g["links"] if t == "Website"][0]


def ld():
    items = []
    for i, g in enumerate(GAMES, 1):
        items.append({"@type": "ListItem", "position": i, "item": {
            "@type": "VideoGame", "name": g["name"], "url": game_url(g), "description": g["text"],
            "author": {"@type": "Person", "name": "KianFloppa"}}})
        if g["id"] == "mining":
            items[-1]["item"]["image"] = f"{HOST}/assets/games/mining-keyart.jpg"
    data = [{"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": HOST + "/"},
            {"@context": "https://schema.org", "@type": "ItemList", "name": "Game projects by KianFloppa",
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
  <p class="tag">Every game project by KianFloppa and where it stands.</p>
</header>
<main>
{chr(10).join(feature(g) for g in out)}
<section class="list" aria-labelledby="hold-h">
  <div class="lhead"><h2 id="hold-h">On hold</h2><p>Work is paused. The websites stay up, and the free ones can still be played.</p></div>
  <div class="rows">
{chr(10).join(card(g) for g in hold)}
  </div>
</section>
<section class="list" aria-labelledby="gone-h">
  <div class="lhead"><h2 id="gone-h">Cancelled</h2><p>No more updates. Still playable, the servers stay online.</p></div>
  <div class="rows">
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
<main><p class="center"><a class="btn main" href="/">All game projects</a></p></main>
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
