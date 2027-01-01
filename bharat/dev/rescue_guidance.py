"""Five honest royal rescue objectives, distinct return markers, selection-safe hints."""
from pathlib import Path
import re
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_RESCUE_GUIDANCE_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a[:110],s.count(a))
        s=s.replace(a,b,1)
    rep("const king=()=>S.u.find(u=>u.k==='dahir'&&u.s===0&&u.hp>0)", """const king=()=>S.u.find(u=>u.k==='dahir'&&u.s===0&&u.hp>0)
// BHARAT_RESCUE_GUIDANCE_V1: the king's besiegers must still be defeated.
// A slightly wider initial contact tolerance accommodates mixed-unit formations.
const ROYAL_CONTACT=110,royalHome=()=>cities(0).find(expeditionHQ)||cities(0)[0]""")
    rep("{t:'Send Paras to protect the cornered Raja Dahir',at:king,done:()=>!S.sc.royalIntro||S.sc.dahirMet},\n  {t:'Bring Raja Dahir to the Expedition Fort',at:king,done:()=>!S.sc.royalIntro||S.sc.dahirSafe},\n  {t:'Bring Dahir’s daughters home from the old fort',at:()=>VIPS.map(k=>S.u.find(u=>u.k===k)).find(Boolean),done:()=>S.sc.safe},","""{t:'Defeat the besiegers and approach Raja Dahir with Paras',at:king,done:()=>!S.sc.royalIntro||S.sc.dahirMet},
  {t:'Move Paras to the Expedition Fort; Dahir follows',at:royalHome,done:()=>!S.sc.royalIntro||S.sc.dahirSafe},
  {t:'Bring Paras to the princesses at the Old Royal Fort',at:()=>VIPS.map(k=>S.u.find(u=>u.k===k&&u.s===0&&u.hp>0)).find(Boolean),done:()=>S.sc.met||S.sc.safe},
  {t:'Lead both princesses back to the Expedition Fort',at:royalHome,done:()=>S.sc.safe},""")
    rep("!X.dahirMet&&para&&para.d<SCEN.follow&&!S.u.some(u=>u.s===1&&u.hp>0&&X.royalGuard.includes(u.i))","!X.dahirMet&&para&&para.d<ROYAL_CONTACT&&!S.u.some(u=>u.s===1&&u.hp>0&&X.royalGuard.includes(u.i))")
    rep("p&&(X.met||p.d<SCEN.follow)","p&&(X.met||p.d<ROYAL_CONTACT)")
    rep("return g&&at?[!S.sc.met&&!S.sc.safe?'Send Expedition special forces to Dahir’s daughters':g.t,'see:'+at.i]:null","return g&&at?[g.t,'see:'+at.i]:null")
    # In the campaign, tapping an objective locates it without deselecting escorts.
    rep("if(o){choose([o.i]);look(o.x,o.y)}","if(o){if(!(S.sc&&S.sc.map!==1&&!S.test&&S.tut==null))choose([o.i]);look(o.x,o.y)}")
    rep("function tipButton(text){return '<button class=tip data-a=tips>'+","function tipButton(text,locate=false){return '<button class=tip data-a=tips>'+")
    rep("+'<span>'+text+'</span></button>'}","+'<span>'+text+(locate?'<small class=locate-hint>Tap to locate</small>':'')+'</span></button>'}")
    rep("+(mission?tipButton(mission[0]):'')","+(mission?tipButton(mission[0],S.sc?.map!==1&&mission[1]?.startsWith('see:')):'')")
    rep('</style></head>','\n#msg .locate-hint{display:block;font-size:10px;color:#c5b58f;line-height:1.2;margin-top:3px;font-weight:400}\n</style></head>')
    rep("The king is safe. Now we bring his daughters home. Not one of them is to be left behind.","The king is safe. Send Paras north to the Old Royal Fort. Approach both princesses, then tap the ground beside this Expedition Fort with your Paras selected. They will follow.")
    rep("Surya Devi, Parimal Devi. Take the royal carriage. We will escort you safely to your father.","Surya Devi, Parimal Devi. Stay with the Paras in your royal carriage. We will lead you south to your father at the Expedition Fort.")
    p.write_text(s)
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'30'",sw.read_text(),count=1))
