// L'appli a déménagé sur https://ou-je-l-ai-mis.tiroirdeshabitudes.com/ : ce service worker efface ses caches et se retire.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(caches.keys()
  .then(l => Promise.all(l.filter(k => k.startsWith('ou-je-l-ai-mis-')).map(k => caches.delete(k))))
  .then(() => self.registration.unregister())));
