"""Original ground-bound movement accents for existing invading mounted units."""
def apply_invader_mounted_dust(html):
    old="""function campaignRoadVisual(u,k){
 return !!S?.sc&&!S.test&&u.s===0&&!u.boat&&ROAD_VISUAL_KEYS.has(k)
}"""
    new=old+"""
// BHARAT_INVADER_MOUNTED_DUST_V1: existing cavalry and camelry use
// the small established ground-sample cache, not a rotated dust sticker.
// No new art download, no altered bearings, formation or game rules.
const INVADER_MOUNT_DUST=new Set(['uhorse','ucamel','qasim']);
function campaignMountedDust(u,k){
 return !!S?.sc&&!S.test&&u.s===1&&!u.boat&&INVADER_MOUNT_DUST.has(k)&&!!PAST[k]?.i;
}"""
    assert html.count(old)==1
    html=html.replace(old,new)
    old="""   const logistics=u.k==='van'||u.k==='merchant';
   const spacing=u.k==='scout'?6.5:logistics?10:7.5,tx=dx/d,ty=dy/d,scale=VSIZE[u.k]||1,rear=(u.k==='truck'||logistics?13:11)*scale;"""
    new="""   const logistics=u.k==='van'||u.k==='merchant',mounted=INVADER_MOUNT_DUST.has(u.k);
   const spacing=mounted?8.2:u.k==='scout'?6.5:logistics?10:7.5,tx=dx/d,ty=dy/d,scale=VSIZE[u.k]||1,rear=(mounted?7:u.k==='truck'||logistics?13:11)*scale,lateral=mounted?8:1.4;"""
    assert html.count(old)==1
    html=html.replace(old,new)
    old="""    const sx=p.x+dx*f-tx*rear+ty*side*1.4;
    const sy=p.y+dy*.574*f-ty*.574*rear-tx*.574*side*1.4+3;"""
    new="""    const sx=p.x+dx*f-tx*rear+ty*side*lateral;
    const sy=p.y+dy*.574*f-ty*.574*rear-tx*.574*side*lateral+3;"""
    assert html.count(old)==1
    html=html.replace(old,new)
    old="""function drawRoadTrail(p,now){
 for(const q of p.points){"""
    new="""function drawRoadTrail(p,now,mounted=false){
 for(const q of p.points){"""
    assert html.count(old)==1
    html=html.replace(old,new)
    old="""  const fade=Math.pow(1-age,1.35),r=3.5+5.5*age;
  puff(q.x+q.side*age*.7,q.y-age*1.05,r,'#cdb88a',.36*fade)"""
    new="""  const fade=Math.pow(1-age,1.35),r=mounted?2.85+5.2*age:3.5+5.5*age;
  puff(q.x+q.side*age*.7,q.y-age*1.05,r,'#cdb88a',(mounted?.31:.36)*fade)"""
    assert html.count(old)==1
    html=html.replace(old,new)
    old=""" const roadArt=campaignRoadVisual(u,k)?roadVehiclePose(u,a,b,yaw,t):null;
 const bearing=roadArt?roadArt.bearing:Math.round(yaw*16/TAU)&15
 if(roadArt)drawRoadTrail(roadArt,t);"""
    new=""" const roadArt=campaignRoadVisual(u,k)?roadVehiclePose(u,a,b,yaw,t):null;
 const mountArt=campaignMountedDust(u,k)?roadVehiclePose(u,a,b,yaw,t):null;
 const bearing=roadArt?roadArt.bearing:Math.round(yaw*16/TAU)&15
 if(mountArt)drawRoadTrail(mountArt,t,true);
 else if(roadArt)drawRoadTrail(roadArt,t);"""
    assert html.count(old)==1
    return html.replace(old,new)
