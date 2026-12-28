// L'appli est partie sur cetait-quand.tiroirdeshabitudes.com. Ce fichier remplace l'ancien service worker, qui servait
// toujours la 1.0 depuis son cache : il efface ce cache, se retire, et les pages ouvertes suivent la redirection.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (k.startsWith('cetait-quand-')) await caches.delete(k);
  await self.registration.unregister();
  for (const c of await self.clients.matchAll({ type: 'window', includeUncontrolled: true })) if (c.url.startsWith(self.registration.scope)) c.navigate(c.url).catch(() => {});
})()));
