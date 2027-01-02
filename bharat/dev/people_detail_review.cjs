const fs=require('fs'),assert=require('node:assert/strict'),{createCanvas,Image}=require('@napi-rs/canvas');
const [baseline,candidate,output]=process.argv.slice(2);
assert(baseline&&candidate&&output,'Expected baseline and candidate bharat/ directories and output PNG');
const h=fs.readFileSync(candidate+'/index.html','utf8'),meta=JSON.parse(h.match(/\nconst PAST=(\{.*\})\n/)[1]),code=h.slice(h.indexOf('function pastSheet(k,s)'),h.indexOf('// Ground covered since'));
async function renderer(root,k){
 const q=meta[k],im=new Image;im.src=fs.readFileSync(root+'/past/'+q.f+'.webp');await im.decode();
 const PAST={[k]:{...q,i:[im,0]}},fn=new Function('PAST','document',`const SOLDIER=.65,clamp=(v,a,b)=>Math.max(a,Math.min(b,v));${code}return pastFrame`)(PAST,{createElement:()=>createCanvas(1,1)});
 return (g,act,i,b,a,y)=>fn(g,k,q.side||0,act,i,b,a,y)
}
const yy=(p,i)=>p[i]*.2126+p[i+1]*.7152+p[i+2]*.0722;
function edges(a,b,w,h,out){
 for(let y=1;y<h-1;y++)for(let x=1;x<w-1;x++){
  const i=(y*w+x)*4,j=i+4,k=i+w*4;
  if(a[i+3]<180||a[j+3]<180||a[k+3]<180)continue;
  out.before+=Math.hypot(yy(a,j)-yy(a,i),yy(a,k)-yy(a,i));out.after+=Math.hypot(yy(b,j)-yy(b,i),yy(b,k)-yy(b,i));out.n++;
  out.absDelta+=Math.abs(yy(a,i)-yy(b,i))
 }
}
(async()=>{
 const sheet=createCanvas(780,970),g=sheet.getContext('2d');
 g.imageSmoothingQuality='high';g.fillStyle='#223229';g.fillRect(0,0,780,970);g.textAlign='center';
 g.fillStyle='#dfc690';g.font='bold 23px Georgia';g.fillText('Sindh 711 · clarity study',390,32);
 g.font='15px sans-serif';g.fillText('Actual game frame renderer • original scale and silhouettes',390,58);
 g.font='bold 17px Georgia';g.fillText('Original',196,88);g.fillText('Refined',586,88);
 for(const [row,k] of ['sbow','ubow','surya','parimal'].entries()){
  const old=await renderer(baseline,k),cur=await renderer(candidate,k),q=meta[k],P=[];
  for(const act of Object.keys(q.r))for(const b of [0,4,8,12])P.push([act,Math.min(1,q.r[act][1]-1),b]);
  for(const [name,z,dpr,offset] of [['desktop',1.5,1,0],['phone',2,2,0],['fractional-low',1.35,1,.25],['fractional-mid',1.7,2,.5],['fractional-high',2.25,2,.75]]){
   const stat={before:0,after:0,n:0,absDelta:0};
   for(const [act,f,b] of P){
    const get=render=>{const c=createCanvas(84*dpr,84*dpr),x=c.getContext('2d');x.imageSmoothingQuality='high';x.scale(z*dpr,z*dpr);render(x,act,f,b,(48+offset)/z,(52+offset)/z);return x.getImageData(0,0,c.width,c.height).data};
    edges(get(old),get(cur),84*dpr,84*dpr,stat)
   }
   console.log(JSON.stringify({k,name,z,dpr,offset,n:stat.n,gradientBefore:stat.before/stat.n,gradientAfter:stat.after/stat.n,gainPct:100*(stat.after-stat.before)/stat.before,meanVisibleDelta:stat.absDelta/stat.n}));
  }
  const label={surya:'Surya Devi',parimal:'Parimal Devi',sbow:'Sindhi archer',ubow:'Umayyad archer'}[k],y=117+row*205;
  g.font='bold 18px Georgia';g.fillStyle='#dfc690';g.fillText(label,390,y);
  for(const [col,R] of [old,cur].entries()){
   const x=26+col*390;
   g.fillStyle='#4a6043';g.beginPath();g.roundRect(x,y+12,338,168,8);g.fill();
   for(const [idx,z] of [2,6].entries()){
    const dx=x+86+idx*153,dy=y+136;g.save();g.translate(dx+14,dy);g.scale(z,z);R(g,q.r.attack?'attack':'walk',Math.min(2,(q.r.attack||q.r.walk)[1]-1),12,0,0);g.restore();
    g.fillStyle='#d3c8a8';g.font='12px sans-serif';g.fillText(idx?'6× inspection':'2× camera',dx,y+160)
   }
  }
 }
 g.fillStyle='#d4c7a6';g.font='13px sans-serif';g.fillText('Alpha-exact offline detail recovery. No runtime filter.',390,955);
 fs.writeFileSync(output,sheet.toBuffer('image/png'))
})().catch(e=>{console.error(e);process.exitCode=1});
