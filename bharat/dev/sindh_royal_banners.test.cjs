const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
;(async()=>{
 const root=process.argv[2]||'.',p=page(root,{w:390,h:844,touch:true});await p.settle();const E=p.E;
 E("newGame(0,1,0,2,true);started=true;S.reveal=1;layout()");
 assert(E(`(()=>{let seen=new Set;for(let i=0;i<100;i++){const p=royalBannerPose(i*.11,8);if(Math.abs(p.fly)>1.6001||Math.abs(p.fold)>.6501||p.width<.8499||p.width>1.0001||p.hang.some(q=>Math.abs(q)>.7801)||p.hem.some(q=>Math.abs(q)>.3801))return false;seen.add(p.fly)}return seen.size===100&&JSON.stringify(royalBannerPose(3.2,8))===JSON.stringify(royalBannerPose(3.2,8))})()`),'Bounded deterministic banner motion');
 assert(E(`(()=>{const f=byId.get(S.sc.fort),before=pack(),n=paintCache.size;drawPastFort(f);const c=paintCache.get('old-sindhi-fort-royal-court-v1'),q=paintCache.size;drawPastFort(f);return c.width===336&&c.height===384&&paintCache.size===q&&pack()===before&&hitTest(f.x+1,f.y-14)===f})()`),'Actual royal court cache, existing hit and save purity');
 const h=fs.readFileSync(root+'/bharat/index.html','utf8');
 assert(h.includes('x.drawImage(picture,b.x-56,b.y-64,112,128);drawRoyalBannerLife(b)'));
 assert.equal(h.match(/W\(\[\[9,-1\],\[15,1\],\[21,0\],\[18,4\],\[21,7\],\[15,6\],\[9,5\]\]/g).length,1);
 console.log('Royal banner life: same two facade mounts and royal pole, bounded visual phase, exact court cache/hit/save unchanged PASS');
})().catch(e=>{console.error(e);process.exit(1)});
