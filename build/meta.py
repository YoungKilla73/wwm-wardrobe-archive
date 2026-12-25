"""Adds "added to the archive" dates to data.json and writes feed.xml and sitemap.xml.

ad  = the day an item first appeared in data.json (from git history; new uncommitted items get today).
feed.xml    = Atom feed of the archive's news, each entry with the items added that day (for RSS readers and Discord RSS bots).
sitemap.xml = home page, the full list and every item's /i/<id> page.
Run from the repo root after any data change:  python3 build/meta.py
"""
import json, subprocess, datetime, html, os
SITE = 'https://wwmarchive.pages.dev/'
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R)
D = json.load(open('data.json'))
items = D['items']

# ---- first-seen dates from git history ----
cache_f = 'build/.ad_cache.json'
cache = json.load(open(cache_f)) if os.path.exists(cache_f) else {'seen': {}, 'done': []}
log = subprocess.run(['git', 'log', '--reverse', '--format=%H %cs', '--', 'data.json'], capture_output=True, text=True, check=True).stdout.split('\n')
for line in filter(None, log):
    h, day = line.split()
    if h in cache['done']: continue
    try: old = json.loads(subprocess.run(['git', 'show', f'{h}:data.json'], capture_output=True, text=True, check=True).stdout)
    except Exception: cache['done'].append(h); continue
    lst = old['items'] if isinstance(old, dict) else old
    for i in lst:
        if isinstance(i, dict) and 'id' in i: cache['seen'].setdefault(i['id'], day)
    cache['done'].append(h)
json.dump(cache, open(cache_f, 'w'))
first = min(cache['seen'].values()) if cache['seen'] else None
today = datetime.date.today().isoformat()
for i in items:
    i['ad'] = cache['seen'].get(i['id'], today)
D['ad0'] = first                      # day the archive's data began; items from that day are the original import
json.dump(D, open('data.json', 'w'), ensure_ascii=False, separators=(',', ':'))

# ---- Atom feed ----
def x(s): return html.escape(s or '', quote=True)
by_ad = {}
for i in items:
    if i['ad'] != first: by_ad.setdefault(i['ad'], []).append(i)
def thumb_html(lst):
    out = []
    for i in lst[:24]:
        img = f'<img src="{SITE}th/{x(i["id"])}.webp" width="102" height="128" alt="">' if i.get('th') is not None else ''
        out.append(f'<a href="{SITE}i/{x(i["id"])}">{img}<br>{x(i["en"])}</a>')
    more = f'<p>…and {len(lst) - 24} more.</p>' if len(lst) > 24 else ''
    return ('<p>Added to the archive:</p><p>' + ' · '.join(out) + '</p>' + more) if out else ''
entries = []
news = D.get('news', [])[:40]
seen_days = set()
for k, (day, text, link) in enumerate(news):
    # attach the day's new items to the first news line of that day only
    add = '' if day in seen_days else thumb_html(by_ad.get(day, []))
    seen_days.add(day)
    href = SITE + (link if link and not link.startswith('#') else '') + (link if link and link.startswith('#') else '')
    title = text if len(text) <= 110 else text[:107].rsplit(' ', 1)[0] + '…'
    uid = f'tag:wwmarchive.pages.dev,{day}:news-{len([n for n in news[k:] if n[0] == day])}'
    entries.append(f'''  <entry>
    <title>{x(title)}</title>
    <link href="{x(href)}"/>
    <id>{uid}</id>
    <updated>{day}T12:00:00Z</updated>
    <content type="html">{x('<p>' + html.escape(text) + '</p>' + add)}</content>
  </entry>''')
upd = (news[0][0] if news else today) + 'T12:00:00Z'
feed = f'''<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <title>WWM Wardrobe Archive · updates</title>
  <subtitle>New Where Winds Meet outfits, weapon skins, VFX and dates on the global and China servers.</subtitle>
  <link href="{SITE}"/>
  <link rel="self" href="{SITE}feed.xml"/>
  <id>{SITE}</id>
  <updated>{upd}</updated>
  <author><name>Leon</name></author>
  <icon>{SITE}img/apple-touch-icon.png</icon>
{chr(10).join(entries)}
</feed>
'''
open('feed.xml', 'w').write(feed)

# ---- sitemap ----
lm = D.get('checked', today)
urls = [f'  <url><loc>{SITE}</loc><lastmod>{lm}</lastmod><changefreq>daily</changefreq></url>',
        f'  <url><loc>{SITE}all</loc><lastmod>{lm}</lastmod><changefreq>weekly</changefreq></url>']
for i in items:
    if os.path.exists(f'i/{i["id"]}.html'):
        urls.append(f'  <url><loc>{SITE}i/{i["id"]}</loc><lastmod>{i["ad"]}</lastmod></url>')
open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(urls) + '\n</urlset>\n')
print(f'ad: {len(cache["seen"])} ids from {len(cache["done"])} commits (first {first}); feed: {len(entries)} entries; sitemap: {len(urls)} urls')
