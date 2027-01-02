// Campaign helicopter artwork only. The existing motor atlas has a
// slate-coloured baked ground shadow separate from the hovering airframe
// (see art/pack_motor.py shadow colour 20,26,30). Separate those exact
// decoded pixels in a small lazy cache so the shadow stays on the ground
// when the aircraft bobs or uses the existing rope animation.
const heliRenderCache=new Map();
function campaignHeliArt(){return !!S?.sc&&!S.test}
function heliShadowPixel(r,g,b,a){
 return a>0&&a<250&&r<35&&g<41&&b<46&&Math.abs(g-r-6)<13&&Math.abs(b-g-4)<13
}
function splitHeliPixels(src,w,h){
 const body=new Uint8ClampedArray(src),shadow=new Uint8ClampedArray(src.length),candidate=new Uint8Array(w*h);
 for(let j=0;j<candidate.length;j++){let i=j*4;candidate[j]=heliShadowPixel(src[i],src[i+1],src[i+2],src[i+3])?1:0}
 // Keep the antialiased boundary of the original body. Only separate
 // slate pixels that aren't immediately adjacent to solid airframe art.
 for(let j=0;j<candidate.length;j++)if(candidate[j]){
  const px=j%w,py=Math.floor(j/w);let edge=false;
  for(let dy=-1;dy<=1&&!edge;dy++)for(let dx=-1;dx<=1;dx++){
   const xx=px+dx,yy=py+dy;if(xx<0||xx>=w||yy<0||yy>=h)continue;
   const n=yy*w+xx;if(!candidate[n]&&src[n*4+3]>140){edge=true;break}
  }
  if(!edge){const i=j*4;shadow[i]=src[i];shadow[i+1]=src[i+1];shadow[i+2]=src[i+2];shadow[i+3]=src[i+3];body[i+3]=0}
 }
 return {body,shadow}
}
function helicopterPlanes(side,bearing){
 const sheet=ART.motor,key=(side*16+(bearing&15));
 if(!sheet)return null;
 let p=heliRenderCache.get(key);if(p?.sheet===sheet){heliRenderCache.delete(key);heliRenderCache.set(key,p);return p}
 try{
  const body=document.createElement('canvas'),shadow=document.createElement('canvas');
  body.width=body.height=shadow.width=shadow.height=128;
  const bg=body.getContext('2d',{willReadFrequently:true}),sg=shadow.getContext('2d');
  const row=MOTOR.indexOf('heli')+side*MOTOR.length;
  bg.drawImage(sheet,(bearing&15)*128,row*128,128,128,0,0,128,128);
  const pixels=bg.getImageData(0,0,128,128),planes=splitHeliPixels(pixels.data,128,128);
  pixels.data.set(planes.body);bg.putImageData(pixels,0,0);
  const sh=sg.createImageData(128,128);sh.data.set(planes.shadow);sg.putImageData(sh,0,0);
  p={body,shadow,sheet};heliRenderCache.set(key,p);
  // At most 12 tiny pairs (~1.5 MiB of RGBA planes), no new downloads.
  if(heliRenderCache.size>12)heliRenderCache.delete(heliRenderCache.keys().next().value);
  return p
 }catch{return null}
}
function heliLayer(g,img,a,b,v){
 g.drawImage(img,a-32*v,b-36*v,64*v,64*v)
}
function drawCampaignHeliAirframe(u,a,b,lift,bearing){
 const p=helicopterPlanes(u.s,bearing),v=VSIZE.heli;
 if(!p)return false;
 heliLayer(x,p.shadow,a,b,v);heliLayer(x,p.body,a,b-lift,v);return true
}
// Keep existing rotor geometry, hub and radius; stylize it as a brief
// translucent exposure rather than four high-contrast flashing spokes.
// Pure canvas presentation with no effect on movement, aim or simulation.
function drawCampaignRotor(a,b,yaw,id){
 const spin=t*33+id;
 x.save();x.translate(a,b-16.54);x.scale(1,.574);
 const grad=x.createRadialGradient(0,0,1.5,0,0,18);
 grad.addColorStop(0,'#d9e4df18');grad.addColorStop(.6,'#bccdcb1a');grad.addColorStop(.88,'#b6c7c71c');grad.addColorStop(1,'#d4e2df00');
 x.fillStyle=grad;x.beginPath();x.arc(0,0,18,0,TAU);x.fill();
 for(let j=0;j<4;j++){
  const angle=spin+j*Math.PI/2,trail=angle-.42;
  x.beginPath();x.arc(0,0,17.8,trail,angle);x.arc(0,0,2,angle,trail,true);x.closePath();x.fillStyle='#26323935';x.fill();
  x.beginPath();x.arc(0,0,17.6,trail+.09,angle);x.strokeStyle='#e0d8ab60';x.lineWidth=.85;x.stroke();
  const c=Math.cos(angle),s=Math.sin(angle);x.beginPath();x.moveTo(c*1.7,s*1.7);x.lineTo(c*16,s*16);x.strokeStyle='#1c2a3480';x.lineWidth=.92;x.lineCap='round';x.stroke()
 }
 x.restore();
 disc(a,b-16.54,1.53,1,'#b8c8ca');
 // Existing tail overlay, with a small soft trace to match the main rotor.
 const cx=a-22*Math.sin(yaw),cy=b+12.63*Math.cos(yaw)-11.52;
 disc(cx,cy,1.8,2.65,'#c2d0d0',.12);
 const r=Math.cos(spin*1.68)*3.24,dy=Math.sin(spin*1.68)*3.24;
 stroke([[cx-r*Math.sin(yaw),cy-dy],[cx+r*Math.sin(yaw),cy+dy]],'#18212685',.82)
}
