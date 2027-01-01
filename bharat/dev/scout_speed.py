"""Campaign-only scout car speed increase, including scout-only formations."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_SCOUT_SPEED_V1' not in s:
 a='function speedOf(u){let v=U[u.k][8];';assert s.count(a)==1
 s=s.replace(a,"// BHARAT_SCOUT_SPEED_V1\nconst moveBase=u=>U[u.k][8]*(campaignActive()&&u.s===0&&u.k==='scout'?4/3:1)\nfunction speedOf(u){let v=moveBase(u);",1)
 a='min(...L.map(u=>U[u.k][8]))+3';assert s.count(a)==1
 p.write_text(s.replace(a,'min(...L.map(moveBase))+3',1))
