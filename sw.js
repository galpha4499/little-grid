const cache='little-grid-v17'
const root=new URL('./',self.location.href)
const start=new URL('./index.html',root)
self.addEventListener('install',e=>e.waitUntil((async()=>{
 // Use a versioned fetch so a stale CDN homepage cannot replace a working offline game.
 const page=await fetch(new URL('./?v=17',root),{cache:'reload'})
 if(!page.ok||!(await page.clone().text()).includes(cache))throw Error('Inconsistent release')
 const c=await caches.open(cache)
 await c.addAll(['./manifest.json','./192.png','./512.png'].map(u=>new Request(new URL(u,root),{cache:'reload'})))
 await c.put(start,page.clone())
 await c.put(root,page)
 await self.skipWaiting()
})()))
self.addEventListener('activate',e=>e.waitUntil((async()=>{
 for(let k of await caches.keys())if(/^little-grid-v\d+$/.test(k)&&k!==cache)await caches.delete(k)
 await self.clients.claim()
})()))
self.addEventListener('fetch',e=>{
 const req=e.request,url=new URL(req.url)
 if(req.method!=='GET'||url.origin!==root.origin)return
 const home=url.pathname===root.pathname||url.pathname===start.pathname
 if(!home&&!['manifest.json','192.png','512.png'].some(f=>url.pathname===root.pathname+f))return
 e.respondWith((async()=>{
  const c=await caches.open(cache)
  const hit=await c.match(req)
  if(hit)return hit
  if(home&&url.searchParams.get('v')==='17')return await c.match(start)||fetch(req)
  try{return await fetch(req)}catch(err){if(home)return await c.match(start)||Response.error();throw err}
 })())
})
