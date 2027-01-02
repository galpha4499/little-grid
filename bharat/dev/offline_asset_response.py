"""Do not report an HTML fallback as a valid image/script offline resource."""
from pathlib import Path

def apply_offline_asset_response(s):
    if 'BHARAT_OFFLINE_ASSET_RESPONSE_V1' in s:return s
    a="self.addEventListener('install',e=>e.waitUntil((async()=>{"
    b="""// BHARAT_OFFLINE_ASSET_RESPONSE_V1 — a host may return a successful HTML
// login/not-found page in place of media or script. HTTP 200 alone is not readiness.
function offlineAssetReady(path,r){
 if(!r||!r.ok)return false;
 if(path==='./'||path.endsWith('.html'))return true;
 const contentType=r.headers.get('content-type')||'';
 return !/^(?:text\\/html|application\\/xhtml\\+xml)(?:\\s*;|\\s*$)/i.test(contentType);
}
async function offlineFilesReady(cache){const found=await Promise.all(files.map(f=>cache.match(f)));return found.every((r,i)=>offlineAssetReady(files[i],r))}
self.addEventListener('install',e=>e.waitUntil((async()=>{"""
    assert s.count(a)==1
    s=s.replace(a,b,1)
    a=" await cache.addAll(files.map(f=>new Request(f,{cache:'reload'})))\n await self.skipWaiting()"
    b=" await cache.addAll(files.map(f=>new Request(f,{cache:'reload'})))\n if(!await offlineFilesReady(cache))throw Error('Offline asset returned an HTML fallback');\n await self.skipWaiting()"
    assert s.count(a)==1
    s=s.replace(a,b,1)
    a=" const c=await caches.open(version),found=await Promise.all(files.map(f=>c.match(f)))\n e.ports[0].postMessage(found.every(r=>r&&r.ok)?'earth-ready':'error')"
    b=" const c=await caches.open(version);\n e.ports[0].postMessage(await offlineFilesReady(c)?'earth-ready':'error')"
    assert s.count(a)==1
    return s.replace(a,b,1)

if __name__=='__main__':
    p=Path('bharat/sw.js');p.write_text(apply_offline_asset_response(p.read_text()))
