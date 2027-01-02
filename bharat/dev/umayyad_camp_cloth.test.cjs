const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
;(async()=>{
 const root=process.argv[2]||'.',p=page(root,{w:390,h:844,touch:true});await p.settle();const E=p.E;
 E("newGame(0,1,0,2,true);started=true;S.reveal=1;layout();finalStronghold(cities(1)[0])");
 assert(E(`(()=>{let [a,b]=S.sc.finalBases.map(i=>byId.get(i)),before=pack();
  drawCamp(a);drawCamp(b);if(campClothCache.size!==2||before!==pack())return false;
  const main=campCloth(ART.umayyadCamp,false),field=campCloth(ART.umayyadOutpost,true);
  if(main.width!==557||main.height!==340||field.width!==309||field.height!==194)return false;
  for(let i=0;i<15;i++){drawCamp(a);drawCamp(b)}
  if(campClothCache.size!==2||main!==campCloth(ART.umayyadCamp,false)||field!==campCloth(ART.umayyadOutpost,true)||before!==pack())return false;
  for(let c of [a,b]){c.hp=0;let down=pack();drawCamp(c);if(down!==pack())return false}
  const altered={width:2,height:3};return campCloth(altered,false)===altered&&campClothCache.size===2
 })()`),'Two bounded original standing cloth variants, exact dimensions, original destroyed state, draw purity, and size guard');
 const q=page(root,{fail:/umayyad(?:Camp|Outpost|Burned)\.webp/});await q.settle();q.E("newGame(0,1,0,2,true);started=true;S.reveal=1;layout();finalStronghold(cities(1)[0])");
 assert(q.E(`(()=>{let [a,b]=S.sc.finalBases.map(i=>byId.get(i)),before=pack();drawCamp(a);drawCamp(b);return before===pack()&&!campClothCache.size})()`),'Original fallback works with no cache');
 const h=fs.readFileSync(root+'/bharat/index.html','utf8');
 assert(h.includes("x.drawImage(down?art:campCloth(art,small),b.x-ax*scale,b.y-ay*scale,art.width*scale,art.height*scale);"));
 assert(h.includes("g.globalCompositeOperation='source-atop';"));
 console.log('Camp cloth: original anchors, two bounded cached standing materials, draw/save purity, destroyed and missing-art variants unchanged PASS')
})().catch(e=>{console.error(e);process.exit(1)});
