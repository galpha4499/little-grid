const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
;(async()=>{
 const root=process.argv[2]||'.',p=page(root,{w:390,h:844,touch:true});await p.settle();
 const E=p.E;
 assert(E('ART.grandTemple.width===132&&ART.grandTemple.height===180&&ART.grandGateway.width===414&&ART.grandGateway.height===261'));
 E("newGame(0,1,0,1);started=true;paused=false;for(let i=0;i<3;i++)dismissStory();for(let i=0;i<100;i++)tick(.1)");
 assert(E("S.u.some(u=>u.villager&&u.at&&u.dig&&u.o?.a==='work')"));
 // River landmark remains within the actual original city hit area.
 assert(E("(()=>{const v=arrivalVillages()[0],f=.95+.08*level(v),k=1.55*f,tx=v.x+16*f,ty=v.y-9*f;return hitTest(tx,ty-20*k)===v&&hitTest(tx,ty-4*k)===v})()"));
 assert(E("periodWorkCycle(2,3,1,'farm').phase!==periodWorkCycle(2,3,2,'farm').phase"));
 assert(E("periodWorkCycle(2,3,1,'farm').phase!==periodWorkCycle(2.4,3,1,'farm').phase"));
 // Actual arrived farmer, original atlas and the exact pose renderer: no unit
 // positions, jobs, production, health or saved fields may be changed by art.
 const pure=E(`(()=>{const u=S.u.find(u=>u.villager&&u.at&&u.dig&&u.o?.a==='work'),b=byId.get(u.o.id),before=pack();drawPeriodWorker(x,u,'village1',u.x,u.y,8,S.t,1,b.k);const v=arrivalVillages();grandSindhCore(x,v[0].x,v[0].y,.95,0,'river');grandSindhCore(x,v[1].x,v[1].y,.95,0,'east');return pack()===before})()`);
 assert(pure,'Rendering must not mutate the saved game');
 E("newGame(0,1,0,2,true);const f=byId.get(S.sc.fort);const before=pack();drawPastFort(f);if(pack()!==before)throw Error('royal art changed world')");
 // Optional artwork decode failure must not prevent the existing game/menu.
 const q=page(root,{fail:/grandTemple\.webp/});await q.settle();
 assert(q.q('#dlg').innerHTML.includes('Play Map 1'));assert(q.E('ART.grandTemple===0'));
 const h=fs.readFileSync(root+'/bharat/index.html','utf8');assert(h.includes('BHARAT_SINDH_LIVING_CITY_V1'));
 console.log('Living Sindh: monument dimensions, actual farmer timing/phase, renderer save purity, royal masonry, optional asset fallback PASS');
})().catch(e=>{console.error(e);process.exit(1)});
