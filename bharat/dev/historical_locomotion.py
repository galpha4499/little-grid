"""Standalone historical gait polish. No atlas, gameplay, or scale changes."""
from pathlib import Path
MARK='BHARAT_HISTORICAL_LOCOMOTION_V1'
def apply_historical_locomotion(s):
    if MARK in s:return s
    src=Path(__file__).with_name('historical_locomotion.js').read_text()
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    rep('function drawPast(u,a,b,f){','// '+MARK+'\n'+src+'\nfunction drawPast(u,a,b,f){')
    rep('now=S.t+(paused?0:f*.1),d=pastStep(u,a,b),since=u.show>0?3-u.show+.1*f:9','now=S.t+(paused?0:f*.1),since=u.show>0?3-u.show+(paused?0:.1*f):9')
    rep(' const pick=(j,stride,hit)=>{const n=act=>q.r[act][1],w=D((d/stride+j*.382)*n(\'walk\'))%n(\'walk\')',' if(HISTORICAL_MOTION_KEYS.has(k))return drawHistoricalMotion(u,a,b,yaw,now,since);\n const d=pastStep(u,a,b);\n const pick=(j,stride,hit)=>{const n=act=>q.r[act][1],w=D((d/stride+j*.382)*n(\'walk\'))%n(\'walk\')')
    rep(" const q=ROYAL_WAGON,sz=SOLDIER/q.px,d=pastStep(p.a,p.x,p.y),[row,n]=p.moving?q.r.walk:q.r.idle,i=p.moving?D(d/18*n)%n:0,k=((row+i)*16+p.bearing)*6,c=q.c;",
        " const q=ROYAL_WAGON,sz=SOLDIER/q.px,m=historicalWagonMotion(p,f),[row]=q.r[m.act],k=((row+m.frame)*16+m.bearing)*6,c=q.c;")
    return s
if __name__=='__main__':
    p=Path('bharat/index.html');s=p.read_text();p.write_text(apply_historical_locomotion(s))
