// Service worker de « C'était quand ? » : l'appli marche sans réseau après la première visite.
// À CHAQUE NOUVELLE VERSION : changer le numéro ci-dessous et VERSION dans appli.js.
// L'adresse est partagée avec le site et d'autres applis : on n'efface que les caches « cetait-quand- ».
const PREFIXE = 'cetait-quand-', CACHE = PREFIXE + 'v1';
const FICHIERS = ['./', './style.css', './dessins.js', './appli.js', './manifest.webmanifest', './confidentialite.html',
  './icons/icon-192.png', './icons/icon-512.png', './icons/icon-maskable-512.png', './icons/apple-touch-icon.png',
  './fonts/archivo-latin.woff2', './fonts/figtree-latin.woff2'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FICHIERS.map(u => new Request(u, { cache: 'reload' })))));
});
// La nouvelle version attend que la personne touche « Mettre à jour »
self.addEventListener('message', e => { if (e.data === 'SKIP_WAITING') self.skipWaiting(); });
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(l => Promise.all(l.filter(k => k.startsWith(PREFIXE) && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
// Toute l'appli vient du cache, d'un seul bloc : jamais un fichier d'une version avec celui d'une autre.
// Le reste (articles du Carnet) passe par le réseau.
self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || !url.href.startsWith(self.registration.scope)) return;
  e.respondWith(caches.open(CACHE).then(c => c.match(url.pathname.endsWith('/index.html') ? './' : e.request, { ignoreSearch: true }))
    .then(r => r || fetch(e.request)));
});
