const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
;(async()=>{
 const root=process.argv[2]||'.',p=page(root,{w:390,h:844,touch:true});await p.settle();const E=p.E;
 E("newGame(0,1,0,1);started=true;paused=false;for(let i=0;i<3;i++)dismissStory();for(let i=0;i<100;i++)tick(.1)");
 assert(E("S.b.some(b=>b.k==='camp'&&b.traditional&&traditionalWork(b))"));
 assert(E(`(()=>{const b=S.b.find(v=>v.k==='camp'&&v.traditional),before=pack(),a=traditionalPicture('camp');
 drawTraditionalWork(b);
 return a.width===282&&a.height===246&&a===traditionalPicture('camp')&&pack()===before})()`),'Timber rendering should preserve the cache, all workers, and simulation save');
 const h=fs.readFileSync(root+'/bharat/index.html','utf8'),i=h.indexOf('BHARAT_SINDH_TIMBER_YARD_V1'),j=h.indexOf("}else{pastPiece(3,-7,1,1.45,g);pastPiece(1,18,4,.68,g)}",i);
 assert(i>0&&j>i);const area=h.slice(i,j);
 assert(area.includes('pastPiece(1,-12,-5,.92,g)')&&area.includes('for(const i of [3,2,1,0,4])')&&area.includes("const slots=[[4,5,15],[21,12.7,16],[9,5.3,15],[26,13,11],[9,10,24]]"));
 assert(h.includes("k==='camp'?'-timber-v1':''),94,82"));
 assert(E("S.b.some(b=>b.k==='camp'&&S.u.some(u=>u.villager&&u.o?.id===b.i))"));
 console.log('Traditional supply timber yard: actual worker assignment, same shed, bounded 94x82 cached art, five logs, draw-save purity PASS');
})().catch(e=>{console.error(e);process.exit(1)});
