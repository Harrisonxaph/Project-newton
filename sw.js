// build.py inserts the release digest and the complete academy inventory.
const cacheName = 'newton:' + self.registration.scope + ':82cc1041846f7638372d';
const files = ["index.html", "manifest.webmanifest", "icon-180.png", "icon-192.png", "icon-512.png", "Newton-00.html", "Newton.html", "Newton-02.html", "Newton-03.html", "Newton-04.html", "Newton-05.html", "Newton-06.html"];
const urls = new Set(files.map(path => new URL(path, self.registration.scope).href));

self.addEventListener('install', event => {
  event.waitUntil(caches.open(cacheName).then(cache =>
    cache.addAll([...urls].map(url => new Request(url, {cache:'reload'})))));
});
self.addEventListener('activate', event => {
  event.waitUntil((async () => {
    for (const key of await caches.keys()) {
      if (key.startsWith('newton:' + self.registration.scope + ':') && key !== cacheName)
        await caches.delete(key);
    }
    await self.clients.claim();
  })());
});
self.addEventListener('fetch', event => {
  const url = new URL(event.request.url);
  url.search = '';
  url.hash = '';
  if (url.href === self.registration.scope) url.pathname += 'index.html';
  if (event.request.method !== 'GET' || !urls.has(url.href)) return;
  event.respondWith(caches.open(cacheName).then(async cache =>
    (await cache.match(url.href)) || fetch(event.request)));
});

// Only the dashboard's explicit update action replaces a waiting release.
self.addEventListener('message',event=>{
  if(event.data==='apply-update')event.waitUntil(self.skipWaiting());
});
