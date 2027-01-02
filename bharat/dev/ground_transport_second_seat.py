"""Expose both independently validated actions on a half-filled ground carrier."""
from pathlib import Path
def apply_ground_transport_second_seat(s):
    if 'BHARAT_GROUND_TRANSPORT_SECOND_SEAT_V1' in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:150],s.count(a))
        s=s.replace(a,b,1)
    rep("""function scoutTransportDock(L){
 if(!campaignActive()||L.length!==1)return null;
 const disembark=scoutDisembarkIntent(L);
 if(disembark?.para&&disembark.scout)return {kind:'leave',intent:disembark,action:'disembark-scout:'+disembark.scout.i+':'+disembark.para.i,label:'Disembark',pic:'para',note:disembark.ready?groundPassengers(disembark.scout).length+' Para group'+(groundPassengers(disembark.scout).length===1?'':'s')+' aboard · disembark onto open ground':disembark.reason};
 const board=scoutBoardIntent(L);
 if(!board?.para||!board.scout)return null;
 const driver=groundCarrier(L[0]);
 return {kind:'board',intent:board,action:'board-scout:'+board.para.i+':'+board.scout.i,label:driver?'Board nearby Paras':board.scout.k==='scout'?'Board scout':'Board missile vehicle',pic:driver?'para':board.scout.k,note:board.ready?(driver?'Nearby Para group':'Nearby ground transport')+' · '+(2-groundPassengers(board.scout).length)+' place(s) available':board.reason}
}""",
        """// BHARAT_GROUND_TRANSPORT_SECOND_SEAT_V1 — keep the old primary dock action,
// but list both currently executable intents for a half-filled selected carrier.
function scoutTransportChoices(L){
 if(!campaignActive()||L.length!==1)return [];
 const choices=[],disembark=scoutDisembarkIntent(L);
 if(disembark?.para&&disembark.scout)choices.push({kind:'leave',intent:disembark,action:'disembark-scout:'+disembark.scout.i+':'+disembark.para.i,label:'Disembark',pic:'para',note:disembark.ready?groundPassengers(disembark.scout).length+' Para group'+(groundPassengers(disembark.scout).length===1?'':'s')+' aboard · disembark onto open ground':disembark.reason});
 const board=scoutBoardIntent(L);
 if(board?.para&&board.scout&&(!disembark||board.ready)){
  const driver=groundCarrier(L[0]);
  choices.push({kind:'board',intent:board,action:'board-scout:'+board.para.i+':'+board.scout.i,label:driver?'Board nearby Paras':board.scout.k==='scout'?'Board scout':'Board missile vehicle',pic:driver?'para':board.scout.k,note:board.ready?(driver?'Nearby Para group':'Nearby ground transport')+' · '+(2-groundPassengers(board.scout).length)+' place(s) available':board.reason})
 }
 return choices
}
function scoutTransportDock(L){return scoutTransportChoices(L)[0]||null}""")
    rep("const L=units(),d=scoutTransportDock(L);\n if(!d||d.action!==v+':'+a+':'+b){",
        "const L=units(),d=scoutTransportChoices(L).find(q=>q.action===v+':'+a+':'+b);\n if(!d){")
    rep("ropeUI=ropeDockIntent(L),transportUI=scoutTransportDock(L),m=mix(L)",
        "ropeUI=ropeDockIntent(L),transportChoices=scoutTransportChoices(L),transportUI=transportChoices[0],m=mix(L)")
    rep("if(transportUI)a+=btn(transportUI.action,transportUI.label,transportUI.pic,{off:!transportUI.intent.ready,n:transportUI.kind==='leave'?groundPassengers(transportUI.intent.scout).length:null});",
        "for(const item of transportChoices)a+=btn(item.action,item.label,item.pic,{off:!item.intent.ready,n:item.kind==='leave'?groundPassengers(item.intent.scout).length:null});")
    return s

if __name__=='__main__':
    p=Path('bharat/index.html');p.write_text(apply_ground_transport_second_seat(p.read_text()))
