"""Build all.html: one plain page listing every item (English and Chinese names, type, status, price),
so search engines can find items by name. Each row links into the app at /#<item id>.
Run after any data.json change:  python3 build/all_page.py
"""
import datetime
import html
import json
import os

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
OUTFIT = {'Outfit set', 'Outfit'}
GROUPS = [('Outfits', lambda i: i['k'] in OUTFIT), ('Weapon skins', lambda i: i['k'] == 'Weapon skin'),
          ('Hairstyles', lambda i: i['k'] == 'Hairstyle'), ('VFX and effects', lambda i: i['k'] == 'Effect'),
          ('Companions, mounts and extras', lambda i: i['k'] not in OUTFIT and i['k'] not in ('Weapon skin', 'Hairstyle', 'Effect'))]
ST = {'global': 'Global', 'soon': 'Coming to global', 'cn': 'China only', 'unconfirmed': 'Unconfirmed'}
PRICE = {'Gacha': 'Draw only', 'Free': 'Free', 'Battle Pass': 'Battle Pass', 'Event': 'Event reward'}


def fd(d):
    try:
        x = datetime.date.fromisoformat(d[:10])
        return f'{x:%b} {x.day}, {x.year}'
    except Exception:
        return ''


def when(it):
    if it['st'] == 'global' and it.get('gd'):
        return fd(it['gd'])
    if it['st'] == 'soon' and it.get('gd'):
        return fd(it['gd'])
    if it.get('cd'):
        return 'China ' + fd(it['cd'])
    return ''


def server(it):
    if it['st'] == 'soon' and it.get('gd'):
        return 'Global from ' + fd(it['gd'])
    return ST.get(it['st'], '')


def kind(it):
    if it['k'] == 'Weapon skin' and it.get('sub'):
        return 'Weapon skin · ' + it['sub']
    if it['k'] == 'Effect':
        return it.get('sub') or 'VFX'
    return it['k']


def main():
    d = json.load(open(f'{SITE}/data.json', encoding='utf-8'))
    items = d['items']
    key = lambda i: (i.get('gd') or i.get('cd') or '')
    sections = []
    for title, f in GROUPS:
        g = sorted([i for i in items if f(i)], key=key, reverse=True)
        if not g:
            continue
        rows = '\n'.join(
            f'<tr><td><a href="/#{E(i["id"])}">{E(i["en"])}</a></td><td lang="zh">{E(i.get("cn") or "")}</td>'
            f'<td>{E(kind(i))}</td><td>{E(server(i))}</td><td>{E(when(i))}</td>'
            f'<td>{E(i.get("pr") or PRICE.get(i.get("ty"), ""))}</td></tr>' for i in g)
        sections.append(f'<h2 id="{E(title.split()[0].lower())}">{E(title)} <small>{len(g)}</small></h2>'
                        f'<div class="tw"><table><thead><tr><th>Name</th><th>Chinese name</th><th>Type</th><th>Server</th>'
                        f'<th>Released</th><th>Price</th></tr></thead><tbody>\n{rows}\n</tbody></table></div>')
    n = len(items)
    page = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Every Where Winds Meet outfit, weapon skin and hairstyle · WWM Archive</title>
<meta name="description" content="A list of all {n} Where Winds Meet cosmetics in the archive: outfits, weapon skins, hairstyles and VFX on the global and Chinese servers, with Chinese names, release dates and prices.">
<link rel="canonical" href="https://wwmarchive.pages.dev/all">
<link rel="icon" type="image/png" href="/img/favicon.png">
<meta name="theme-color" content="#0b0d12">
<style>
body{{margin:0;background:#0b0d12;color:#ebe5d9;font:15px/1.5 Georgia,"Noto Serif",serif}}
.w{{max-width:1180px;margin:0 auto;padding:28px 18px 60px}}
a{{color:#ecd08a}} h1{{font-size:30px;margin:0 0 6px;color:#d8c391}} h2{{margin:34px 0 10px;color:#d8c391;font-size:21px}}
h2 small{{color:#a49c8f;font-size:14px;font-weight:normal}} p{{color:#a49c8f;max-width:760px}}
.tw{{overflow-x:auto}} table{{border-collapse:collapse;width:100%;min-width:720px}}
th,td{{text-align:left;padding:7px 10px;border-bottom:1px solid rgba(216,195,145,.18);vertical-align:top}}
th{{color:#a49c8f;font-weight:normal;font-size:13px;text-transform:uppercase;letter-spacing:.05em}}
td:nth-child(2){{font-family:"Noto Serif SC",serif;color:#d8c391}} nav a{{margin-right:14px}}
</style></head><body><div class="w">
<nav><a href="/">← WWM Archive</a><a href="/#wardrobe">Wardrobe</a><a href="/#weapons">Weapon skins</a><a href="/#extras">Other cosmetics</a><a href="/#cn">Coming from CN</a></nav>
<main>
<h1>Every item in the archive</h1>
<p>All {n} Where Winds Meet (燕云十六声) cosmetics in the WWM Archive, newest first: outfits, weapon skins, hairstyles and VFX on the global and Chinese servers. Tap a name for official art, clips, every piece in the set and how to get it. Unofficial fan archive by Leon; checked {E(fd(d.get("checked", "")))}.</p>
{"".join(sections)}
</main>
</div></body></html>
'''
    open(f'{SITE}/all.html', 'w', encoding='utf-8').write(page)
    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          '  <url><loc>https://wwmarchive.pages.dev/</loc><changefreq>weekly</changefreq></url>\n'
          f'  <url><loc>https://wwmarchive.pages.dev/all</loc><lastmod>{d.get("checked", "")}</lastmod><changefreq>weekly</changefreq></url>\n'
          '</urlset>\n')
    open(f'{SITE}/sitemap.xml', 'w').write(sm)
    print('all.html:', n, 'items')


if __name__ == '__main__':
    main()
