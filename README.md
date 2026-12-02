# WWM Archive

Unofficial fan archive of every Where Winds Meet (燕云十六声) outfit and weapon skin on the global and Chinese servers: official art and clips, every piece in each set, how to get it, prices and release dates.

Not affiliated with or endorsed by NetEase or Everstone Studio. Game art and clips belong to their owners.

Live at https://wwmarchive.pages.dev — made by Leon.

Static site: open `index.html` or serve the folder with any web server.

Share links: `i/<item id>.html` pages carry each item's own link preview (title, description and `og/<item id>.jpg` picture) for Discord and other apps, then send visitors on to `/#<item id>`. Rebuild them after any `data.json` change with `python3 build2/share_pages.py`.

Full list page: `all.html` lists every item by name (English and Chinese) so search engines can find them, and it's in `sitemap.xml`. Rebuild both after any `data.json` change with `python3 build/all_page.py`.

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

Saved items, owned items (the collection tracker), recent searches and filter choices are stored in each visitor's own browser (localStorage), not on the server. Visitors move them between devices with the share links on My list.
