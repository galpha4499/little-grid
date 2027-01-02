const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
;(async()=>{
 const root=process.argv[2]||'.',p=page(root,{w:390,h:844,touch:true});await p.settle();const E=p.E;
 E("newGame(0,1,0,1);started=true;S.reveal=1;layout()");
 assert(E(`(()=>{let [v,w]=arrivalVillages(),before=pack(),n=S.b.length,terrain=Array.from(ground);drawPastCity(v);drawPastCity(w);grandSindhCore(x,v.x,v.y,.95,0,'major');let cs=[...paintCache.keys()].filter(k=>k.startsWith('grand-sindh-civic-street-v1-'));let g=paintCache.get('period-market-courtyard-textiles-v1');
 return before===pack()&&n===S.b.length&&terrain.every((a,i)=>a===ground[i])&&cs.length===3&&cs.every(k=>paintCache.get(k).width===432&&paintCache.get(k).height===282)&&g.width===66&&g.height===42
 })()`),'Same footprint caches, no state or terrain mutation');
 assert(E(`(()=>{let [v,w]=arrivalVillages();return hitTest(v.x+16,v.y-32)===v&&hitTest(w.x+9,w.y-45)===w})()`),'Existing temple objective hits remain same cities');
 const h=fs.readFileSync(root+'/bharat/index.html','utf8');assert(h.includes('BHARAT_SINDH_CIVIC_STREETS_V1')&&h.includes("g.drawImage(goods,a+(gx-11)*f,b+(gy-7)*f,22*f,14*f)")&&h.includes("g.drawImage(p,a-72*f,b-47*f,144*f,94*f)"));
 console.log('Civic streets: three original-footprint ground caches and one market group, same objective hit, no world/terrain/save changes PASS');
})().catch(e=>{console.error(e);process.exit(1)});
