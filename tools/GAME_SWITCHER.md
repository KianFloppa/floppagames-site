# The game switcher list (all Floppa game sites)

The list that opens from the arrow next to the logo is the same on every Floppa game site (since 2026-12-20):
floppamining.com, floppaland.com, felony., kart., party., floppatopia., odyssey.floppaland.com and floppamystery.pages.dev.

- Order: Free to play (Floppa Mining), Paid game (Floppaland), then **Coming soon**, folded into one row with the
  number of games. It opens with a tap. On a coming soon game's own site that row starts open.
- Floppa Mining and Floppaland both use the thick one-line logo (Fredoka Bold in capitals, dark outline).
- Change the list in `game_switcher.py` (`GAMES`), then run it on every site:
  `python3 game_switcher.py <site key> <site folder>` (floppaland.com: on `tools/layout.html` with `--data-m`, then
  `tools/sync_layout.py`; floppamining.com: on `tools/header.html`, then `tools/build.py`; Floppa Felony: the
  `GAMEMENU` line in `tools/build.py`, then `tools/build.py`).
- `game_switcher.css` is the style block at the end of each site's header stylesheet (layout.css or header.css).
  Bump the `?v=` of that stylesheet after a change, or browsers keep the old style.
