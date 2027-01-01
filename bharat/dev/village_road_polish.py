"""Use existing muted village dirt lanes until both Map1 villages modernise."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text();a="if(p)pave(p,5,S.sc?.map===1&&!S.sc.secured.every(Boolean)?0:age(N(s)))";b="if(p){if(S.sc?.map===1&&!S.sc.secured.every(Boolean))villageLane(p);else pave(p,5,age(N(s)))}"
if a in s:assert s.count(a)==1;s=s.replace(a,b,1);p.write_text(s)
