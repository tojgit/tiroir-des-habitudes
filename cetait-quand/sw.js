// Service worker de « C'était quand ? » : l'appli marche sans réseau après la première visite.
// À CHAQUE NOUVELLE VERSION : changer le numéro ci-dessous et VERSION dans appli.js.
// L'adresse est partagée avec le site et d'autres applis : on n'efface que les caches « cetait-quand- ».
const PREFIXE = 'cetait-quand-', CACHE = PREFIXE + 'v2';
// Écrit par l'appli (compte.js, memoNoms) : les noms des choses, pour le texte des rappels. Gardé d'une version à l'autre.
const ETAT = PREFIXE + 'etat';
const FICHIERS = ['./', './style.css', './dessins.js', './compte.js', './appli.js', './vendor/supabase.js', './manifest.webmanifest', './confidentialite.html',
  './icons/icon-192.png', './icons/badge-96.png', './icons/icon-512.png', './icons/icon-maskable-512.png', './icons/apple-touch-icon.png',
  './fonts/archivo-latin.woff2', './fonts/figtree-latin.woff2'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FICHIERS.map(u => new Request(u, { cache: 'reload' })))));
});
// La nouvelle version attend que la personne touche « Mettre à jour »
self.addEventListener('message', e => { if (e.data === 'SKIP_WAITING') self.skipWaiting(); });
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(l => Promise.all(l.filter(k => k.startsWith(PREFIXE) && k !== CACHE && k !== ETAT).map(k => caches.delete(k))))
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

// ---------- Rappels doux ----------
// Le serveur (fonction cetait-quand-rappels) envoie seulement les numéros des choses dues : { ids: [...] }.
const jours = n => n < 60 ? n + ' jour' + (n > 1 ? 's' : '') : Math.round(n / 30.44) < 24 ? Math.round(n / 30.44) + ' mois' : Math.round(n / 365) + ' ans';
async function texteRappel(ids) {
  let choses = {};
  try { choses = await (await (await caches.open(ETAT)).match('choses')).json(); } catch {}
  const age = d => { const [a, m, j] = d.split('-'), t = new Date(); return Math.round((new Date(t.getFullYear(), t.getMonth(), t.getDate()) - new Date(a, m - 1, j)) / 864e5); };
  // Une chose faite entre-temps sur ce téléphone n'est plus à rappeler
  const l = ids.map(i => ({ i, ...choses[i] })).filter(c => c.nom && c.der && age(c.der) >= c.r);
  if (!l.length) return { titre: "C'était quand ?", corps: 'Un petit tour pour voir ce qui date ?', id: '' };
  if (l.length > 1) return { titre: l.length + ' choses datent un peu', corps: l.slice(0, 4).map(c => c.nom).join(', ') + (l.length > 4 ? '…' : ''), id: '' };
  const c = l[0];
  return { titre: c.nom + ' : ça fait ' + jours(age(c.der)), corps: (c.sait ? "D'habitude, c'est tous les " : "C'est prévu tous les ") + jours(c.r) + '. Quand tu veux.', id: c.i };
}
// L'image voyage dans la notification (data:) : par une adresse, Android peut ne pas la charger quand l'appli est fermée
async function image(nom) {
  try {
    const o = new Uint8Array(await (await caches.match(nom) || await fetch(nom)).arrayBuffer());
    let s = '';
    for (const x of o) s += String.fromCharCode(x);
    return 'data:image/png;base64,' + btoa(s);
  } catch { return nom; }
}
self.addEventListener('push', e => {
  let d = {};
  try { d = e.data.json(); } catch {}
  e.waitUntil((async () => {
    const t = d.essai ? { titre: "C'était quand ?", corps: 'Les rappels marchent. Tu en recevras un par jour au plus, seulement si quelque chose date.', id: '' } : await texteRappel(Array.isArray(d.ids) ? d.ids : []);
    const [icon, badge] = await Promise.all([image('icons/icon-192.png'), image('icons/badge-96.png')]);
    return self.registration.showNotification(t.titre, { body: t.corps, icon, badge, tag: 'cetait-quand', renotify: true, data: { id: t.id } });
  })());
});
self.addEventListener('notificationclick', e => {
  e.notification.close();
  const id = e.notification.data?.id || '';
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(l => {
    const w = l.find(c => c.url.startsWith(self.registration.scope));
    if (!w) return self.clients.openWindow(id ? './?chose=' + id : './');
    if (id) w.postMessage({ fiche: id });
    return w.focus();
  }));
});
