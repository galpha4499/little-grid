"""Campaign helicopter landing/boarding: preserve existing rope flight and saves."""
def apply_heli_pickup_cinema(s):
    if 'BHARAT_HELI_PICKUP_CINEMA_V1' in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)
    rep("let groups=P.filter(u=>gap(h,u)<=ROPE_NEAR);","let nearby=P.filter(u=>gap(h,u)<=ROPE_NEAR),groups=nearby.slice(0,4);")
    rep("best={h,P:groups,d}","best={h,P:groups,d,extra:nearby.length-groups.length}")
    rep("return {P:plan.P,h:plan.h,reason:''};","return {P:plan.P,h:plan.h,extra:plan.extra||0,reason:''};")
    rep("ids:r.P.map(u=>u.i),x:null,y:null};fold(false);ui(true);","ids:r.P.map(u=>u.i),extra:r.extra||0,x:null,y:null};fold(false);ui(true);")
    rep("!m.x?'Tap open ground you have seen':","!m.x?'Tap open ground you have seen'+(m.extra?' · 4 aboard, '+m.extra+' stay on ground':''):")
    rep('function ropeDrop(L,x,y){','''// BHARAT_HELI_PICKUP_CINEMA_V1 — land only where the original assigned
// passengers can approach across a clear, dry route. Legacy deploys from
// unreachable terrain retain their existing air pickup rather than walk through obstacles.
const PICKUP_TIME=2.1,PICKUP_SETTLE=.4,PICKUP_LIFT=.4;
function pickupDuration(h,P){
 return campaignActive()&&!S.prac&&!h.tg&&!h.post&&rideDry(h.x,h.y)&&P.every(p=>!p.tg&&!p.post&&rideDry(p.x,p.y)&&clearLine(0,p.x,p.y,h.x,h.y,true))?PICKUP_TIME:0
}
function pickupProgress(f){return clamp((f.t+PICKUP_TIME-PICKUP_SETTLE)/(PICKUP_TIME-PICKUP_SETTLE-PICKUP_LIFT),0,1)}
function ropeDrop(L,x,y){''')
    rep('let T=3+dist(h.x,h.y,x,y)/260;h.rope={x0:h.x,y0:h.y,x1:x,y1:y,t:0,T};','let T=3+dist(h.x,h.y,x,y)/260,pickup=pickupDuration(h,P);h.rope={x0:h.x,y0:h.y,x1:x,y1:y,t:-pickup,T,...(pickup?{pickup}:null)};')
    rep('safeX:u.x,safeY:u.y,t:0,T};','safeX:u.x,safeY:u.y,t:-pickup,T,...(pickup?{pickup}:null)};')
    rep('function ropeTravel(f){return min(1,f.t/max(.1,f.T-1.5))}','function ropeTravel(f){return clamp(f.t/max(.1,f.T-1.5),0,1)}')
    rep('f.t+=dt;let q=ropeTravel(f);u.x=f.x0+(f.x1-f.x0)*q;u.y=f.y0+(f.y1-f.y0)*q;turn(u,f.x1-f.x0,f.y1-f.y0);u.mv=q<1?1:0;',
        'f.t+=dt;if(f.pickup&&f.t<0){u.mv=0;return}let q=ropeTravel(f);u.x=f.x0+(f.x1-f.x0)*q;u.y=f.y0+(f.y1-f.y0)*q;turn(u,f.x1-f.x0,f.y1-f.y0);u.mv=q<1?1:0;')
    rep('f.t+=dt;let q=ropeTravel(f);u.x=f.x0+(f.x1-f.x0)*q;u.y=f.y0+(f.y1-f.y0)*q;u.mv=0;',
        '''f.t+=dt;
 if(f.pickup&&f.t<0){
  const q=pickupProgress(f),a=f.safeX+(f.x0-f.safeX)*q,b=f.safeY+(f.y0-f.safeY)*q;
  // A new obstacle during pickup must not cause a walk through a wall.
  if(!rideDry(a,b)||!clearLine(0,u.x,u.y,a,b,true)){u.fly=null;u.mv=0;u.dropT=S.t+DROPWAIT;restoreLandUnit(u);return}
  turn(u,a-u.x,b-u.y);u.mv=dist(u.x,u.y,a,b)>.01?1:0;u.x=a;u.y=b;return
 }
 let q=ropeTravel(f);u.x=f.x0+(f.x1-f.x0)*q;u.y=f.y0+(f.y1-f.y0)*q;u.mv=0;''')
    rep('lift=39;\n let yaw=vehicleAngle(u,f),bearing=', '''lift=39;
 if(F.pickup&&F.t<0){
  const phase=clamp((F.t+.1*f+F.pickup),0,F.pickup);
  lift=39*max(0,1-phase/PICKUP_SETTLE,(phase-F.pickup+PICKUP_LIFT)/PICKUP_LIFT);
 }
 let yaw=vehicleAngle(u,f),bearing=''')
    rep(' if(u.fly.rope)return;\n let F=u.fly,',''' if(u.fly.rope){
  const F=u.fly;
  if(F.pickup&&F.t<-PICKUP_LIFT){
   const a=u.px+(u.x-u.px)*f,b=u.py+(u.y-u.py)*f;
   drawPeople(u,a,b,f,false);
  }
  return;
 }
 let F=u.fly,''')
    rep("choose(deployed);toast(n+' Para group'+(n===1?'':'s')+' deploying · selected for landing');",
        """choose(deployed);const craft=byId.get(r.h?.i||mode?.craft)||S.u.find(h=>h.rope?.pickup&&deployed.some(i=>byId.get(i)?.fly?.rope===h.i));
    if(craft?.rope?.pickup&&cineMotion())cineGo({x:craft.x,y:craft.y+14,z:min(2.15,max(1.45,z))});
    toast(n+' Para group'+(n===1?'':'s')+(craft?.rope?.pickup?' boarding · selected for deployment':' deploying · selected for landing'));""")
    return s
