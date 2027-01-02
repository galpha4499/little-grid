"""Complete existing expedition road-render visual coverage without new assets."""
from pathlib import Path
MARK='BHARAT_MODERN_GROUND_VISUALS_V1'
DETAIL_MARK='BHARAT_MODERN_GROUND_DETAILS_V1'
def apply_modern_ground_visuals(s):
    if MARK not in s:
        a="const ROAD_VISUAL_KEYS=new Set(['scout','truck','general']);"
        b="""// BHARAT_MODERN_GROUND_VISUALS_V1 — use the established purely cosmetic
// ground-travel dust and heading stability for the remaining approved
// support-car and logistics sprites. No change to their actions or scale.
const ROAD_VISUAL_KEYS=new Set(['scout','truck','general','atgm','van','merchant']);"""
        assert s.count(a)==1
        s=s.replace(a,b)
        a="const spacing=u.k==='scout'?6.5:7.5,tx=dx/d,ty=dy/d,scale=VSIZE[u.k]||1,rear=(u.k==='truck'?13:11)*scale;"
        b="""const logistics=u.k==='van'||u.k==='merchant';
   const spacing=u.k==='scout'?6.5:logistics?10:7.5,tx=dx/d,ty=dy/d,scale=VSIZE[u.k]||1,rear=(u.k==='truck'||logistics?13:11)*scale;"""
        assert s.count(a)==1
        s=s.replace(a,b)
    if DETAIL_MARK not in s:
        anchor='function drawUnit(u,f){'
        insert="""// BHARAT_MODERN_GROUND_DETAILS_V1 — restrained suspension and contact
// shadow for the existing expedition vehicle atlas. This is draw-only: no
// unit fields, bearings, movement rules, saves or helicopter art change.
function modernGroundBob(u,now){
 if(!campaignRoadVisual(u,u.k)||!u.mv)return 0;
 const amp=u.k==='truck'?.48:(u.k==='merchant'||u.k==='van'?.36:.30); // refined for smoother visual weight
 return Math.sin(now*(u.k==='truck'?5.4:6.6)+u.i*.73)*amp;
}
function drawModernGroundShadow(u,a,b,yaw){
 if(!campaignRoadVisual(u,u.k))return;
 const scale=VSIZE[u.k]||1;
 x.save();x.translate(a,b+3);x.rotate(yaw);x.globalAlpha=u.mv?.23:.16;
 x.fillStyle='#141914';x.beginPath();x.ellipse(0,0,10.5*scale,3.1*scale,0,0,TAU);x.fill();
 if(u.mv){x.strokeStyle='#d0b87d55';x.lineWidth=.55;x.beginPath();x.moveTo(-6.2*scale,0);x.lineTo(6.2*scale,0);x.stroke()}
 x.restore()
}
function drawUnit(u,f){"""
        assert s.count(anchor)==1
        s=s.replace(anchor,insert,1)
        old="const roadArt=campaignRoadVisual(u,k)?roadVehiclePose(u,a,b,yaw,t):null;"
        new="""const modernBob=typeof modernGroundBob==='function'?modernGroundBob(u,t):0;if(typeof drawModernGroundShadow==='function')drawModernGroundShadow(u,a,b,yaw);
 const roadArt=campaignRoadVisual(u,k)?roadVehiclePose(u,a,b,yaw,t):null;"""
        assert s.count(old)==1
        s=s.replace(old,new,1)
        old="""else if(!human||!drawPeople(u,a,b,f,k==='citizen'))sprite(k,u.s,h,a,b-bob-lift,x,bearing,VSIZE[k]||1)"""
        new="""else if(!human||!drawPeople(u,a,b-modernBob,f,k==='citizen'))sprite(k,u.s,h,a,b-bob-lift-modernBob,x,bearing,VSIZE[k]||1)"""
        assert s.count(old)==1
        s=s.replace(old,new,1)
    return s
if __name__=='__main__':
    p=Path('bharat/index.html');p.write_text(apply_modern_ground_visuals(p.read_text()))
