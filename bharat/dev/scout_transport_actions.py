"""Explicit single-group fictional scout transport: never changes stats, costs or unit IDs."""
def apply_scout_transport_actions(s):
    anchor='const dropUnits=L=>[...L.filter(u=>u.k===\'sf\'&&dropBase(u)),...(ropePlan(L)?.P||[])]'
    assert s.count(anchor)==1
    layer="""// BHARAT_SCOUT_TRANSPORT_ACTIONS_V1 — one existing group, ordinary game ground transport.
const SCOUT_BOARD_NEAR=50;
function scoutTransportOpen(){return campaignActive()&&!S.prac&&S.won==null&&!S.sc.complete&&!openingLocked()}
function scoutTransportUnit(u,k){
 return !!u&&byId.get(u.i)===u&&u.s===0&&u.k===k&&u.hp>0
}
function scoutTransportGround(u){
 return !u.fly&&!u.rope&&!u.boat&&rideDry(u.x,u.y)
}
function scoutBoardReason(para,scout){
 if(!scoutTransportOpen())return 'Scout transport is unavailable';
 if(!scoutTransportUnit(para,'para'))return 'Select a living Para group';
 if(!scoutTransportUnit(scout,'scout'))return 'Select a living friendly scout car';
 if(carriedPara(para))return 'This Para group is already aboard';
 if(scoutPassenger(scout))return 'This scout already carries a Para group';
 if(!scoutTransportGround(para)||!scoutTransportGround(scout))return 'Both groups must be on open ground';
 const d=gap(para,scout);
 if(d>SCOUT_BOARD_NEAR)return 'Bring the Para group closer to the scout';
 // Existing map-cell rules: nearby boarding cannot jump a river or closed wall.
 const n=max(1,Math.ceil(d/4));
 for(let i=1;i<n;i++){
  const x=para.x+(scout.x-para.x)*i/n,y=para.y+(scout.y-para.y)*i/n;
  if(!inRegion(x,y)||at(x,y)===1||!step(domain(scout),cell(x,y)))return 'Clear ground must connect the Para group and scout'
 }
 return ''
}
function scoutBoardIntent(L){
 if(!scoutTransportOpen()||L.length!==1)return null;
 const u=L[0];
 if(!u||!scoutTransportUnit(u,u.k)||!['para','scout'].includes(u.k))return null;
 const isPara=u.k==='para';
 if(isPara&&carriedPara(u)||!isPara&&scoutPassenger(u))return null;
 const candidates=S.u.filter(v=>scoutTransportUnit(v,isPara?'scout':'para')&&gap(u,v)<=SCOUT_BOARD_NEAR).sort((a,b)=>gap(u,a)-gap(u,b)||a.i-b.i);
 let fallback=null;
 for(const v of candidates){
  const para=isPara?u:v,scout=isPara?v:u,reason=scoutBoardReason(para,scout),r={ready:!reason,para,scout,reason};
  if(r.ready)return r;
  if(!fallback)fallback=r
 }
 return fallback||{ready:false,para:isPara?u:null,scout:isPara?null:u,reason:'Bring a Para group near an empty scout car'}
}
function boardScout(para,scout){
 const reason=scoutBoardReason(para,scout);if(reason)return reason;
 give(para,null);para.post=null;para.fortified=0;para.explore=0;para.xgoal=null;para.mv=0;
 para.ride=scout.i;
 syncScoutRides();rehash();
 return ''
}
function scoutDisembarkReason(scout,para){
 if(!scoutTransportOpen())return 'Scout transport is unavailable';
 if(!scoutTransportUnit(scout,'scout')||!scoutTransportUnit(para,'para')||scoutPassenger(scout)!==para)return 'The selected scout no longer carries that Para group';
 if(!scoutTransportGround(scout)||!scoutReleaseSpot(scout,para))return 'Move the scout to open ground before disembarking';
 return ''
}
function scoutDisembarkIntent(L){
 if(!scoutTransportOpen()||L.length!==1||!scoutTransportUnit(L[0],'scout'))return null;
 const scout=L[0],para=scoutPassenger(scout);if(!para)return null;
 const reason=scoutDisembarkReason(scout,para);
 return {ready:!reason,scout,para,reason}
}
function disembarkScout(scout,para){
 const reason=scoutDisembarkReason(scout,para);if(reason)return reason;
 if(!releaseScoutRide(para,scout))return 'No open ground to disembark';
 rehash();return ''
}
"""
    return s.replace(anchor,layer+anchor,1)
