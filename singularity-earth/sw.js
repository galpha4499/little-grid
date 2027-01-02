const prefix='singularity-earth-', cache=prefix+'13'
const assets=['./','./index.html','./build.webp','./land.webp','./cities.webp','./infantry.webp','./barracks.webp']
self.oninstall=e=>e.waitUntil(caches.open(cache).then(c=>c.addAll(assets.map(a=>new Request(a,{cache:'reload'})))))
self.onactivate=e=>e.waitUntil((async()=>{
 for(let name of await caches.keys())if(name.startsWith(prefix)&&name!==cache)await caches.delete(name)
 await clients.claim()
})())
self.onmessage=e=>{if(e.data==='activate')e.waitUntil(self.skipWaiting())}
self.onfetch=e=>{
 if(e.request.method!=='GET'||!e.request.url.startsWith(self.registration.scope))return
 e.respondWith(caches.open(cache).then(async c=>await c.match(e.request,{ignoreSearch:true})||fetch(e.request)))
}
