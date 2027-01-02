"""Recover only when a real dry route step cuts across a wet bridge corner."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_CORNER_ROUTE_RECOVERY_V1' not in s:
 def rep(a,b):
  global s
  assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
 rep(" const dry=dryLandUnit(u);\n if(dry){",""" // BHARAT_CORNER_ROUTE_RECOVERY_V1: a failed corner gets a one-cell route until the unit leaves that cell.
 const dry=dryLandUnit(u);
 if(dry){""")
 rep(" let tx=x,ty=y,sp=speedOf(u)\n if(!flies(u.k)){let dom=domain(u)\n  if(!(d<110&&clearLine(dom,u.x,u.y,x,y,landOnly(u)))){",""" let tx=x,ty=y,sp=speedOf(u)
 if(!flies(u.k)){let dom=domain(u),here=cell(u.x,u.y),corner=dry&&u.dryCorner===here;
  if(u.dryCorner!=null&&!corner)delete u.dryCorner;
  if(!(d<110&&clearLine(dom,u.x,u.y,x,y,landOnly(u)||corner))){""")
 rep("for(let i=0;i<(landOnly(u)?1:4);i++)","for(let i=0;i<(landOnly(u)||corner?1:4);i++)")
 rep("if(dry&&at(a,b)===1){let c=cell(u.x,u.y),cx=c%GW*C+5,cy=D(c/GW)*C+5,dx=cx-u.x,dy=(cy-u.y)*YK,m=Math.hypot(dx,dy)||1,ss=min(sp*dt,m);u.x+=dx/m*ss;u.y+=dy/m*ss/YK;u.boat=0;u.mv=1;return false}","if(dry&&at(a,b)===1){let c=cell(u.x,u.y),cx=c%GW*C+5,cy=D(c/GW)*C+5,dx=cx-u.x,dy=(cy-u.y)*YK,m=Math.hypot(dx,dy)||1,ss=min(sp*dt,m);u.dryCorner=c;u.x+=dx/m*ss;u.y+=dy/m*ss/YK;u.boat=0;u.mv=1;return false}")
 rep("u.o=o;u.tg=0;u.pace=o?.pace||0;","u.o=o;if(!o||o.a!=='go')delete u.dryCorner;u.tg=0;u.pace=o?.pace||0;")
 p.write_text(s)
