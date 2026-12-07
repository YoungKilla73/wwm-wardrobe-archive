"""Front-door page for the old claude.ai copy of the archive.
claude.ai pages can hold at most 512 files, so the full site can't live there.
This writes a small page (latest news, newest items, key dates, a big link to
the live site) to /home/claude/fd/ for publishing. Rerun after data updates."""
import json, os, shutil, html, datetime

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = '/home/claude/fd'
LIVE = 'https://wwmarchive.pages.dev/'
D = json.load(open(os.path.join(SITE, 'data.json'), encoding='utf-8'))
its = D['items']
e = html.escape

def fmt(d):
    return datetime.date.fromisoformat(d).strftime('%b %-d, %Y')

glob_new = sorted([i for i in its if i['st'] == 'global' and i.get('gd') and i.get('th')], key=lambda i: i['gd'], reverse=True)[:6]
cn_new = sorted([i for i in its if i['st'] == 'cn' and i.get('cd') and i.get('th')], key=lambda i: i['cd'], reverse=True)[:6]
clips = sum(len(i.get('vid') or []) for i in its)
counts = {
    'outfits': sum(1 for i in its if i['k'] in ('Outfit set', 'Outfit')),
    'weapons': sum(1 for i in its if i['k'] == 'Weapon skin'),
    'cn': sum(1 for i in its if i['st'] == 'cn'),
}

def card(i, date):
    kind = i['k'] + (' · ' + i['sub'] if i.get('sub') and i['k'] == 'Weapon skin' else '')
    return (f'<a class="card" href="{LIVE}#{e(i["id"])}"><img src="th/{e(i["id"])}.webp" alt="" width="340" height="425" loading="lazy">'
            f'<span class="cn">{e(i.get("cn") or "")}</span><b>{e(i["en"])}</b><small>{e(kind)} · {e(fmt(date))}</small></a>')

news = ''.join(f'<li><time>{e(fmt(d))}</time><p>{e(t)}</p></li>' for d, t, *_ in D['news'][:4])
evs = ''.join(f'<li data-d="{e(x["d"])}"><time>{e(fmt(x["d"]))}</time><div><b>{e(x["t"])}</b><p>{e(x.get("n", ""))}</p></div><span class="in"></span></li>'
              for x in D['ev'])
gl = ''.join(card(i, i['gd']) for i in glob_new)
cn = ''.join(card(i, i['cd']) for i in cn_new)

page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>WWM Wardrobe Archive</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&family=Noto+Serif:wght@400;600&family=Noto+Serif+SC:wght@600&display=swap" rel="stylesheet">
<style>
/* VOICE: the archive's own night-ink and gold, calm and inviting.
   IDEA: a gate in a wall: you see the courtyard through it, then walk to the real site.
   PICTURE: the archive's hero art full-bleed behind the title, then real item cards.
   COLOUR and TYPE: ink #0b0d12, gold #d8c391, vermilion accent; Cinzel titles, Noto Serif text, one palette in both themes.
   LAYOUT: hero with the big link, coming-up dates, two rows of newest items, news, footer. */
:root{{color-scheme:dark;--ink:#0b0d12;--panel:#161a22;--line:#2a303c;--text:#ebe5d9;--muted:#a49c8f;--gold:#d8c391;--gold2:#ecd08a;--verm:#b8382f}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--ink);color:var(--text);font:16px/1.55 "Noto Serif",Georgia,serif;overflow-x:clip}}
a{{color:var(--gold2)}}
.wrap{{max-width:1180px;margin:0 auto;padding:0 max(4vw,16px)}}
h2{{font:600 26px/1.15 Cinzel,"Noto Serif",serif;color:var(--gold);margin:0 0 16px;letter-spacing:.02em}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
body{{background:var(--ink) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .86 0 0 0 0 .79 0 0 0 0 .62 0 0 0 .045 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E") repeat}}
.hero:after{{content:"";position:absolute;left:0;right:0;bottom:-1px;height:clamp(70px,13vw,180px);background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1440 220' preserveAspectRatio='none'%3E%3Cdefs%3E%3ClinearGradient id='m' x1='0' y1='0' x2='0' y2='1'%3E%3Cstop offset='0' stop-color='%239fb3c8' stop-opacity='.10'/%3E%3Cstop offset='1' stop-color='%230b0d12' stop-opacity='0'/%3E%3C/linearGradient%3E%3C/defs%3E%3Cpath fill='%231b2431' fill-opacity='.55' d='M0 128C110 92 180 118 268 80C340 50 402 96 488 70C590 40 650 102 758 58C858 20 930 92 1042 74C1140 58 1206 104 1306 70C1366 52 1410 80 1440 72V220H0Z'/%3E%3Cpath fill='url(%23m)' d='M0 128C110 92 180 118 268 80C340 50 402 96 488 70C590 40 650 102 758 58C858 20 930 92 1042 74C1140 58 1206 104 1306 70C1366 52 1410 80 1440 72V220H0Z'/%3E%3Cpath fill='%23121821' fill-opacity='.92' d='M0 168C136 128 222 166 330 136C432 108 520 152 642 128C762 104 846 160 982 138C1102 120 1182 162 1302 140C1382 126 1420 140 1440 136V220H0Z'/%3E%3Cpath fill='%230b0d12' d='M0 202C204 182 362 206 562 190C762 174 902 206 1102 192C1262 182 1362 198 1440 192V220H0Z'/%3E%3C/svg%3E") bottom/100% 100% no-repeat;pointer-events:none;z-index:0}}
.hero .wrap{{z-index:1}}
h2:after{{content:"";display:block;width:min(320px,60%);height:10px;margin-top:8px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 600 14' preserveAspectRatio='none'%3E%3Cdefs%3E%3ClinearGradient id='g' x1='0' x2='1'%3E%3Cstop offset='0' stop-color='%23ecd08a' stop-opacity='.85'/%3E%3Cstop offset='.55' stop-color='%23d8c391' stop-opacity='.35'/%3E%3Cstop offset='1' stop-color='%23d8c391' stop-opacity='0'/%3E%3C/linearGradient%3E%3C/defs%3E%3Cpath fill='url(%23g)' d='M1 8C14 3 40 2 90 3C190 5 320 5 450 6C520 7 570 7 599 7L599 8C560 9 500 10 430 10C300 11 170 12 80 12C36 12 10 12 1 8Z'/%3E%3C/svg%3E") left/100% 100% no-repeat}}

</style></head><body>
<style>
.hero{{position:relative;min-height:min(78vh,640px);display:flex;align-items:flex-end;background:#0b0d12 url(img/hero_main.webp) center/cover no-repeat}}
.hero:before{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,13,18,.15) 0%,rgba(11,13,18,.55) 45%,#0b0d12 100%)}}
.hero .wrap{{position:relative;padding-block:48px 40px;width:100%}}
.hero h1{{font:700 clamp(36px,6vw,58px)/1.05 Cinzel,serif;margin:0 0 6px;color:var(--gold2);text-wrap:balance;text-shadow:0 2px 18px rgba(0,0,0,.6)}}
.hero .zh{{font:600 20px/1.2 "Noto Serif SC",serif;color:var(--gold);margin:0 0 14px}}
.hero p.lede{{max-width:60ch;margin:0 0 24px;font-size:17px}}
.go{{display:inline-flex;align-items:center;gap:12px;min-height:56px;padding:12px 26px;border-radius:4px;background:var(--verm);color:#fff;text-decoration:none;font:600 18px/1.2 Cinzel,serif;box-shadow:0 8px 30px rgba(184,56,47,.35);transition:transform .15s}}
.go:hover,.go:focus-visible{{transform:translateY(-2px);outline:2px solid var(--gold2);outline-offset:3px}}
.go small{{font:400 14px "Noto Serif",serif;opacity:.85}}
.stats{{display:flex;flex-wrap:wrap;gap:8px 22px;margin:22px 0 0;padding:0;list-style:none;color:var(--muted);font-size:15px}}
.stats b{{color:var(--text);font-size:18px}}
.jump{{margin:18px 0 0;font-size:15px;color:var(--muted)}}
.note{{margin:14px 0 0;color:var(--muted);font-size:14px;max-width:62ch}}
</style>
<header class="hero"><div class="wrap">
 <h1>WWM Wardrobe Archive</h1>
 <p class="zh">燕云十六声 · 衣橱</p>
 <p class="lede">Every Where Winds Meet outfit, weapon skin and hairstyle, from global and the China server, with pictures, clips, prices and release dates.</p>
 <a class="go" href="{LIVE}">Open the archive <small>wwmarchive.pages.dev ↗</small></a>
 <p class="jump">Jump to: <a href="{LIVE}#now">On sale now ↗</a> · <a href="{LIVE}#upcoming">Upcoming ↗</a> · <a href="{LIVE}#draws">Draws ↗</a> · <a href="{LIVE}#cost">Cost calculator ↗</a> · <a href="{LIVE}#watch">Clips ↗</a></p>
 <ul class="stats"><li><b>{counts['outfits']}</b> outfits</li><li><b>{counts['weapons']}</b> weapon skins</li><li><b>{counts['cn']}</b> China-only items</li><li><b>{clips}</b> clips &amp; previews</li></ul>
 <p class="note">This is the archive's front door. The full archive is too big for this page, so it lives on its own site, updated as the game changes. Last checked {e(fmt(D['checked']))}.</p>
</div></header>

<style>
.band{{padding:clamp(28px,4vw,52px) 0;border-top:1px solid var(--line)}}
.dates{{list-style:none;margin:0;padding:0;display:grid;gap:12px}}
.dates li{{display:grid;grid-template-columns:8.5em minmax(0,1fr) auto;gap:16px;align-items:start;background:var(--panel);border:1px solid var(--line);border-radius:6px;padding:14px 18px}}
.dates time{{color:var(--gold);font-weight:600;white-space:nowrap}}
.dates b{{display:block}}.dates p{{margin:2px 0 0;color:var(--muted);font-size:15px}}
.dates .in{{color:var(--gold2);white-space:nowrap;font-size:15px}}
@media(max-width:600px){{.dates li{{grid-template-columns:minmax(0,1fr)}}.dates .in:empty{{display:none}}}}
</style>
<section class="band"><div class="wrap"><h2>Coming up</h2><ol class="dates">{evs}</ol></div></section>

<style>
.row{{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:14px}}
@media(max-width:1000px){{.row{{grid-template-columns:repeat(3,minmax(0,1fr))}}}}
@media(max-width:520px){{.row{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
.card{{display:flex;flex-direction:column;gap:2px;text-decoration:none;color:var(--text);background:var(--panel);border:1px solid var(--line);border-radius:6px;overflow:hidden;padding-bottom:10px;transition:border-color .15s}}
.card:hover,.card:focus-visible{{border-color:var(--gold);outline:none}}
.card img{{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;display:block;margin-bottom:8px;background:#11141b}}
.card .cn{{padding:0 10px;font:600 13px "Noto Serif SC",serif;color:var(--gold)}}
.card b{{padding:0 10px;font-size:15px;line-height:1.3}}
.card small{{padding:0 10px;color:var(--muted);font-size:13px}}
.more{{margin:16px 0 0}}
</style>
<section class="band"><div class="wrap"><h2>New on global</h2><div class="row">{gl}</div>
<p class="more"><a href="{LIVE}#now">Everything on global now ↗</a></p></div></section>
<section class="band"><div class="wrap"><h2>New from China</h2><div class="row">{cn}</div>
<p class="more"><a href="{LIVE}#cn">All China-only items and global guesses ↗</a></p></div></section>

<style>
.news{{list-style:none;margin:0;padding:0;display:grid;gap:14px;max-width:820px}}
.news li{{display:grid;grid-template-columns:8.5em minmax(0,1fr);gap:16px}}
.news time{{color:var(--gold);white-space:nowrap}}.news p{{margin:0}}
@media(max-width:600px){{.news li{{grid-template-columns:minmax(0,1fr);gap:2px}}}}
footer{{padding:28px 0 40px;border-top:1px solid var(--line);color:var(--muted);font-size:14px}}
footer p{{margin:0 0 6px;max-width:75ch}}
</style>
<section class="band"><div class="wrap"><h2>Latest news</h2><ul class="news">{news}</ul></div></section>
<footer><div class="wrap">
<p>Created &amp; maintained by Leon. A fan project, not affiliated with NetEase or Everstone Studio.</p>
<p>Some pictures are in-game renders courtesy of <a href="https://www.whereguildsmeet.org/">Where Guilds Meet</a>, used with permission.</p>
</div></footer>
<script>{{
const today=new Date();today.setHours(0,0,0,0);
for(const li of document.querySelectorAll('.dates li')){{
 const [y,m,d]=li.dataset.d.split('-').map(Number),t=new Date(y,m-1,d),n=Math.round((t-today)/864e5),s=li.querySelector('.in');
 if(n<0){{li.remove();continue}}
 s.textContent=n===0?'Today':n===1?'Tomorrow':`in ${{n}} days`;
}}
if(!document.querySelector('.dates li'))document.querySelector('.dates').closest('section').remove();
}}</script>
</body></html>
'''
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(os.path.join(OUT, 'th')); os.makedirs(os.path.join(OUT, 'img'))
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(page)
shutil.copyfile(os.path.join(SITE, 'img', 'hero_main.webp'), os.path.join(OUT, 'img', 'hero_main.webp'))
files = ['index.html', 'img/hero_main.webp']
for i in glob_new + cn_new:
    shutil.copyfile(os.path.join(SITE, 'th', i['id'] + '.webp'), os.path.join(OUT, 'th', i['id'] + '.webp')); files.append(f'th/{i["id"]}.webp')
json.dump(files, open(os.path.join(OUT, '.files.json'), 'w'))
print(len(files), 'files:', ', '.join(i['en'] for i in glob_new), '|', ', '.join(i['en'] for i in cn_new))
