"""Commissioned works must actually produce before the oil reward and preparation timer."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
a="const arrivalResourceReady=k=>built(0,k).some(b=>k==='barracks'||ships(b)&&workers(b)>0)"
b="// BHARAT_ARRIVAL_LIVE_SUPPLY_V1\nconst arrivalResourceReady=k=>built(0,k).some(b=>b.hp>0&&(k==='barracks'||ships(b)&&!cityOf(b)?.as&&!(b.off>0)&&N(0).rate[JOB[k]]>0&&S.u.some(u=>u.s===0&&u.hp>0&&u.o?.a==='work'&&u.o.id===b.i&&u.at)))"
assert s.count(a)==1 or s.count(b)==1
p.write_text(s.replace(a,b,1))
