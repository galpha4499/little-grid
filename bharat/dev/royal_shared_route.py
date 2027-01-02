"""Route both sisters via one shared escort flow field, keeping their two existing slots."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_ROYAL_SHARED_ROUTE_V1' not in s:
 a="  for(let u of L)give(u,{a:'go',x:p.x+(u.k==='surya'?-9:9),y:p.y+8,atk:false,escort:1})"
 b="""  // BHARAT_ROYAL_SHARED_ROUTE_V1: use one route toward the escort, not two diverging paths around walls.
  for(let u of L)give(u,{a:'go',x:p.x+(u.k==='surya'?-9:9),y:p.y+8,gx:p.x,gy:p.y+8,atk:false,escort:1})"""
 assert s.count(a)==1,(a,s.count(a));p.write_text(s.replace(a,b,1))
