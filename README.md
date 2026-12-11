# floppagames-site

**https://floppagames.pages.dev**: every KianFloppa game and where it stands (made 2026-12-04, Kian: "a new site that
just shows all floppa games and their development status. primarily show floppamining because its the only finished
game second floppaland as coming and wishlistable and rest as on hold").

## How it is made

One page. Everything on it comes from the `GAMES` list in `tools/build.py`:

```
python3 tools/build.py        # writes index.html, 404.html, sitemap.xml, robots.txt, llms.txt
python3 tools/seo_check.py .  # must end with "OK: all required items present"
python3 tools/csp_check.py --lint .
```

Then commit the generated files and push (`git pull` first). Cloudflare Pages builds nothing: the project
`floppagames` deploys the repo root as it is (Git integration, production branch `main`, previews off).

**When a game's status changes**, change its entry in `GAMES` (status `out` / `soon` / `hold`, badge or note, text,
links) and `CHECKED` (the date the statuses were checked), run the build, commit.

- Look (redesign 2026-12-11, Kian: "minimal and dark like the others", "ugly non promo images"): dark page, gold accent,
  Fredoka headings. Only official promo art is shown: Floppa Mining's key art (`assets/games/mining-keyart.jpg` and
  `-640.jpg`, from floppamining.com's press kit, the same picture as on IGDB) and Floppaland's logo
  (`assets/games/floppaland-logo.png`, from floppaland.com's press kit). Games without promo art are text rows only:
  no in-game screenshots on this page. When a game gets real promo art, it can get a picture again.
- `assets/og.jpg`: the share picture (1200x630), cut from Floppa Mining's key art.
- `assets/site.css`, `assets/fonts/` (Fredoka Bold, OFL), `favicon.png` (the KianFloppa icon).

## Files that must stay

`SECURITY.md`, `INDEXING.md`, `CLAUDE.md`, `_headers`, `functions/_middleware.js` (404 for internal files and the
per-page nonce of the strict script policy), `.well-known/security.txt`, `googlee3e2342532254b80.html` (Search
Console), the Bing meta tag in every page's head, the IndexNow key file (`<key>.txt` at the root; the daily IndexNow
job lives in kianfloppa-site `.github/workflows/indexnow.yml`).

## Where it is listed

kianfloppa-site `functions/api/domains.js` (official addresses), kianfloppa-site `docs/REBUILD.md`,
floppaland.com/security/, Google Search Console and Bing Webmaster Tools.
