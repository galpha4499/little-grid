const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createCanvas,Image}=require('@napi-rs/canvas');
const base=process.env.BHARAT_ASSETS||path.join(__dirname,'..');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
const chunk=(s,a,b)=>s.slice(s.indexOf(a),s.indexOf(b));
async function decode(file){
 const im=new Image();im.src=fs.readFileSync(path.join(base,file));await im.decode();assert(im.width>0&&im.height>0,file);return im;
}
async function run(){
 const ART={artisan:await decode('base/artisan.webp')},PEOPLE=[];
 for(let i=1;i<6;i++)PEOPLE[i]=await decode('people'+i+'.webp');
 const PAST=JSON.parse(html.match(/^const PAST=(\{.*\})$/m)[1]);
 for(const k of ['village1','village2'])PAST[k].i=[await decode('past/'+PAST[k].f+'.webp'),0];
 function fixture(s,canvas){
  const x=canvas.getContext('2d'),calls=[];
  const draw=chunk(s,'function drawPeople(','\nfunction vehicleAngle(');
  assert(draw.startsWith('function drawPeople('));
  const funcs=chunk(s,'function faceStep(','// BHARAT_PARA_LOCOMOTION_V1')+
   chunk(s,'const PARA_ATLAS_WALK=','function drawPeople(')+draw;
  const S={t:0,sc:1,test:false},byId=new Map(),farm={x:80,y:60,s:0,k:'farm',done:1,hp:100};
  byId.set(7,farm);
  const program=`const TAU=Math.PI*2,D=Math.floor,min=Math.min,max=Math.max,MAN=.6,SOLDIER=.65,YK=1/.574,paused=false,poses=new WeakMap(),workerGroup=[[0,-3,2],[-5,1,0],[4,3,4]],WOODS=[],HILLS=[];
 const dist=Math.hypot,speedOf=()=>0;
 const clamp=(v,a,b)=>min(b,max(a,v));
 function pastFrame(g,k,side,act,i,bearing,a,b,size=SOLDIER){
  calls.push({kind:k,act,row:i,a,b});const q=PAST[k],[n0,n]=q.r[act]||q.r.idle,o=((n0+clamp(i,0,n-1))*16+(bearing&15))*6,c=q.c,m=size/q.px;
  g.drawImage(q.i[0],c[o],c[o+1],c[o+2],c[o+3],a-c[o+4]*m,b-c[o+5]*m,c[o+2]*m,c[o+3]*m);
 }
 `+funcs+`\nreturn {drawPeople,S}`;
  const p=new Function('ART','PEOPLE','PAST','S','byId','x','calls',program)(ART,PEOPLE,PAST,S,byId,x,calls);
  return {p,x,calls,S,byId};
 }
 const before=process.env.BHARAT_BEFORE?fs.readFileSync(process.env.BHARAT_BEFORE,'utf8'):null;
 const frames=[
  {t:0,x:20,dig:0,at:0,mv:0},{t:.12,x:23,dig:0,at:0,mv:1},{t:.24,x:26,dig:1,at:1,mv:0},
  {t:.36,x:26,dig:1,at:1,mv:0},{t:.48,x:26,dig:0,at:1,mv:0},{t:.60,x:26,dig:1,at:1,mv:0}];
 const canvas=createCanvas(390,844),ctx=canvas.getContext('2d');ctx.fillStyle='#637e3e';ctx.fillRect(0,0,390,844);
 const snapshots=[];
 for(const [col,s] of (before?[before,html]:[html]).entries()){
  const c=createCanvas(160,60),f=fixture(s,c),u={i:31,k:'citizen',s:0,o:{a:'work',id:7},a:Math.PI/2,x:20,y:30,px:20,py:30};
  ctx.fillStyle='#fff';ctx.font='bold 13px sans-serif';ctx.fillText(before?(col?'v56 refined':'v56 original'):'Mixed crew',12+194*col,26);
  const captures=[];
  for(const [i,m] of frames.entries()){
   Object.assign(u,{px:u.x,x:m.x,dig:m.dig,at:m.at,mv:m.mv});
   f.S.t=m.t;f.x.clearRect(0,0,160,60);f.calls.length=0;
   const saved=JSON.stringify(u);assert(f.p.drawPeople(u,m.x+45,33,0,true));assert.equal(JSON.stringify(u),saved);
   const ink=f.x.getImageData(0,0,160,60).data;assert(ink.some((v,i)=>i%4===3&&v>0),'empty native frame');
   captures.push(f.calls.map(o=>o.act));
   ctx.drawImage(c,45,10,53,33,12+194*col,42+i*129,159,99);
   ctx.fillStyle='#fff';ctx.font='12px sans-serif';ctx.fillText(['assignment','walk','last moving frame','arrived work','dig flag gap','work continues'][i],12+194*col,155+i*129);
  }
  snapshots.push(captures);
 }
 // Existing all-modern expedition building and well teams, enemy crews, and
 // an invalid/disconnected resource order never acquire local assistants.
 for(const [kind,side,done,hp,workerSide,action,sc] of [
  ['well',0,1,100,0,'work',1],['farm',0,1,100,0,'build',1],
  ['farm',1,1,100,0,'work',1],['farm',0,0,100,0,'work',1],
  ['farm',0,1,0,0,'work',1],['farm',1,1,100,1,'work',1],
  ['farm',0,1,100,0,'work',0]]){
  const c=createCanvas(100,60),f=fixture(html,c);f.S.sc=sc;
  f.byId.set(7,{k:kind,s:side,x:80,y:60,done,hp});
  const u={i:31,k:'citizen',s:workerSide,o:{a:action,id:7},a:0,x:20,y:30,px:20,py:30};
  assert(f.p.drawPeople(u,40,33,0,true));assert.equal(f.calls.length,0,kind+action+side+sc);
 }
 const candidate=snapshots.at(-1);
 assert(candidate.every(a=>a.length===2));
 assert.deepEqual(candidate[1],['walk','walk']);assert.deepEqual(candidate[2],['walk','walk']);
 assert.deepEqual(candidate[3],['idle','idle']); // drawPeriodWorker uses idle atlas plus actual tool overlays
 assert.deepEqual(candidate[4],['idle','idle']);
 if(before){assert.equal(snapshots[0][1].length,0);assert.equal(snapshots[0][4].length,0);fs.writeFileSync(process.env.BHARAT_COMPARE||'mixed-crew-native-comparison.png',canvas.toBuffer('image/png'));}
 console.log('Mixed crew continuity / actual native atlas render across flags, approach, arrival and no source mutation PASS',snapshots);
}
run().catch(e=>{console.error(e);process.exitCode=1});
