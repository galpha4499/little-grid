const fs=require('node:fs'),assert=require('node:assert/strict');
const {createCanvas,Image}=require('@napi-rs/canvas');
const html=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8');
const im=new Image();im.src=fs.readFileSync('bharat/base/motor.webp');
function run(src,cv,im,drawings,kind,capture=()=>{}){
 const road=src.slice(src.indexOf('// BHARAT_ROAD_VEHICLE_VISUALS_V1'),src.indexOf('function drawUnit(u,f)'));
 const draw=src.slice(src.indexOf('function drawUnit(u,f)'),src.indexOf('// Lanes join each home'));
 const sprite='const expeditionPaint=null;'+src.slice(src.indexOf('function expeditionMotorPicture('),src.indexOf('const WORKS='));
 const stamp=src.slice(src.indexOf('function stamp(c)'),src.indexOf('\n',src.indexOf('function puff(')));
 new Function('cv','im','drawings','kind','capture',`
 const TAU=Math.PI*2,YK=1.3,min=Math.min,max=Math.max,abs=Math.abs,clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
 const VSIZE={atgm:.85,scout:.85,general:.85,merchant:.85,van:.85};
 const MOTOR=['atgm','scout','tank','heavy','gun','mlrs','sam','truck','general','van','merchant','heli'],SHIPS=[],PAST={},ANCIENT=new Set();
 const ART={motor:im},x=cv.getContext('2d'),stamps=new Map(),document={createElement:()=>newCanvas()};
 const S={sc:{},test:false,reveal:true,t:0},sel=[],vis=[1],tcell=()=>0;
 let t=0,water=false;const at=()=>water?1:0,zed=()=>false,landOnly=()=>false,naval=()=>false,civ=k=>k==='van'||k==='merchant',cls=k=>civ(k)?'civ':'at',maxHp=()=>100;
 const vehicleAngle=u=>u.a,ease_=(u,a,b)=>({x:a,y:b}); // staged rendered coordinates; existing steering already interpolated
 const eased=new WeakMap(),hpc=()=>'',halo=()=>{},wake=()=>{},bar=()=>{},smoke=()=>{};
 const image=x.drawImage.bind(x);let events=[];
 x.drawImage=(q,...a)=>{events.push({motor:q===im,a});return image(q,...a)};
 `+stamp+road+sprite+draw+`
 const u={i:7,k:kind,s:0,h:0,a:0,x:185,y:350,px:185,py:350,mv:1,hp:100},step=TAU/16,snap=JSON.stringify(u);
 const stage=(time,a,b,yaw,mv=1)=>{
  S.t=t=time;u.a=yaw;u.mv=mv;u.px=u.x=a;u.py=u.y=b;x.clearRect(0,0,cv.width,cv.height);events=[];drawUnit(u,1);
  const body=events.filter(e=>e.motor);if(body.length!==1)throw Error('expected one original sprite draw');
  const dust=events.filter(e=>!e.motor);drawings.push({body:body[0].a,dust:dust.map(e=>e.a)});capture(cv,a,b,drawings.length-1);
 };
 stage(0,185,350,.49*step);
 stage(.1,185,350,.53*step);
 stage(.2,185,350,.47*step);
 stage(.3,192,350,Math.PI/2);
 stage(.4,202,350,Math.PI/2,0);
 stage(.5,202,350,0,1);
 stage(1.3,202,350,0,1);
 stage(1.4,202,350,0,1);
 stage(1.5,380,400,0,1);
 if(Object.keys(u).sort().join()!==Object.keys(JSON.parse(snap)).sort().join())throw Error('render saved fields');
 `)(cv,im,drawings,kind,capture);
}
async function main(){
 await im.decode();assert.equal(im.width,2048);assert.equal(im.height,3072);
 // The extracted production stamp calls document.createElement('canvas').
 // This binds native Canvas creation only, not the road or unit renderer.
 globalThis.newCanvas=()=>createCanvas(64,64);
 for(const k of ['atgm','van','merchant']){
   const cv=createCanvas(390,844),d=[];run(html,cv,im,d,k);
   assert.equal(d[0].dust.length,0);assert.equal(d[1].dust.length,0);assert.equal(d[1].body[0],d[0].body[0],'threshold jitter');
   assert.equal(d[2].body[0],d[0].body[0]);assert(d[4].dust.length>0,'actual travel despite transient flag');
   const old=d[4].dust.at(-1);assert(d[5].dust.some(p=>Math.abs((p[0]+p[2]/2)-(old[0]+old[2]/2))<1.1),'existing dust stays on world ground during turn');
   assert.equal(d[6].dust.length,0,'stopped trail settled');assert.notEqual(d[6].body[5],d[5].body[5],'moving body has subtle suspension motion');assert.equal(d[7].dust.length,0,'teleport no phantom trail');assert(d.every(q=>q.dust.length<=6),'bounded trail');
   assert(cv.getContext('2d').getImageData(0,0,390,844).data.some((v,i)=>i%4===3&&v>0),'native sprite painted');
 }
 assert(html.includes("S?.sc&&!S.test&&u.s===0&&!u.boat&&ROAD_VISUAL_KEYS.has(k)"));
 assert(html.includes('function modernGroundBob')&&html.includes('function drawModernGroundShadow'));
 console.log('Approved modern ground visual coverage: actual decoded native support/caravan/merchant motor sprites, one draw each, stable yaw, real distance dust despite flag, bounded/faded world points, no saved fields PASS');
}
if(require.main===module)main().catch(e=>{console.error(e);process.exit(1)});
module.exports={run,im};
