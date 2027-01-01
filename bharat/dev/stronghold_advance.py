"""A tap on a guarded stronghold advances on it and fights the guards, instead of shooting the tents while the guards close in."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_STRONGHOLD_ADVANCE_V1' not in s:
 a="if(o&&o.s>0){let army=mineU.filter(u=>armed(u.k)&&u.k!=='citizen');if(army.length){let n=0;"
 assert s.count(a)==1,s.count(a)
 s=s.replace(a,"if(o&&o.s>0){let army=mineU.filter(u=>armed(u.k)&&u.k!=='citizen');/* BHARAT_STRONGHOLD_ADVANCE_V1 */if(army.length&&S.sc&&!S.test&&o.k==='city'&&o.hp>o.mx*.1&&S.u.some(u=>u.s===1&&u.hp>0&&gap(u,o)<220)){send(mineU,o.x,o.y+60,'attack');view.ord=S.t;return toast('Advancing on '+o.name.replace(/^The /,'the '))}if(army.length){let n=0;",1)
 p.write_text(s)
