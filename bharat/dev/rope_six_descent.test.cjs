const page=require('./page_stub.cjs'),assert=require('node:assert/strict');
;(async()=>{
 const p=page('.',{w:390,h:844,touch:true});await p.settle();const E=p.E;
 assert(E(`(()=>{
 const frames=Array.from({length:101},(_,i)=>ropeSixFrame(i/100,39,2+i/100));
 if(frames.some(f=>f.lines.length!==2||f.figures.length>6))return false;
 if(frames[0].figures.length||frames[72].figures.length!==6)return false;
 if(frames[72].figures.some(v=>v.opacity!==1))return false;
 if(frames[100].figures.some(v=>v.opacity!==0||v.ground!==1))return false;
 for(const lane of [0,1]){
 const figures=frames[92].figures.filter(v=>v.lane===lane).sort((a,b)=>a.rank-b.rank);
 if(!(Math.abs(figures[0].a)>Math.abs(figures[1].a)&&Math.abs(figures[1].a)>Math.abs(figures[2].a)))return false;
 }
 for(let j=1;j<=100;j++)if(ropeRankBlend(j/100)<ropeRankBlend((j-1)/100))return false;
 return ropeRankBlend(.72)===0&&ropeRankBlend(1)===1
 })()`));
 const report=E(`(()=>{
 newGame(0,1,0,2,true);started=true;paused=false;seen.fill(1);S.reveal=1;
 const h=S.u.find(u=>!u.s&&u.k==='heli'),P=S.u.filter(u=>!u.s&&u.k==='para'),n=S.u.length;
 if(airdrop(P,h.x+25,h.y-40)!==4)return {fail:'dispatch'};
 for(let i=0;i<80&&h.rope&&h.rope.t<h.rope.T-.2;i++){h.px=h.x;h.py=h.y;for(const p of P){p.px=p.x;p.py=p.y}ropeThink(h,.1);for(const p of P)ropePassenger(p,.1);S.t+=.1;t+=.1}
 if(!h.rope||P.some(p=>!p.fly))return {fail:'timing'};
 const before=pack();drawRopeCinematic(h,h.x,h.y,.85,39,2,4);for(const p of P)drawDrop(p,1);
 if(pack()!==before)return {fail:'draw mutated save'};
 const frame=ropeSixFrame(.75,39,2);if(frame.figures.length!==6)return {fail:'count'};
 for(let i=0;i<10;i++){if(h.rope)ropeThink(h,.1);for(const p of P)if(p.fly)ropePassenger(p,.1)}
 return {n:S.u.length,original:n,landed:P.every(p=>!p.fly&&p.dropT>S.t),heli:!h.rope}
 })()`);
 assert.equal(report.n,report.original);assert(report.landed&&report.heli,JSON.stringify(report));
 console.log('Six descending representatives, clear staggered pairs, visible squad rank blend, original four squads, real draw/save purity and landing PASS');
})().catch(e=>{console.error(e);process.exit(1)});
