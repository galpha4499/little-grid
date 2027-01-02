"""Optional long ground-relocation ride using existing in-game troop transport."""
from pathlib import Path
MARK='BHARAT_AUTO_GROUND_TRANSPORT_V1'
def apply_auto_ground_transport(s):
    if MARK in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    rep("const scoutPassenger=scout=>scout?.k==='scout'&&", "const groundCarrier=u=>u?.k==='scout'||u?.k==='atgm';\nconst scoutPassenger=scout=>groundCarrier(scout)&&")
    rep("const scoutPassenger=scout=>groundCarrier(scout)&&scout.s===0&&scout.hp>0&&campaignActive()?S.u.find(u=>u.hp>0&&carriedPara(u)&&u.ride===scout.i)||null:null;", """const groundPassengers=scout=>groundCarrier(scout)&&scout.s===0&&scout.hp>0&&campaignActive()?S.u.filter(u=>u.hp>0&&carriedPara(u)&&u.ride===scout.i):[];
const scoutPassenger=scout=>groundCarrier(scout)&&scout.s===0&&scout.hp>0&&campaignActive()?S.u.find(u=>u.hp>0&&carriedPara(u)&&u.ride===scout.i)||null:null;""")
    rep("!scoutPassenger(scout)||scoutPassenger(scout)!==u", "!groundPassengers(scout).includes(u)")
    rep("&&!occupied?.has(scout.i)", "&&(occupied?.get(scout.i)||0)<2")
    rep("(occupied??=new Set()).add(scout.i);", "(occupied??=new Map()).set(scout.i,(occupied.get(scout.i)||0)+1);")
    rep("if(scoutPassenger(scout))return 'This scout already carries a Para group';", "if(groundPassengers(scout).length>=2)return 'This transport carries two Para groups';")
    rep("scoutPassenger(scout)!==para", "!groundPassengers(scout).includes(para)")
    rep("if(isPara&&carriedPara(u)||!isPara&&scoutPassenger(u))", "if(isPara&&carriedPara(u)||!isPara&&groundPassengers(u).length>=2)")
    rep("g.fillText('1',0,.25)", "g.fillText(String(groundPassengers(u).length),0,.25)")
    rep("note:disembark.ready?'1 Para group aboard · disembark onto open ground'", "note:disembark.ready?groundPassengers(disembark.scout).length+' Para group'+(groundPassengers(disembark.scout).length===1?'':'s')+' aboard · disembark onto open ground'")
    rep("n:transportUI.kind==='leave'?1:null", "n:transportUI.kind==='leave'?groundPassengers(transportUI.intent.scout).length:null")
    rep("note:board.ready?(driver?'Nearby Para group · one transport place available':'Nearby scout · one transport place available')", "note:board.ready?(driver?'Nearby Para group':'Nearby ground transport')+' · '+(2-groundPassengers(board.scout).length)+' place(s) available'")
    rep("!['para','scout'].includes(u.k)", "!(u.k==='para'||groundCarrier(u))")
    rep("S.u.filter(v=>scoutTransportUnit(v,isPara?'scout':'para')&&gap(u,v)<=SCOUT_BOARD_NEAR)", "S.u.filter(v=>(isPara?groundCarrier(v)&&scoutTransportUnit(v,v.k):scoutTransportUnit(v,'para'))&&gap(u,v)<=SCOUT_BOARD_NEAR)")
    rep("const driver=L[0].k==='scout';", "const driver=groundCarrier(L[0]);")
    rep("label:driver?'Board nearby Paras':'Board scout',pic:driver?'para':'scout'", "label:driver?'Board nearby Paras':board.scout.k==='scout'?'Board scout':'Board missile vehicle',pic:driver?'para':board.scout.k")
    rep("const source=scout?.k==='scout'&&scout.s===0", "const source=groundCarrier(scout)&&scout.s===0")
    rep("valid=carriedPara(u)&&scout?.k==='scout'&&scout.s===0", "valid=carriedPara(u)&&groundCarrier(scout)&&scout.s===0")
    rep("!(u.k==='scout'&&scoutPassenger(u))", "!(groundCarrier(u)&&scoutPassenger(u))")
    rep("if(!scoutTransportUnit(scout,'scout'))return 'Select a living friendly scout car';", "if(!groundCarrier(scout)||!scoutTransportUnit(scout,scout.k))return 'Select a living friendly ground transport';")
    rep("if(!scoutTransportUnit(scout,'scout')||!scoutTransportUnit(para,'para')||!groundPassengers(scout).includes(para))", "if(!groundCarrier(scout)||!scoutTransportUnit(scout,scout.k)||!scoutTransportUnit(para,'para')||!groundPassengers(scout).includes(para))")
    rep("if(!scoutTransportOpen()||L.length!==1||!scoutTransportUnit(L[0],'scout'))return null;", "if(!scoutTransportOpen()||L.length!==1||!groundCarrier(L[0])||!scoutTransportUnit(L[0],L[0].k))return null;")
    rep("u.s!==0||u.k!=='scout'||!scoutPassenger(u)", "u.s!==0||!groundCarrier(u)||!scoutPassenger(u)")
    rep("if(k===1&&u.s===0&&u.k==='scout')drawScoutRideMark(u,f)", "if(k===1&&u.s===0&&groundCarrier(u))drawScoutRideMark(u,f)")
    rep("const moveBase=u=>U[u.k][8]*(campaignActive()&&u.s===0&&u.k==='scout'?4/3:1)", "const moveBase=u=>campaignActive()&&u.s===0&&u.k==='atgm'&&groundPassengers(u).some(p=>p.autoRide?.phase==='aboard'&&u.o?.ridePlan===p.i)?40:U[u.k][8]*(campaignActive()&&u.s===0&&u.k==='scout'?4/3:1)")
    rep("function send(list,x,y,mode='attack'){","function send(list,x,y,mode='attack',autoGround=false){")
    rep("for(let p of plans)give(p.u,p.o)\n}", "for(let p of plans){give(p.u,p.o);if(autoGround)beginAutoRide(p.u,p.o,list)}\n}")
    rep("send(mineU,wx,wy,dbl?'move':'attack');view.ord=S.t;", "send(mineU,wx,wy,dbl?'move':'attack',!o&&!mode&&!S.dialogue?.length);view.ord=S.t;")
    rep("syncScoutRides();\n let drop=", "syncScoutRides();\n advanceAutoRides();\n let drop=")
    rep("function scoutDisembarkIntent(L){",Path(__file__).with_name('auto_ground_transport.js').read_text()+"\nfunction scoutDisembarkIntent(L){")
    rep("if(!releaseScoutRide(para,scout))return 'No open ground to disembark';\n rehash();", "if(!releaseScoutRide(para,scout))return 'No open ground to disembark';\n if(para.autoRide)finishAutoRide(para,scout,false);\n rehash();")
    rep("Select a single Para group near an empty scout car and choose Board scout, or select the scout and choose Board nearby Paras. Each scout carries one Para group across connected dry ground. Select the occupied scout and choose Disembark to release the Paras onto open ground. Paras must disembark before meeting the king or the princesses.", "For a long ground move, Paras use a nearby idle scout or missile vehicle when the ride saves time and the route is clear. Up to two Para groups per ground transport. You can also choose Board scout, Board missile vehicle or Board nearby Paras. Groups disembark automatically at a relocation destination or near visible enemy troops; choose Disembark to release a group earlier. Paras must disembark before meeting the king or the princesses.")
    rep("return L.length===1&&L[0].k==='scout'&&scoutTransportOpen()&&!scoutPassenger(L[0])?'Scout terrain · bring a Para group nearby to board.':''", "return L.length===1&&groundCarrier(L[0])&&scoutTransportOpen()&&!scoutPassenger(L[0])?'Ground transport · space for two nearby Para groups.':''")
    rep("reason:'Bring a Para group near an empty scout car'", "reason:'Bring a Para group near a ground transport with a free place'")
    rep("toast(d.kind==='board'?'Para group aboard · scout selected':'Para group disembarked · Paras selected');", "toast(d.kind==='board'?'Para group aboard · transport selected':'Para group disembarked · Paras selected');")
    return s
if __name__=='__main__':
    p=Path('bharat/index.html');p.write_text(apply_auto_ground_transport(p.read_text()))
