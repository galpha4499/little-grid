// Nonfatal Para reaction only. The approved armour atlas already contains
// eight fall poses and separate native walking/running cycles. Let the
// injured figure rise at the original contact point and then step back
// into its existing formation, instead of translating the prone body.
function paraRecoveryFrame(pose,p,age,now,idle,facing){
 const offset=p.j*.382,start=.62,end=1.1;
 let a=pose.hitX,b=pose.hitY,bearing=pose.bearing,row;
 if(age<start){
  if(age<.28)row=44+clamp(D(max(0,age)/.28*8),0,7);
  else if(age<.38)row=51;
  else row=44+clamp(D((start-age)/(start-.38)*8),0,7);
  // Keep the existing gait tracker grounded during the reaction. This
  // also prevents a fresh phase reset at the first recovery step.
  paraLocomotionRow(pose,{j:p.j,x:a,y:b},now,false,idle,offset);
 }else{
  const q=clamp((age-start)/(end-start),0,1);
  a=pose.hitX+(p.x-pose.hitX)*q;b=pose.hitY+(p.y-pose.hitY)*q;
  // The current destination is still the exact existing visual rank
  // point. No collision, order, health, action or hitbox is changed.
  const travel=Math.hypot(p.x-pose.hitX,(p.y-pose.hitY)/.574);
  row=paraLocomotionRow(pose,{j:p.j,x:a,y:b},now,travel>5,idle,offset);
  if(travel>.5){
   const yaw=pose.bearing*TAU/16,target=Math.atan2(p.x-pose.hitX,-(p.y-pose.hitY)/.574);
   bearing=Math.round(faceStep(yaw,target,(age-start)*12)*16/TAU)&15
  }else bearing=facing;
 }
 return {x:a,y:b,row,bearing}
}
