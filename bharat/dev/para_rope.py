"""Contextual campaign helicopter deployment; existing sprites, no new assets."""
from pathlib import Path
p=Path('bharat/index.html')
s=p.read_text()
if 'BHARAT_PARA_ROPE_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    rep('const DROPWAIT=60','''const DROPWAIT=60
// BHARAT_PARA_ROPE_V1: the existing aircraft is temporarily assigned to a deployment, never cloned.
const ROPE_NEAR=75 // modest map-unit selection radius, not a real-world distance
const ropeHelis=()=>S.sc?.map===1&&!S.sc.secured[0]?[]:S.u.filter(h=>h.s===0&&h.k==='heli'&&h.hp>0&&!h.rope&&!h.fly)
const ropeHeli=()=>ropeHelis()[0]||null
const dropBase=u=>u?.s===0&&u.hp>0&&!(u.dropT>S.t)&&!u.fly&&!u.boat
const ropeNear=u=>ropeHelis().some(h=>gap(h,u)<=ROPE_NEAR)
const dropReady=u=>dropBase(u)&&(u.k==='sf'||u.k==='para'&&ropeNear(u))
// Pick one aircraft covering the most selected groups, breaking ties by nearest average distance.
function ropePlan(L){
 let P=L.filter(u=>u.k==='para'&&dropBase(u)),best=null;
 for(let h of ropeHelis()){
  let groups=P.filter(u=>gap(h,u)<=ROPE_NEAR);
  if(!groups.length)continue;
  let d=groups.reduce((sum,u)=>sum+gap(h,u),0)/groups.length;
  if(!best||groups.length>best.P.length||groups.length===best.P.length&&d<best.d)best={h,P:groups,d}
 }return best
}
const dropUnits=L=>[...L.filter(u=>u.k==='sf'&&dropBase(u)),...(ropePlan(L)?.P||[])]
const dropGround=(x,y)=>Number.isFinite(x)&&Number.isFinite(y)&&x>0&&y>0&&x<W&&y<H&&seen[tcell(x,y)]&&at(x,y)!==1&&!!step(0,cell(x,y))
function ropeDrop(L,x,y){
 let plan=ropePlan(L);if(!plan||!dropGround(x,y))return 0;let {h,P}=plan
 let T=3+dist(h.x,h.y,x,y)/260;h.rope={x0:h.x,y0:h.y,x1:x,y1:y,t:0,T};give(h,null);h.explore=0;
 for(let [i,u] of P.entries()){
  let [a,b]=snap(0,x+(i%3-1)*16,y+D(i/3)*14);if(!dropGround(a,b))[a,b]=[x,y];
  u.fly={rope:h.i,x0:h.x,y0:h.y,x1:a,y1:b,safeX:u.x,safeY:u.y,t:0,T};give(u,null);u.fortified=0;u.explore=0
 }
 say(0,'Paras deploying by helicopter',x,y);return P.length
}
function ropeTravel(f){return min(1,f.t/max(.1,f.T-1.5))}
function ropeThink(u,dt){
 let f=u.rope;f.t+=dt;let q=ropeTravel(f);u.x=f.x0+(f.x1-f.x0)*q;u.y=f.y0+(f.y1-f.y0)*q;turn(u,f.x1-f.x0,f.y1-f.y0);u.mv=q<1?1:0;
 if(f.t>=f.T){delete u.rope;u.mv=0}return
}
function ropePassenger(u,dt){
 let f=u.fly,h=byId.get(f.rope);if(!h||h.hp<=0){u.x=u.px=f.safeX;u.y=u.py=f.safeY;u.fly=null;u.dropT=S.t+DROPWAIT;u.mv=0;return}
 f.t+=dt;let q=ropeTravel(f);u.x=f.x0+(f.x1-f.x0)*q;u.y=f.y0+(f.y1-f.y0)*q;u.mv=0;
 if(f.t>=f.T){u.fly=null;u.dropT=S.t+DROPWAIT;u.still=0}
}''')
    rep('function airdrop(L,x,y){let n=0;', 'function airdrop(L,x,y){let ropes=ropeDrop(L,x,y),n=0;')
    rep("if(n)say(0,'Special forces are in the air',x,y);return n}", "if(n)say(0,'Special forces are in the air',x,y);return n+ropes}")
    # Old SF plane path independent of the campaign rope grouping.
    rep("function think(u,dt){\n", "function think(u,dt){\n if(u.rope)return ropeThink(u,dt);if(u.fly?.rope)return ropePassenger(u,dt);\n")
    rep("if(u.at||u.fly||u.k==='merchant'", "if(u.at||u.fly||u.rope||u.k==='merchant'")
    rep('function drawDrop(u,f){\n', '''function drawRopeHeli(u,f){
 let F=u.rope,a=u.px+(u.x-u.px)*f,b=u.py+(u.y-u.py)*f,q=min(1,(F.t+.1*f)/max(.1,F.T-1.5)),p=clamp((F.t+.1*f-(F.T-1.5))/1.5,0,1),lift=39;
 let yaw=vehicleAngle(u,f),bearing=Math.round(yaw*16/TAU)&15,v=VSIZE.heli;
 if(q>=1){for(let side of [-1,1]){let o=side*5;stroke([[a+o,b-lift+2],[a+o,b+3]],'#242b27',1.05);stroke([[a+o+.4,b-lift+2],[a+o+.4,b+3]],'#d8cbbb',.45);infantryFrame(x,u.s,bearing,0,a+o,b-lift+8+p*(lift-8),ART.armoured,SOLDIER)}}
 disc(a,b+2,18,7,'#171a15',.23);sprite('heli',u.s,u.h||0,a,b-lift,x,bearing,v);x.save();x.translate(a,b-lift);x.scale(v,v);rotor(0,0,bearing*TAU/16,u.i);x.restore()
}
function drawDrop(u,f){
 if(u.fly.rope)return;
''')
    rep('if(u.fly)return drawDrop(u,f)','if(u.rope)return drawRopeHeli(u,f);if(u.fly)return drawDrop(u,f)')
    rep("else if(mode?.m==='drop')h=headline('sf','Airdrop',mode.x?mode.ids.length+' special forces will drop here':'Tap any ground you have seen',null,", "else if(mode?.m==='drop')h=headline(mode.rope?'heli':'sf',mode.rope?'Helicopter deployment':'Airdrop',mode.x?mode.ids.length+' special forces will drop here':'Tap any ground you have seen',null,")
    a="if(L.some(u=>u.k==='sf')){let rd=L.filter(u=>u.k==='sf'&&!(u.dropT>S.t)&&!u.fly).length,wait=L.filter(u=>u.k==='sf'&&u.dropT>S.t).map(u=>u.dropT-S.t);a+=btn('drop','Airdrop'+(!rd&&wait.length?' '+Math.ceil(min(...wait))+'s':''),'sf',{n:rd||null,off:!rd})}"
    b="if(L.some(u=>u.k==='sf'||u.k==='para'&&ropeNear(u))){let rd=dropUnits(L).length,wait=L.filter(u=>elite(u)&&u.dropT>S.t).map(u=>u.dropT-S.t),name=L.some(u=>u.k==='para')?'Helicopter deploy':'Airdrop';a+=btn('drop',name+(!rd&&wait.length?' '+Math.ceil(min(...wait))+'s':''),name==='Helicopter deploy'?'heli':'sf',{n:rd||null,off:!rd})}"
    rep(a,b)
    rep("if(!seen[tcell(wx,wy)]||!step(0,cell(wx,wy)))return toast('Choose open ground you have seen');mode.x=wx", "if(!dropGround(wx,wy))return toast('Choose open ground you have seen');mode.x=wx")
    rep("let L=units().filter(u=>u.k==='sf'&&!(u.dropT>S.t)&&!u.fly);if(!L.length)return toast('No special forces are ready to drop');mode={m:'drop',ids:L.map(u=>u.i),x:0,y:0}", "let L=dropUnits(units());if(!L.length)return toast('No special forces are ready to drop');mode={m:'drop',rope:L.some(u=>u.k==='para'),ids:L.map(u=>u.i),x:0,y:0}")
    rep("'>Drop here</button>'","'>'+(mode.rope?'Deploy here':'Drop here')+'</button>'")
    p.write_text(s)
