const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const {createCanvas,Path2D,CanvasRenderingContext2D}=require('@napi-rs/canvas');
const src=fs.readFileSync(process.argv[2]||path.join(__dirname,'../index.html'),'utf8');
const js=[...src.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]).join('\n');
const noop=()=>{}, elements=new Map();
function element(){
 const c={width:1,height:1};
 const g=new Proxy({canvas:c,globalAlpha:1,createImageData:(w,h)=>({data:new Uint8ClampedArray(w*h*4),width:w,height:h}),createLinearGradient:()=>({addColorStop:noop}),createRadialGradient:()=>({addColorStop:noop})},{get:(o,k)=>k in o?o[k]:noop});c.getContext=()=>g;
 return Object.assign(c,{style:{setProperty:noop},classList:{toggle:noop,add:noop,remove:noop,contains:()=>false},dataset:{},querySelectorAll:()=>[],querySelector:()=>null,addEventListener:noop,removeEventListener:noop,showModal(){this.open=true},close(){this.open=false},getBoundingClientRect:()=>({x:0,y:0,width:390,height:844}),offsetHeight:60,hidden:false,innerHTML:'',scrollLeft:0,scrollWidth:0,clientWidth:0});
}
function get(k){if(!elements.has(k))elements.set(k,element());return elements.get(k)}
class FakeImage{decode(){return Promise.resolve()} get width(){return 0}get height(){return 0}}
const store=new Map(),sandbox={console,Math,Path2D,CanvasRenderingContext2D:CanvasRenderingContext2D||createCanvas(1,1).getContext("2d").constructor,Image:FakeImage,innerWidth:390,innerHeight:844,devicePixelRatio:1,performance,location:{search:'',protocol:'file:'},navigator:{},localStorage:{getItem:k=>store.get(k)??null,setItem:(k,v)=>store.set(k,v),removeItem:k=>store.delete(k)},document:{querySelector:get,querySelectorAll:()=>[],createElement:element,body:get('body'),addEventListener:noop,hidden:false},addEventListener:noop,setTimeout:noop,clearTimeout:noop,setInterval:noop,requestAnimationFrame:noop,matchMedia:()=>({matches:false}),window:null};
sandbox.window=sandbox;
// Evaluate the actual page script, including newGame/layout and production draw path.
// Art loading is suppressed by unresolved promises, then a local dummy atlas
// supplies the actual sprite drawImage path for a deterministic rendering check.
FakeImage.prototype.decode=()=>new Promise(()=>{});
vm.createContext(sandbox);vm.runInContext(js,sandbox,{timeout:15000});
const report=vm.runInContext(`(()=>{
 const motor=document.createElement('canvas');motor.width=2048;motor.height=3072;ART.motor=motor;
 S.reveal=true;paused=false;sel=[];let errors=[],draws=0,stamps=0,ships=0,bodies=0,maxPoints=0;
 const original=puff,originalSprite=sprite,originalWake=wake;
 const active=['atgm','tank','heavy','gun','sam'],dead=['truck','general','van','merchant','scout','mlrs','heli','sub','mech','troops'];
 for(let k of active)if(cut('u',k))errors.push('active disabled '+k);
 for(let k of dead)if(EARTH_ROAD_KEYS.has(k))errors.push('unrelated visual '+k);
 // Find a contiguous dry patch on actual Earth terrain, not a replacement map.
 let site;
 outer:for(let b=100;b<H-100;b+=10){inner:for(let a=100;a<W-100;a+=10){
  for(let dy=-25;dy<=25;dy+=5)for(let dx=-25;dx<=65;dx+=5)if(!earthRoadGround(a+dx,b+dy))continue inner;
  site=[a,b];break outer;
 }
 }
 if(!site)throw Error('no dry site');
 puff=function(a,b,r,color,alpha){if(color==='#cdb88a'){stamps++;if(!earthRoadGround(a,b))errors.push('dust crossed non-land')}return original(a,b,r,color,alpha)};
 sprite=function(k,...args){bodies++;return originalSprite(k,...args)};
 wake=function(...args){ships++;return originalWake(...args)};
 for(let side of [0,1])for(let k of active){
  let u=spawn(side,k,...site);u.hp=maxHp(side,k);let [a,b]=site;let before;
  for(let i=0;i<31;i++){
   t=100+i*.04;S.t=t;u.x=u.px=a+i*1.8;u.y=u.py=b;u.a=Math.PI/2;u.mv=true;before=JSON.stringify(u);const n=bodies;drawUnit(u,1);draws++;
   if(before!==JSON.stringify(u)||bodies!==n+1)errors.push('unit mutated or sprite missing '+k);
   const p=earthRoadPoses.get(u);if(!p)errors.push('no pose '+k);else maxPoints=Math.max(maxPoints,p.points.length);
  }
  // Stop expires dust, and a discontinuity resets old cached samples.
  const p=earthRoadPoses.get(u),n=stamps;
  for(let i=31;i<55;i++){t=100+i*.04;S.t=t;u.mv=false;drawUnit(u,1)}
  if(p.points.length||Math.abs(p.bob)>.001)errors.push('did not settle '+k);
  t=103;S.t=t;u.x=u.px=a;drawUnit(u,1);if(earthRoadPoses.get(u).points.length)errors.push('teleport residue '+k);
 }
 const on={k:'tank',i:987,s:0};let p=earthRoadPose(on,...site,0,1);
 earthRoadPose(on,...site,TAU/16*.55,1.1);if(p.bearing!==0)errors.push('bearing chatter');
 earthRoadPose(on,...site,TAU/16*.61,1.2);if(p.bearing!==1)errors.push('bearing held too far');
 if(earthRoadGround(-1,1)||earthRoadGround(W,1))errors.push('bounds');
 for(let b=0;b<H;b+=10)for(let a=0;a<W;a+=10){if(at(a,b)!==0&&earthRoadGround(a,b))errors.push('terrain mask')}
 return {draws,stamps,bodies,maxPoints,errors};
})()`,sandbox,{timeout:15000});
assert.deepEqual(Array.from(report.errors),[]);assert.ok(report.stamps>0);assert.ok(report.maxPoints<=6);console.log(report);
