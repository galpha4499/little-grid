"""Owner requested half HP for the two new royal scenario strongholds; preserve legacy saves."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
for a,b in [('q.mx=q.hp=SCEN.campHp;','q.mx=q.hp=SCEN.campHp*(royalIntro?0.5:1);'),('b.mx=b.hp=3400;X.finalBases','b.mx=b.hp=1700;X.finalBases')]:
 assert s.count(a)==1 or s.count(b)==1;s=s.replace(a,b,1)
p.write_text(s)
