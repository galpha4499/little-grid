"""With soldiers selected, a tap on the marked goal, a royal or a friendly village under attack is an order, not a new selection."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_ORDER_TO_OBJECTIVE_V1' not in s:
 def rep(a,b):
  global s
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 rep("function tap(sx,sy,dbl,right){","""// BHARAT_ORDER_TO_OBJECTIVE_V1
function orderGoal(o){
 if(!S.sc||S.test||S.prac||!o||o.s!==0)return false
 if(royalUnit(o))return true
 if(!(o.k==='city'||o.old))return false
 const g=objectiveTarget()
 return !!g&&Math.hypot(g.x-o.x,g.y-o.y)<12||S.u.some(u=>u.s===1&&gap(u,o)<170&&vis[tcell(u.x,u.y)]&&!hidden(u,0))
}
function tap(sx,sy,dbl,right){""")
 rep(" if(o&&o.s===0&&!right){\n"," if(o&&!right&&!sel.includes(o.i)&&mineU.some(u=>armed(u.k)&&!civ(u.k)&&!royalUnit(u))&&orderGoal(o)){for(let u of mineU)u.explore=0;send(mineU,o.x,o.y+(o.q?46:14),'attack');view.ord=S.t;return toast('Moving to '+(o.old?'the royal village':o.q?o.name:U[o.k][0]))}\n if(o&&o.s===0&&!right){\n")
 rep("if(!(S.sc&&S.sc.map!==1&&!S.test&&S.tut==null))choose([o.i])","if(!(S.sc&&!S.test&&S.tut==null))choose([o.i])")
 p.write_text(s)
