"""Do not snap a valid airborne deployment to ground when reloading a save."""
from pathlib import Path

def apply_airborne_save_position(s):
    if 'BHARAT_AIRBORNE_SAVE_POSITION_V1' in s:
        return s
    a="function restoreLandUnit(u){\n if(!dryLandUnit(u)||(!u.boat&&at(u.x,u.y)!==1))return"
    b="""function restoreLandUnit(u){
 // BHARAT_AIRBORNE_SAVE_POSITION_V1: the existing airborne deployment may legitimately cross water.
 // A live rope carrier owns passenger travel; the ground-only repair resumes when they land.
 const carrier=u.fly?.rope&&byId.get(u.fly.rope);
 if(carrier?.k==='heli'&&carrier.hp>0)return;
 if(!dryLandUnit(u)||(!u.boat&&at(u.x,u.y)!==1))return"""
    assert s.count(a)==1,(a,s.count(a))
    return s.replace(a,b,1)

if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_airborne_save_position(p.read_text()))
