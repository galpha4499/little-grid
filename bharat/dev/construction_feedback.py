"""v48 construction: preview exactly what can be built and guard stale confirms.

No new economy/build rules. Existing partial wall placement, role restrictions,
map, and order logic retained; resolve eligible builders before any demolition.
"""
MARK='// BHARAT_CONSTRUCTION_FEEDBACK_V1'

def apply_construction_feedback(s):
    if MARK in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:180],s.count(a))
        s=s.replace(a,b,1)
    rep('function buildWall(L,crew){', '''// BHARAT_CONSTRUCTION_FEEDBACK_V1
function placementCrew(p){
 const size=p.k==='wall'||WONDERS[p.k]||p.k==='city'||p.k==='fort'?3:p.k==='farm'?1:2;
 const usable=u=>u?.s===0&&u.hp>0&&u.k==='citizen'&&workerCan(u,p);
 const selected=(p.crew||[]).map(i=>byId.get(i)).filter(usable);
 return selected.length?selected:crewFor(0,p,size).filter(usable)
}
function crewProblem(p){
 if(placementCrew(p).length)return '';
 if(S.sc?.map===1&&!['farm','camp'].includes(p.k)){if(!S.sc.secured[0])return 'Secure the first village to release engineers';if(arrivalWorksPending())return 'Finish the village rebuilding dialogue'};
 return campaignActive()&& !['farm','camp','mine'].includes(p.k)?'No available expedition engineers nearby':'No available worker groups nearby'
}
function placementProblem(p){return place(0,p.k,p.x,p.y)||why(0,'b',p.k)||crewProblem(p)}
function wallPreview(){
 const points=wallPts(),legal=points.filter(p=>p[2]).length,c=cost(0,'b','wall'),funded=min(legal,...Object.keys(c).filter(r=>c[r]>0).map(r=>Math.floor(N(0).res[r]/c[r])));
 const issue=why(0,'b','wall')||crewProblem(mode)||(!legal?'No room for a wall there':'');
 let left=issue?0:funded;
 return {legal,n:left,issue,c,points:points.map(([a,b,ok])=>[a,b,!!(ok&&left-->0)])}
}
function wallPlacementNote(){
 if(!mode.a)return placementProblem(mode)||'Tap where it starts, inside your border';
 const p=wallPreview();
 if(p.issue)return p.issue;
 const bill=Object.keys(p.c).map(r=>p.c[r]*p.n+' '+r).join(' + ');
 return (p.n<p.legal?p.n+' of '+p.legal+' affordable':p.n+' pieces')+' · '+bill+' · Tap to adjust end'
}
function buildWall(L,crew){''')
    rep("let G=wallPts().map(([a,b,ok])=>", "let G=(mode.a?wallPreview().points:wallPts()).map(([a,b,ok])=>")
    rep("14,place(0,'wall',mode.x,mode.y)?'#ff6a4a':'#a8ff7a'", "14,placementProblem(mode)?'#ff6a4a':'#a8ff7a'")
    rep("else if(mode?.m==='build'&&mode.k==='gate'){let bad=place(0,'gate',mode.x,mode.y);drawWall", "else if(mode?.m==='build'&&mode.k==='gate'){let bad=placementProblem(mode);drawWall")
    rep("else if(mode?.m==='build'){let bad=place(0,mode.k,mode.x,mode.y);x.globalAlpha", "else if(mode?.m==='build'){let bad=placementProblem(mode);x.globalAlpha")
    a=s.index(" if(mode?.m==='build'&&mode.k==='wall'){let L=wallPts().filter")
    b=s.index("\n else if(mode?.m==='strike')",a)
    s=s[:a]+''' if(mode?.m==='build'&&mode.k==='wall'){h=headline('wall','Wall',wallPlacementNote());a=''}
 else if(mode?.m==='build'){let bad=placementProblem(mode),lose=bad||WALLS.includes(mode.k)?0:homesIn(mode.k,mode.x,mode.y);h=headline(periodPreview(mode.k,mode.x,mode.y)&&mode.k!=='city'?'period-'+mode.k:mode.k,compactInfraLabel(mode.k),bad||(lose?'Clears '+lose+(lose>1?' homes':' home'):'Tap another site · '+(campaignActive()&&mode.k==='gate'?'Replaces the indicated stretch of wall.':campaignBuildingNote(mode.k))));a=''}'''+s[b:]
    rep("let L=wallPts().filter(p=>p[2]).length,bad=mode.a?!L:!!place(0,'wall',mode.x,mode.y);c='<button data-a=nope>Cancel</button><button class=go data-a=yes'+(bad?' disabled':'')+'>'+(mode.a?'Build wall':'Start here')",
        "let p=mode.a?wallPreview():null,bad=p?!p.n:!!placementProblem(mode);c='<button data-a=nope>Cancel</button><button class=go data-a=yes'+(bad?' disabled':'')+'>'+(p?p.n?'Build '+p.n+' pieces':'Build wall':'Start here')")
    rep("let bad=place(0,mode.k,mode.x,mode.y)||why(0,'b',mode.k);c='<button data-a=nope>Cancel", "let bad=placementProblem(mode);c='<button data-a=nope>Cancel")
    a=s.index(" else if(v==='yes'){if(mode.m==='build'&&mode.k==='wall')")
    b=s.index("\n  else if(mode.m==='drop')",a)
    s=s[:a]+''' else if(v==='yes'){if(!mode)return;if(mode.m==='build'&&mode.k==='wall'){if(!mode.a){let w=placementProblem(mode);if(w)return toast(w);mode.a=[mode.x,mode.y];toast('Now tap where the wall ends');return ui(true)}
   let p=wallPreview();if(p.issue||!p.n)return toast(p.issue||'No affordable wall pieces');let crew=placementCrew(mode),n=buildWall(p.points.filter(p=>p[2]),crew);if(n){view.ord=S.t;choose([]);if(n<p.legal)toast('Built '+n+' of '+p.legal+' wall pieces · resources limited')}else toast(why(0,'b','wall')||'No room for a wall there')}
  else if(mode.m==='build'&&mode.k==='gate'){let w=placementProblem(mode);if(w)return toast(w);let crew=placementCrew(mode);
   // Construct first: only a successful gate can replace existing walls.
   let old=S.b.filter(b=>b.s===0&&b.k==='wall'&&abs(b.x-mode.x)<17&&abs(b.y-mode.y)<10);
   if(construct(0,'gate',mode.x,mode.y,crew)){for(let b of old)byId.delete(b.i);S.b=S.b.filter(b=>!old.includes(b));block();view.ord=S.t;choose([])}else toast('Choose an available worker')}
  else if(mode.m==='build'){let w=placementProblem(mode);if(w)return toast(w);let crew=placementCrew(mode),kk=mode.k;if(construct(0,kk,mode.x,mode.y,crew)){view.ord=S.t;choose([])}else toast(why(0,'b',kk)||place(0,kk,mode.x,mode.y)||'Choose an available worker')}'''+s[b:]
    return s
