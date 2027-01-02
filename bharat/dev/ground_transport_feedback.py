"""Describe only the requested transport pair. Never use feedback to permit an action."""
def apply_ground_transport_feedback(s):
    if 'BHARAT_GROUND_TRANSPORT_FEEDBACK_V1' in s:
        return s
    def rep(old,new):
        nonlocal s
        assert s.count(old)==1,(old,s.count(old))
        s=s.replace(old,new,1)
    rep('function scoutTransportChoices(L){',"""// BHARAT_GROUND_TRANSPORT_FEEDBACK_V1
function groundTransportMessage(reason){
 switch(reason){
  case 'This transport carries two Para groups':return 'Vehicle full · disembark a group first';
  case 'Bring the Para group closer to the scout':return 'Bring the Para group closer to the vehicle';
  case 'Clear ground must connect the Para group and scout':return 'Keep a clear path to the vehicle';
  case 'Move the scout to open ground before disembarking':return 'Move the vehicle to open ground first';
  case 'The selected scout no longer carries that Para group':return 'This group is no longer aboard';
  case 'Scout transport is unavailable':return 'Ground transport is unavailable';
  default:return reason||'Transport unavailable'
 }
}
function expiredTransportMessage(L,v,a,b){
 const changed='Transport selection changed · select the unit again';
 if(L.length!==1||!scoutTransportOpen())return changed;
 const board=v==='board-scout',p=byId.get(board?a:b),c=byId.get(board?b:a);
 if(!groundCarrier(c)||!scoutTransportUnit(c,c.k)||!scoutTransportUnit(p,'para'))return changed;
 if(L[0]!==c&&!(board&&L[0]===p))return changed;
 // The first passenger or another nearby squad can become the new default.
 // Diagnose the old IDs, but only the live dock choices can execute an order.
 const reason=board?scoutBoardReason(p,c):scoutDisembarkReason(c,p);
 return reason?groundTransportMessage(reason):changed
}
function transportLoadNote(c){
 return groundPassengers(c).length===1?'1 Para group aboard · 1 seat free':'2 Para groups aboard · full'
}
function scoutTransportChoices(L){""")
    rep("""groundPassengers(disembark.scout).length+' Para group'+(groundPassengers(disembark.scout).length===1?'':'s')+' aboard · disembark onto open ground':disembark.reason""","""transportLoadNote(disembark.scout):groundTransportMessage(disembark.reason)""")
    rep("""(2-groundPassengers(board.scout).length)+' place(s) available':board.reason""","""(groundPassengers(board.scout).length?'1 seat free':'2 seats free'):groundTransportMessage(board.reason)""")
    rep('Select a scout or nearby Para group first','Select a vehicle or nearby Para group first')
    rep(""" if(!d){
  const i=v==='board-scout'?scoutBoardIntent(L):scoutDisembarkIntent(L);
  return toast(i?.reason||'Transport selection changed · select the unit again')
 }
 if(!d.intent.ready)return toast(d.intent.reason||'Transport unavailable');""",""" if(!d)return toast(expiredTransportMessage(L,v,a,b));
 if(!d.intent.ready)return toast(groundTransportMessage(d.intent.reason));""")
    rep("if(problem)return toast(problem);\n choose([d.kind==='board'?scout.i:para.i]);save();","if(problem)return toast(groundTransportMessage(problem));\n choose([d.kind==='board'?scout.i:para.i]);save();")
    rep('Paras are aboard scouts · select a scout to disembark','Paras aboard · select their vehicle to disembark')
    return s
