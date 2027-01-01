"""Rendering-only Para footfall polish; no new art, simulation changes or atlas edits."""
from pathlib import Path
MARK='BHARAT_PARA_LOCOMOTION_V1'

def apply_para_locomotion(s):
    if MARK in s:return s
    src=Path(__file__).with_name('para_locomotion.js').read_text()
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    rep('function drawPeople(u,a,b,f,citizen){','// '+MARK+'\n'+src+'\nfunction drawPeople(u,a,b,f,citizen){')
    rep(' const now=S.t+.1*f,seed=(u.i*.618034)%1',' const paraArt=u.k===\'para\'&&!!S.sc&&!S.test;\n const now=S.t+(paraArt&&paused?0:.1*f),seed=(u.i*.618034)%1')
    rep(' const dt=now-pose.time',' const dt=now-pose.time') if False else None
    rep(' pose.yaw=faceStep(pose.yaw,site?pose.jobAngle:heading,dt*6.4)',' pose.yaw=faceStep(pose.yaw,site?pose.jobAngle:heading,dt*(paraArt?9:6.4))')
    rep(' const facing=Math.round(pose.yaw*16/TAU)&15',' const facing=paraArt?paraFacing(pose):Math.round(pose.yaw*16/TAU)&15')
    rep(' const brace=!moving&&(since<.85||u.tg||u.o?.a===\'hit\')',' const brace=!moving&&(since<.85||u.tg||u.o?.a===\'hit\'||(paraArt&&u.fortified))')
    rep('  let row=moving?(fast?20:4)+D((pose.step+offset)*16)%16:D((idle+offset)*4)%4','  let row=paraArt?paraLocomotionRow(pose,p,now,fast,idle,offset):moving?(fast?20:4)+D((pose.step+offset)*16)%16:D((idle+offset)*4)%4')
    rep('  else if(brace)row=36','  else if(brace&&(!paraArt||row<4))row=36')
    # Hold selected ground posture through the view-easing tail. The offset
    # does not sway with time: native footfall is the rendered atlas cycle.
    return s

if __name__=='__main__':
    p=Path('bharat/index.html');s=p.read_text();p.write_text(apply_para_locomotion(s))
