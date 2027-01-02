const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
;(async()=>{
 const root=process.argv[2]||'.',p=page(root,{w:390,h:844,touch:true});await p.settle();const E=p.E;
 E("newGame(0,1,0,1);started=true;paused=false;for(let i=0;i<3;i++)dismissStory();for(let i=0;i<100;i++)tick(.1);mode=null");
 assert(E(`(()=>{let seen=new Set;for(let i=0;i<50;i++){const p=courtyardLifePose(530,930,i*.17);if(Math.abs(p.wind)>.0691||p.water<0||p.water>1)return false;seen.add(p.wind)}return seen.size===50&&JSON.stringify(courtyardLifePose(530,930,3.2))===JSON.stringify(courtyardLifePose(530,930,3.2))})()`),'Bounded, deterministic render-only time phase');
 assert(E(`(()=>{const c=arrivalVillages()[0],before=pack();drawPastCity(c);pastPiece(4,c.x+35,c.y+30,.94);return pack()===before})()`),'Village drawing cannot alter save or gameplay');
 const h=fs.readFileSync(root+'/bharat/index.html','utf8');
 assert(h.includes('root=top+split*d')&&h.includes('sheet,4*132,split,132,180-split,left,root,44*k,(180-split)*d')&&h.includes('sheet,4*132,0,132,split,left,top,44*k,split*d'));
 assert(h.includes('i===4&&k>=.85&&g===x&&S.sc&&!S.test&&ART.pastTown.width===792&&ART.pastTown.height===180&&!mode'));
 console.log('Courtyard living detail: stable bounded deterministic phase, existing source/sprite dimensions and actual village draw-save purity PASS');
})().catch(e=>{console.error(e);process.exit(1)});
