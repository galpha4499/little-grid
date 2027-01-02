// BHARAT_AUTO_GROUND_TRANSPORT_V1 — fictional squad logistics, existing boarding
// and safe release, no new combat behavior or ordinary vehicle speed change.
const AUTO_RIDE_MIN=230,AUTO_RIDE_NEAR=100,AUTO_RIDE_ENEMY=90;
function autoRideOpen(){return scoutTransportOpen()&&!S.dialogue?.length}
function autoRideRoyal(u){
 const X=S.sc;if(!X?.royalIntro||X.map===1)return false;
 if(X.met&&!X.safe&&X.escortPara===u.i)return true;
 // The nearest grounded Para is Dahir's escort until he reaches the base.
 const k=king();return !!(X.dahirMet&&!X.dahirSafe&&k&&nearest(S.u.filter(v=>v.k==='para'&&v.s===0&&v.hp>0&&!carriedPara(v)&&!v.fly&&!v.boat&&!v.rope),k.x,k.y)?.o===u)
}
function autoRideThreat(u){
 return S.u.some(v=>v.s===1&&v.hp>0&&armed(v.k)&&!civ(v.k)&&!royalUnit(v)&&gap(u,v)<=AUTO_RIDE_ENEMY&&seesAt(0,v.x,v.y)&&!hidden(v,0))
}
function autoRideLeg(a,b){return rideDry(a.x,a.y)&&rideDry(b.x,b.y)&&clearLine(0,a.x,a.y,b.x,b.y,true)}
function autoRideFree(c,u,selected=[],goal=null){
 if(!groundCarrier(c)||thirsty(c)||!scoutTransportUnit(c,c.k)||!scoutTransportGround(c)||c.o||c.mv||c.tg||c.post||c.explore||c.fortified||c.autoRide||selected.includes(c)||autoRideThreat(c))return false;
 const other=S.u.filter(v=>v!==u&&v.autoRide?.c===c.i),riders=groundPassengers(c);
 if(goal&&other.some(v=>!selected.includes(v)||v.autoRide.phase!=='approach'||gap(goal,v.autoRide.goal)>35))return false;
 if(riders.some(v=>!v.autoRide||v.autoRide.c!==c.i))return false;
 return new Set([...other,...riders]).size<2
}
function beginAutoRide(u,goal,selected=[]){
 if(!autoRideOpen()||u.k!=='para'||u.s!==0||u.hp<=0||u.o!==goal||goal.a!=='go'||u.autoRide||carriedPara(u)||!scoutTransportGround(u)||autoRideRoyal(u)||autoRideThreat(u)||gap(u,goal)<AUTO_RIDE_MIN||!autoRideLeg(u,goal))return false;
 const speed=speedOf(u),walk=gap(u,goal)/speed;
 const options=S.u.filter(c=>autoRideFree(c,u,selected,goal)&&gap(u,c)<=AUTO_RIDE_NEAR&&autoRideLeg(u,c)&&autoRideLeg(c,goal)).sort((a,b)=>gap(u,a)-gap(u,b)||a.i-b.i);
 const c=options.find(c=>max(0,gap(u,c)-SCOUT_BOARD_NEAR+8)/speed+gap(c,goal)/(c.k==='atgm'?min(c.pace||Infinity,40*(N(0).march>0?1.5:1)):speedOf(c))+1.5<walk);
 if(!c)return false;
 u.autoRide={c:c.i,goal:{...goal},phase:'approach',due:S.t+12};
 // Approach rather than summon the idle car. Board only at existing legal range.
 give(u,{a:'go',x:c.x,y:c.y,gx:c.x,gy:c.y,atk:false,ridePlan:u.i});
 say(0,'Paras taking nearby transport',u.x,u.y);return true
}
function finishAutoRide(u,c,resume){
 const plan=u.autoRide;if(!plan)return;
 delete u.autoRide;
 if(c?.o?.ridePlan===u.i)give(c,null);
 if(!carriedPara(u)&&u.hp>0){
  if(resume&&plan.goal&&rideDry(plan.goal.x,plan.goal.y))give(u,plan.goal);
  else if(u.o?.ridePlan===u.i)give(u,null)
 }
}
function advanceAutoRides(){
 if(!autoRideOpen())return;
 for(const u of S.u){
  const p=u.autoRide;
  if(!p&&!carriedPara(u))continue;
  if(u.hp<=0||u.s!==0||u.k!=='para'){if(p)finishAutoRide(u,byId.get(p.c),false);continue}
  const c=byId.get(p?.c??u.ride);
  if(p&&(!Number.isInteger(p.c)||!['approach','aboard'].includes(p.phase)||!p.goal||p.goal.a!=='go'||!Number.isFinite(p.goal.x)||!Number.isFinite(p.goal.y)||!Number.isFinite(p.due))){
   finishAutoRide(u,c,false);continue
  }
  if(p?.phase==='approach'&&!carriedPara(u)){
   // A replacement order/Stop is authoritative. A failed rendezvous resumes the original foot move.
   if(u.o?.ridePlan!==u.i){finishAutoRide(u,c,false);continue}
   if(!autoRideFree(c,u)||!scoutTransportGround(u)||autoRideRoyal(u)||autoRideThreat(u)||S.t>=p.due){finishAutoRide(u,c,true);continue}
   if(!scoutBoardReason(u,c)){
    if(boardScout(u,c)){finishAutoRide(u,c,true);continue}
    p.phase='aboard';p.due=S.t+max(25,gap(c,p.goal)/20+12);
   }
   continue
  }
  if(!carriedPara(u)){if(p)finishAutoRide(u,c,true);continue}
  if(!c||!groundCarrier(c)||c.hp<=0)continue;
  const enemy=autoRideThreat(c);
  if(p?.phase==='aboard'&&!c.o&&!p.departed&&!enemy&&S.t<p.due){
   if(S.u.some(v=>v!==u&&v.autoRide?.c===c.i&&v.autoRide.phase==='approach'))continue;
   // Both onboard groups share the first delivered relocation order.
   const riders=groundPassengers(c).filter(v=>v.autoRide?.c===c.i&&v.autoRide.phase==='aboard');
   const leader=riders[0];if(leader){for(const v of riders){v.autoRide.departed=1;v.autoRide.leader=leader.i;v.autoRide.travel={x:leader.autoRide.goal.x,y:leader.autoRide.goal.y}}
    const goal=leader.autoRide.goal;give(c,{a:'go',x:goal.x,y:goal.y,gx:goal.x,gy:goal.y,atk:false,ridePlan:leader.i})}
  }
  const atGoal=p?.phase==='aboard'&&(p.arrived||gap(c,p.travel||p.goal)<45);if(atGoal){for(const v of groundPassengers(c))if(v.autoRide?.phase==='aboard')v.autoRide.arrived=1}
  const overridden=p?.phase==='aboard'&&(p.departed?c.o?.ridePlan!==p.leader:!!c.o)&&!atGoal,expired=p&&S.t>=p.due;
  if(!enemy&&!atGoal&&!overridden&&!expired)continue;
  if(!scoutTransportGround(c)||!scoutReleaseSpot(c,u))continue;
  if(!releaseScoutRide(u,c)){
   continue;
  }
  if(p)finishAutoRide(u,c,!enemy&&!overridden);
  rehash();
  if(enemy)say(0,'Paras disembarked near the enemy',u.x,u.y);
 }
}
