"""Keep Meghnadh's existing gold helmet trim consistent in the approved fall poses."""
from pathlib import Path
MARK='BHARAT_MEGHNADH_FALL_IDENTITY_V1'
def apply_meghnadh_fall_identity(s):
    if MARK in s:return s
    old='const meghnadhHelmets=new Map()'
    assert s.count(old)==1
    src=r"""// BHARAT_MEGHNADH_FALL_IDENTITY_V1 — the same gold trim on the
// existing fall/recovery cells, including the four horizontal poses.
// Screen-space mask derives from the authored helmet band in
// render_armour.py, the same 35-degree camera and 80x70 cells.
function meghnadhFallBand(row,bearing){
 const f=(row-43)/8,d=f*f*(3-2*f),hip=8.15+(2.06-8.15)*d;
 const RX=(p,a)=>[p[0],p[1]*Math.cos(a)-p[2]*Math.sin(a),p[1]*Math.sin(a)+p[2]*Math.cos(a)];
 const RY=(p,a)=>[p[0]*Math.cos(a)+p[2]*Math.sin(a),p[1],-p[0]*Math.sin(a)+p[2]*Math.cos(a)];
 const RZ=(p,a)=>[p[0]*Math.cos(a)-p[1]*Math.sin(a),p[0]*Math.sin(a)+p[1]*Math.cos(a),p[2]];
 const project=p=>{
  let h=RX(RZ(p,.16),.21);
  h=RY(RX(RZ([h[0]+.26,h[1]+.24,h[2]+5.36],-.14),-.154),1.54*d);
  h=RZ([h[0],h[1],h[2]+hip],-bearing*Math.PI/8);
  return [40+2.75*h[0],50-2.75*(.574*h[1]+.819*h[2])]
 };
 const pts=[];
 for(let i=0;i<24;i++){
  const a=(i+.5)*2*Math.PI/24;
  for(const z of [2.22,2.96])pts.push(project([1.85*Math.cos(a),1.98*Math.sin(a),z]))
 }
 // Small side trim tabs are included; pack/shoulder bands are not.
 for(const sign of [-1,1])for(const yy of [.14,.70])for(const zz of [2.28,2.45])pts.push(project([sign*1.88,yy,zz]));
 const cross=(a,b,c)=>(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);
 pts.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
 const half=L=>{const H=[];for(const p of L){while(H.length>1&&cross(H[H.length-2],H[H.length-1],p)<=0)H.pop();H.push(p)}return H.slice(0,-1)};
 const hull=half(pts).concat(half(pts.slice().reverse()));
 // Subpixel decoded antialiasing allowance. Actual recolour additionally
 // requires the original blue trim chroma and solid source alpha.
 return (xx,yy)=>hull.every((a,i)=>{const b=hull[(i+1)%hull.length];return cross(a,b,[xx+.5,yy+.5])>=-.7*Math.hypot(b[0]-a[0],b[1]-a[1])})
}
"""
    s=s.replace(old,src+old,1)
    old="infantryFrame(g,side,bearing,row,a,b,img,k);if(side||row>=48)return"
    new="infantryFrame(g,side,bearing,row,a,b,img,k);if(side||row>51)return"
    assert s.count(old)==1;s=s.replace(old,new,1)
    old="let bottom=top;for(let y=top;y<Math.min(70,top+10);y++){let n=0;for(let a=0;a<80;a++)if(blue((y*80+a)*4))n++;if(!n&&y>top+1)break;bottom=y}"
    assert s.count(old)==1
    s=s.replace(old,old+"\n  const fallen=row>=44?meghnadhFallBand(row,bearing):null",1)
    old="if(y>=top&&y<=bottom&&blue(i)){let l=.22*p[i]+.58*p[i+1]+.2*p[i+2];"
    new="if(blue(i)&&(fallen?fallen(a,y)&&p[i+3]>=236:y>=top&&y<=bottom)){let l=.22*p[i]+.58*p[i+1]+.2*p[i+2];"
    assert s.count(old)==1;s=s.replace(old,new,1)
    return s
if __name__=='__main__':
    p=Path('bharat/index.html');p.write_text(apply_meghnadh_fall_identity(p.read_text()))
