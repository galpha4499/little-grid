const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
;(async()=>{
 const root=process.argv[2]||'.',p=page(root,{w:390,h:844,touch:true});await p.settle();const E=p.E;
 assert(E('ART.pastTownLife.width===792&&ART.pastTownLife.height===540'));
 assert(E('periodHouseVariant(1,550,875)===periodHouseVariant(1,550,875)'));
 assert(E("new Set([0,1,2,3,4,5,6,7,8].map(i=>periodHouseVariant(1,550+i*9,875+i*4))).size>=3"));
 assert(E("(()=>{let f=Array.from({length:100},(_,i)=>periodWorkCycle(i*.03,8,2,'farm'));return f.some(p=>p.gather>.8)&&f.some(p=>p.contact>.8)&&f.every(p=>p.gather>=0&&p.gather<=1&&p.contact>=0&&p.contact<=1)})()"));
 assert(E("periodWorkCycle(1,8,2,'mine').gather===0"));
 E("newGame(0,1,0,1);started=true;paused=false;for(let i=0;i<3;i++)dismissStory();for(let i=0;i<100;i++)tick(.1)");
 assert(E("S.u.some(u=>u.villager&&u.at&&u.dig&&u.o?.a==='work')"));
 // Both the new work-state and actual city visual paths must leave save data unchanged.
 assert(E(`(()=>{const u=S.u.find(u=>u.villager&&u.at&&u.dig&&u.o?.a==='work'),b=byId.get(u.o.id),before=pack(),v=arrivalVillages();
 drawPeriodWorker(x,u,'village1',u.x,u.y,8,S.t,1,b.k);drawPeriodIdle(x,u,'village1',u.x,u.y,8,S.t,1);
 grandSindhCore(x,v[0].x,v[0].y,.95,0,'river');grandSindhCore(x,v[1].x,v[1].y,.95,0,'east');return pack()===before})()`));
 assert(E("(()=>{const v=arrivalVillages()[0],f=.95+.08*level(v),k=1.55*f,tx=v.x+16*f,ty=v.y-9*f;return hitTest(tx,ty-20*k)===v&&hitTest(tx,ty-4*k)===v})()"));
 // Test optional new atlas failure: original art remains playable.
 const q=page(root,{fail:/pastTownLife\.webp/});await q.settle();assert(q.q('#dlg').innerHTML.includes('Play Map 1'));assert(q.E('ART.pastTownLife===0'));
 const h=fs.readFileSync(root+'/bharat/index.html','utf8');assert(h.includes('BHARAT_SINDH_MARKET_LIFE_V1'));
 console.log('Sindh market life: atlas dimensions, deterministic diverse pigments, real worker phase/contact, no save mutations, original temple hit area and optional asset fallback PASS');
})().catch(e=>{console.error(e);process.exit(1)});
