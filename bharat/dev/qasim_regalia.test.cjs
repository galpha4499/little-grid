const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),{createCanvas}=require('@napi-rs/canvas');
const src=fs.readFileSync(path.join(__dirname,'qasim_regalia.js'),'utf8'),file=fs.existsSync(path.join(__dirname,'../index.html'))?path.join(__dirname,'../index.html'):'/tmp/royal-regalia-v51/after.html',h=fs.readFileSync(file,'utf8');
assert(h.includes("if(k==='qasim'&&j===1)qasimBanner(pos,m,now)"));
assert(h.includes("kind=k==='qasim'&&j!==0?'uhorse':k"));
const old=h.indexOf('function drawHistoricalMotion('),end=h.indexOf('function historicalWagonMotion(',old);
assert.equal((h.slice(old,end).match(/qasimBanner\(/g)||[]).length,1,'Expected one existing escort banner');
new Function('assert','createCanvas',`const TAU=Math.PI*2;let x;`+src+`
 let minX=Infinity,minY=Infinity,maxX=-Infinity,maxY=-Infinity;
 for(let b=0;b<16;b++)for(let frame=0;frame<12;frame++){
  const p={x:56,y:56,j:1},m={yaw:b*TAU/16,phase:frame/12,moving:frame>0};
  const before=JSON.stringify([p,m]),cv=createCanvas(120,120);x=cv.getContext('2d');
  qasimBanner(p,m,frame/12);
  assert.equal(JSON.stringify([p,m]),before,'Render changed escort state');
  const d=x.getImageData(0,0,120,120).data;
  let count=0;
  for(let i=0;i<d.length;i+=4)if(d[i+3]>12){const px=(i/4)%120-56,py=Math.floor((i/4)/120)-56;count++;minX=Math.min(minX,px);maxX=Math.max(maxX,px);minY=Math.min(minY,py);maxY=Math.max(maxY,py)}
  assert(count>25,'Cloth disappeared');assert.equal(x.globalAlpha,1,'Canvas state leaked');
 }
 assert(minX>=-2&&maxX<=14&&minY>=-41&&maxY<=-10,'Regalia exceeds previous small visual envelope');
 console.log('Original standard: 192 native pose renders, within prior banner envelope ['+[minX,minY,maxX,maxY]+'], one Qasim escort, no state mutation PASS');
 `)(assert,createCanvas)
