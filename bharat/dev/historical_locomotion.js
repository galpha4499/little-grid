// Ground-plane calibration from approved east-facing atlas frames. The
// horse/camel source "walk" is a trot; elephant is a real walking clip.
// Keep rounded, slightly longer cycles than raw hoof-travel estimates to
// avoid frantic cadence at the game's intentionally compressed unit scale.
const HIST_STRIDE={uhorse:14,qasim:14,ucamel:20,eleph:18,dahir:18,surya:8,parimal:8,wagon:24};
const HISTORICAL_MOTION_KEYS=new Set(['uhorse','ucamel','qasim','eleph','dahir','surya','parimal']);
const historicalMotion=new WeakMap(),historicalWagons=new WeakMap();
const HIST_PROJ=.574;
function historicalBearing(p,yaw){
 const step=TAU/16,nearest=Math.round(yaw/step)&15;
 if(p.bearing==null)return p.bearing=nearest;
 const d=yaw-p.bearing*step;
 if(Math.abs(Math.atan2(Math.sin(d),Math.cos(d)))>step*.60)p.bearing=nearest;
 return p.bearing
}
function historicalPose(cache,u,a,b,yaw,now){
 let p=cache.get(u);
 if(!p||now<p.time||now-p.time>.45){
  p={x:a,y:b,time:now,dt:0,moving:false,reset:true,line:yaw,members:[]};cache.set(u,p);return p
 }
 const dt=now-p.time;
 if(dt<=0){p.dt=0;return p}
 const d=Math.hypot(a-p.x,(b-p.y)/HIST_PROJ);
 p.time=now;p.dt=dt;p.x=a;p.y=b;
 p.reset=d>40||d>100*dt+5;
 p.moving=!p.reset&&d>.018;
 if(p.reset){p.line=yaw;p.members=[];p.bearing=null}
 // A group facing its enemy should turn in place, not orbit its centre.
 // Formation changes direction only as the group traverses actual ground.
 else if(p.moving)p.line=faceStep(p.line,yaw,dt*4);
 return p
}
function historicalMember(p,j,a,b,kind,yaw,seed,panic=false){
 let m=p.members[j],key=panic?'panic':kind,stride=panic?24:HIST_STRIDE[kind];
 if(!m||m.key!==key||p.reset){
  let phase=m?.phase??(seed+j*.382)%1;
  m={x:a,y:b,phase,key,moving:false,yaw,bearing:Math.round(yaw*16/TAU)&15};p.members[j]=m;
  return m
 }
 if(!p.dt)return m;
 const dx=a-m.x,dy=(b-m.y)/HIST_PROJ,d=Math.hypot(dx,dy);
 m.x=a;m.y=b;
 m.moving=d>.018&&d<=40&&d<=100*p.dt+5;
 // No reset-at-each-tick and no accumulated phantom travel on re-entry.
 if(m.moving)m.phase=(m.phase+d/stride)%1;
 // Allow the outside member to turn gently into a curved path, but the
 // commander and escort retain readable heading and distinct silhouettes.
 let desired=yaw;
 if(m.moving&&d>.05&&['uhorse','ucamel','qasim'].includes(kind)){
  const tangent=Math.atan2(dx,-dy),delta=tangent-yaw;
  desired=yaw+clamp(Math.atan2(Math.sin(delta),Math.cos(delta)),-.42,.42);
 }
 m.yaw=faceStep(m.yaw,desired,p.dt*7.5);historicalBearing(m,m.yaw);
 return m
}
function drawHistoricalMotion(u,a,b,yaw,now,since){
 const k=u.k,p=historicalPose(historicalMotion,u,a,b,yaw,now),seed=(u.i*.618034)%1;
 const group=['uhorse','ucamel','qasim'].includes(k);
 const L=group?mountedPositions(a,b,p.line):[{j:0,x:a,y:b}];
 for(const pos of L){
  const j=pos.j,kind=k==='qasim'&&j!==0?'uhorse':k,q=PAST[kind],panic=!!(u.panic>0&&q.r.panic);
  const m=historicalMember(p,j,pos.x,pos.y,kind,yaw,seed,panic),e=since-j*.07;
  let act='idle',n=q.r.idle[1],i=D(now*(VIPS.includes(kind)?.9:.7)+seed+j*.6)%n,bearing=m.bearing;
  if(panic){act='panic';n=q.r.panic[1];i=D(m.phase*n)%n}
  else if(q.r.attack&&e>=0&&e<(group?.75:.8)){act='attack';n=q.r.attack[1];i=D(e/(group?.75:.8)*n);bearing=historicalBearing(p,yaw)}
  else if(m.moving){act='walk';n=q.r.walk[1];i=D(m.phase*n)%n}
  pastFrame(x,kind,VIPS.includes(kind)?0:u.s,act,i,bearing,pos.x,pos.y);
  if(k==='qasim'&&j===1)qasimBanner(pos)
 }
}
function historicalWagonMotion(p,f){
 const now=S.t+(paused?0:.1*f),q=historicalPose(historicalWagons,p.a,p.x,p.y,p.yaw,now);
 const m=historicalMember(q,0,p.x,p.y,'wagon',q.line,(p.a.i*.618034)%1);
 return {act:m.moving?'walk':'idle',frame:m.moving?D(m.phase*ROYAL_WAGON.r.walk[1])%ROYAL_WAGON.r.walk[1]:0,bearing:m.bearing}
}
