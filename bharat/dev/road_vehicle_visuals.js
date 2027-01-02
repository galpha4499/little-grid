// Expedition ground vehicles only: keep the existing 16-bearing motor
// atlas, scale and steering. The little dust puffs are sampled along
// actual rendered travel, so they remain on the ground during a turn
// and settle naturally after a stop rather than rotating with the body.
const ROAD_VISUAL_KEYS=new Set(['scout','truck','general']);
const roadVisualPoses=new WeakMap(),ROAD_DUST_LIFE=.72,ROAD_DUST_CAP=6;
function campaignRoadVisual(u,k){
 return !!S?.sc&&!S.test&&u.s===0&&!u.boat&&ROAD_VISUAL_KEYS.has(k)
}
function roadBearing(p,yaw){
 const step=TAU/16,nearest=Math.round(yaw/step)&15;
 if(p.bearing==null)return p.bearing=nearest;
 const delta=yaw-p.bearing*step;
 if(Math.abs(Math.atan2(Math.sin(delta),Math.cos(delta)))>step*.60)p.bearing=nearest;
 return p.bearing
}
// Timber crossings are walkable land in the navigation grid. Test the
// actual rear contact only when emitting a sample, not every frame.
// Deck x ±24, y 751..848; include the largest stamp and outward drift.
function roadDustGround(a,b){
 if(at(a,b)!==0)return false;
 return b<741||b>859||(Math.abs(a-188)>34&&Math.abs(a-528)>34&&Math.abs(a-858)>34)
}
function roadVehiclePose(u,a,b,yaw,now){
 let p=roadVisualPoses.get(u);
 if(!p||now<p.time||now-p.time>.42){
  p={x:a,y:b,time:now,bearing:Math.round(yaw*16/TAU)&15,carry:0,ordinal:0,points:[]};
  roadVisualPoses.set(u,p);return p
 }
 const dt=now-p.time;
 if(dt<=0)return p;
 const dx=a-p.x,dy=(b-p.y)/.574,d=Math.hypot(dx,dy);
 if(d>40||d>dt*100+4){
  p.points.length=0;p.carry=0;p.bearing=Math.round(yaw*16/TAU)&15;
 }else{
  roadBearing(p,yaw);
  if(d>.025&&at(a,b)!==1){
   const spacing=u.k==='scout'?6.5:7.5,tx=dx/d,ty=dy/d,scale=VSIZE[u.k]||1,rear=(u.k==='truck'?13:11)*scale;
   // Interpolate each fixed sample back along the actual segment, never
   // derive the trail from the current steering angle or the move flag.
   for(let q=spacing-p.carry;q<=d;q+=spacing){
    const f=q/d,n=p.ordinal++,side=n%2?1:-1;
    const sx=p.x+dx*f-tx*rear+ty*side*1.4;
    const sy=p.y+dy*.574*f-ty*.574*rear-tx*.574*side*1.4+3;
    if(roadDustGround(sx,sy)){
     p.points.push({x:sx,y:sy,time:p.time+dt*f,side,n});
     if(p.points.length>ROAD_DUST_CAP)p.points.shift()
    }
   }
   p.carry=(p.carry+d)%spacing
  }else if(at(a,b)===1)p.carry=0
 }
 p.x=a;p.y=b;p.time=now;
 while(p.points.length&&now-p.points[0].time>=ROAD_DUST_LIFE)p.points.shift();
 return p
}
function drawRoadTrail(p,now){
 for(const q of p.points){
  const age=(now-q.time)/ROAD_DUST_LIFE;
  if(age<0||age>=1||at(q.x,q.y)===1||!(S.reveal||vis[tcell(q.x,q.y)]))continue;
  // Same native dust stamp and colour, restrained density. Tiny outward
  // drift is deterministic and follows no gameplay RNG.
  const fade=Math.pow(1-age,1.35),r=3.5+5.5*age;
  puff(q.x+q.side*age*.7,q.y-age*1.05,r,'#cdb88a',.36*fade)
 }
}
