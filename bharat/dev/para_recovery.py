"""Native Para visual-only nonfatal impact/stand/rejoin transition."""
from pathlib import Path
MARK='BHARAT_PARA_RECOVERY_V1'
def apply_para_recovery(s):
    if MARK in s:return s
    src=Path(__file__).with_name('para_recovery.js').read_text()
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    rep('function drawPeople(u,a,b,f,citizen){','// '+MARK+'\n'+src+'\nfunction drawPeople(u,a,b,f,citizen){')
    rep('  if(p.j===pose.member&&age<1.1){\n   const row=44+clamp(D(min(age,1.1-age)*17),0,7)',
        '  if(p.j===pose.member&&age<1.1){\n   if(paraArt){const r=paraRecoveryFrame(pose,p,age,now,idle,facing);(u.leader&&p.j===0?meghnadhFrame:infantryFrame)(x,u.s,r.bearing,r.row,r.x,r.y,sheet,SOLDIER);continue}\n   const row=44+clamp(D(min(age,1.1-age)*17),0,7)')
    return s
if __name__=='__main__':
    p=Path('bharat/index.html');s=p.read_text();p.write_text(apply_para_recovery(s))
