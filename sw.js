// RouteReel service worker (generato da build.py: BUILD cambia da solo a ogni versione)
// L'app parte SEMPRE dalla copia completa salvata sul dispositivo: avvio immediato, anche offline o con poca rete.
// La versione nuova viene scaricata per intero in sottofondo e solo allora prende il posto della vecchia.
const BUILD = 'ce282aa4a2', CACHE = 'routereel-' + BUILD;
const SHELL = ['./manifest.webmanifest', './icon-192.png', './icon-512.png', './icon-maskable-512.png', './apple-touch-icon.png'];
self.addEventListener('install', e => {
  e.waitUntil((async () => {
    const c = await caches.open(CACHE);
    const r = await fetch('./index.html?b=' + BUILD, { cache: 'reload' }), html = await r.clone().text();
    // la pagina deve essere proprio quella di questa versione e arrivata fino in fondo
    if (!r.ok || !html.includes("BUILD='" + BUILD + "'") || !html.trimEnd().endsWith('</html>')) { await caches.delete(CACHE); throw new Error('versione non ancora disponibile'); }
    await c.put('./index.html', new Response(html, { headers: { 'Content-Type': 'text/html; charset=utf-8' } }));
    await c.addAll(SHELL.map(u => new Request(u, { cache: 'reload' })));
    self.skipWaiting();
  })());
});
self.addEventListener('activate', e => {
  e.waitUntil((async () => { for (const k of await caches.keys()) if (k !== CACHE) await caches.delete(k); await self.clients.claim(); })());
});
self.addEventListener('message', e => { if (e.data === 'build' && e.ports[0]) e.ports[0].postMessage(BUILD); });
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  const page = e.request.mode === 'navigate' && u.pathname.startsWith(new URL('./', location).pathname);
  e.respondWith((async () => {
    const c = await caches.open(CACHE);
    return (await c.match(page ? './index.html' : e.request, { ignoreSearch: true })) || fetch(e.request);
  })());
});
