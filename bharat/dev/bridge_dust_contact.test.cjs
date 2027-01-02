// Exercise the shipped road renderer, terrain grid and native motor/dust stamps.
// Bridge lanes deliberately remain navigable; that must not make timber dusty.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createCanvas,Image}=require('@napi-rs/canvas');
const root=path.join(__dirname,'..'),html=fs.readFileSync(process.argv[2]||path.join(root,'index.html'),'utf8');
function block(start,end){
 const a=html.indexOf(start),b=html.indexOf(end,a+start.length);
 assert(a>=0&&b>a,start);return html.slice(a,b)+'\n';
}
async function run(){
 const motor=new Image();motor.src=fs.readFileSync(path.join(root,'base/motor.webp'));await motor.decode();
 let paint=null;
 if(html.includes('function expeditionMotorPicture(')){
  const packed=block('let expeditionPaint=null;', 'function expeditionMotorPicture(').match(/data:image\/webp;base64,([^']+)/)[1];
  paint=new Image();paint.src=Buffer.from(packed,'base64');await paint.decode();
 }
 const code='const LITE=true;'+block("const MAP='",'const dist=')+block('const ground=(()=>','// BHARAT_ARRIVAL_V1')+
  block('const cell=(x,y)=>clamp','const RAREKIND=')+
  block('const stamps=new Map()', 'let dice=')+
  block('const ROAD_VISUAL_KEYS=','// Lanes join each home')+block(paint?'function expeditionMotorPicture(':'function sprite(k,s,h,a,b,','const WORKS=');
 const scene=new Function('assert','createCanvas','motor','expeditionPaint',code+`
 const ART={motor},MOTOR=['atgm','scout','tank','heavy','gun','mlrs','sam','truck','general','van','merchant','heli'],SHIPS=[];
 const VSIZE={scout:.85},ANCIENT=new Set(),PAST={},S={sc:{map:2},reveal:true,t:0},sel=[],vis=[1],tcell=()=>0;
 const zed=()=>false,naval=()=>false,civ=()=>false,cls=()=> 'light',maxHp=()=>100,vehicleAngle=u=>u.a;
 const document={createElement:()=>createCanvas(64,64)},cv=createCanvas(390,844),x=cv.getContext('2d'),draw=x.drawImage.bind(x);
 let t=0,body=0,stampsOnTimber=0,stampsOnDirt=0,frames=0,centre;
 x.drawImage=(im,...a)=>{
   if(im===motor||im===expeditionPaint)body++;
   else {
    const [l,top,w,h]=a;
    if(l<centre+24&&l+w>centre-24&&top<848&&top+h>751)stampsOnTimber++;
    else stampsOnDirt++;
   }
   return draw(im,...a)
 };
 for(centre of [188,528,858]){
  assert.equal(at(centre,798),0,'bridge must still be walkable');
  x.setTransform(1,0,0,1,195-centre,422-798);
  for(const k of ['scout','truck'])for(const dir of [-1,1]){
   const u={k,i:13,s:0,hp:100,h:0,mv:1,a:dir>0?Math.PI:0,px:centre,x:centre};
   const approach=stampsOnDirt;
   for(let i=0;i<=100;i++){
    t=S.t=i/10;u.py=u.y=798+dir*(i-50)*2;
    const snapshot=JSON.stringify(u);drawUnit(u,1);frames++;
    assert.equal(JSON.stringify(u),snapshot,'saved unit mutated');
   }
   assert(stampsOnDirt>approach,'missing approach dust');
   assert(roadVisualPoses.get(u).points.length<=6);
  }
 }
 assert.equal(body,frames,'expected one sprite per unit per frame');
 console.log({frames,body,stampsOnTimber,stampsOnDirt});
 assert.equal(stampsOnTimber,0,'dry dust spilled onto timber');
 `);
 scene(assert,createCanvas,motor,paint);
}
run().catch(e=>{console.error(e);process.exitCode=1});
