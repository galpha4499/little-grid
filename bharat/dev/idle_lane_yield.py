"""Avoid convoy units pushing a stopped friendly campaign unit along their entire route."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_IDLE_LANE_YIELD_V1' not in s:
 def rep(a,b):
  global s
  assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
 rep("function tick(dt){","""// BHARAT_IDLE_LANE_YIELD_V1
function idleLaneYield(u,v,p,d){
 // Only a stopped friendly land unit yielding to an actual friendly move order.
 if(!campaignActive()||u.s!==0||v.s!==0||royalUnit(u)||royalUnit(v)||civ(u.k)||civ(v.k)||u.o||u.mv||u.fortified||u.boat||v.boat||v.fly||v.rope||!v.mv||v.o?.a!=='go'||flies(u.k)||naval(u.k)||flies(v.k)||naval(v.k))return null;
 let vx=v.x-(v.px??v.x),vy=(v.y-(v.py??v.y))*YK,m=Math.hypot(vx,vy);
 if(m<.01||d<.2)return null;
 vx/=m;vy/=m;let dx=(u.x-v.x)/d,dy=(u.y-v.y)*YK/d;
 if(dx*vx+dy*vy<.72)return null; // side-by-side contacts keep ordinary separation
 let side=dy*vx-dx*vy>=0?1:-1,dom=domain(u),g=at(u.x,u.y);
 // Move sideways first; try the other side if terrain is impassable. No teleport, no speed or order changes.
 for(let k of [side,-side]){
  let x=u.x-vy*p*k,y=u.y+vx*p*k/YK;
  if(x>5&&x<W-5&&y>8&&y<H-5&&step(dom,cell(x,y))&&(at(x,y)===1)===(g===1))return [x,y];
 }
 return null
}
function tick(dt){""")
 a="""b=u.y+(d<.2?Math.cos(u.i):(u.y-v.y)/d)*p;if(flies(u.k)||"""
 b="""b=u.y+(d<.2?Math.cos(u.i):(u.y-v.y)/d)*p;let side=idleLaneYield(u,v,p,d);if(side)[a,b]=side;if(flies(u.k)||"""
 rep(a,b)
 p.write_text(s)
