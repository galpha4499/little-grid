"""Animate the existing tiny well-tree courtyard with bounded draw-only
canopy sway and subtle water sheen. No new art, objects, jobs, or world data."""
from pathlib import Path

def apply_sindh_courtyard_life(s):
    if 'BHARAT_SINDH_COURTYARD_LIFE_V1' in s:return s
    a='function pastPiece(i,a,b,k=1,g=x,shade=true){'
    b="""// BHARAT_SINDH_COURTYARD_LIFE_V1 — only the existing well-tree sprite.
// Fixed masonry and lower tree; two source slices preserve original art,
// with a tiny local upper-canopy shear. The source well mouth gets a quiet
// reflecting glint, so civilian courtyards feel alive without another job.
function courtyardLifePose(a,b,time){
 const ph=time*1.44+a*.037+b*.019;
 return {wind:.055*Math.sin(ph)+.014*Math.sin(ph*1.72+.7),water:.5+.5*Math.sin(time*1.91+a*.021+b*.041)}
}
function drawCourtyardLife(g,a,b,k){
 const sheet=ART.pastTown,d=k/3,left=a-22*k,top=b-38*k;
 const F=courtyardLifePose(a,b,S.t),split=124,root=top+split*d;
 // These exact atlas coordinates mark the visual crown/ground seam and
 // well mouth. Keep the source rectangle and full 132x180 destination.
 g.drawImage(sheet,4*132,split,132,180-split,left,root,44*k,(180-split)*d);
 g.save();g.transform(1,0,F.wind,1,-F.wind*root,0);
 g.drawImage(sheet,4*132,0,132,split,left,top,44*k,split*d);g.restore();
 // The existing stone rim stays untouched: clip inside the dark mouth.
 const u=left+55.5*d,v=top+135.3*d;
 g.save();g.beginPath();g.ellipse(u,v,6.1*d,1.55*d,0,0,TAU);g.clip();
 g.fillStyle='#40534c64';g.fillRect(u-7*d,v-2*d,14*d,4*d);
 g.lineCap='round';g.lineWidth=.62*d;g.strokeStyle='rgba(185,198,169,'+(.31+.33*F.water)+')';
 g.beginPath();g.moveTo(u+(-4+2*F.water)*d,v-.5*d);g.lineTo(u+(1+2*F.water)*d,v-.38*d);g.stroke();
 g.strokeStyle='#9ab2a45e';g.lineWidth=.42*d;
 g.beginPath();g.moveTo(u+(.4-1.3*F.water)*d,v+.66*d);g.lineTo(u+(4-1.3*F.water)*d,v+.66*d);g.stroke();g.restore()
}
function pastPiece(i,a,b,k=1,g=x,shade=true){"""
    assert s.count(a)==1;s=s.replace(a,b,1)
    a=" if(v)g.drawImage(ART.pastTownLife,i*132,(v-1)*180,132,180,a-22*k,b-38*k,44*k,60*k);"
    b=""" if(i===4&&k>=.85&&g===x&&S.sc&&!S.test&&ART.pastTown.width===792&&ART.pastTown.height===180&&!mode)drawCourtyardLife(g,a,b,k);
 else if(v)g.drawImage(ART.pastTownLife,i*132,(v-1)*180,132,180,a-22*k,b-38*k,44*k,60*k);"""
    assert s.count(a)==1;s=s.replace(a,b,1)
    return s

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args();assert a.source.resolve()!=a.output.resolve()
    a.output.write_text(apply_sindh_courtyard_life(a.source.read_text()))
