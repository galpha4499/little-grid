"""Prevent a shore-corner false transport for land units with no naval route."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_DRY_BRIDGE_ROUTES_V1' not in s:
 def rep(a,b):
  global s
  assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
 rep("function snap(dom,x,y){","""// BHARAT_DRY_BRIDGE_ROUTES_V1: no boat animation or wet step on dry-only domains.
const dryLandUnit=u=>landOnly(u)||(!flies(u.k)&&!naval(u.k)&&[0,4].includes(domain(u)))
function snap(dom,x,y){""")
 rep("if(!landOnly(u)||(!u.boat&&at(u.x,u.y)!==1))return","if(!dryLandUnit(u)||(!u.boat&&at(u.x,u.y)!==1))return")
 rep("function go(u,x,y,dt,gx=x,gy=y){\n if(landOnly(u)){","function go(u,x,y,dt,gx=x,gy=y){\n const dry=dryLandUnit(u);\n if(dry){")
 rep("if(landOnly(u)&&at(a,b)===1){","if(dry&&at(a,b)===1){")
 p.write_text(s)
