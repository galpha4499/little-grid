"""Draw-only bridge terrain cleanup: preserve the real shoreline, remove only modern remnants."""
from pathlib import Path

def apply_bridge_banks(s):
    if 'BHARAT_BRIDGE_BANKS_V1' in s:
        return s
    i=s.index('function drawAncientBridges(){')
    j=s.index('   // A contiguous neighboring clean terrain strip',i)
    k=s.index('   // Worn earth ramps',j)
    s=s[:j]+'''   // BHARAT_BRIDGE_BANKS_V1: The timber deck already conceals the modern road.
   // Clone only its exposed shadow margins and the pole heads above the deck.
   // Each side is mirrored from immediately adjacent untouched terrain. Correct
   // for the local north/south shoreline slopes, preserving the original bank line.
   const slopes={188:[-.23,.12,.13,0],528:[.01,0,-.10,.08],858:[-.40,-.09,.24,.11]}[a];
   // Sample a small untouched neighborhood once at the decal resolution.
   const src=document.createElement('canvas');src.width=396;src.height=504;
   const sg=src.getContext('2d');
   sg.drawImage(ART.land,(a-66)*px,(798-84)*py,132*px,168*py,0,0,396,504);
   const source=sg.getImageData(0,0,396,504).data;
   const smooth=(v)=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)};
   const patch=(l,r,t,b,map)=>{
    const c=document.createElement('canvas');c.width=288;c.height=456;
    const h=c.getContext('2d'),im=h.createImageData(c.width,c.height),d=im.data;
    const xf=Math.min(3.5,(r-l)*.24),yf=Math.min(5,(b-t)*.22);
    for(let yy=Math.max(0,Math.floor((t+76)*3));yy<Math.min(c.height,Math.ceil((b+76)*3));yy++)
     for(let xx=Math.max(0,Math.floor((l+48)*3));xx<Math.min(c.width,Math.ceil((r+48)*3));xx++){
      const u=(xx+.5)/3-48,v=(yy+.5)/3-76,f=smooth(Math.min((u-l)/xf,(r-u)/xf))*smooth(Math.min((v-t)/yf,(b-v)/yf));
      if(f<=0)continue;
      const [sx,sy]=map(u,v),U=Math.max(0,Math.min(394.999,(sx+66)*3-.5)),V=Math.max(0,Math.min(502.999,(sy+84)*3-.5));
      const X=Math.floor(U),Y=Math.floor(V),fu=U-X,fv=V-Y,I=(Y*396+X)*4,O=(yy*c.width+xx)*4;
      // Bilinear sampling prevents one-pixel bands in the water or sand.
      for(let k=0;k<3;k++)d[O+k]=Math.round((source[I+k]*(1-fu)+source[I+4+k]*fu)*(1-fv)+(source[I+396*4+k]*(1-fu)+source[I+396*4+4+k]*fu)*fv);
      d[O+3]=Math.round(255*f);
     }
    h.putImageData(im,0,0);g.drawImage(c,-48,-76,96,152);
   };
   const margin=(left)=>{
    const e=left?-41:31,l=left?-41:22,r=left?-21:31,t=-62,b=55;
    const [north,south]=left?slopes.slice(0,2):slopes.slice(2,4);
    patch(l,r,t,b,(u,v)=>{
      const sx=2*e-u,frac=Math.max(0,Math.min(1,(v+28)/50));
      return [sx,v+(sx-u)*(north*(1-frac)+south*frac)];
    });
   };
   margin(true);margin(false);
   // Pole heads sit on dry grass above the deck. Their small local masks never
   // reach the waterline, leaving the actual banks and surrounding trees intact.
   for(let side of [-1,1]){
    const l=side<0?-29:11,r=side<0?-10:30,t=-71,b=-43,offset=side*42-(l+r)/2;
    patch(l,r,t,b,(u,v)=>[u+offset,v]);
   }
'''+s[k:]
    # Distinct cache key so a live rebuild never reuses the obsolete wide sample.
    return s.replace("decal('period-bridge-detail-'+a","decal('period-bridge-bank-v1-'+a",1)

if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_bridge_banks(p.read_text()))
