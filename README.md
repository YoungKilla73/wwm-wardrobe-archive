# WWM Archive

Unofficial fan archive of every Where Winds Meet (燕云十六声) outfit and weapon skin on the global and Chinese servers: official art and clips, every piece in each set, how to get it, prices and release dates.

Not affiliated with or endorsed by NetEase or Everstone Studio. Game art and clips belong to their owners.

Live at https://wwmarchive.pages.dev — made by Leon.

Static site: open `index.html` or serve the folder with any web server.

Share links: `i/<item id>.html` pages carry each item's own link preview (title, description and `og/<item id>.jpg` picture) for Discord and other apps, then send visitors on to `/#<item id>`. Rebuild them after any `data.json` change with `python3 build2/share_pages.py`.

Full list page: `all.html` (served at `/all`) lists every item by name (English and Chinese) so search engines can find them, and it's in `sitemap.xml`. Rebuild both after any `data.json` change with `python3 build/all_page.py`.

## Offline and app install (sw.js)

`sw.js` lets the site work offline and be installed as an app.

- Pages and `data.json` always come from the network first. The saved copy is only used offline, so new data shows up right away.
- Pictures (`th/`, `g/`, `p/`, `r/`, `img/`, `og/`) load from the saved copy and refresh in the background. Up to 700 are kept.
- Clips (`v/`) and share pages (`i/`) are never cached.
- If you change the caching rules, bump the cache names at the top of `sw.js` (for example `wwa-pages-v2` to `wwa-pages-v3`). Old caches are then deleted.

## Editing dates and notes by hand (data.json)

- **Key dates** (`ev`): shown on the home page ("Coming up") and on Now on global, with a countdown, in the Discord summary and in the calendar file. Past dates hide themselves. Each entry looks like this:

  ```json
  {"d": "2026-12-25", "t": "Jiangnan arrives on global", "n": "Optional one-line note.", "h": "#timeline", "hl": "Optional link text"}
  ```

  `d` and `t` are required. `n` adds a note, and `h` plus `hl` add a link under the note.
- **Archive updates** (`news`): newest first, each as `["2026-12-02", "What changed.", "#page"]`. The home page shows the latest few.
- **Last checked** (`checked`): the date shown in the hero and footer.
- After changing `data.json`, change the `?v=` number in `index.html` in both places (the `preload` link and the `fetch` call) so browsers pick up the new file.

## What visitors keep in their browser

Saved items, owned items (the collection tracker), personal notes, recent searches and filter choices are stored in each visitor's own browser (localStorage), not on the server. Visitors move them between devices with the share links on My list, or with the backup file (Download backup / Restore from file at the bottom of My list).

## Using the data in a bot or another tool

`https://wwmarchive.pages.dev/data.json` is plain JSON, so a Discord bot or spreadsheet can read it directly. The main parts:

- `items`: every cosmetic. Common fields:
  - `id` (also the page link: `https://wwmarchive.pages.dev/#<id>`, or `/i/<id>` for a link with a preview card), `en` English name, `cn` Chinese name, `tr` our translation of the Chinese name
  - `k` kind (`Outfit set`, `Outfit`, `Weapon skin`, `Hairstyle`, `Effect`, `Companion`, `Mount`, `Extra`), `sub` weapon type or VFX type
  - `st` server status: `global`, `soon` (dated for global), `cn` (China only) or `unconfirmed`
  - `gd` global release date, `cd` China release date (YYYY-MM-DD)
  - `ty` how you get it (`Shop`, `Gacha`, `Battle Pass`, `Event`, `Free`), `how` the details, `pr` price, `pd` rough draw count for gacha items
  - `av` availability window on global: `s` start and `e` end (ISO times), `est` true when the end is our estimate
  - `pc` pieces in the set, `co` main colours, `el` elegance, `d` short description
  - pictures: `img` gallery sizes, served at `g/<id>_<n>.webp`; `th` means a card thumbnail exists at `th/<id>.webp`; `ava` is the index of the avatar portrait in `img`
  - clips: `vid` is a list of `[file, width, height, kind]` with kind `video` (has sound, controls) or `anim` (silent loop); its poster is `g/<id>_p<n>.webp`. A fifth value `wgm` marks an in-game preview clip from Where Guilds Meet (files `v/<id>_w<n>.mp4`); the item page credits them
- `ev`: key dates, `news`: archive update notes, `checked`: the date the data was last checked.

## The claude.ai page

The old claude.ai copy of the archive is now a front door: news, key dates, the newest items and a big link here. claude.ai pages hold at most 512 files, so the full site can't live there. `python3 build/front_door.py` rebuilds it from `data.json` into `/home/claude/fd/` for publishing.

## Shop pages (Shop & dates)

The "Shop & dates" link opens a tab bar: On sale now (`#now`), Upcoming with a week strip and calendar (`#upcoming`), Left the shop (`#left`), Draws (`#draws`), Soaring Record (`#soar`), Cost calculator (`#cost`) and Clips (`#watch`).

- `dc` on an item is a temporary sale: `{"p": "300 Echo Beads", "e": "<end, ISO with +08:00>"}`. While it lasts, cards show a Sale badge and the old price struck through; it disappears by itself after `e`.
- `draws` (top level) lists draws: `kind` is `tab`, `special` or `ended`; `tiers` are `[label, [names]]`, `stages` are `[stage, cost a draw, guarantee, prizes]`. Names that match an item's English name become links.
- `soar` holds the Soaring Record phases and tiers (`[name, points, dollars, rewards, grand prize?]`).
- `packs` are the US Echo Bead packs `[beads, dollars]` the cost calculator uses.
- Mounts use ids `m<WGM number>`, pet sets and pet accessories `q<WGM number>`.

## The wardrobe screen and lobby

- On screens 1000px and wider, Outfits, Weapon skins and Other cosmetics open as a wardrobe screen: a sticky stage on the left shows the selected item (pictures and clips, price, availability, pieces, Save/Own/Cost/Compare), and the grid on the right selects into it. ← → flip through the list, Enter or a double-click opens the full item page. Filters sit behind the Filters button there. Narrower screens keep the plain grid, where a tap opens the item page.
- The home page opens with a lobby: up to six featured outfits (newest on global and in China, leaving soon, on sale, coming next) that rotate every 8 seconds, pause on hover, and can be picked from the row underneath. It's built by `lobbySlides()`.
- Item pages glow with a blurred copy of the item's art behind them.
- The top menu is grouped: Home, Wardrobe (outfits, weapon skins, other cosmetics), Shop & dates, China (Coming from CN, bosses, regions, timeline) and My list. Coming from CN uses the same wardrobe screen, ordered by the month or by our global guess.

## Tags & quick filters

- **Price row** in Filters: Free, 60 / 180 / 300 / 680 / 1,280 / 2,580 Echo Beads, Sound Jade, Harmonic Cores (sale prices count).
- **⏳ Time-limited** chip: items on sale now that have an end date.
- **Category tabs** on the wardrobe screen: Outfits, Weapons, Hairstyles, VFX, Mounts, Companions & pets, Extras, Coming from CN.
- **Search words**: `1280`, `1280p`, `60p`, `mount`, `weapon`, `accessory`, `pet`, `limited`, `sale`, piece names.
- **Tags row** on every item page; each tag links to the matching filtered list (e.g. `#extras?xk=Mount`, `#wardrobe?pr=eb1280`, `#wardrobe?lim=1`).

## Item links and Discord previews

- An open item's address is `/i/<id>` (for example `https://wwmarchive.pages.dev/i/o5217`), so copying it straight from the address bar gives a link whose Discord/social preview shows that item's picture, name and price.
- `/i/<id>` serves the item's share page (Open Graph tags + `og/<id>.jpg`), which forwards people to `/#<id>`; the app then shows `/i/<id>` again.
- Old `/#<id>` links still open the item, but they preview as the home page because the part after `#` never reaches the server.

## Feed, sitemap and "new for you"

- `python3 build/meta.py` (run after `share_pages.py` and `build/all_page.py` on every data change) adds each item's `ad` date (first day it appeared in `data.json`, from git history), writes `feed.xml` (Atom: every archive update with thumbnails of the items added that day) and `sitemap.xml` (home, `/all` and every `/i/<id>` page).
- The feed works in RSS readers and Discord RSS bots: `https://wwmarchive.pages.dev/feed.xml`.
- The home page shows "New since your last visit" (items whose `ad` is after the visitor's previous visit) and cards get a "New for you" badge; catalogue pages can sort by "Recently added here".
- Item pages show when the item was added, a US-dollar estimate for Echo Bead prices (cheapest mix of bead packs) and a "Save picture" button. The home news has "Copy latest update for Discord"; My list shows what an owned collection cost.
