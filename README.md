# WWM Archive

Unofficial fan archive of every Where Winds Meet (燕云十六声) outfit and weapon skin on the global and Chinese servers: official art and clips, every piece in each set, how to get it, prices and release dates.

Not affiliated with or endorsed by NetEase or Everstone Studio. Game art and clips belong to their owners.

Live at https://wwmarchive.pages.dev — made by Leon.

Static site: open `index.html` or serve the folder with any web server.

Share links: `i/<item id>.html` pages carry each item's own link preview (title, description and `og/<item id>.jpg` picture) for Discord and other apps, then send visitors on to `/#<item id>`. Rebuild them after any `data.json` change with `python3 build2/share_pages.py`.

## Offline and app install (sw.js)

`sw.js` lets the site work offline and be installed as an app.

- Pages and `data.json` always come from the network first. The saved copy is only used offline, so new data shows up right away.
- Pictures (`th/`, `g/`, `p/`, `r/`, `img/`, `og/`) load from the saved copy and refresh in the background. Up to 700 are kept.
- Clips (`v/`) and share pages (`i/`) are never cached.
- If you change the caching rules, bump the cache names at the top of `sw.js` (for example `wwa-pages-v2` to `wwa-pages-v3`). Old caches are then deleted.
