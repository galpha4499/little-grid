"""Campaign Para walking/running formations: each rendered member looks
towards their own displacement on a turn. Existing image cells, anchors,
stance timings and state remain fixed. No extra draws or assets."""
def apply_para_travel_facing(s):
    if 'BHARAT_PARA_TRAVEL_FACING_V1' in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    rep(" const d=Math.hypot(p.x-m.x,(p.y-m.y)/.574);\n m.x=p.x;m.y=p.y;m.t=now;",
""" const dx=p.x-m.x,dy=(p.y-m.y)/.574,d=Math.hypot(dx,dy);
 m.x=p.x;m.y=p.y;m.t=now;
 // BHARAT_PARA_TRAVEL_FACING_V1 — record the rendered rank's travel,
 // not the actual unit's state, aim or command angle.
 m.travelYaw=d>Math.max(.018,dt*2)?Math.atan2(dx,-dy):null;
 m.travelDt=dt;""")
    rep("if(d>dt*95+3||d>24){m.rate=0;m.run=false;return m.row=",
        "if(d>dt*95+3||d>24){m.rate=0;m.run=false;m.travelYaw=null;m.bodyYaw=null;m.bodyBearing=null;m.bodyTurning=false;return m.row=")
    rep("function paraFacing(pose){",
"""// A flanking rank may travel sideways while the leader and formation turn.
 // Follow its own visible trajectory using the existing atlas directions.
 // Shared idle/aim facing still takes precedence; no draw is added.
 function paraTravelFacing(pose,j,facing,row){
  const m=pose.paraMembers?.[j],step=TAU/16;
  if(!m)return facing;
  if(row<4||row>=36||m.travelYaw==null){
   m.bodyYaw=facing*step;m.bodyBearing=facing;m.bodyTurning=false;return facing;
  }
  // Ignore ordinary small heading differences; reserve extra atlas directions
  // for conspicuous side/back steps during the actual formation turn.
  const delta=m.travelYaw-facing*step,mis=Math.abs(Math.atan2(Math.sin(delta),Math.cos(delta)));
  if(mis<step*(m.bodyTurning?1.15:1.85)){
   m.bodyYaw=facing*step;m.bodyBearing=facing;m.bodyTurning=false;return facing;
  }
  m.bodyTurning=true;
  if(m.bodyYaw==null){m.bodyYaw=facing*step;m.bodyBearing=facing}
  // dt is consumed once even if the renderer redraws the same instant.
  if(m.travelUsed!==m.t){
   m.travelUsed=m.t;
   m.bodyYaw=faceStep(m.bodyYaw,m.travelYaw,m.travelDt*12);
   const d=m.bodyYaw-m.bodyBearing*step;
   if(Math.abs(Math.atan2(Math.sin(d),Math.cos(d)))>step*.60)m.bodyBearing=Math.round(m.bodyYaw/step)&15;
  }
  return m.bodyBearing
 }
function paraFacing(pose){""")
    rep("const bearing=row>=36&&since<.36?(pose.shot??facing):facing",
"""const bearing=row>=36&&since<.36?(pose.shot??facing):isCampaignPara(u)?paraTravelFacing(pose,p.j,facing,row):facing""")
    return s
