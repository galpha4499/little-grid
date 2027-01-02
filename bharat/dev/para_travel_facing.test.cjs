const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
const a=html.indexOf('function faceStep('),b=html.indexOf('// Only the source resolution',a);
const c=html.indexOf('const PARA_ATLAS_WALK='),d=html.indexOf('function periodWorkCycle',c);
assert(a>=0&&b>a&&c>=0&&d>c);
new Function('assert', 'const SOLDIER=.65,TAU=Math.PI*2,clamp=(x,a,b)=>Math.max(a,Math.min(b,x));'+html.slice(a,b)+html.slice(c,d)+`
 const p={step:0},q={j:0,x:0,y:0};
 let row=paraLocomotionRow(p,q,0,true,0,0);assert.equal(paraTravelFacing(p,0,0,row),0);
 for(let i=1;i<=12;i++){q.x+=.4;row=paraLocomotionRow(p,q,i/60,true,0,0);paraTravelFacing(p,0,0,row)}
 assert.equal(paraTravelFacing(p,0,0,row),4,'individual rank actually moving right faces right, despite current group facing north');
 const repeat=p.paraMembers[0].bodyYaw;assert.equal(paraTravelFacing(p,0,0,row),4);assert.equal(p.paraMembers[0].bodyYaw,repeat,'no double interpolation at identical timestamp');
 assert.equal(paraTravelFacing(p,0,7,36),7,'aiming preserves shared stance direction');
 q.x+=100;row=paraLocomotionRow(p,q,.22,true,0,0);assert(row<4);assert.equal(paraTravelFacing(p,0,3,row),3,'teleport clears rank turn memory');
 assert.equal(paraTravelFacing(p,0,8,0),8,'idle uses ordinary shared facing');
 console.log('Render-only rank travel bearing, angular continuity, same-instant stability, idle/aim/teleport behavior PASS');
`)(assert);
assert(html.includes('isCampaignPara(u)?paraTravelFacing(pose,p.j,facing,row):facing'),'practice and other armies unchanged');
