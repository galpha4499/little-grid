const version='open-front-v7-singularity-01', files=['./index.html','./manifest.json','./192.png','./512.png',...['land','motor','fleet','build','cities','aviation','icons','horizon','artisan','armoured'].map(k=>'./art/'+k+'.webp')]
self.addEventListener('install',e=>e.waitUntil((async()=>{
 const cache=await caches.open(version)
 await cache.addAll(files.map(f=>new Request(f,{cache:'reload'})))
 await self.skipWaiting()
})()))
self.addEventListener('activate',e=>e.waitUntil((async()=>{
 const keys=await caches.keys()
 for(let k of keys)if(k.startsWith('open-front-v7-')&&k!==version)await caches.delete(k)
 await self.clients.claim()
})()))
self.addEventListener('message',e=>{if(e.data==='check')e.waitUntil((async()=>{
 const c=await caches.open(version),resp=await Promise.all(files.map(f=>c.match(f)))
 const ok=resp.every(r=>r&&r.ok)&& (await resp[0].text()).includes('<title>The Singularity</title>')
 e.ports[0].postMessage(ok?'open-v7-singularity-1':'error')
})())})
self.addEventListener('fetch',e=>{
 if(e.request.method!=='GET'||!e.request.url.startsWith(self.registration.scope))return
 e.respondWith((async()=>{
 const c=await caches.open(version)
 if(e.request.mode==='navigate'){
  return (await c.match('./index.html'))||fetch(e.request)
 }
 return await c.match(e.request,{ignoreSearch:true})||fetch(e.request)
 })())
})
