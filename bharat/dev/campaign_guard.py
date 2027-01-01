"""Preserve the Sindh mission's objective and tutorial invariants. Run from repo root."""
from pathlib import Path
import re
root = Path('bharat')
html = root / 'index.html'
s = html.read_text()
if 'BHARAT_CAMPAIGN_GUARD_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1, (a[:100], s.count(a))
        s=s.replace(a,b,1)
    rep('if(!X||!c||c.hp<=0&&c.grab>0)return\n let mineU=', 'if(!X||!c||c.hp<=0&&c.grab>0)return\n // BHARAT_CAMPAIGN_GUARD_V1: Tutorial time advances industry but not campaign deadlines.\n if(S.tut!=null){X.tutDelay=(X.tutDelay||0)+1;X.next++;return}\n let mineU=')
    rep('S.t>=SCEN.column.at){X.col','S.t>=SCEN.column.at+(X.tutDelay||0)){X.col')
    rep("lost:()=>S.sc.dahir&&!S.u.some(u=>u.k==='dahir')&&'dahir'", "lost:()=>S.sc.dahir&&!S.u.some(u=>u.k==='dahir'&&u.s===0&&u.hp>0)?'dahir':!VIPS.every(k=>S.u.some(u=>u.k===k&&u.s===0&&u.hp>0))?'daughters':null")
    rep(" dahir:'Raja Dahir has fallen',", " dahir:'Raja Dahir has fallen',\n daughters:'Dahir’s daughters could not both be protected. The expedition has failed its mission.',")
    rep('function win(s,how){if(S.won!=null||S.test||S.prac)return;', "function win(s,how){if(S.won!=null||S.test||S.prac||S.sc&&s===0&&how!=='sindh')return;")
    rep("dahir:'Raja Dahir has fallen, and Sindh falls with him.',", "dahir:'Raja Dahir has fallen, and Sindh falls with him.',daughters:'The expedition could not protect both of Dahir’s daughters. Begin a new game to try again.',")
    rep('VIPS.every(k=>ladies.some(u=>u.k===k))','VIPS.every(k=>ladies.some(u=>u.k===k&&u.s===0&&u.hp>0))')
    html.write_text(s)
# The menu's last line names this game.
s=html.read_text();html.write_text(s.replace('The Singularity: Earth · ','Akhand Bharat · '))
sw=root/'sw.js';s=sw.read_text();s=re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'7'",s,count=1);sw.write_text(s)
