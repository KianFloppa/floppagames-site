#!/usr/bin/env python3
"""One game switcher list for every Floppa game website (the list that opens from the arrow next to the logo).

2026-12-20 (Kian): the list must look the same on ALL Floppa sites, and the "Coming soon" games are hidden by
default (folded under a "Coming soon" row that opens on a tap) unless the site itself belongs to a coming soon game,
then that group starts open. Same order everywhere: Floppa Mining, Floppaland, then the coming soon games.

  python3 game_switcher.py SITE_KEY FILE_OR_DIR [...]   rewrite every <div class="brandmenu">…</div> in place

SITE_KEY: mining, floppaland, felony, mystery, kart, party, topia, odyssey (marks "you're here").
Use --data-m for floppaland.com's tools/layout.html (its sync_layout.py marks the current entry by data-m).
The fold is a plain <details>, so it works without script and with the strict script policy.
Kept in KianFloppa/floppagames-site (tools/game_switcher.py); copy the CSS block from there too."""
import os, re, sys

GAMES = [  # key, url, dot colour, logo html, aria name, subtitle, group
    ("mining", "https://floppamining.com/", "#ffd166", '<span class="lg lg-mining">Floppa Mining</span>', "Floppa Mining", "Digging game · free to play", "free"),
    ("hub", "https://floppaland.com/", "#5fd0a0", '<span class="lg lg-main">Floppaland</span>', "Floppaland", "Island life &amp; adventure · paid game", "paid"),
    ("felony", "https://felony.floppaland.com/", "#e08a3c", '<span class="lg lg-felony">Floppa Felony</span>', "Floppa Felony", "Cops &amp; robbers · free public test", "soon"),
    ("mystery", "https://floppamystery.pages.dev/", "#d8dce4", 'Floppa Mystery', "Floppa Mystery", "Murder mystery · free open beta", "soon"),
    ("kart", "https://kart.floppaland.com/", "#ff5e5e", '<span class="lg lg-kart"><span>FLOPPA</span> <span class="a">KART</span></span>', "Floppa Kart", "Kart racing · paid game", "soon"),
    ("party", "https://party.floppaland.com/", "#c58cff", '<span class="lg lg-party"><span>FLOPPA</span> <span class="a">PARTY</span></span>', "Floppa Party", "Party board game · paid game", "soon"),
    ("topia", "https://floppatopia.floppaland.com/", "#7fd0ff", '<span class="lg lg-topia">Floppatopia</span>', "Floppatopia", "Team adventure · paid game", "soon"),
    ("odyssey", "https://odyssey.floppaland.com/", "#ffe14d", '<span class="lg lg-ody"><span>FLOPPA</span> <span class="a">ODYSSEY</span></span>', "Floppa Odyssey", "3D platformer · paid game", "soon"),
]
ALIAS = {"floppaland": "hub", "floppatopia": "topia"}
CHEV = '<svg class="bm-chev" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def menu(site, data_m=False):
    site = ALIAS.get(site, site)
    out, soon = ['<div class="brandmenu">'], []
    for key, url, col, logo, name, sub, grp in GAMES:
        here = key == site and not data_m
        href = "/" if key == site else url
        attrs = 'href="%s"' % href
        if key != site:
            attrs += ' target="_blank" rel="noopener"'
        if data_m:
            attrs += ' data-m="%s"' % key
        cls = (["bm-soon"] if grp == "soon" else []) + (["cur"] if here else [])
        if cls:
            attrs += ' class="%s"' % " ".join(cls)
        if here:
            attrs += ' aria-current="true"'
        a = '<a %s><span class="bm-ic" style="background:%s" aria-hidden="true"></span><b aria-label="%s">%s</b><small>%s</small></a>' % (attrs, col, name, logo, sub)
        if grp == "soon":
            soon.append(a)
        else:
            out.append('<p class="bm-sep">%s</p>' % ("Free to play" if grp == "free" else "Paid game"))
            out.append(a)
    is_soon = any(site == g[0] and g[6] == "soon" for g in GAMES)
    out.append('<details class="bm-fold"%s><summary class="bm-sep"><span>Coming soon</span><em>%d</em>%s</summary>%s</details>'
               % (" open" if is_soon else "", len(soon), CHEV, "".join(soon)))
    more = "/modes/" if site == "hub" else "https://floppaland.com/modes/"
    out.append('<a href="%s"%s%s class="bm-all"><b>More Floppa games</b></a>' % (more, "" if site == "hub" else ' target="_blank" rel="noopener"', ' data-m="modes"' if data_m else ""))
    out.append("</div>")
    return "".join(out)

BLOCK = re.compile(r'<div class="brandmenu">.*?</div>(?=\s*</div>)', re.S)

def run(site, paths, data_m=False):
    new = menu(site, data_m)
    n = 0
    for p in paths:
        files = [p] if os.path.isfile(p) else [os.path.join(d, f) for d, _, fs in os.walk(p) if "/.git" not in d for f in fs if f.endswith((".html", ".py"))]
        for f in files:
            if f.endswith("game_switcher.py"):
                continue
            s = open(f, encoding="utf-8").read()
            if '<div class="brandmenu">' not in s:
                continue
            t = BLOCK.sub(lambda m: new, s)
            if t != s:
                open(f, "w", encoding="utf-8").write(t); n += 1
    return n

if __name__ == "__main__":
    a = sys.argv[1:]
    dm = "--data-m" in a
    a = [x for x in a if x != "--data-m"]
    print(run(a[0], a[1:], dm), "files rewritten")
