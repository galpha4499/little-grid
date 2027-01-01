"""Adapt Claude's reviewed browser-control fixes onto v35 without touching save state.
Source branch claude/review-browser: army_without_royals.py (11f7feb5), order_to_objective.py
(0e1ecd63), close_resumes.py (8e9b803f), faith_hint_clear.py (3d9c8ff3).
"""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_BROWSER_REVIEW_CONTROLS_V1' not in s:
 def rep(a,b):
  global s
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 rep("const waitingVIP=u=>","// BHARAT_BROWSER_REVIEW_CONTROLS_V1 / BHARAT_ARMY_WITHOUT_ROYALS_V1\nconst royalUnit=u=>!!(S.sc&&!S.test&&(u?.k==='dahir'||VIPS.includes(u?.k)))\nconst waitingVIP=u=>")
 rep("let L=S.u.filter(u=>u.s===0&&!civ(u.k)&&!naval(u.k)&&u.k!=='scout'),all=","let L=S.u.filter(u=>u.s===0&&!civ(u.k)&&!naval(u.k)&&u.k!=='scout'&&!royalUnit(u)),all=")
 rep("arm=S.u.filter(u=>u.s===0&&!civ(u.k)&&u.k!=='scout').length","arm=S.u.filter(u=>u.s===0&&!civ(u.k)&&u.k!=='scout'&&!royalUnit(u)).length")
 # Box select: filter at source, so even a box containing only royals cannot accidentally issue commands.
 rep("L=S.u.filter(u=>u.s===0&&u.x>a-4&&u.x<c+4&&u.y>b-4&&u.y<f+8),war=L.filter(u=>!civ(u.k))","L=S.u.filter(u=>u.s===0&&!royalUnit(u)&&u.x>a-4&&u.x<c+4&&u.y>b-4&&u.y<f+8),war=L.filter(u=>!civ(u.k))")
 rep("function tap(sx,sy,dbl,right){","""// BHARAT_ORDER_TO_OBJECTIVE_V1
function orderGoal(o){
 if(!S.sc||S.test||S.prac||!o||o.s!==0)return false
 if(royalUnit(o))return true
 if(!(o.k==='city'||o.old))return false
 const g=objectiveTarget()
 return !!g&&Math.hypot(g.x-o.x,g.y-o.y)<12||S.u.some(u=>u.s===1&&gap(u,o)<170&&vis[tcell(u.x,u.y)]&&!hidden(u,0))
}
function tap(sx,sy,dbl,right){""")
 rep(" if(o&&o.s===0&&!right){\n"," if(o&&!right&&!sel.includes(o.i)&&mineU.some(u=>armed(u.k)&&!civ(u.k)&&!royalUnit(u))&&orderGoal(o)){let escort=mineU.filter(u=>!royalUnit(u));for(let u of escort)u.explore=0;send(escort,o.x,o.y+(o.q?46:14),'attack');view.ord=S.t;return toast('Moving to '+(o.old?'the royal village':o.q?o.name:U[o.k][0]))}\n if(o&&o.s===0&&!right){\n")
 rep("if(!(S.sc&&S.sc.map!==1&&!S.test&&S.tut==null))choose([o.i])","if(!(S.sc&&!S.test&&S.tut==null))choose([o.i])")
 rep("function page(title,body,k=''){dlg.dataset.k=k;","// BHARAT_CLOSE_RESUMES_V1\nfunction page(title,body,k=''){dlg.dataset.k=k||{'How to play':'help',Report:'report'}[title]||'';")
 rep("else if((k==='menu'||k==='renamen')&&S.won==null)","else if(['menu','renamen','help','report','gallery','start'].includes(k)&&S.won==null&&!S.sc?.complete&&!checkpointReview)")
 rep(".divinity #toast{bottom:calc(var(--b) + 62px)}",".divinity #toast{bottom:calc(var(--b) + 82px)}")
 p.write_text(s)

# A story landmark remains a movement destination even when a different objective is highlighted.
# This refinement can run against an already-generated V1 as well as a fresh patch build.
if 'BHARAT_ORDER_STORY_TARGETS_V2' not in s:
 a=" if(royalUnit(o))return true\n if(!(o.k==='city'||o.old))return false"
 b=""" if(royalUnit(o))return true
 // BHARAT_ORDER_STORY_TARGETS_V2
 if(expeditionHQ(o)||o.old&&S.sc.royalIntro||S.sc.map===1&&S.sc.villages?.includes(o.i))return true
 if(!(o.k==='city'||o.old))return false"""
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1);p.write_text(s)
