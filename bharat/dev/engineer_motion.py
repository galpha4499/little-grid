"""Expedition engineer render-only native gait and staggered work cycles."""
from pathlib import Path
MARK='BHARAT_ENGINEER_MOTION_V1'
def apply_engineer_motion(s):
    if MARK in s:return s
    src=Path(__file__).with_name('engineer_motion.js').read_text()
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    rep('function drawPeople(u,a,b,f,citizen){','// '+MARK+'\n'+src+'\nfunction drawPeople(u,a,b,f,citizen){')
    rep(" const now=S.t+(paraArt&&paused?0:.1*f),seed=(u.i*.618034)%1",
        " const engineerArt=!!(citizen&&!u.s&&!u.villager&&S.sc&&!S.test);\n const now=S.t+((paraArt||engineerArt)&&paused?0:.1*f),seed=(u.i*.618034)%1")
    rep(' const facing=paraArt?paraFacing(pose):Math.round(pose.yaw*16/TAU)&15',
        ' const facing=paraArt?paraFacing(pose):engineerArt?engineerFacing(pose):Math.round(pose.yaw*16/TAU)&15')
    rep('  const variant=(u.i*7+D(u.i/6))%6,who=PEOPLE[variant],k=(.95+u.i*.37%1*.12)*MAN',
        '  const variant=(u.i*7+D(u.i/6))%6,who=PEOPLE[variant],k=(.95+u.i*.37%1*.12)*MAN;\n  const engineerMove=engineerArt?engineerGait(u,a,b,now,k):null')
    rep('   let col=facing,row=D(idle*4)%4\n   if(site){',
        '   let col=facing,row=D(idle*4+(engineerArt?n*.53:0))%4\n   if(site&&!(engineerArt&&engineerMove.moving)){')
    rep('    const poseIndex=compact?action*5+(phase>>1):action*10+phase',
        '    const memberPhase=engineerArt?engineerWorkPhase(now,job,seed,n):phase;\n    const poseIndex=compact?action*5+(memberPhase>>1):action*10+memberPhase')
    rep('   }else if(moving)row=4+D(pose.step*(compact?8:16))',
        '   }else if(engineerArt?engineerMove.moving:moving)row=engineerArt?engineerWalkRow(engineerMove,n,compact):4+D(pose.step*(compact?8:16))')
    return s
if __name__=='__main__':
    p=Path('bharat/index.html');s=p.read_text();p.write_text(apply_engineer_motion(s))
