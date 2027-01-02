const assert=require('node:assert/strict'),page=require('./page_stub.cjs');
(async()=>{
 const p=page(process.argv[2]||'.',{w:390,h:844,touch:true});await p.settle();
 const result=p.E(`(()=>{
 let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
 newGame(0,1,0,2,true);started=true;paused=false;S.dialogue=[];S.calm=1;let q=byId.get(55),s=byId.get(56);
 if(!q||q.k!=='para'||!s||s.k!=='scout')throw Error('starting IDs changed');
 if(!scoutTransportGround(q)||!scoutTransportGround(s))throw Error('fixture not dry');
 const dry=N(0).dry;N(0).dry=true;
 if(thirsty(s)&&autoRideFree(s,q,[q]))throw Error('fuel-starved vehicle should not be borrowed');
 N(0).dry=dry;
 const hp=q.hp,ids=S.u.map(u=>u.i);
 // Short tap remains ordinary walking. A long, directly connected tap borrows the empty car.
 const short={a:'go',x:q.x+15,y:q.y,atk:false};
 give(q,short);if(beginAutoRide(q,short,[q]))throw Error('short order boarded');
 let long=null;
 for(let r=245;r<500&&!long;r+=10)for(let j=0;j<32;j++){
  const x=q.x+Math.cos(j*TAU/32)*r,y=q.y+Math.sin(j*TAU/32)*r/YK,goal={a:'go',x,y,gx:x,gy:y,atk:false};
  if(autoRideLeg(q,goal)&&autoRideLeg(s,goal)){give(q,goal);if(beginAutoRide(q,goal,[q])){long=goal;break}}
 }
 if(!long||q.autoRide.c!==s.i)throw Error('no valid starting relocation');
 advanceAutoRides();if(!carriedPara(q))throw Error('expected boarding');
 advanceAutoRides();if(s.o?.ridePlan!==q.i)throw Error('expected ordinary move order');
 const pos={x:s.x,y:s.y};for(let n=0;n<10;n++)tick(.1);
 if(gap(s,pos)<10)throw Error('no actual driving');
 if(!carriedPara(q)||q.x!==s.x||q.y!==s.y)throw Error('desynchronized travel');
 // Manual Stop or redirect should never cause the abandoned order to restart.
 give(s,null);advanceAutoRides();if(carriedPara(q)||q.autoRide)throw Error('manual stop did not release');
 if(q.hp!==hp||ids.some(i=>!byId.has(i)))throw Error('unexpected loss in peaceful fixture');
 return {destination:long,moved:gap(s,pos),remaining:gap(q,long),normalMissileSpeed:U.atgm[8]}
 })()`);
 assert.equal(result.normalMissileSpeed,19);console.log('Long-path transport and short/cancel behavior:',result);
})().catch(e=>{console.error(e);process.exit(1)})
