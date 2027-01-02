// Uses the real current atlas renderer rather than invented sprite cropping.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),crypto=require('node:crypto'),{createCanvas,Image}=require('@napi-rs/canvas');
const html=fs.readFileSync('bharat/index.html','utf8'),regex=/\nconst PAST=(\{.*\})\n/,meta=JSON.parse(html.match(regex)[1]);
const code=html.slice(html.indexOf('function pastSheet(k,s)'),html.indexOf('// Ground covered since'));
const hash=p=>crypto.createHash('sha256').update(p).digest('hex');
const dims={sbow:[704,1398,320,'92cbf9803e2348bf0fb83d9d114bc369b2b50e2408482bdb508551453e956936'],ubow:[1088,794,288,'04e18316af282807295ad226c904436578a2e5f1626218a90864ae91b69fd329']};
async function renderer(root){
 const PAST={};for(const k of Object.keys(dims)){const q=meta[k],src=path.join(root,'past',q.f+'.webp'),im=new Image;im.src=fs.readFileSync(src);await im.decode();PAST[k]={...q,i:[im,0]}}
 const render=new Function('PAST','document',`const SOLDIER=.65,clamp=(v,a,b)=>Math.max(a,Math.min(b,v));${code}return pastFrame`)(PAST,{createElement:()=>createCanvas(1,1)});
 return {PAST,render}
}
async function paints(root){
 const {PAST,render}=await renderer(root),cv=createCanvas(390,844),g=cv.getContext('2d'),draw=g.drawImage.bind(g),calls=[];
 g.drawImage=(q,...a)=>{calls.push(a);return draw(q,...a)};
 for(const [k,[w,h,n,digest]] of Object.entries(dims)){
  const q=PAST[k],im=q.i[0],j=JSON.parse(fs.readFileSync(path.join(root,'past',q.f+'.json'),'utf8'));
  assert.equal(im.width,w);assert.equal(im.height,h);assert.equal(q.c.length,n*6);
  assert.equal(hash(fs.readFileSync(path.join(root,'past',q.f+'.json'))),digest);
  assert.deepEqual(q.c,j.cells.flat());assert.equal(q.px,j.px);assert.deepEqual(q.r,j.rows);
  for(const [act,[start,len]] of Object.entries(q.r))for(let f=0;f<len;f++)for(let ang=0;ang<16;ang++){
   const x=194,y=422,m=.65/q.px,i=((start+f)*16+ang)*6,c=q.c;
   render(g,k,k==='sbow'?0:1,act,f,ang,x,y);
   assert.deepEqual(calls.at(-1),[...c.slice(i,i+4),x-c[i+4]*m,y-c[i+5]*m,c[i+2]*m,c[i+3]*m]);assert(!q.i[1]);
  }
 }
 assert.equal(calls.length,608);assert(g.getImageData(0,0,390,844).data.some((v,i)=>i%4===3&&v>0),'actual native pixels decoded');
 return calls
}
(async()=>{const candidate='bharat',baseline=process.argv[2],preview=process.argv[3],calls=await paints(candidate);
if(baseline)assert.deepEqual(calls,await paints(baseline));
if(baseline&&preview){
 const old=await renderer(baseline),cur=await renderer(candidate),cv=createCanvas(780,720),g=cv.getContext('2d');
 g.fillStyle='#526845';g.fillRect(0,0,780,720);g.font='bold 18px sans-serif';g.fillStyle='#fbefd4';g.fillText('Foot bowmen • real inherited frame renderer',20,28);
 for(const [i,label] of ['Before','Refined'].entries()){g.font='bold 14px sans-serif';g.fillText(label,40+i*390,52)}
 for(const [col,R] of [old,cur].entries()){
  // Four existing views/poses, no invented shapes. Top at actual game zoom
  // (2.0), lower review enlargement at 4.0 of the SAME frames.
  for(const [krow,k] of ['sbow','ubow'].entries()){
   for(const [i,[act,frame,bearing]] of [['idle',0,0],['walk',2,4],['attack',1,8],['attack',3,12]].entries()){
    for(const [row,z] of [2,4].entries()){
     const x=col*390+60+i*90,y=100+krow*305+row*132;
     g.save();g.translate(x,y);g.scale(z,z);R.render(g,k,k==='sbow'?0:1,act,frame,bearing,0,0);g.restore();
    }
   }
  }
 }
 g.fillStyle='#f2dfb7';g.font='13px sans-serif';for(const [krow,k] of ['Sindhi','Umayyad'].entries()){
  g.fillText(k+' · native 2× camera',20,132+krow*305);g.fillText(k+' · 4× material inspection',20,267+krow*305)
 }
 fs.writeFileSync(preview,cv.toBuffer('image/png'))
}
console.log('608 actual packed foot archer frame draws: geometry, original anchors, all walk/attack/fall strips, both existing atlas paths and no derived runtime texture PASS.');})().catch(e=>{console.error(e);process.exitCode=1});
