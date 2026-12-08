/* WWM Archive service worker: fresh pages and data when online, cached copies offline, fast repeat image loads. */
const PAGES = 'wwa-pages-v2', IMGS = 'wwa-img-v1', FONTS = 'wwa-fonts-v1';
const CORE = ['./', 'data.json', 'manifest.webmanifest', 'img/favicon.png', 'img/hero_main.webp'];
const MAX_IMGS = 700;

self.addEventListener('install', e => {
  e.waitUntil(caches.open(PAGES).then(c => Promise.all(CORE.map(u => fetch(u, { cache: 'reload' }).then(r => r.ok ? clean(r).then(x => c.put(u, x)) : null).catch(() => null)))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  const keep = [PAGES, IMGS, FONTS];
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => !keep.includes(k)).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});

async function trim(cache, max) {
  const keys = await cache.keys();
  for (let i = 0; i < keys.length - max; i++) await cache.delete(keys[i]);
}
// A response that followed a redirect can't answer a page load, so store a clean copy.
function clean(res) {
  return res.redirected ? res.blob().then(b => new Response(b, { status: res.status, statusText: res.statusText, headers: res.headers })) : Promise.resolve(res);
}
async function networkFirst(req, key) {
  const cache = await caches.open(PAGES);
  try {
    const res = await fetch(req);
    if (res.ok) clean(res.clone()).then(c => cache.put(key || req, c));
    return res;
  } catch (err) {
    const hit = await cache.match(key || req, { ignoreSearch: true });
    if (hit) return clean(hit);
    throw err;
  }
}
async function staleWhileRevalidate(req, name, max) {
  const cache = await caches.open(name);
  const hit = await cache.match(req);
  const net = fetch(req).then(res => {
    if (res.ok || res.type === 'opaque') { cache.put(req, res.clone()).then(() => max && trim(cache, max)); }
    return res;
  }).catch(() => hit);
  return hit || net;
}

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin === location.origin) {
    const p = url.pathname;
    // item links (/i/<id>): the share page from the network, or the app itself when offline
    if (/\/i\//.test(p) && req.mode === 'navigate') { e.respondWith(fetch(req).catch(() => caches.open(PAGES).then(c => c.match('./')).then(h => h ? clean(h) : Response.error()))); return; }
    if (/\/(v|i)\//.test(p) || p.endsWith('/sw.js')) return;                // videos, share pages: straight to network
    if (req.mode === 'navigate' || p.endsWith('/') || p.endsWith('index.html')) { e.respondWith(networkFirst(req, './')); return; }
    if (p.endsWith('data.json')) { e.respondWith(networkFirst(req, 'data.json')); return; }
    if (/\/(th|g|p|r|img|og)\//.test(p)) { e.respondWith(staleWhileRevalidate(req, IMGS, MAX_IMGS)); return; }
    return;
  }
  if (url.hostname === 'fonts.googleapis.com' || url.hostname === 'fonts.gstatic.com') {
    e.respondWith(staleWhileRevalidate(req, FONTS, 40));
  }
});
