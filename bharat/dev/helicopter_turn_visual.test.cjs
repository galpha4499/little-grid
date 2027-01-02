const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createCanvas,Image}=require('@napi-rs/canvas');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
const root=process.env.BHARAT_ASSETS||path.join(__dirname,'..');
const snippet=(s,a,b)=>{let i=s.indexOf(a),j=s.indexOf(b,i+1);assert(i>=0&&j>i,a);return s.slice(i,j)};
const before=process.env.BHARAT_BEFORE?fs.readFileSync(process.env.BHARAT_BEFORE,'utf8'):null;
(async()=>{
 const image=new Image();image.src=fs.readFileSync(path.join(root,'base/motor.webp'));await image.decode();assert.equal(image.width,2048);assert.equal(image.height,3072);
 const art={
  image,
  make(s){
   const c=createCanvas(180,142),x=c.getContext('2d');
   const renderer=snippet(s,'function faceStep(','// Only the source resolution changes.')+
    snippet(s,'const headings=new WeakMap()','// Fine grass texture')+
    (s.includes('const INVADER_MOUNT_DUST=')?snippet(s,'const INVADER_MOUNT_DUST=','function roadBearing('):'')+
    snippet(s,'function drawUnit(u,f)','// Lanes join each home');
   const source=`
    const ART={motor:image},MOTOR=['atgm','scout','tank','heavy','gun','mlrs','sam','truck','general','van','merchant','heli'],VSIZE={heli:1.25};
    const TAU=Math.PI*2,D=Math.floor,min=Math.min,max=Math.max,abs=Math.abs,clamp=(v,a,b)=>min(b,max(a,v));
    const S={t:0,sc:{},test:false},sel=[],ANCIENT=new Set(),document={createElement:()=>createCanvas(128,128)};
    let t=0,paused=false;
    const zed=()=>false,naval=()=>false,campaignRoadVisual=()=>false,maxHp=()=>100;
    function sprite(k,side,h,a,b,g,bearing,v){g.drawImage(image,bearing*128,(MOTOR.indexOf(k)+side*MOTOR.length)*128,128,128,a-32*v,b-36*v,64*v,64*v)}
    `+snippet(s,'function disc(','function ring(')+snippet(s,'function stroke(','\nfunction ')+renderer+`
    return {draw(u,time){t=time;S.t=time-.1;drawUnit(u,1)},lean(u){return typeof heliTurnCache==='undefined'?0:heliTurnCache.get(u)?.lean??0},
     layers(side,bearing){return helicopterPlanes(side,bearing)},setCampaign(v){S.sc=v},cache(){return heliRenderCache.size},heading(u){return headings.get(u)?.yaw}};
   `;
   const p=new Function('image','createCanvas','x',source)(image,createCanvas,x);
   return {c,x,p};
  }
 };
 const frames=[
  [0,45,90,0],[.10,48,90,.5],[.20,52,88,1.0],
  [.30,56,87,1.35],[.45,60,86,1.35],[.65,66,84,1.35],[.85,66,84,1.35],[1.05,66,84,1.35]
 ];
 const candidate=art.make(html),original=before?art.make(before):null;
 const montage=createCanvas(390,844),g=montage.getContext('2d');g.fillStyle='#607c41';g.fillRect(0,0,390,844);
 const makeUnit=()=>({i:2,k:'heli',s:0,h:0,a:0,x:45,y:90,px:45,py:90,hp:100,mv:true});
 const snapshots=[],leans=[];
 for(const [col,f] of (original?[original,candidate]:[candidate]).entries()){
  const u=makeUnit(),images=[];
  g.font='bold 13px sans-serif';g.fillStyle='#fff';g.fillText(original?(col?'Refined visual':'v57 original'):'Helicopter',12+194*col,23);
  for(const [i,[time,a,b,yaw]] of frames.entries()){
   Object.assign(u,{px:u.x,py:u.y,x:a,y:b,a:yaw});const state=JSON.stringify(u);
   f.x.clearRect(0,0,180,142);f.p.draw(u,time);assert.equal(JSON.stringify(u),state);
   const d=f.x.getImageData(0,0,180,142).data;assert(d.some((v,i)=>i%4===3&&v>0));images.push(Buffer.from(d));
   if(f===candidate)leans.push(f.p.lean(u));
   // Preserve actual native view; enlarge the cropped unit for inspection only.
   g.drawImage(f.c,a-47,b-52,94,67,11+194*col,31+i*99,149,86);
   g.font='11px sans-serif';g.fillStyle='#fff';g.fillText(['initial','curve begins','turning','curve settles','aligning','straight','stationary','stationary'][i],12+194*col,123+i*99);
  }
  snapshots.push(images);
  if(f===candidate){
   assert(Math.abs(f.p.lean(u))<.025,'stationary tilt did not settle');
   const held=f.p.lean(u);f.p.draw(u,1.05);assert.equal(f.p.lean(u),held);
   Object.assign(u,{x:120,y:30,a:3});f.p.draw(u,1.15);assert.equal(f.p.lean(u),0,'teleport tilt');
   f.p.draw(u,2);assert.equal(f.p.lean(u),0,'offscreen reset');
   f.p.draw(u,1.8);assert.equal(f.p.lean(u),0,'rewind reset');
   f.p.setCampaign(null);f.p.draw(u,1.9);assert.equal(f.p.lean(u),0,'fallback visual');
   assert(f.p.cache()<=12);
  }
 }
 // Opposite curved visual and wrap at 2π. A purely stationary turn remains upright.
 const f=art.make(html),u=makeUnit();
 u.a=.1;f.p.draw(u,0);u.x+=3;u.a=Math.PI*2-.6;f.p.draw(u,.1);
 assert(f.p.lean(u)<-.04,'opposite turn or angle wrap');
 const v=makeUnit();f.p.draw(v,.3);v.a=1.5;f.p.draw(v,.4);assert.equal(f.p.lean(v),0);
 assert(leans.slice(1,5).some(v=>Math.abs(v)>.04));assert(leans.every(v=>Math.abs(v)<=.105));
 if(before){assert(snapshots[0][0].equals(snapshots[1][0]),'initial steady frame changed');
  assert(!snapshots[0][2].equals(snapshots[1][2]),'turn pose unchanged');
  fs.writeFileSync(process.env.BHARAT_COMPARE||'helicopter-turn-native-comparison.png',montage.toBuffer('image/png'));}
 // Renderer hook and rope reset; ordinary path retains native shadow before any transform.
 assert(html.includes('if(campaignAirframe)heliScreenTilt(x,a,b-lift,v,heliTurnCache.get(u)?.lean||0)'));
 assert(html.includes('function drawRopeHeli(u,f){\n if(campaignHeliArt())heliTurnCache.delete(u);'));
 assert(html.indexOf('heliLayer(x,p.shadow,a,b,v);')<html.indexOf('if(pose.lean){x.save();heliScreenTilt'));
 console.log('Actual decoded native drawUnit (same rotor+body anchor, upright stills unchanged, turn/settle, repeat/teleport/offscreen/rewind, bounded cache, no state mutation) PASS. Lean:',leans);
})().catch(e=>{console.error(e);process.exitCode=1});
