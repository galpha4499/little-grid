const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
;(async()=>{
 const root=process.argv[2]||'.',h=fs.readFileSync(root+'/bharat/index.html','utf8'),mark='// BHARAT_MULTAN_TORANA_GATEWAY_V1';
 assert(h.includes(mark));
 const snippet=h.slice(h.indexOf(mark),h.indexOf('// Fixed royal pole remains exactly',h.indexOf(mark)));
 const recipe=new Function('sun','sunTempleCache','TAU','path','oval',snippet);
 let points=[],calls=0;
 const path=(P,c,w)=>{calls++;points.push(...P)},oval=(x,y,a,b,c)=>{calls++;points.push([x-a,y-b],[x+a,y+b])};
 recipe(false,{monumental:true},2*Math.PI,path,oval);recipe(true,{monumental:false},2*Math.PI,path,oval);
 assert.equal(calls,0,'Old generic and small art fallback do not paint new gate');
 recipe(true,{monumental:true},2*Math.PI,path,oval);assert(calls>45,'Meaningful carved original static portal');
 assert(points.every(([x,y])=>Number.isFinite(x)&&Number.isFinite(y)&&x>=-13.5&&x<=13.5&&y>=-11&&y<=21),'Portal detail stays within original gate/court');
 assert(points.every(([x,y])=>y<5||Math.abs(x)>=6.8),'Open central route below overhead lintel stays unobstructed');
 for(const [w,h] of [[390,844],[844,390],[1366,768]]){
  const p=page(root,{w,h,touch:w!==1366});await p.settle();const E=p.E;
  E('newGame(0,1,0,2,true);started=true;S.reveal=1;layout()');
  assert(E(`(()=>{const b=byId.get(S.sc.fort),before=pack(),n=S.b.length,terrain=Array.from(ground);
    drawPastFort(b);const court=paintCache.get('north-multan-sun-court-v1'),sprite=sunTempleCache.canvas,k=paintCache.size;
    drawPastFort(b);drawPastFort(b);
    return court.width===444&&court.height===384&&sprite.width===132&&sprite.height===180&&sunTempleCache.monumental&&paintCache.get('north-multan-sun-court-v1')===court&&sunTempleCache.canvas===sprite&&paintCache.size===k&&before===pack()&&n===S.b.length&&terrain.every((a,i)=>a===ground[i])&&hitTest(b.x+1,b.y-14)===b
  })()`),'Current north original cache identity, anchor, route and pack unchanged '+w+'x'+h);
  E('newGame(0,1,0,2,false);started=true;S.reveal=1;layout()');
  assert(E(`(()=>{const b=byId.get(S.sc.fort),before=pack();drawPastFort(b);return before===pack()&&paintCache.get('old-sindhi-fort-royal-court-v1')!==paintCache.get('north-multan-sun-court-v1')})()`),'Separate original legacy court '+w+'x'+h);
  assert(!p.st.bad.length,'No invalid render calls');
 }
 console.log('Multan torana:',calls,'one-time cached draw-detail primitives; exact bounds, open ground gate, no new canvas or repeated work, current/legacy three viewports PASS');
})().catch(e=>{console.error(e);process.exit(1)});
