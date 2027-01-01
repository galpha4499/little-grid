"""Close the remaining rescue/objective issues without changing save format."""
from pathlib import Path
import re
root=Path('bharat');html=root/'index.html';s=html.read_text()
if 'BHARAT_MISSION_HANDOVER_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a[:150],s.count(a))
        s=s.replace(a,b,1)
    rep('const give=(u,o)=>{u.o=o;', '''// BHARAT_MISSION_HANDOVER_V1
const waitingVIP=u=>!!(S.sc&&!S.test&&!S.sc.safe&&!S.sc.met&&VIPS.includes(u?.k))
const give=(u,o)=>{if(o&&waitingVIP(u))return;u.o=o;''')
    rep('function think(u,dt){\n if(u.fly)', 'function think(u,dt){\n if(waitingVIP(u)){if(u.o)give(u,null);u.mv=0;return}\n if(u.fly)')
    rep("S.u.filter(v=>v.s===0&&v.k==='para'),u.x,u.y", "S.u.filter(v=>v.s===0&&v.k==='para'&&v.hp>0),u.x,u.y")
    rep('if(c&&ladies.length===VIPS.length','if(c&&X.met&&ladies.length===VIPS.length')
    rep("if(!h.u||h.u.s||h.u.hp<=0||h.u.fly||h.u.boat)h.reason='Start on a friendly land unit'", "if(!h.u||h.u.s||h.u.hp<=0||h.u.fly||h.u.boat)h.reason='Start on a friendly land unit'\n else if(waitingVIP(h.u))h.reason='The daughters await Expedition special forces'")
    rep('if(!i){\n give(u,null);u.x=u.px=a;', "if(!i){\n if(waitingVIP(u))return toast('The daughters await Expedition special forces')\n give(u,null);u.x=u.px=a;")
    rep('if(mineU.length){for(let u of mineU)u.explore=0;let R1=', "if(mineU.length){if(mineU.every(waitingVIP))return toast('Send Expedition special forces to the old fort first');for(let u of mineU)u.explore=0;let R1=")
    rep("b:['tower','liberty','collider','space','smelter']", "b:['tower','liberty','collider','space','smelter','deep']")
    line=next(l for l in s.splitlines() if l.startswith(" if(!S.b.some(b=>!b.s&&b.sea)&&built(0,'dock')[0])"));rep(line+'\n','')
    rep('function advice(){', '''function campaignAdvice(){
 if(S.test||S.won!=null)return null
 let g=goal(),at=g&&g.at();return g&&at?[!S.sc.met&&!S.sc.safe?'Send Expedition special forces to Dahir’s daughters':g.t,'see:'+at.i]:null
}
function advice(){''')
    rep("let G=goal(),T_=G&&G.at();if(T_&&(!S.sc.safe||S.sec%40<14))return [G.t,'see:'+T_.i]",'let mission=campaignAdvice();if(mission)return mission')
    original="""'<button class=tip data-a=tips>'+svg('<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.8.8 1 1.6 1 2.5h6c0-.9.2-1.7 1-2.5A6 6 0 0 0 12 3z"/>')+'<span>'+s[0]+'</span></button>'"""
    rep(original,'tipButton(s[0])')
    rep('function ui(force){','function tipButton(text){return '+original.replace('s[0]','text')+'}\nfunction ui(force){')
    rep('let tut=lesson(),fresh=','let tut=lesson(),mission=started&&(!tut||tut.goal)?campaignAdvice():null,fresh=')
    rep('+(fresh.map',"+(mission?tipButton(mission[0]):'')+(fresh.map")
    rep('||((tut?tut.goal:tips)','||(!mission&&(tut?tut.goal:tips)')
    html.write_text(s)
sw=root/'sw.js';s=sw.read_text();s=re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'13'",s,count=1);sw.write_text(s)
