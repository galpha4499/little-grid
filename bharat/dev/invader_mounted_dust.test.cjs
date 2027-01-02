const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),{createCanvas,Image}=require('@napi-rs/canvas');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),root=process.env.BHARAT_ASSETS||path.join(__dirname,'..');
const code=html.slice(html.indexOf('const ROAD_VISUAL_KEYS='),html.indexOf('\nfunction drawUnit(u,f)'));
(async()=>{
 const PAST=JSON.parse(html.match(/^const PAST=(\{.*\})$/m)[1]);
 for(const k of ['uhorse','ucamel','qasim']){
  const im=new Image();im.src=fs.readFileSync(path.join(root,'past/'+PAST[k].f+'.webp'));await im.decode();assert(im.width>0&&im.height>0);
  PAST[k].i=[im,0];
  const [sx,sy,w,h]=PAST[k].c,c=createCanvas(w,h),x=c.getContext('2d');x.drawImage(im,sx,sy,w,h,0,0,w,h);
  assert(x.getImageData(0,0,w,h).data.some((v,i)=>i%4===3&&v===255),'Native source mount not visible');
 }
 new Function('assert','PAST',`
 const TAU=Math.PI*2,VSIZE={scout:.85,truck:1.6};
 const S={sc:{},test:false,reveal:false},vis=[1];let water=false;
 const at=()=>water?1:0,tcell=()=>0,calls=[],puff=(...v)=>calls.push(v);
 `+code+`
 for(const k of ['uhorse','ucamel','qasim']){
  const u={i:18,k,s:1,mv:false},saved=JSON.stringify(u);
  assert(campaignMountedDust(u,k));assert(!campaignMountedDust({...u,s:0},k));assert(!campaignMountedDust({...u,boat:true},k));
  assert(!campaignRoadVisual(u,k));
  S.test=true;assert(!campaignMountedDust(u,k));S.test=false;
  let p=roadVehiclePose(u,0,0,Math.PI/2,0);
  for(let j=1;j<=14;j++)p=roadVehiclePose(u,j*.85,0,Math.PI/2,j/60);
  assert(p.points.length>0);const first={...p.points[0]},before=p.points.length;
  assert(Math.abs(first.y-3)>4,'Dust still at wheel-track spacing');
  p=roadVehiclePose(u,11.9,0,Math.PI, .27);assert.equal(p.points.length,before);assert.deepEqual(p.points[0],first);
  let frozen=JSON.stringify(p);roadVehiclePose(u,11.9,0,0,.27);assert.equal(JSON.stringify(p),frozen);
  for(let j=18;j<38;j++)p=roadVehiclePose(u,11.9,(j-17)*.8*.574,Math.PI,j/60);
  assert(p.points.some(q=>q.n===first.n&&q.x===first.x&&q.y===first.y),'Old dust moved with bearing');
  assert(p.points.length<=ROAD_DUST_CAP);
  calls.length=0;drawRoadTrail(p,p.time,true);assert(calls.length>0&&calls.every(v=>v[4]<=.31));
  vis[0]=0;calls.length=0;drawRoadTrail(p,p.time,true);assert(!calls.length);vis[0]=1;
  water=true;calls.length=0;drawRoadTrail(p,p.time,true);assert(!calls.length);water=false;
  for(let j=38;j<100;j++)p=roadVehiclePose(u,p.x,p.y,0,j/60);
  assert(!p.points.length);
  p=roadVehiclePose(u,p.x+200,p.y,0,1.7);assert(!p.points.length);
  assert.equal(JSON.stringify(u),saved);
 }
 const n={s:1,k:'uspear'};assert(!campaignMountedDust(n,n.k));
 const u={s:0,k:'scout'};assert(campaignRoadVisual(u,u.k));
 const p=roadVehiclePose(u,0,0,0,0);roadVehiclePose(u,7,0,0,.1);
 assert(Math.abs(p.points[0].y-3)<1,'Legacy modern track changed');
 console.log('Three decoded native invading mounts, actual-distance dust while move bit false, stable ground samples, no stationary/teleport emission, fog/water, cap and modern trail unchanged PASS');
 `)(assert,PAST);
 assert(html.includes("const mountArt=campaignMountedDust(u,k)?roadVehiclePose(u,a,b,yaw,t):null;"));
 assert(html.includes('if(mountArt)drawRoadTrail(mountArt,t,true);'));
})().catch(e=>{console.error(e);process.exitCode=1});
