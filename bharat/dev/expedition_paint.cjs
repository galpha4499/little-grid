// Refine the authored scout and truck's opaque painted panels, rubber,
// glass and cargo canvas. Directional contrast uses existing authored
// surface detail rather than introducing geometry or a second light.
function shadeExpeditionMotor(p,k){
 const src=new Uint8ClampedArray(p),W=128,H=128;
 const luma=i=>.24*src[i]+.66*src[i+1]+.1*src[i+2];
 const clamp255=x=>Math.max(0,Math.min(255,x));
 for(let y=1;y<H-1;y++)for(let a=1;a<W-1;a++){
  const i=(y*W+a)*4,r=src[i],g=src[i+1],b=src[i+2],alpha=src[i+3],l=luma(i);
  // Do not repaint transparent/antialiased edges, baked ground shadow,
  // or rear/front marker lamps; no changes to per-pixel alpha.
  if(alpha<240||l<32||r>g+32||r>180&&g>165&&b<g-20)continue;
  let dr=0,dg=0,db=0;
  const blue=b-r>34&&b-g>15,cargo=k==='truck'&&r>g+8&&g>b+10&&l>70;
  const steel=b>=r+8&&b-r<45&&g>=r&&l>60;
  const dark=l<68&&Math.max(r,g,b)-Math.min(r,g,b)<30;
  if(blue){ // crisp, slightly cleaner blue paint without neon highlights
   dr=-7;dg=3;db=11;
  }else if(cargo){ // warm natural cargo cloth, brighter folded edges
   dr=10;dg=5;db=-3;
  }else if(steel){ // neutral field-painted steel with readable reflection
   const hi=Math.max(0,l-65)*.12;dr=5+hi;dg=hi;db=-5+hi;
  }else if(dark){ // deeper neutral rubber and glazing
   dr=-6;dg=-8;db=-9;
  }
  let total=0,n=0;
  for(const j of [i-4,i+4,i-W*4,i+W*4]){
    if(src[j+3]>=240){total+=luma(j);n++}
  }
  // Only enhance internal contours. Keep edge/ground silhouette as-is.
  const d=n>=3?Math.max(-17,Math.min(18,(l-total/n)*.48)):0;
  p[i]=clamp255(r+dr+d);p[i+1]=clamp255(g+dg+d);p[i+2]=clamp255(b+db+d);
 }
}

module.exports=shadeExpeditionMotor;
if(require.main===module){
 const pixels=new Uint8ClampedArray(require('node:fs').readFileSync(0)),size=128*128*4;
 if(pixels.length!==32*size)throw Error("Expected 32 vehicle cells");
 for(let n=0;n<32;n++)shadeExpeditionMotor(pixels.subarray(n*size,(n+1)*size),n<16?'scout':'truck');
 process.stdout.write(pixels);
}
