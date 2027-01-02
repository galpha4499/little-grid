const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),{createCanvas,Image}=require('@napi-rs/canvas');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),root=process.env.BHARAT_ASSETS||path.join(__dirname,'..'),old=process.env.BHARAT_BEFORE?fs.readFileSync(process.env.BHARAT_BEFORE,'utf8'):null;
const cut=(s,a,b)=>{let i=s.indexOf(a),j=s.indexOf(b,i+1);assert(i>=0&&j>i,a);return s.slice(i,j)};
(async()=>{
 const image=new Image();image.src=fs.readFileSync(path.join(root,'base/armoured.webp'));await image.decode();assert.equal(image.width,2560);assert.equal(image.height,3640);
 function make(s){
  const c=createCanvas(180,96),x=c.getContext('2d'),calls=[];
  const draw=x.drawImage.bind(x);x.drawImage=(im,...args)=>{if(im===image||im.paraAtlasRow!=null)calls.push({row:im.paraAtlasRow??args[1]/70,x:args[4],y:args[5],w:args[6],h:args[7]});return draw(im,...args)};
  const loop=s.match(/^ for\(let u of S\.u\)\{if\(carriedPara\(u\).*list\.push.*$/m)[0];assert(loop.includes('list.push'));
  const src=`const ART={armoured:image},TAU=Math.PI*2,D=Math.floor,min=Math.min,max=Math.max,clamp=(v,a,b)=>min(b,max(a,v)),YK=1/.574,MAN=.6,SOLDIER=.65;
  const U={troops:Array(9).fill(10)},speedOf=()=>10,fx=[],S={t:0,sc:{},test:false,u:[],reveal:true},paused=false,byId=new Map(),blackOps=()=>false,document={createElement:()=>createCanvas(80,70)};
  let clock=1000,visible=true;const performance={now:()=>clock},PEOPLE=[],PAST={},stamps=new Map(),campaignActive=()=>true,carriage=null,vis=[],tcell=()=>0,hidden=()=>false,onscreen=()=>visible;
  `+s.match(/^const carriedPara=.*$/m)[0]+cut(s,'function disc(','function ring(')+cut(s,'function stamp(c)','\nlet dice=')+
  cut(s,'function meghnadhFallBand(','// One scale for everything')+
  cut(s,'const poses=new WeakMap()','// Follow the existing steering angle between ticks')+
  cut(s,'const eased=new WeakMap()','// BHARAT_PLAGUE_ON_DEMAND_V1')+
  `return {render(u,time,a,b){S.t=time;clock=1000+time*1000;const q=ease_(u,a,b);drawPeople(u,q.x,q.y,0,false);return {x:q.x,y:q.y}},pass(u,screen){S.u=[u];visible=screen;const list=[];`+loop+`return list.length},cached(u){return [eased.has(u),poses.has(u)]}};`;
  return {p:new Function('x','image','createCanvas',src)(x,image,createCanvas),c,x,calls};
 }
 const montage=createCanvas(390,844),g=montage.getContext('2d');g.fillStyle='#637b46';g.fillRect(0,0,390,844);
 const snapshots=[];
 for(const [col,s] of (old?[old,html]:[html]).entries()){
  const f=make(s),u={i:7,k:'para',s:0,a:Math.PI/2,h:4,x:60,y:55,px:60,py:55,mv:0,show:0,hp:100};
  assert(f.p.render(u,0,60,55).x===60);assert.equal(f.calls.length,5);
  const paint=(label,y)=>{g.drawImage(f.c,25,25,100,55,10+195*col,y,171,94);g.fillStyle='#fff';g.font='12px sans-serif';g.fillText(label,10+195*col,y+115)};
  paint(col?'Refined original pose':'Original pre-board pose',50);
  assert.deepEqual(f.p.cached(u),[true,true]);
  // Existing carried relation observed in world draw, regardless of camera.
  u.ride=99;let saved=JSON.stringify(u);assert.equal(f.p.pass(u,false),0);assert.equal(JSON.stringify(u),saved);
  const cacheWhileCarried=f.p.cached(u);
  assert.equal(f.p.pass(u,true),0);delete u.ride;Object.assign(u,{px:88,x:88,py:55,y:55});
  f.x.clearRect(0,0,180,96);f.calls.length=0;saved=JSON.stringify(u);
  const released=f.p.render(u,.16,88,55);assert.equal(JSON.stringify(u),saved);assert.equal(f.calls.length,5);
  assert(f.calls.every(c=>c.w===32*.65&&c.h===28*.65));assert(f.x.getImageData(0,0,180,96).data.some((v,i)=>i%4===3&&v>0));
  paint('First release frame',220);
  f.x.clearRect(0,0,180,96);f.calls.length=0;f.p.render(u,.26,88,55);paint('Next idle frame',390);
  snapshots.push({released,cacheWhileCarried,calls:f.calls});
 }
 const cur=snapshots.at(-1);assert.deepEqual(cur.cacheWhileCarried,[false,false]);assert.equal(cur.released.x,88);assert.equal(cur.released.y,55);
 if(old){assert.deepEqual(snapshots[0].cacheWhileCarried,[true,true]);assert(snapshots[0].released.x<88);fs.writeFileSync(process.env.BHARAT_COMPARE||'scout-ride-pose-native-comparison.png',montage.toBuffer('image/png'))}
 console.log('Exact native five-member Para atlas, actual world carried filter resets both render caches offscreen, release anchor immediate and unchanged scale/state PASS',snapshots.map(v=>({release:v.released,cache:v.cacheWhileCarried})));
})().catch(e=>{console.error(e);process.exitCode=1});
