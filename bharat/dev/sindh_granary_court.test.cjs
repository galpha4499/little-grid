const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
;(async()=>{
 const root=process.argv[2]||'.',p=page(root,{w:390,h:844,touch:true});await p.settle();const E=p.E;
 E("newGame(0,1,0,1);started=true;paused=false;for(let i=0;i<3;i++)dismissStory();for(let i=0;i<100;i++)tick(.1)");
 assert(E("S.b.filter(b=>b.k==='store'&&b.traditional&&traditionalWork(b)).length===2"));
 assert(E(`(()=>{const b=S.b.filter(v=>v.k==='store'&&v.traditional),before=pack(),a=traditionalPicture('store');
 for(const lot of b)drawTraditionalWork(lot);
 return a.width===282&&a.height===246&&a===traditionalPicture('store')&&pack()===before})()`),'Store dressing should preserve the cache, all buildings, and simulation save');
 const h=fs.readFileSync(root+'/bharat/index.html','utf8'),i=h.indexOf('BHARAT_SINDH_GRANARY_COURT_V1'),j=h.indexOf("}else{pastPiece(3,-7,1,1.45,g);pastPiece(1,18,4,.68,g)}",i);
 assert(i>0&&j>i);const area=h.slice(i,j);
 assert(area.includes('pastPiece(3,-7,1,1.45,g);pastPiece(1,18,4,.68,g)'));
 assert(area.includes('const P=[[-17,4],[-3,-2],[22,7],[12,19],[-5,25],[-22,16]]'));
 assert(h.includes("k==='camp'?'-timber-v1':''),94,82"));
 console.log('Traditional storehouse court: two actual campaign lots, unchanged building anchors, one bounded 94x82 cached decal and draw-save purity PASS');
})().catch(e=>{console.error(e);process.exit(1)});
