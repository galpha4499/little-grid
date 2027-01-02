"""Purely fictional game animation: visible existing passenger groups descend
with separate, lightly swaying visual timing. No changes to the deployment
engine, movement, asset scale, duration or any unit data."""
from pathlib import Path

def apply_heli_rope_cinema(s):
    if 'BHARAT_HELI_ROPE_CINEMA_V1' in s:return s
    a='function drawRopeHeli(u,f){'
    b="""// BHARAT_HELI_ROPE_CINEMA_V1 — cinematic, render-only descent.
// Each visible miniature stands for an existing passenger group; cap four
// at phone-scale, never create a unit or alter the existing animation clock.
function ropeCinematicGroups(u){
 let n=0;
 for(const v of S.u)if(v.s===u.s&&v.hp>0&&v.fly?.rope===u.i&&++n===4)break;
 return n
}
function ropeCinematicFrame(n,p,lift,phase){
 const lanes=Math.min(2,n),top=-lift-4,length=lift+7,lines=[],figures=[];
 for(let i=0;i<lanes;i++){
  const offset=lanes===1?0:(i===0?-5:5),bend=Math.sin(phase*3.6+i*1.4)*.82;
  const point=v=>[offset+bend*Math.sin(Math.PI*v),top+v*length];
  const reach=Math.min(1,.35+5*p);
  const rope=Array.from({length:6},(_,j)=>point(reach*j/5));
  lines.push(rope);
 }
 for(let i=0;i<n;i++){
  const lane=i%lanes,rank=Math.floor(i/lanes),offset=lanes===1?0:(lane===0?-5:5);
  // Broadly staggered visual beats make the descent read on a small screen.
  const start=.05+i*.085,end=.73+i*.075;
  if(p<start)continue;
  const q=clamp((p-start)/(end-start),0,1),progress=q*q*(3-2*q);
  const v=clamp((12+progress*(lift-8))/length,0,1);
  const bend=Math.sin(phase*3.6+lane*1.4)*.82;
  const settled=clamp((p-end)/.12,0,1);
  const a=offset+bend*Math.sin(Math.PI*v)+settled*(rank?1:-1)*(lane?1:-1)*2.2;
  figures.push({a,b:-lift+8+progress*(lift-8),
   row:Math.floor((q*3+i*.7)%4),lean:(lane?1:-1)*.095*Math.sin(q*Math.PI)*(1-settled),
   ground:progress,offset})
 }
 return {lines,figures}
}
function drawRopeCinematic(u,a,b,p,lift,bearing,phase){
 const n=ropeCinematicGroups(u);
 if(!n)return;
 const F=ropeCinematicFrame(n,p,lift,phase);
 // Existing ground shadow remains beneath the hovering airframe; tiny
 // separate contact softening only as a visual miniature reaches the ground.
 for(const v of F.figures)if(v.ground>.62)disc(a+v.a,b+1,2.5,1.1,'#191b17',.19*(v.ground-.62)/.38);
 for(const line of F.lines){
  const points=line.map(([u,v])=>[a+u,b+v]);
  stroke(points,'#353833',1.22);
  stroke(points.map(([u,v])=>[u+.3,v]),'#cbb899',.56);
 }
 for(const v of F.figures){
  x.save();x.translate(a+v.a,b+v.b);x.rotate(v.lean);
  infantryFrame(x,u.s,bearing,v.row,0,0,ART.armoured,SOLDIER);
  x.restore()
 }
}
function drawRopeHeli(u,f){"""
    assert s.count(a)==1;s=s.replace(a,b,1)
    old=""" if(q>=1){for(let side of [-1,1]){let o=side*5;stroke([[a+o,b-lift+2],[a+o,b+3]],'#242b27',1.05);stroke([[a+o+.4,b-lift+2],[a+o+.4,b+3]],'#d8cbbb',.45);infantryFrame(x,u.s,bearing,0,a+o,b-lift+8+p*(lift-8),ART.armoured,SOLDIER)}}"""
    new=""" if(q>=1&&campaignHeliArt())drawRopeCinematic(u,a,b,p,lift,bearing,F.t+.1*f);
 else if(q>=1){for(let side of [-1,1]){let o=side*5;stroke([[a+o,b-lift+2],[a+o,b+3]],'#242b27',1.05);stroke([[a+o+.4,b-lift+2],[a+o+.4,b+3]],'#d8cbbb',.45);infantryFrame(x,u.s,bearing,0,a+o,b-lift+8+p*(lift-8),ART.armoured,SOLDIER)}}"""
    assert s.count(old)==1;s=s.replace(old,new,1)
    return s

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args();assert a.source.resolve()!=a.output.resolve()
    a.output.write_text(apply_heli_rope_cinema(a.source.read_text()))
