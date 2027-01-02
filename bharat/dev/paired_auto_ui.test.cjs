const path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(process.argv[2]||'.'),page=require(path.join(root,'bharat/dev/page_stub.cjs'));
(async()=>{
 for(const kind of ['scout','atgm']){
 const p=page(root,{w:390,h:844,touch:true});await p.settle();
 let result=p.E(`(()=>{
 let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
 newGame(0,1,0,2,true);while(S.dialogue?.length)dismissStory();started=true;paused=false;mode=null;S.calm=1;N(0).res.oil=9999;N(0).dry=0;N(0).autoLv=0;
 const type='${kind}',P=S.u.filter(v=>!v.s&&v.k==='para').slice(2,4);let c=S.u.find(v=>v.s===0&&v.k===type);
 // Test staging: isolate a pair and one carrier on existing dry terrain. If a missile vehicle
 // is not yet built in this campaign fresh start, spawn an existing game-defined unit.
 // No modifications to movement, capacities, map geometry, or actual UI action.
 if(!c)c=spawn(0,type,500,1000);
 const set=(u,x,y)=>{u.x=u.px=x;u.y=u.py=y;give(u,null);u.mv=0;u.tg=0;u.post=null;u.explore=0};
 const allOther=S.u.filter(v=>v.s===0&&groundCarrier(v)&&v!==c);
 // Mark other vehicles busy with a legitimate go order; no ambiguity in selected carrier.
 for(const v of allOther)give(v,{a:'go',x:v.x+12,y:v.y,gx:v.x+12,gy:v.y,atk:false});
 const enemy=S.u.find(v=>v.s===1&&v.hp>0&&armed(v.k)&&!civ(v.k)&&!royalUnit(v));
 const trial=pack();let dst=null;
 for(let y=910;y<1450&&!dst;y+=18)for(let x=100;x<940&&!dst;x+=18){
  for(let a=0;a<16&&!dst;a++){
   const yaw=a*TAU/16,dx=Math.cos(yaw),dy=Math.sin(yaw);
   const pos=[{x:x+14*dx+12*dy,y:y+(14*dy-12*dx)/YK},{x:x+14*dx-12*dy,y:y+(14*dy+12*dx)/YK}];
   const target={x:x+370*dx,y:y+370*dy/YK},car={x,y};
   if(!autoRideLeg(car,target)||!pos.every(q=>autoRideLeg(q,car)&&autoRideLeg(q,target)))continue;
   if(S.u.some(v=>!P.includes(v)&&v!==c&&gap(v,car)<48)||hitTest(target.x,target.y))continue;
   set(c,x,y);for(let j=0;j<2;j++)set(P[j],pos[j].x,pos[j].y);
   rehash();fog();vis.fill(0);S.reveal=0;
   choose(P.map(v=>v.i));look(target.x,target.y);z=1.5;
   const tapX=(target.x-cx)*z+vw/2,tapY=(target.y-cy)*z+vh/2;
   if(tapX<0||tapX>vw||tapY<0||tapY>vh)continue;
   tap(tapX,tapY,type==='atgm',false);
   if(P.every(v=>v.autoRide?.c===c.i)){dst=target;break}
   for(const v of P){if(v.autoRide)delete v.autoRide;give(v,null)}
  }
 }
 if(!dst)throw Error('no staged clear path for '+type);
 const beforeSpeed=moveBase(c);
 advanceAutoRides();advanceAutoRides();advanceAutoRides();
 if(groundPassengers(c).length!==2||!P.every(v=>v.ride===c.i)||c.o?.ridePlan==null)throw Error('pair did not board/depart: '+JSON.stringify(P.map(v=>v.autoRide)));
 if(type==='atgm'&&moveBase(c)!==40)throw Error('missile relocation speed');
 const at={x:c.x,y:c.y};
 for(let j=0;j<8;j++){tick(.1);while(S.dialogue?.length)dismissStory()}
 if(gap(c,at)<9||groundPassengers(c).length!==2)throw Error('actual paired drive did not move');
 const travel=gap(c,at);
 // Save and restore exact passenger identities and assigned journey.
 const ids=P.map(v=>v.i),cid=c.i;if(!unpack(pack()))throw Error('save load');
 const pp=ids.map(i=>byId.get(i)),cc=byId.get(cid),ee=byId.get(enemy.i);
 if(groundPassengers(cc).length!==2||!pp.every(v=>v.ride===cid))throw Error('pair save lost');
 // Put one existing hostile at nearby dry ground, initially hidden. Then reveal precisely that cell.
 const near=snap(0,cc.x+55,cc.y);set(ee,...near);vis.fill(0);S.dialogue=[];advanceAutoRides();
 if(groundPassengers(cc).length!==2)throw Error('fog contact leaked');
 vis[tcell(ee.x,ee.y)]=1;advanceAutoRides();
 if(groundPassengers(cc).length||pp.some(v=>v.ride!=null||v.autoRide||!rideDry(v.x,v.y))||gap(pp[0],pp[1])<5)throw Error('contact failed to safely unload both');
 if(type==='atgm'&&moveBase(cc)!==19)throw Error('missile normal speed not restored');
 for(let i=0;i<3;i++)advanceAutoRides();
 if(pp.some(v=>v.ride!=null))throw Error('unexpected reboarding loop');
 return {kind:type,ordinaryTap:type==='scout',doubleTap:type==='atgm',destination:dst,travel,ids,carrier:cid,preRideSpeed:beforeSpeed,postRideSpeed:moveBase(cc),exitGap:gap(pp[0],pp[1])}
 })()`);
 console.log('STAGED CLEAR-TERRAIN actual player UI path:',result);
 }
})().catch(e=>{console.error(e);process.exit(1)})
