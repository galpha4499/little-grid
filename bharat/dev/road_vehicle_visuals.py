"""Render-only expedition scout/supply/general ground dust and bearing stability."""
from pathlib import Path
MARK='BHARAT_ROAD_VEHICLE_VISUALS_V1'
def apply_road_vehicle_visuals(s):
    if MARK in s:return s
    src=Path(__file__).with_name('road_vehicle_visuals.js').read_text()
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    rep('function drawUnit(u,f){','// '+MARK+'\n'+src+'\nfunction drawUnit(u,f){')
    rep(" const bearing=Math.round(yaw*16/TAU)&15\n if(u.mv&&u.k!=='heli')",
        " const roadArt=campaignRoadVisual(u,k)?roadVehiclePose(u,a,b,yaw,t):null;\n const bearing=roadArt?roadArt.bearing:Math.round(yaw*16/TAU)&15\n if(roadArt)drawRoadTrail(roadArt,t);\n else if(u.mv&&u.k!=='heli')")
    return s
if __name__=='__main__':
    p=Path('bharat/index.html');s=p.read_text();p.write_text(apply_road_vehicle_visuals(s))
