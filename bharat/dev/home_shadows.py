"""Cached cast shadows for period houses; render-only, no changes to atlas or geometry.

Apply to a text string with apply_home_shadows(). CLI requires explicit output
path so the frozen game index cannot be overwritten accidentally.
"""
from pathlib import Path

MARK = '// BHARAT_HOME_CAST_SHADOWS_V1'
BASE = 'function pastPiece(i,a,b,k=1,g=x){g.drawImage(ART.pastTown,i*132,0,132,180,a-22*k,b-38*k,44*k,60*k)}'
NEW = r'''// BHARAT_HOME_CAST_SHADOWS_V1 — one small cached mask per atlas cell.
const homeShadowCache=new Map();
let homeShadowAtlas=null;
function pastShadowCell(i){
 if(homeShadowAtlas!==ART.pastTown){homeShadowCache.clear();homeShadowAtlas=ART.pastTown}
 if(homeShadowCache.has(i))return homeShadowCache.get(i);
 // Project the actual opaque silhouette down to its per-column ground edge,
 // and then left/down from the same foot anchor, consistent with east light.
 const src=document.createElement('canvas');src.width=132;src.height=180;
 const s=src.getContext('2d',{willReadFrequently:true});
 s.drawImage(ART.pastTown,i*132,0,132,180,0,0,132,180);
 const data=s.getImageData(0,0,132,180).data;
 const p=document.createElement('canvas');p.width=220;p.height=78;
 const ctx=p.getContext('2d'),mask=ctx.createImageData(p.width,p.height),pix=mask.data;
 let low=new Int16Array(132);low.fill(-1);
 for(let a=0;a<132;a++)for(let b=179;b>=0;b--)if(data[(b*132+a)*4+3]>145){low[a]=b;break}
 // Smooth a few columns of the lower edge so roof eaves don't become
 // parallel stripes; preserve each building's own isometric ground profile.
 const floor=Array.from(low,(v,a)=>{
  if(v<0)return -1;let n=0,sum=0;
  for(let u=Math.max(0,a-2);u<=Math.min(131,a+2);u++)if(low[u]>=0){n++;sum+=low[u]}
  return Math.max(v,sum/n)
 });
 for(let a=0;a<132;a++)if(floor[a]>=0)for(let b=0;b<=low[a];b++){
  let al=data[(b*132+a)*4+3];if(al<110)continue;
  const h=Math.max(0,floor[a]-b);
  const u=Math.round(a+84-.92*h),v=Math.round(floor[a]-111+.14*h);
  // Max-composite nearby samples, not additive opacity: no dark blob where
  // projected roof/wall overlap. Low contact alpha is stronger than far edge.
  const value=Math.round((103-29*Math.min(1,h/58))*Math.min(1,al/210));
  for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++){
   const xx=u+dx,yy=v+dy;if(xx<0||xx>=p.width||yy<0||yy>=p.height)continue;
   const n=(yy*p.width+xx)*4;pix[n]=31;pix[n+1]=32;pix[n+2]=22;
   pix[n+3]=Math.max(pix[n+3],value*(dx&&dy?.75:1));
  }
 }
 ctx.putImageData(mask,0,0);
 const soft=document.createElement('canvas');soft.width=p.width;soft.height=p.height;
 const g=soft.getContext('2d');g.filter='blur(1.65px)';g.drawImage(p,0,0);
 homeShadowCache.set(i,soft);return soft
}
function pastShadow(i,a,b,k=1,g=x){if(!ART.pastTown)return;
 const p=pastShadowCell(i);
 g.drawImage(p,a-(22+84/3)*k,b-(38-111/3)*k,p.width*k/3,p.height*k/3)
}
function pastPiece(i,a,b,k=1,g=x,shade=true){if(shade)pastShadow(i,a,b,k,g);g.drawImage(ART.pastTown,i*132,0,132,180,a-22*k,b-38*k,44*k,60*k)}'''

def apply_home_shadows(s: str) -> str:
    if MARK in s:
        return s
    assert s.count(BASE)==1
    s=s.replace(BASE,NEW,1)
    # Fallback temple is deliberately excluded: no changes to the shrine.
    old='else pastPiece(2,a,b,k,g)}'
    assert s.count(old)==1
    s=s.replace(old,'else pastPiece(2,a,b,k,g,false)}')
    # First cast onto the ground, then paint buildings in normal depth order.
    # The same composition occurs in optional grand settlements; process each.
    old=""" for(const [i,dx,dy,k] of pieces){let u=a+dx*f,v=b+dy*f,w=k*f;
  if(i===2&&typeof templePiece==='function')templePiece(u,v,w,g);else pastPiece(i,u,v,w,g)
 }"""
    new=""" for(const [i,dx,dy,k] of pieces)if(i!==2)pastShadow(i,a+dx*f,b+dy*f,k*f,g);
 for(const [i,dx,dy,k] of pieces){let u=a+dx*f,v=b+dy*f,w=k*f;
  if(i===2&&typeof templePiece==='function')templePiece(u,v,w,g);else pastPiece(i,u,v,w,g,false)
 }"""
    assert s.count(old)>=1
    s=s.replace(old,new)
    old="""  for(const [kind,a,b,k] of homes){
   if(kind===2&&typeof templePiece==='function')templePiece(a,b,k,g);else pastPiece(kind,a,b,k,g)
  }"""
    new="""  for(const [kind,a,b,k] of homes)if(kind!==2)pastShadow(kind,a,b,k,g);
  for(const [kind,a,b,k] of homes){
   if(kind===2&&typeof templePiece==='function')templePiece(a,b,k,g);else pastPiece(kind,a,b,k,g,false)
  }"""
    assert s.count(old)==1
    s=s.replace(old,new)
    return s

if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('source',type=Path);ap.add_argument('output',type=Path);args=ap.parse_args()
    assert args.source.resolve()!=args.output.resolve()
    args.output.write_text(apply_home_shadows(args.source.read_text()))
