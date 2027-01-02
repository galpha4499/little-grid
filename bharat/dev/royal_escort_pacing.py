"""Keep the assigned fictional escort physically near both living princesses.

Local movement presentation/coordination only. Existing orders, route,
rescue gates, saved assignment, combat and unrelated speed stats remain.
"""
from pathlib import Path

def apply_royal_escort_pacing(s):
    marker='// BHARAT_ROYAL_ESCORT_PACING_V1'
    if marker in s:
        return s
    anchor='function go(u,x,y,dt,gx=x,gy=y){'
    assert s.count(anchor)==1
    layer="""// BHARAT_ROYAL_ESCORT_PACING_V1 — follow the pair's pace, not a global speed change.
function escortMoveStep(u,dx,dy,step){
 const X=S.sc;
 if(step<=0||!X?.royalIntro||X.map===1||S.test||S.prac||S.won!=null||!X.dahirSafe||!X.met||X.safe||X.escortPara!==u.i||u.k!=='para'||u.s!==0||u.hp<=0||u.fly||u.boat||u.rope||carriedPara(u))return step;
 // Recompute from the actual two living daughters. A player may redirect
 // the escort; only steps which increase its worst separation are paced.
 let n=0,far=0,next=0;
 for(const v of S.u)if(v.s===0&&v.hp>0&&VIPS.includes(v.k)){
  n++;const a=u.x-v.x,b=(u.y-v.y)*YK;
  far=max(far,Math.hypot(a,b));next=max(next,Math.hypot(a+dx*step,b+dy*step));
 }
 if(n!==VIPS.length||next<=far+.001)return step;
 const separation=clamp((74-far)/42,0,1);
 return step*separation;
}
"""
    s=s.replace(anchor,layer+anchor,1)
    old='let vx=tx-u.x,vy=(ty-u.y)*YK,m=Math.hypot(vx,vy)||1,s=min(sp*dt,m);turn(u,vx,vy)'
    new="let vx=tx-u.x,vy=(ty-u.y)*YK,m=Math.hypot(vx,vy)||1,s=min(sp*dt,m);if(u.k==='para'){s=escortMoveStep(u,vx/m,vy/m,s);if(!s)return false}turn(u,vx,vy)"
    assert s.count(old)==1
    s=s.replace(old,new,1)
    old='ss=min(sp*dt,m);u.dryCorner=c;'
    new="ss=min(sp*dt,m);if(u.k==='para'){ss=escortMoveStep(u,dx/m,dy/m,ss);if(!ss)return false}u.dryCorner=c;"
    assert s.count(old)==1
    return s.replace(old,new,1)

if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_royal_escort_pacing(p.read_text()))
