const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto'),page=require('./page_stub.cjs');
const {createCanvas,Path2D,DOMMatrix}=require('@napi-rs/canvas');
const root=process.argv[2]||'.',h=fs.readFileSync(root+'/bharat/index.html','utf8');
(async()=>{
 const p=page(root,{w:390,h:844,touch:true});await p.settle();
 const proof=p.E(`(()=>{
  newGame(0,1,0,2,true);const packed=pack();z=1.35;look(467,1290);grain();const first=grainMask;
  grain();if(first!==grainMask)throw Error('same camera rebuilt cache');
  look(490,1308);grain();if(first===grainMask)throw Error('pan did not invalidate mask');
  const second=grainMask;z=1.5;grain();if(second===grainMask)throw Error('zoom did not invalidate mask');
  if(pack()!==packed)throw Error('grain changed world');
  newGame(0,1,0,1);while(openingLocked())dismissStory();grain();if(grainMask.map!==1||grainMask.world!==S)throw Error('map/world invalidation');
  return {stable:true}
 })()`);
 assert(proof.stable);
 // Obtain production cached function and independent exact prior operation body.
 const start=h.indexOf('function grain(){'),end=h.indexOf('// Slow cloud shadows',start);
 const cached=h.slice(start,end);
 const old=cached.replace(/ const map=S\.sc[\s\S]*? x.globalAlpha=clamp\(/,
 ` x.beginPath()
 for(let b=r0;b<=r1;b++){let from=-1;for(let a=c0;a<=c1+1;a++){let ok=a<=c1&&ground[b*GW+a]===0;if(ok&&from<0)from=a;if(!ok&&from>=0){x.rect(from*C,b*C,(a-from)*C,C);from=-1}}}
 x.globalAlpha=clamp(`).replace('x.fill(grainMask.path)','x.fill()');
 const MAP=h.match(/const MAP='([^']+)'/)[1];
 function run(code){
  const c=createCanvas(780,1688),x=c.getContext('2d'),sha=o=>crypto.createHash('sha256').update(o).digest('hex');
  return new Function('x','createCanvas','Path2D','DOMMatrix','MAP','sha',`const document={createElement:()=>createCanvas(1,1)},GW=140,GH=160,C=10,D=Math.floor,max=Math.max,min=Math.min,clamp=(v,a,b)=>min(b,max(a,v));
  const ground=new Uint8Array(GW*GH);let i=0;for(let m of MAP.matchAll(/([a-d])(\\d*)/g))for(let n=+m[2]||1;n--;)ground[i++]='abcd'.indexOf(m[1]);
  let seed=1337,roll=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296),spread=r=>(roll()-.5)*2*r;
  let S={sc:{}},grainP=null,grainMask=null,cx=467,cy=1290,z=1.35,vw=390,vh=844,results=[];
  `+code+`
   let rects=0,orig=x.rect.bind(x);x.rect=(...a)=>{rects++;return orig(...a)};
   for(let [a,b,Z,j] of [[467,1290,1.35,0],[467,1290,1.35,0],[467.7,1290.5,1.35,1],[489,1300,1.35,0],[560,560,2.25,1],[470,1000,1.5,0]]){
    cx=a;cy=b;z=Z;x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,x.canvas.width,x.canvas.height);x.fillStyle='#718451';x.fillRect(0,0,x.canvas.width,x.canvas.height);
    x.setTransform(z*2,0,0,z*2,(vw/2-cx*z+j)*2,(vh/2-cy*z-j)*2);rects=0;grain();
    results.push({hash:sha(x.getImageData(0,0,x.canvas.width,x.canvas.height).data),rects})
   }
   return results`)(x,createCanvas,Path2D,DOMMatrix,MAP,sha)
 }
 const a=run(old),b=run(cached);
 assert.deepEqual(b.map(r=>r.hash),a.map(r=>r.hash),'Exact native texture pixels under fixed, panned, zoomed and shaking view');
 assert(a.every(r=>r.rects>0)&&b.every(r=>r.rects===0),'Repeated main-path rectangle calls removed');
 console.log('Grain cache: exact native pixels, original rect calls',a.map(r=>r.rects),'cached main-context rect calls',b.map(r=>r.rects));
})().catch(e=>{console.error(e);process.exit(1)})
