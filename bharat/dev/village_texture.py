"""Draw-only historic village compounds, dirt paths and natural greenery.
Apply after final_refinement.py and devi_temple.py. No simulation or asset changes.
"""
from pathlib import Path
import re


def apply_village_texture(s):
    if 'BHARAT_VILLAGE_TEXTURE_V1' in s:
        return s

    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)

    # Keep the existing lot/house dimensions, positions, bed counts and hit tests.
    rep("if(ART.pastTown)return pastPiece({shops:3,park:4,clock:5}[kind]??min(2,floors-1),a,b);", "if(ART.pastTown){let i={shops:3,park:4,clock:5}[kind]??(floors>2?2:floors===2?(j%4===0?0:1):(j%3===1?1:0));return pastPiece(i,a,b)};")

    opening='function drawPastCity(b){'
    i=s.index(opening);j=s.index('\nfunction drawCity(b){',i)
    s=s[:i]+'''// BHARAT_VILLAGE_TEXTURE_V1. Decorative compound only: no lots, units, buildings or path cells are added.
function villageGround(){
 return decal('village-ground-711',144,94,(g,r,oval,path)=>{
  oval(0,7,64,40,'#9a805437');
  // Softly broken earth tracks rather than a rigid paved square.
  const lanes=[[[-47,-9],[-29,-1],[-12,7],[0,12]],[[44,-8],[31,-1],[15,8],[0,12]],[[0,12],[-5,23],[-4,35]],[[-36,20],[-22,17],[-5,23]],[[34,19],[20,16],[8,23]]];
  for(const P of lanes){path(P,'#765f4160',5);path(P,'#bea67aaf',2.8)}
  // Dust, tiny leaves and ground-cover; fixed local seed from decal(), no simulation randomness.
  for(let n=0;n<58;n++){let a=r()*6.283,q=.45+.55*r(),u=Math.cos(a)*59*q,v=7+Math.sin(a)*35*q;
   oval(u,v,.7+r()*1.9,.45+r(),['#9e8b5e55','#6d734449','#bdac7b55'][n%3]);
  }
  const shrubs=[[-50,-19],[32,-28],[-56,5],[55,5],[-39,27],[43,26],[6,33]];
  for(const [u,v] of shrubs){oval(u-1,v+1,5,2.25,'#23381944');for(let n=0;n<5;n++){let a=u-3+r()*6,b=v-2+r()*4;oval(a,b,1.4+r()*1.5,1+r()*1.1,['#52683b','#6b7d43','#82924b'][n%3])}}
 });
}
function villageCore(g,a,b,f=.95,tier=0){
 const p=villageGround();g.drawImage(p,a-72*f,b-47*f,144*f,94*f);
 // One compact central shrine, with court houses tucked in around it. All at the existing native scale.
 const pieces=[[0,-39,-23,.94],[1,35,-24,1.04],[2,0,-13,1.55],[0,-47,3,1.02],[1,47,4,1.05],[3,-26,22,1.12],[4,26,24,.94]];
 if(tier>0)pieces.push([0,-4,29,.68]);
 pieces.sort((p,q)=>p[2]-q[2]);
 for(const [i,dx,dy,k] of pieces){let u=a+dx*f,v=b+dy*f,w=k*f;
  if(i===2&&typeof templePiece==='function')templePiece(u,v,w,g);else pastPiece(i,u,v,w,g)
 }
}
function drawPastCity(b){
 const f=.95+.08*level(b),done=b.done<1;
 x.save();x.globalAlpha=done?.35+.6*b.done:1;villageCore(x,b.x,b.y,f,level(b));
 x.restore();if(b.off>0)arcs(b.x,b.y-14,44);if(!done&&b.hp<b.mx*.5)smoke(b.x-20,b.y-10)
}'''+s[j:]

    # Use identical silhouette when positioning a new civilian settlement.
    s,n=re.subn(r'function pastTownSilhouette\(g,a,b,f=\.95\)\{[^\n]*\}',
                'function pastTownSilhouette(g,a,b,f=.95){villageCore(g,a,b,f)}',s)
    assert n==1,('pastTownSilhouette',n)

    # Draw only the existing lane_ paths with a narrower muted earth finish.
    rep('function drawStreets(){', '''function villageLane(p){for(const [c,w] of [['#76604560',5.1],['#aa906c',3.1],['#bea5798c',1.65]]){x.strokeStyle=c;x.lineWidth=w;x.stroke(p)}}
function drawStreets(){''')
    rep('pave(lane_(c),3.2,expeditionHQ(c)?age(N(c.s)):0)', 'expeditionHQ(c)?pave(lane_(c),3.2,age(N(c.s))):villageLane(lane_(c))')
    return s


if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_village_texture(p.read_text()))
