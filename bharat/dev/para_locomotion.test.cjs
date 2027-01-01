const fs=require('node:fs'),assert=require('node:assert/strict'),path=require('node:path');
const src=fs.readFileSync(path.join(__dirname,'para_locomotion.js'),'utf8');
globalThis.__paraAssert=assert;
new Function('const SOLDIER=.65,TAU=Math.PI*2;'+src+`
 const assert=globalThis.__paraAssert;
 assert(Math.abs(PARA_ATLAS_WALK-8.1796)<.001);
 assert(Math.abs(PARA_ATLAS_RUN-11.3256)<.001);
 const p={step:0,yaw:0},q={j:0,x:0,y:0};let row=paraLocomotionRow(p,q,0,true,0,0);
 assert(row<4);
 let frames=new Set(),runDistance=0,runPhase0;
 for(let i=1;i<=80;i++){q.x+=32/60;row=paraLocomotionRow(p,q,i/60,true,0,0);frames.add(row);if(i===30)runPhase0=p.paraMembers[0].phase;else if(i>30)runDistance+=32/60}
 assert([...frames].some(i=>i>=20)&&[...frames].some(i=>i>=4&&i<20));
 let expected=(runPhase0+runDistance/PARA_ATLAS_RUN)%1;
 assert(Math.abs(p.paraMembers[0].phase-expected)<1e-8);
 const oldPhase=p.paraMembers[0].phase,oldRow=row;
 assert.equal(paraLocomotionRow(p,q,80/60,true,0,0),oldRow);
 for(let i=81;i<90;i++){row=paraLocomotionRow(p,q,i/60,false,0,0);assert(row<4)}
 assert.equal(p.paraMembers[0].phase,oldPhase);
 assert.equal(paraFacing(p),0);
 p.yaw=.55*TAU/16;assert.equal(paraFacing(p),0);
 p.yaw=.65*TAU/16;assert.equal(paraFacing(p),1);
 p.yaw=.45*TAU/16;assert.equal(paraFacing(p),1);
 p.yaw=.35*TAU/16;assert.equal(paraFacing(p),0);
 const v={step:0,yaw:0},w={j:0,x:0,y:0};
 paraLocomotionRow(v,w,0,false,0,0);
 w.y=.574*PARA_ATLAS_WALK/8;
 paraLocomotionRow(v,w,.1,false,0,0);
 assert(Math.abs(v.paraMembers[0].phase-.125)<1e-8);
 q.x+=200;row=paraLocomotionRow(p,q,1.5,true,0,0);assert(row<4);
 console.log('Para source atlas stride, per-member/projected displacement, walk→run, idle stop, pause stability, turn hysteresis, teleport reset PASS');
`)();
