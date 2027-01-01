// The ground speed of the planted foot in the existing 3D atlas fixes the
// cycle length. Source render_armour.py: reach 2.86/3.96, model factor 1.10,
// sprite SOLDIER=.65, complete alternating cycle traverses four reaches.
// Use the *rendered* member displacement, including a formation pivot,
// rather than simulation speed, and match the atlas's .574 projection.
const PARA_ATLAS_WALK=4*2.86*1.10*SOLDIER,PARA_ATLAS_RUN=4*3.96*1.10*SOLDIER;
function paraLocomotionRow(pose,p,now,wantsRun,idle,offset){
 const members=pose.paraMembers||(pose.paraMembers=[]);
 let m=members[p.j];
 if(!m||now<m.t||now-m.t>.4){
  members[p.j]={x:p.x,y:p.y,t:now,phase:(pose.step+offset)%1,rate:0,run:false,row:Math.floor((idle+offset)*4)%4};
  return members[p.j].row
 }
 const dt=now-m.t;
 if(dt<=0)return m.row;
 const d=Math.hypot(p.x-m.x,(p.y-m.y)/.574);
 m.x=p.x;m.y=p.y;m.t=now;
 // Re-entry/teleport has no meaningful planted-foot trajectory.
 if(d>dt*95+3||d>24){m.rate=0;m.run=false;return m.row=Math.floor((idle+offset)*4)%4}
 const rate=d/dt;
 m.rate+=(rate-m.rate)*(1-Math.exp(-dt*18));
 // Slow starts/stops use the existing walk stance instead of snapping
 // immediately into or out of the deeper running pose.
 m.run=wantsRun&&m.rate>(m.run?17:22);
 if(d>.018){
  m.phase=(m.phase+d/(m.run?PARA_ATLAS_RUN:PARA_ATLAS_WALK))%1;
  return m.row=(m.run?20:4)+Math.floor(m.phase*16)%16
 }
 // No drift, bounce or marching in place once the member is grounded.
 // Preserve a stable idle frame while paused or at repeated timestamps.
 return m.row=Math.floor((idle+offset)*4)%4
}
// One tenth of a bearing of hysteresis prevents tiny path corrections from
// making a helmet/silhouette flicker between neighbouring atlas directions.
function paraFacing(pose){
 const step=TAU/16,nearest=Math.round(pose.yaw/step)&15;
 if(pose.paraFacing==null)return pose.paraFacing=nearest;
 const d=pose.yaw-pose.paraFacing*step;
 if(Math.abs(Math.atan2(Math.sin(d),Math.cos(d)))>step*.6)pose.paraFacing=nearest;
 return pose.paraFacing
}
