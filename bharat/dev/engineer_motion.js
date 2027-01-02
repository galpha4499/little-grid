// Expedition engineer animation: preserve the original model atlas and
// group offsets. render_people.py planted-foot reach=3.45, model scale=1.16;
// one complete alternating gait traverses four reaches in model space.
const engineerPoses=new WeakMap();
const ENGINEER_CYCLE=4*3.45*1.16;
function engineerGait(u,a,b,now,k){
 let p=engineerPoses.get(u);
 if(!p||now<p.time||now-p.time>.4){
  p={x:a,y:b,time:now,phase:(u.i*.618034)%1,moving:false};engineerPoses.set(u,p);return p
 }
 const dt=now-p.time;
 if(dt<=0)return p;
 const d=Math.hypot(a-p.x,(b-p.y)/.574);
 p.x=a;p.y=b;p.time=now;
 // Do not march while idle, paused, off-screen, or after a teleport.
 p.moving=d>.018&&d<40&&d<=dt*95+3;
 if(p.moving)p.phase=(p.phase+d/(ENGINEER_CYCLE*k))%1;
 return p
}
function engineerWalkRow(p,n,compact){
 const cycle=(p.phase+n*.173)%1;
 return 4+Math.floor(cycle*(compact?8:16))
}
function engineerWorkPhase(now,job,seed,n){
 // Preserve the approved tool action's tempo. Different bodies no longer
 // swing, hammer or turn a wheel in perfect lockstep.
 const rate=[1.05,.91,.77,1.34,.78][job];
 return Math.floor(((now*rate+seed+n*.173)%1)*10)
}
function engineerFacing(p){
 const step=TAU/16,nearest=Math.round(p.yaw/step)&15;
 if(p.engineerBearing==null)return p.engineerBearing=nearest;
 const d=p.yaw-p.engineerBearing*step;
 if(Math.abs(Math.atan2(Math.sin(d),Math.cos(d)))>step*.6)p.engineerBearing=nearest;
 return p.engineerBearing
}
