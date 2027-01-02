// Geometry fixture and actual engine/controller route. Real DOM audit is separate.
const fs=require('node:fs'),assert=require('node:assert/strict'),page=require('./page_stub.cjs');
(async()=>{
 for(const [w,h] of [[320,568],[390,844],[844,390],[1366,768]]){
 const p=page('.',{w,h,touch:w<1000});await p.settle();
 const boxes=w<h?[[8,8,w-8,92],[96,95,w-8,Math.min(h-200,350)],[8,95,88,260],[w-65,h-180,w-8,h-100],[8,h-95,w-8,h-8]]:[[8,8,w-8,48],[10,54,80,135],[82,52,255,150],[w*.42,52,w-8,Math.min(h-100,300)],[8,h-85,w-8,h-8]];
 const result=p.E(`(()=>{
  newGame(0,1,0,2,true);started=true;paused=true;dlg.open=false;layout();
  const b=byId.get(S.sc.fort);
  if(!storyVisible(b))throw Error('actual sanctuary not visible');
  const boxes=${JSON.stringify(boxes)};
  document.querySelectorAll=()=>boxes.map(([left,top,right,bottom])=>({hidden:false,getClientRects:()=>[1],getBoundingClientRect:()=>({left,top,right,bottom,width:right-left,height:bottom-top})}));
  globalThis.getComputedStyle=()=>({visibility:'visible',display:'block',opacity:'1'});
  const shot=multanFraming(b),saved=pack();if(!shot)throw Error('no fit in fixture '+vw+' '+vh);
  cx=shot.x;cy=shot.y;z=shot.z;clampCam();
  const a=MULTAN_FRAME_BOUNDS,box={l:vw/2+(b.x+a.l-cx)*z,r:vw/2+(b.x+a.r-cx)*z,t:vh/2+(b.y+a.t-cy)*z,b:vh/2+(b.y+a.b-cy)*z};
  if(boxes.some(([l,t,r,bt])=>l<box.r&&r>box.l&&t<box.b&&bt>box.t))throw Error('overlap');
  if(box.l<0||box.r>vw||box.t<0||box.b>vh)throw Error('clipped');
  if(saved!==pack()||multanFraming(royalHome()))throw Error('state or unrelated city');
  return {z,box}
 })()`);
 console.log(w+'x'+h+' simulated rectangle fixture '+JSON.stringify(result))
 }
})().catch(e=>{console.error(e);process.exitCode=1});
