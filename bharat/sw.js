// Every file this game needs is in its own folder.
// The game keeps its own cache, apart from the old full version and the shared game.
const prefix='akhand-bharat-',version=prefix+'70'
const files=['./deviTemple.webp','./royalResidence.webp','./pastTownLife.webp','./grandTemple.webp','./grandGateway.webp','./past/period-coal.webp','./past/field-generator.webp','./past/uqasim.webp','./umayyadCamp.webp','./umayyadOutpost.webp','./umayyadBurned.webp','./past/carriage.webp','./temple.webp','./past/uspear.webp','./past/uarcher.webp','./past/uhorse.webp','./past/ucamel.webp','./past/usiege.webp','./past/sarcher.webp','./past/dahir.webp','./past/surya.webp','./past/parimal.webp','./past/village1.webp','./past/village2.webp','./past/eleph.webp','./past/spear.webp',...['worker','woman','clerk','runner','brute','soldier'].map(k=>'./dead_'+k+'.webp'),'./','./index.html','./manifest.json','./192.png','./512.png','./pastTown.webp','./works.webp','./belts.webp','./town.webp','./walls.webp','./works2.webp','./carts.webp','./robot0.webp','./robot1.webp','./rigcopter.webp','./space.webp',...[1,2,3,4,5].map(i=>'./people'+i+'.webp'),...['land','motor','fleet','build','cities','aviation','icons','horizon','artisan','armoured','men'].map(k=>'./base/'+k+'.webp')]
// BHARAT_OFFLINE_ASSET_RESPONSE_V1 — a host may return a successful HTML
// login/not-found page in place of media or script. HTTP 200 alone is not readiness.
function offlineAssetReady(path,r){
 if(!r||!r.ok)return false;
 if(path==='./'||path.endsWith('.html'))return true;
 const contentType=r.headers.get('content-type')||'';
 return !/^(?:text\/html|application\/xhtml\+xml)(?:\s*;|\s*$)/i.test(contentType);
}
async function offlineFilesReady(cache){const found=await Promise.all(files.map(f=>cache.match(f)));return found.every((r,i)=>offlineAssetReady(files[i],r))}
self.addEventListener('install',e=>e.waitUntil((async()=>{
 const cache=await caches.open(version)
 await cache.addAll(files.map(f=>new Request(f,{cache:'reload'})))
 if(!await offlineFilesReady(cache))throw Error('Offline asset returned an HTML fallback');
 await self.skipWaiting()
})()))
self.addEventListener('activate',e=>e.waitUntil((async()=>{
 for(const k of await caches.keys())if(k.startsWith(prefix)&&k!==version)await caches.delete(k)
 await self.clients.claim()
})()))
self.addEventListener('message',e=>{if(e.data==='check')e.waitUntil((async()=>{
 const c=await caches.open(version);
 e.ports[0].postMessage(await offlineFilesReady(c)?'earth-ready':'error')
})())})
self.addEventListener('fetch',e=>{
 if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return
 e.respondWith((async()=>{
  const c=await caches.open(version)
  if(e.request.mode==='navigate')return await c.match('./index.html')||fetch(e.request)
  return await c.match(e.request,{ignoreSearch:true})||fetch(e.request)
 })())
})
