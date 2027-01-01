"""Small display-only refinements learned from Singularity's previous passes."""
from pathlib import Path
import re
root=Path('bharat');p=root/'index.html';s=p.read_text()
if 'BHARAT_REFINEMENT_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)
    rep('function drawTraditionalWork(b){','''// BHARAT_REFINEMENT_V1
function periodPreview(k,a,b){let c=home(0,a,b);return ART.pastTown&&(k==='city'||['farm','camp','store'].includes(k)&&c&&!expeditionHQ(c))}
function pastTownSilhouette(g,a,b,f=.95){for(let [i,dx,dy,k] of [[2,6,-19,1.55],[0,-43,-13,1.22],[1,45,-4,1.24],[3,-26,20,1.35],[4,26,22,1.06]])pastPiece(i,a+dx*f,b+dy*f,k*f,g)}
function drawTraditionalWork(b){''')
    rep("if(mode.k==='city')x.drawImage(ART.cities,age(N(0))*170*CX,3*CX,170*CX,125*CX,mode.x-76,mode.y-65,136,100);else house(mode.k,0,mode.x,mode.y)","if(mode.k==='city'&&ART.pastTown)pastTownSilhouette(x,mode.x,mode.y,1);else if(periodPreview(mode.k,mode.x,mode.y))x.drawImage(traditionalPicture(mode.k),mode.x-47,mode.y-41,94,82);else if(mode.k==='city')x.drawImage(ART.cities,age(N(0))*170*CX,3*CX,170*CX,125*CX,mode.x-76,mode.y-65,136,100);else house(mode.k,0,mode.x,mode.y)")
    rep("if(k==='city'&&s)g.drawImage(ART.cities,(340+96)*CX,(130+28)*CX,70*CX,74*CX,0,-1,36,38);else if(k==='jet'", """if(k.startsWith('period-')&&['farm','camp','store'].includes(k.slice(7))&&ART.pastTown&&ART.build)g.drawImage(traditionalPicture(k.slice(7)),1,3,34,30);
  else if(k==='period-fort'&&ART.pastTown){pastPiece(2,18,26,.64,g);pastPiece(5,20,17,.46,g)}
  else if(k==='city'&&!s&&ART.pastTown)pastPiece(2,18,25,.7,g);
  else if(k==='city'&&s){for(let [a,b] of [[9,24],[23,26],[18,16]]){g.fillStyle='#a99b7c';g.beginPath();g.moveTo(a-8,b);g.lineTo(a,b-12);g.lineTo(a+8,b);g.fill();g.fillStyle='#71563d';g.beginPath();g.moveTo(a,b-12);g.lineTo(a+8,b);g.lineTo(a+2,b);g.fill()}}
  else if(k==='village1'||k==='village2'){if(PAST[k]?.i)pastFrame(g,k,0,'idle',0,5,18,28,1);else sprite('citizen',0,3,18,23,g)}
  else if(k==='jet'""")
    rep("h=headline(b.k==='pad'?'pad':face(b),b.k==='city'?b.name:nameB(b)","h=headline(b.old?'period-fort':expeditionHQ(b)?'fort':traditionalWork(b)?'period-'+b.k:b.k==='pad'?'pad':face(b),b.k==='city'?b.name:b.old?'Old royal fort':nameB(b)")
    rep("h=headline(mode.k,B[mode.k][0],bad||","h=headline(periodPreview(mode.k,mode.x,mode.y)&&mode.k!=='city'?'period-'+mode.k:mode.k,B[mode.k][0],bad||")
    rep("if(b.done>=1&&!(b.as)){a=queueHtml(b)","if(b.done>=1&&!(b.as)&&!b.old){a=queueHtml(b)")
    rep("built(s,'fort').find(b=>!b.as)","built(s,'fort').find(b=>!b.as&&!b.old)")
    rep("expeditionHQ(b)?'Engineers':'Sindhi villagers','citizen'","expeditionHQ(b)?'Engineers':'Sindhi villagers',expeditionHQ(b)?'citizen':'village1'")
    rep("h=headline(k,L.length===1&&L[0].leader?L[0].leader:","h=headline(L.every(u=>u.villager)?'village1':k,L.every(u=>u.villager)?(L.length>1?L.length+' × ':'')+'Sindhi villagers':L.length===1&&L[0].leader?L[0].leader:")
    rep("pave(p,5,age(N(s)))","pave(p,5,S.sc?.map===1&&!S.sc.secured.every(Boolean)?0:age(N(s)))")
    rep("if(u.k==='troops'||u.k==='citizen'||u.k==='atgm'||u.k==='sf'||u.k==='para'){let e=ease_(u,a,b)","if(old||u.k==='troops'||u.k==='citizen'||u.k==='atgm'||u.k==='sf'||u.k==='para'){let e=ease_(u,a,b)")
    rep("yaw=human||old?h*TAU/8:vehicleAngle(u,f)","yaw=old?(eased.get(u)?.yaw??vehicleAngle(u,f)):human?h*TAU/8:vehicleAngle(u,f)")
    rep("const k=u.k,q=PAST[k],yaw=vehicleAngle(u,f)","const k=u.k,q=PAST[k],yaw=eased.get(u)?.yaw??vehicleAngle(u,f)")
    rep("function drawMini(){",'''function objectiveTarget(){if(!started||!S.sc||S.test||S.prac||S.tut!=null||S.won!=null||S.sc.complete||dlg.open||mode||powerGod>=0||boxMode||drag?.box)return null;const g=goal();if(!g)return null;const a=g.action?.();const o=a?(a.startsWith('see:')?byId.get(+a.slice(4)):null):g.at?.();if(!o||!Number.isFinite(o.x)||!Number.isFinite(o.y)||!inRegion(o.x,o.y))return null;const v=vis[tcell(o.x,o.y)];if(o.s!==0&&!S.reveal&&!v&&!(o.q&&o.sn&&seen[tcell(o.x,o.y)]))return null;return o}
function drawMini(){''')
    rep(' skylight()\n paintGod()',""" const obj=objectiveTarget();if(obj&&onscreen(obj.x,obj.y,20)&&!sel.includes(obj.i)){let r=clamp((obj.q?34:18)*z,15,30)/z;ring(obj.x,obj.y+2,r,'#1e2018',3.6/z,.52);ring(obj.x,obj.y+2,r,'#c8ad70',1.5/z,.92)}
 skylight()
 paintGod()""")
    rep(" if(N(0).sat>0){let w=watch(0);g.fillStyle",""" const obj=objectiveTarget();if(obj){let [a,b,c,d]=region(),mx=(obj.x-a)*192/(c-a),my=(obj.y-b)*220/(d-b);g.save();g.strokeStyle='#262719';g.lineWidth=5;g.beginPath();g.arc(mx,my,9,0,TAU);g.stroke();g.strokeStyle='#d2b77a';g.lineWidth=2.8;g.beginPath();g.arc(mx,my,9,0,TAU);g.stroke();g.restore()}
 if(N(0).sat>0){let w=watch(0);g.fillStyle""")
    # Reuse Singularity PR #88's display-only lorry spacing, retaining all historical security gates.
    rep("L=served(s).filter(q=>q[0]===a&&lorryAllowed(q[1])).map(q=>q[1]);if(!L.length)continue","L=served(s).filter(q=>q[0]===a&&lorryAllowed(q[1])).map(q=>q[1]);if(!L.length||lorries.filter(l=>l.a===a.i).length>=2)continue")
    rep("let q=tripFor(a,b);if(q&&q.len>30)lorries.push","let q=tripFor(a,b);if(q&&q.len>30&&!lorries.some(l=>l.x!=null&&Math.hypot(l.x-q.p[0],l.y-q.p[1])<GAPL*1.2))lorries.push")
    rep(" // Out with a load, a short stop, then home again.\n lorries=lorries.filter"," // Reuse the tested visual-only spacing from Singularity.\n let dt=min(.2,max(0,t-(traffic.t??t)));traffic.t=t\n lorries=lorries.filter")
    rep("let out=lorries.map(l=>rolling(l.q,t-l.t0,l.v,l.s,l.k))","let cars=[];for(let l of lorries)cars.push({who:l,key:'l'+l.a+'>'+l.b+'@'+l.t0.toFixed(3),go:()=>rolling(l.q,t-l.t0,l.v,l.s,l.k),stay:()=>rolling(l.q,t-l.t0-dt,l.v,l.s,l.k),hold:()=>{l.t0+=dt}})")
    rep("let was=c.e;if(on||c.e>.1)c.e+=min(.2,max(0,t-c.t));c.t=t;if(c.e>=T)c.e=0\n  out.push(rolling(l,c.e,v,q.s,HAUL[a.k]))}","let was=c.e,step_=0;if(on||c.e>.1)step_=min(.2,max(0,t-c.t));c.e+=step_;c.t=t;if(c.e>=T)c.e=0\n  cars.push({who:c,key:'c'+q.a+'>'+q.b,go:()=>rolling(l,c.e,v,q.s,HAUL[a.k]),stay:()=>rolling(l,was,v,q.s,HAUL[a.k]),hold:()=>{c.e=was}})}\n let out=queueLorries(cars)")
    rep("const HAUL={farm:0,camp:1,chip:3,server:3},carts=new WeakMap()", """const GAPL=19*LORRY,LANE=5*LORRY,ROOM=12*LORRY,LEN=8.5*LORRY,WID=4*LORRY,BAYR=16*LORRY
function queueLorries(cars){
 for(let c of cars){c.o=c.go();c.p=c.stay();let dx=c.o.x-c.p.x,dy=c.o.y-c.p.y,m=Math.hypot(dx,dy);c.mv=m>.01;c.h=[Math.sin(c.o.yaw),-Math.cos(c.o.yaw)/1.34];let n=Math.hypot(...c.h)||1;c.h=[c.h[0]/n,c.h[1]/n]}
 let ahead=(a,b)=>{let dx=b.p.x-a.o.x,dy=b.p.y-a.o.y,f=dx*a.h[0]+dy*a.h[1],side=Math.abs(dx*a.h[1]-dy*a.h[0]);if(f<=0)return 0;let same=a.h[0]*b.h[0]+a.h[1]*b.h[1];if(same<=-.5)return 0;return f<=GAPL&&side<=LANE||Math.hypot(dx,dy)<ROOM}
 for(let a of cars){a.wait=0;if(!a.mv)continue;for(let b of cars)if(b!==a&&ahead(a,b)){if(a.mv&&b.mv&&ahead(b,a)&&a.key<b.key)continue;a.wait=1;break}}
 for(let a of cars){let w=a.who;a.held=0;if(a.wait&&(w.held||0)<5){w.held=(w.held||0)+min(.2,max(0,t-(w.heldAt??t)));a.hold();a.held=1;a.o=a.p}else if(!a.wait)w.held=0;w.heldAt=t}
 let G=[0,1].flatMap(s=>built(s,'store').filter(b=>b.done>=1&&lorryAllowed(b)).map(b=>[b.x,b.y,...gate_(b)])),near=o=>G.some(g=>Math.hypot(o.x-g[0],o.y-g[1])<70),bay=o=>G.findIndex(g=>Math.hypot(o.x-g[2],o.y-g[3])<BAYR)
 let body=(o,h)=>({x:o.x,y:o.y-3,h}),hits=(A,B)=>{for(let [ax,ay] of [A.h,[-A.h[1],A.h[0]],B.h,[-B.h[1],B.h[0]]]){let d=Math.abs((B.x-A.x)*ax+(B.y-A.y)*ay),r=q=>LEN*Math.abs(q.h[0]*ax+q.h[1]*ay)+WID*Math.abs(-q.h[1]*ax+q.h[0]*ay);if(d>=r(A)+r(B))return 0}return 1}
 let placed=[],shown=[],clash=(c,o)=>{let B=body(o,c.h),n=near(o),k=bay(o);return placed.some(p=>(k>=0&&p.bay===k)||(n||p.near||c.h[0]*p.h[0]+c.h[1]*p.h[1]>-.5)&&hits(B,p.B))}
 for(let c of cars.slice().sort((p,q)=>(p.mv-q.mv)||(p.key<q.key?-1:1))){
  let o=c.o;if(clash(c,o)){if(c.mv&&!c.held){c.hold();c.held=1;o=c.o=c.p}if(clash(c,o)){let w=c.who;w.x=o.x;w.y=o.y;w.hid=(w.hid||0)+min(.2,max(0,t-(w.hidAt??t)));w.hidAt=t;if(w.hid>6){w.hid=0;if(w.q)w.t0=-1e9;else w.e=0}continue}}
  placed.push({B:body(o,c.h),h:c.h,near:near(o),bay:bay(o)});c.who.x=o.x;c.who.y=o.y;c.who.hid=0;c.who.hidAt=t;shown.push(o)}
 return shown
}
const HAUL={farm:0,camp:1,chip:3,server:3},carts=new WeakMap()""")
    rep("x:a-dy/m*2.2,y:b+dx/m*2.2,yaw:","x:a-dy/m*3.4,y:b+dx/m*3.4,yaw:")
    p.write_text(s)
sw=root/'sw.js';t=sw.read_text();t=re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'26'",t,count=1);sw.write_text(t)
