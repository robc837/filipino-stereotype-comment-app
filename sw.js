// Offline support. All files are cached together under one version. The cache name is Tito Boom's own,
// because other apps on the same web address share the same storage.
const V='tito-1d6ed099e2',FILES=["./", "voice.mp3", "install.js", "manifest.webmanifest", "fonts/chango.woff2", "fonts/fredoka.woff2", "img/icon-192.png", "img/icon-512.png", "img/apple-touch-icon.png"];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(FILES.map(f=>new Request(f,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('tito-')&&n!==V).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
 const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
 e.respondWith(caches.open(V).then(c=>c.match(e.request.mode==='navigate'?'./':e.request,{ignoreSearch:true})).then(r=>r||fetch(e.request)));
});
