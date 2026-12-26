const version='little-front-v7-motion-01', files=['./index.html','./manifest.json','./192.png','./512.png',...['land','men','ships','build','cities','planes','icons','horizon','workers','infantry'].map(k=>'./art/'+k+'.webp')]
self.addEventListener('install',e=>e.waitUntil((async()=>{
 const cache=await caches.open(version)
 await cache.addAll(files.map(f=>new Request(f,{cache:'reload'})))
 await self.skipWaiting()
})()))
self.addEventListener('activate',e=>e.waitUntil((async()=>{
 const keys=await caches.keys()
 for(let k of keys)if(k.startsWith('little-front-v')&&k!==version)await caches.delete(k)
 await self.clients.claim()
 // Visitors opening the version link may still have the previous cache-first page.
 if(!keys.some(k=>k.startsWith('little-front-v2-')))return
 const scope=new URL(self.registration.scope)
 for(const tab of await self.clients.matchAll({type:'window'})){
  const url=new URL(tab.url)
  if(url.origin===scope.origin && url.pathname===scope.pathname && url.searchParams.get('edition')==='coast'){
   url.searchParams.delete('edition')
   tab.navigate(url.href).catch(()=>{})
  }
 }
})()))
self.addEventListener('message',e=>{if(e.data==='check')e.waitUntil((async()=>{
 const c=await caches.open(version),resp=await Promise.all(files.map(f=>c.match(f)))
 const ok=resp.every(r=>r&&r.ok)&& (await resp[0].text()).includes('Little Front · Open Front')
 e.ports[0].postMessage(ok?'open-v7-motion-1':'error')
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
