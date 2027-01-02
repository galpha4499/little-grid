const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
;(async()=>{
 const root=process.argv[2]||'.',p=page(root,{w:390,h:844,touch:true});await p.settle();const E=p.E;
 E("newGame(0,1,0,2,true);started=true;S.reveal=1;layout();finalStronghold(cities(1)[0])");
 assert(E(`(()=>{let [a,b]=S.sc.finalBases.map(i=>byId.get(i)),before=pack();
  drawCamp(a);drawCamp(b);if(campCourtCache.size!==2||before!==pack())return false;
  const main=campCourt(false),field=campCourt(true),m=main.canvas,f=field.canvas;
  if(m.width!==190||m.height!==90||f.width!==125||f.height!==58||main.ox!==188||main.oy!==188||field.ox!==92||field.oy!==114)return false;
  for(let i=0;i<20;i++){drawCamp(a);drawCamp(b)}
  if(campCourtCache.size!==2||main!==campCourt(false)||field!==campCourt(true)||before!==pack())return false;
  campCourtCache.clear();
  for(let c of [a,b]){c.hp=0;let down=pack();drawCamp(c);if(down!==pack())return false}
  return !campCourtCache.size
 })()`),'Two bounded decorative surfaces, fixed known coordinates, reuse during repeated render, exact state and no burned court');
 const q=page(root,{fail:/umayyad(?:Camp|Outpost|Burned)\.webp/});await q.settle();q.E("newGame(0,1,0,2,true);started=true;S.reveal=1;layout();finalStronghold(cities(1)[0])");
 assert(q.E(`(()=>{let [a,b]=S.sc.finalBases.map(i=>byId.get(i)),before=pack();drawCamp(a);drawCamp(b);return before===pack()&&!campCourtCache.size})()`),'Original fallback works with no cache');
 const h=fs.readFileSync(root+'/bharat/index.html','utf8');
 assert(h.includes("if(!down&&art.width===(small?309:557)&&art.height===(small?194:340)){"));
 console.log('Camp courtyard: existing art/anchors, two bounded cache surfaces, render/save purity, original destroyed/fallback unchanged PASS')
})().catch(e=>{console.error(e);process.exit(1)});
