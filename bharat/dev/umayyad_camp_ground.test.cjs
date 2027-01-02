const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
;(async()=>{
 const root=process.argv[2]||'.',p=page(root,{w:390,h:844,touch:true});await p.settle();const E=p.E;
 E("newGame(0,1,0,2,true);started=true;S.reveal=1;layout();finalStronghold(cities(1)[0])");
 assert(E(`(()=>{let [a,b]=S.sc.finalBases.map(i=>byId.get(i)),before=pack(),n=paintCache.size;
  drawCamp(a);drawCamp(b);let count=paintCache.size-n;
  if(count!==2||before!==pack())return false;
  drawCamp(a);drawCamp(b);if(paintCache.size!==n+2||before!==pack())return false;
  for(const c of [a,b]){c.hp=0;let down=pack();drawCamp(c);if(down!==pack())return false}
  return paintCache.size===n+4
 })()`),'Four bounded cached texture variants and standing/burned drawing leaves save unchanged');
 assert(E("(()=>{let a=campGround(false,false);return a.width===504&&a.height===288})()"));
 const q=page(root,{fail:/umayyad(?:Camp|Outpost|Burned)\.webp/});await q.settle();
 assert(q.st.booted&&q.st.raf&&q.E('pageReady&&dlg.open'));assert(q.q('#dlg').innerHTML.includes('Play Map 1'),'missing optional camp textures must not block actual title');
 q.E("newGame(0,1,0,2,true);started=true;S.reveal=1;layout();finalStronghold(cities(1)[0])");
 assert(q.E(`(()=>{let a=cities(1)[0],b=byId.get(S.sc.finalBases[1]),before=pack();drawCamp(a);drawCamp(b);return before===pack()&&!ART.umayyadCamp&&!ART.umayyadOutpost&&![...paintCache.keys()].some(k=>k.startsWith('umayyad-earthen-court-'))})()`),'Existing no-art fallback remains active and does not create new ground texture');
 const h=fs.readFileSync(root+'/bharat/index.html','utf8');
 assert(h.includes("const [ax,ay]=down?[279,161]:small?[157,102]:[281,176],scale=(down&&small ? .52 : 1)/3;"));
 assert(h.includes("x.drawImage(g,b.x-84*f,b.y-48*f,168*f,96*f);"));
 console.log('Camp ground: exact existing footprint/anchors, four bounded cached standing/burned variants, save purity, missing-art fallback PASS');
})().catch(e=>{console.error(e);process.exit(1)});
