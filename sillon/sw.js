/* Toujours la dernière version en ligne ; la copie locale ne sert que sans réseau. */
const CACHE = 'sillon';
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || url.origin !== location.origin) return;
  const key = url.origin + url.pathname;
  e.respondWith((async () => {
    const cache = await caches.open(CACHE);
    try {
      const res = await fetch(key, { cache: 'no-cache' });
      if (res.ok) await cache.put(key, res.clone());
      return res;
    } catch (err) {
      const copy = await cache.match(key);
      if (copy) return copy;
      throw err;
    }
  })());
});
