"""Narrow campaign production without removing legacy units or sandbox art."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_EXPEDITION_ROSTER_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    rep("cut=(type,k)=>!!CUT[type]?.includes(k)","cut=(type,k)=>type==='u'?!(S?.test||EXPEDITION_TRAIN.includes(k)||SINDH_TRAIN.includes(k)&&S?.sc?.map!==1&&(!S?.sc?.royalIntro||S.sc.safe)):type==='t'&&k==='para'&&!S?.test?true:!!CUT[type]?.includes(k)\n/* BHARAT_EXPEDITION_ROSTER_V1 */\nconst EXPEDITION_TRAIN=['citizen','para','scout','truck','heli','atgm','van','merchant'],SINDH_TRAIN=['sspear','sbow','eleph']")
    rep("start:{para:4,scout:2,truck:1,heavy:1,gun:1,heli:1","start:{para:4,scout:2,truck:1,atgm:2,heli:1")
    rep("['eleph','dahir','sspear','sbow','para','scout','truck','heavy','gun','heli']","['eleph','dahir','sspear','sbow','para','scout','truck','atgm','heli']")
    rep("muster(0,'heavy',v.x-20,v.y+75,1);muster(0,'heli',v.x+25,v.y+70,2);say(0,'The engineers have restored a battle tank and helicopter.',v.x,v.y,'lab')","muster(0,'scout',v.x-20,v.y+75,1);muster(0,'atgm',v.x+5,v.y+75,2);muster(0,'heli',v.x+25,v.y+70,3);say(0,'The engineers have restored a scout car and helicopter; a missile team has joined them.',v.x,v.y,'lab');narrative('Expedition engineer','The oil well is operational. We can fuel the helicopter and bring additional vehicles into service.')")
    rep("dry:'You are out of oil. Tanks and helicopters crawl until you pump more'","dry:'Fuel is running low. Vehicles slow down until more oil arrives.'")
    rep(".filter(k=>built(0,k).length&&!(LITE&&k==='fort')).map(k=>btn('open:'+k",".filter(k=>built(0,k).length&&!(LITE&&k==='fort')&&(S.test||Object.keys(U).some(u=>U[u][1]===k&&!cut('u',u)))).map(k=>btn('open:'+k")
    rep("Reach and protect the cornered Raja Dahir","Send Paras to protect the cornered Raja Dahir")
    p.write_text(s)
