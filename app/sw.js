const C="learnora-v3",F=["./","engine.js","manifest.json","icon.svg","../content/pack.json"];
self.addEventListener("install",e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith("learnora-")&&n!==C).map(n=>caches.delete(n)))).then(()=>clients.claim())));
// network first so updates arrive; saved copy when offline
self.addEventListener("fetch",e=>{if(e.request.method!=="GET")return;
  e.respondWith(fetch(e.request).then(n=>{if(n.ok){const k=n.clone();caches.open(C).then(c=>c.put(e.request,k))}return n})
    .catch(()=>caches.match(e.request,{ignoreSearch:true})))});
