// Offline support. App files: network first, so updates arrive. Vendor files: cache first.
const CACHE = 'foodlog-1';
const FILES = ['./', 'styles.css', 'plan.js', 'data.js', 'scanner.js', 'app.js', 'manifest.webmanifest', 'icons/icon-192.png', 'vendor/figtree.woff2', 'vendor/barcode-detector.js', 'vendor/zxing_reader.wasm'];
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('foodlog-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || !e.request.url.startsWith(self.registration.scope)) return;
  const net = async () => { const r = await fetch(e.request); if (r.ok) (await caches.open(CACHE)).put(e.request, r.clone()); return r; };
  e.respondWith(u.pathname.includes('/vendor/')
    ? caches.match(e.request).then(hit => hit || net())
    : net().catch(async () => (await caches.match(e.request, { ignoreSearch: true })) || Response.error()));
});
