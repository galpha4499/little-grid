// Foot squads use the existing five-member footprint and their own
// original walk/attack strips. Side-on planted-foot travel in those strips
// is approximately 32–40 source pixels over a full gait; at .65/2.5 world
// scaling, use conservative 10/8.5 cycles for shield-bearing/bow figures.
const HIST_FOOT_MOTION_KEYS=new Set(['sspear','sbow','uspear','ubow']);
const historicalFootMotion=new WeakMap();
function drawHistoricalFootMotion(u,a,b,yaw,now,since){
 const k=u.k,q=PAST[k],p=historicalPose(historicalFootMotion,u,a,b,yaw,now),seed=(u.i*.618034)%1;
 // Keep exact existing rank geometry. A target-facing change while the
 // group is stationary rotates the individuals, not their ground positions.
 for(const pos of squadPositions(u,a,b,p.line)){
  const j=pos.j,m=historicalMember(p,j,pos.x,pos.y,k,yaw,seed),e=since-j*.07;
  let act='idle',n=q.r.idle[1],i=D(now*.7+j*.6+u.i*.3)%n,bearing=m.bearing;
  // Preserve the original event, per-member attack stagger, timing and
  // complete attack strip. The new motion does not aim or fire any unit.
  if(e>=0&&e<.6&&q.r.attack){
   act='attack';n=q.r.attack[1];i=D(e/.6*n);bearing=historicalBearing(p,yaw)
  }else if(m.moving){
   act='walk';n=q.r.walk[1];i=D(m.phase*n)%n
  }
  pastFrame(x,k,u.s,act,i,bearing,pos.x,pos.y)
 }
}
