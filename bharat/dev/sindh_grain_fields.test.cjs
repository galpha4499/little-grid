const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
;(async()=>{
 const root=process.argv[2]||'.',p=page(root,{w:390,h:844,touch:true});await p.settle();const E=p.E;
 E("newGame(0,1,0,1);started=true;paused=false;for(let i=0;i<3;i++)dismissStory();for(let i=0;i<100;i++)tick(.1)");
 assert(E("S.b.filter(b=>b.k==='farm'&&b.traditional).length===6"));
 assert(E("new Set(S.b.filter(b=>b.k==='farm'&&b.traditional).map(periodFarmVariant)).size===3"));
 assert(E("S.u.some(u=>u.villager&&u.at&&u.dig&&u.o?.a==='work')"));
 assert(E(`(()=>{const variants=[0,1,2].map(v=>traditionalPicture('farm',v));
 return variants.every(c=>c.width===282&&c.height===246)&&new Set(variants).size===3&&traditionalPicture('farm',0)===variants[0]&&traditionalPicture('farm')===variants[0]})()`));
 assert(E(`(()=>{const b=S.b.find(v=>v.k==='farm'&&v.traditional),before=pack();
 drawTraditionalWork(b);traditionalPicture('farm',1);traditionalPicture('farm',2);return pack()===before})()`),'Farm render must not change saved worker, map or economy data');
 const h=fs.readFileSync(root+'/bharat/index.html','utf8');
 const f=h.slice(h.indexOf("}else if(k==='farm'){",h.indexOf('BHARAT_SINDH_GRAIN_FIELDS_V1')),h.indexOf("}else if(k==='camp'){",h.indexOf('BHARAT_SINDH_GRAIN_FIELDS_V1')));
 assert(f.includes('[[-36,4],[-23,-6],[-8,-15],[7,-23],[22,-13],[38,1],[23,12],[9,20],[-5,29],[-21,18]]'));
 assert(f.includes('pastPiece(0,-22,-4,.52,g)')&&!f.includes('ART.build,126,220'));
 console.log('Sindh grain fields: same outline/hut, three cached variants on six real farms, existing workers and render-save purity PASS');
})().catch(e=>{console.error(e);process.exit(1)});
