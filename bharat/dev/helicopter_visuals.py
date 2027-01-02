"""Only campaign helicopter airframe shadow and rotor presentation."""
from pathlib import Path
MARK='BHARAT_HELICOPTER_VISUALS_V1'
def apply_helicopter_visuals(s):
    if MARK in s:return s
    src=Path(__file__).with_name('helicopter_visuals.js').read_text()
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    rep('function rotor(a,b,yaw,id){','// '+MARK+'\n'+src+'\nfunction rotor(a,b,yaw,id){\n if(campaignHeliArt())return drawCampaignRotor(a,b,yaw,id);')
    rep(' let yaw=vehicleAngle(u,f),bearing=Math.round(yaw*16/TAU)&15,v=VSIZE.heli;\n if(q>=1)',
        ' let yaw=vehicleAngle(u,f),bearing=Math.round(yaw*16/TAU)&15,v=VSIZE.heli;\n const layers=campaignHeliArt()?helicopterPlanes(u.s,bearing):null;\n if(layers)heliLayer(x,layers.shadow,a,b,v);\n if(q>=1)')
    rep(" disc(a,b+2,18,7,'#171a15',.23);sprite('heli',u.s,u.h||0,a,b-lift,x,bearing,v);x.save();",
        " if(layers)heliLayer(x,layers.body,a,b-lift,v);else{disc(a,b+2,18,7,'#171a15',.23);sprite('heli',u.s,u.h||0,a,b-lift,x,bearing,v)}x.save();")
    rep(" else if(!human||!drawPeople(u,a,b,f,k==='citizen'))sprite(k,u.s,h,a,b-bob-lift,x,bearing,VSIZE[k]||1)",
        " else if(k==='heli'&&campaignHeliArt()&&drawCampaignHeliAirframe(u,a,b,lift,bearing)){}\n else if(!human||!drawPeople(u,a,b,f,k==='citizen'))sprite(k,u.s,h,a,b-bob-lift,x,bearing,VSIZE[k]||1)")
    return s
if __name__=='__main__':
    p=Path('bharat/index.html');s=p.read_text();p.write_text(apply_helicopter_visuals(s))
