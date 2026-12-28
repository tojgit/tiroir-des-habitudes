// Service worker : l'appli marche hors ligne après la première visite. Il ne s'occupe que de ce dossier.
// À CHAQUE NOUVELLE VERSION : changer le numéro ci-dessous et VERSION dans index.html.
const PREFIXE = 'ou-je-l-ai-mis-', CACHE = PREFIXE + 'v1';
const FICHIERS = ['./', './manifest.webmanifest', './confidentialite.html', './icons/icon-192.png', './icons/icon-512.png',
  './icons/apple-touch-icon.png', './fonts/gabarito-latin.woff2', './fonts/figtree-latin.woff2'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FICHIERS.map(u => new Request(u, { cache: 'reload' })))));
});
self.addEventListener('message', e => { if (e.data === 'SKIP_WAITING') self.skipWaiting(); });

// L'adresse est partagée avec le site et d'autres applis : on n'efface que ses propres anciens caches.
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(l => Promise.all(l.filter(k => k.startsWith(PREFIXE) && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

// Réseau d'abord, copie gardée si le réseau manque ou tarde plus de 3 s.
self.addEventListener('fetch', e => {
  const req = e.request, url = new URL(req.url), dossier = new URL('./', self.location).pathname;
  if (req.method !== 'GET' || url.origin !== self.location.origin) return;
  const carnet = url.pathname === '/carnet/articles.json';
  if (!url.pathname.startsWith(dossier) && !carnet) return;
  e.respondWith((async () => {
    const cache = await caches.open(CACHE);
    const garde = await cache.match(req, { ignoreSearch: true }) || (/\/index\.html$/.test(url.pathname) ? await cache.match('./') : undefined);
    if (garde && /\/(fonts|icons)\//.test(url.pathname)) return garde; // ne changent qu'avec une nouvelle version
    const reseau = fetch(req).then(res => {
      if (res.ok) cache.put(url.origin + url.pathname, res.clone());
      return res;
    });
    if (!garde) return reseau;
    return Promise.race([reseau.catch(() => garde), new Promise(r => setTimeout(() => r(garde), 3000))]);
  })());
});
