// Choo Choo Hex offline + self-updating. VERSION is filled in by build.py, so every release replaces the old copy.
const CACHE='cch-fdbc5f3480',FILES=["./", "apple-touch-icon.png", "icon-192.png", "icon-512.png", "icon-maskable.png", "manifest.webmanifest", "sounds/chuff1.mp3", "sounds/chuff2.mp3", "sounds/chuff3.mp3", "sounds/horn_diesel.mp3", "sounds/roll.wav", "sounds/whistle_bigboy.mp3", "sounds/whistle_steam.mp3", "three.min.js"];
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE)
  .then(c=>c.addAll(FILES.map(f=>new Request(f,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys()
  .then(k=>Promise.all(k.filter(n=>n.startsWith('cch-')&&n!==CACHE).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request;
  if(r.method!=='GET'||!r.url.startsWith(self.registration.scope))return;
  const saved=k=>caches.open(CACHE).then(c=>c.match(k,{ignoreSearch:true}));
  if(r.mode==='navigate'){                      // the game page: newest from the web, saved copy if offline or slow
    e.respondWith((async()=>{const old=await saved('./'),net=fetch(r.url,{cache:'no-cache'}).then(x=>{if(!x.ok)throw 0;return x});
      if(!old)return net;net.catch(()=>{});
      return Promise.race([net.catch(()=>old),new Promise(f=>setTimeout(()=>f(old),4000))])})());return}
  e.respondWith(saved(r).then(x=>x||fetch(r)))});
