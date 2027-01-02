const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createCanvas,Image}=require('@napi-rs/canvas');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),root=process.env.BHARAT_ASSETS||path.join(__dirname,'..');
const old=process.env.BHARAT_BEFORE?fs.readFileSync(process.env.BHARAT_BEFORE,'utf8'):null;
const cut=(s,a,b)=>{let i=s.indexOf(a),j=s.indexOf(b,i+1);assert(i>=0&&j>i,a);return s.slice(i,j)};
(async()=>{
 const image=new Image();image.src=fs.readFileSync(path.join(root,'base/armoured.webp'));await image.decode();assert.equal(image.width,2560);assert.equal(image.height,3640);
 function fixture(s){
  const c=createCanvas(150,94),x=c.getContext('2d'),calls=[];
  const draw=x.drawImage.bind(x);x.drawImage=(im,...args)=>{if(im===image||im.paraAtlasRow!=null)calls.push({row:im.paraAtlasRow??args[1]/70,bearing:args[0]/80,x:args[4],y:args[5],w:args[6],h:args[7]});return draw(im,...args)};
  const src=`const ART={armoured:image},TAU=Math.PI*2,D=Math.floor,min=Math.min,max=Math.max,clamp=(v,a,b)=>min(b,max(a,v)),YK=1/.574,MAN=.6,SOLDIER=.65;
  const U={troops:Array(9).fill(10)},speedOf=()=>10,fx=[],S={t:0,sc:{},test:false},paused=false,byId=new Map(),blackOps=()=>false,document={createElement:()=>createCanvas(80,70)};
  const PEOPLE=[],PAST={},stamps=new Map();
  `+cut(s,'function disc(','function ring(')+cut(s,'function stamp(c)','\nlet dice=')+
  cut(s,'function meghnadhFallBand(','// One scale for everything')+
  cut(s,'const poses=new WeakMap()','// Follow the existing steering angle between ticks')+
  `return {draw(u,time,a,b){S.t=time;drawPeople(u,a,b,0,false)},S,rank};`;
  const p=new Function('x','image','createCanvas',src)(x,image,createCanvas);
  return {p,c,x,calls};
 }
 const snapshots=[];
 const montage=createCanvas(390,844),g=montage.getContext('2d');g.fillStyle='#344e38';g.fillRect(0,0,390,844);
 const cases=[
  {time:0,x:60,show:0,mv:1,label:'Initial standing'},
  {time:.1,x:66,show:2.84,mv:0,label:'Eased travel; move flag clear'},
  {time:.2,x:66,show:2.74,mv:0,label:'Feet planted; original stance'},
  {time:.3,x:71,show:2.84,mv:1,label:'Actual travel; flag true'},
  {time:.4,x:71,show:2.74,mv:0,label:'Stopped; original stance'}
 ];
 for(const [col,s] of (old?[old,html]:[html]).entries()){
  const v=fixture(s),u={i:7,k:'para',s:0,a:Math.PI/2,h:4,x:60,y:50,px:60,py:50,mv:1,show:0,leader:false};
  const captures=[];
  g.fillStyle='#fff4d4';g.font='bold 12px sans-serif';g.fillText(old?(col?'Actual gait gate':'v59 original'):'Actual gait gate',10+195*col,22);
  for(const [i,q] of cases.entries()){
   Object.assign(u,{px:q.mv?u.x:q.x,x:q.x,py:50,mv:q.mv,show:q.show});
   const saved=JSON.stringify(u);v.calls.length=0;v.x.clearRect(0,0,150,94);v.p.draw(u,q.time,q.x,50);assert.equal(JSON.stringify(u),saved);
   assert.equal(v.calls.length,5);assert(v.calls.every(c=>c.w===32*.65&&c.h===28*.65));
   assert(v.x.getImageData(0,0,150,94).data.some((a,i)=>i%4===3&&a>0),'actual native atlas pixels missing');
   captures.push(v.calls.map(c=>({...c})));
   g.drawImage(v.c,43,25,52,38,8+195*col,34+i*160,171,125);
   g.fillStyle='#fff4d4';g.font='11px sans-serif';g.fillText(q.label,8+195*col,172+i*160);
  }
  snapshots.push(captures);
 }
 const cur=snapshots.at(-1),hasKneel=rows=>rows.some(c=>c.row>=40&&c.row<=43);
 assert(!hasKneel(cur[1]),'visually still travelling, but selected a crouching cell');
 assert(hasKneel(cur[2]),'standing still lost existing stance');
 assert(!hasKneel(cur[3]),'actual movement flag true but crouching frame');
 assert(hasKneel(cur[4]),'stopped lost stance');
 if(old){
  const prior=snapshots[0];assert(hasKneel(prior[1]),'fixture did not reproduce original sliding pose');
  for(const i of [0,2,3,4])assert.deepEqual(cur[i],prior[i],'unrelated pose changed '+i);
  for(let i=0;i<5;i++){const a=cur[1][i],b=prior[1][i];const {row:ar,...aa}=a,{row:br,...bb}=b;assert.deepEqual(aa,bb);assert(ar===br||ar===br-4)}
  fs.writeFileSync(process.env.BHARAT_COMPARE||'para-stance-native-comparison.png',montage.toBuffer('image/png'));
 }
 const v=fixture(html);v.p.S.sc=null;const u={i:7,k:'para',s:0,a:Math.PI/2,x:60,y:50,px:60,py:50,mv:0,show:2.84};v.p.draw(u,0,60,50);assert(hasKneel(v.calls),'practice legacy stance changed');
 const f=fixture(html),moving={...u,px:55,mv:1};f.p.draw(moving,0,60,50);assert(!hasKneel(f.calls),'First render still obeys original moving stance guard');
 console.log('Native five-member Para source atlas, stale move flag during visual travel no lower-body snap, original grounded/other states, unchanged frame scale/anchors/effect timing and no saved mutation PASS',snapshots.map(v=>v.map(rows=>rows.map(r=>r.row))));
})().catch(e=>{console.error(e);process.exitCode=1});
