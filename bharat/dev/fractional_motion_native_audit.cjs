// Optional native profiling, not a physical browser benchmark.
const fs=require('fs'),path=require('path'),assert=require('node:assert/strict');
const {createCanvas,Image:NativeImage,Path2D,DOMMatrix}=require('@napi-rs/canvas');
const file=process.argv[2]||'bharat/index.html',out=process.argv[3]||'motion-audit',root=process.argv[4]||path.dirname(path.resolve(file));fs.mkdirSync(out,{recursive:true});
const h=fs.readFileSync(file,'utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]),[e,u]=scripts;assert(scripts.length===2);
const width=390,height=844;
function dom(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},addEventListener(){},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const cv=Object.assign(createCanvas(width,height),dom('cv'));
const mini=Object.assign(createCanvas(192,220),dom('mini'));
const map=new Map([['#cv',cv],['#mini',mini]]);
const document={querySelector(q){if(!map.has(q))map.set(q,dom(q.slice(1)));return map.get(q)},createElement(k){return k==='canvas'?createCanvas(1,1):dom(k)},body:dom('body'),hidden:false,title:'',addEventListener(){}};
const missing=[];class Image extends NativeImage{set src(s){if(typeof s!=='string'){missing.push(String(s));throw Error('bad image '+s)}if(s.startsWith('data:'))super.src=Buffer.from(s.slice(s.indexOf(',')+1),'base64');else try{super.src=fs.readFileSync(path.join(root,s))}catch(e){missing.push(s);throw e}}get src(){return super.src}get naturalWidth(){return this.width}}
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,v)},removeItem(k){this.data.delete(k)}};
let clock=1000;const args={missing,fetch:(url)=>{if(typeof url!=='string')throw Error('bad asset');if(url.startsWith('data:'))return global.fetch(url);return Promise.resolve(new Response(fs.readFileSync(path.join(root,url))))},performance:{now:()=>clock},setClock:t=>{clock=t},window:{},document,Image,Path2D,DOMMatrix,CanvasRenderingContext2D:Object.getPrototypeOf(cv.getContext('2d')).constructor,localStorage,
 matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},assert,write:(n,buf)=>fs.writeFileSync(path.join(out,n),buf),text:(n,s)=>fs.writeFileSync(path.join(out,n),s),
 innerWidth:width,innerHeight:height,devicePixelRatio:1,perf:()=>performance.now()};

// Deterministic renderer-only temporal samples. Compare held pose pan against
// walking samples, after accounting for known world-to-screen translation.
// Alpha-premultiplied RGB against transparent background excludes changes in
// terrain, lighting, combat and HUD. Residual includes resampling error and,
// for walking, intentional stride differences: report, not a universal gate.
const code=e+'\n'+u.slice(0,u.indexOf('let resumed=false'))+`
return (async()=>{
 await artReady;for(let i=0;i<100&&!Object.values(PAST).every(q=>q.i);i++)await new Promise(r=>setTimeout(r,40));
 assert(Object.values(PAST).every(q=>q.i),'Historical art decoded');
 let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
 newGame(0,1,0,2,true);while(S.dialogue?.length)dismissStory();started=true;paused=false;sel=[];S.reveal=1;layout();
 const before=pack(),N=48,w=220,h=180,left=85,top=270;
 const stats=a=>{let b=[...a].sort((a,b)=>a-b);return {mean:+(a.reduce((x,y)=>x+y,0)/a.length).toFixed(4),p50:+b[Math.floor(b.length*.5)].toFixed(4),p95:+b[Math.floor(b.length*.95)].toFixed(4),max:+b.at(-1).toFixed(4)}};
 const alphaGeom=d=>{let mass=0,cx=0,cy=0;for(let j=0;j<h;j++)for(let i=0;i<w;i++){const a=d[(j*w+i)*4+3]/255;mass+=a;cx+=i*a;cy+=j*a}assert(mass>5,'non-empty sample');return {mass,cx:cx/mass,cy:cy/mass}}
 const channel=(d,i,j,k)=>{if(i<0||j<0||i>=w||j>=h)return 0;let p=(j*w+i)*4;return k===3?d[p+3]/255:d[p+k]*d[p+3]/65025};
 const aligned=(prev,curr,dx,dy)=>{
  let diff=0,den=0;for(let j=0;j<h;j++)for(let i=0;i<w;i++){
   let a=i-dx,b=j-dy,r=Math.floor(a),s=Math.floor(b),u=a-r,v=b-s;
   for(let k=0;k<4;k++){let p=(1-u)*(1-v)*channel(prev,r,s,k)+u*(1-v)*channel(prev,r+1,s,k)+(1-u)*v*channel(prev,r,s+1,k)+u*v*channel(prev,r+1,s+1,k),q=channel(curr,i,j,k);diff+=Math.abs(p-q);if(k===3)den+=Math.max(p,q)}
  }return diff/(4*Math.max(1,den))
 };
 const kinds=['sspear','sbow','uspear','ubow','surya','parimal'];
 const rows=[];
 for(const k of kinds)for(const zoom of [1.17,1.53,1.88])for(const mode of ['held','pan','walk']){
  const orig=S.u.find(u=>u.k===k)||{i:1001,s:k.startsWith('u')?1:0,k,h:4,a:Math.PI};
  const u={...orig,i:orig.i,k,h:2,a:Math.PI/2,show:0,att:0,cd:0,mv:mode==='walk'?1:0,panic:0,fly:null,boat:0,ride:null,rope:null,hp:maxHp(orig.s,k)};
  const ox=500,oy=1100,oldT=S.t,drifts=[],res=[],mass=[],cx=[],cy=[];let prev=null;
  for(let f=0;f<N;f++){
   const t0=12+(mode==='walk'?f/30:0),ax=ox+(mode==='walk'?f*.8:0),ay=oy;
   const panX=mode==='pan'?f*.23:0,panY=mode==='pan'?f*.17:0;
   u.x=u.px=ax;u.y=u.py=ay;S.t=t0;t=t0;setClock(1000+f*1000/30);
   x.save();x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,cv.width,cv.height);
   const tx=left+w/2-zoom*ax-panX,ty=top+h/2-zoom*ay-panY;
   x.setTransform(zoom,0,0,zoom,tx,ty);
   drawUnit(u,1);
   x.restore();
   const d=x.getImageData(left,top,w,h).data,q=alphaGeom(d);
   if(prev)res.push(aligned(prev,d,mode==='pan'?-.23:0,mode==='pan'?-.17:0));
   prev=d;mass.push(q.mass);cx.push(q.cx+panX);cy.push(q.cy+panY);
  }
  S.t=oldT;
  const mu=mass.reduce((a,b)=>a+b,0)/mass.length;
  rows.push({k,zoom,mode,alignedResidual:stats(res),alphaMassRelativeRange:+((Math.max(...mass)-Math.min(...mass))/mu).toFixed(4),centroidXRange:+(Math.max(...cx)-Math.min(...cx)).toFixed(3),centroidYRange:+(Math.max(...cy)-Math.min(...cy)).toFixed(3)});
 }
 assert.equal(pack(),before,'Renderer fixture did not mutate saved campaign');assert(!missing.length,'Missing assets '+missing);
 text('motion-stability.json',JSON.stringify({engine:'native software Canvas at DPR1; not browser',framesPerCase:N,metric:'mean normalized absolute premultiplied RGBA residual under known translation; interpolation contributes baseline error',rows},null,2));
 for(const q of rows)console.log(q.k,q.zoom,q.mode,q.alignedResidual.p50,q.alignedResidual.p95,q.alphaMassRelativeRange,q.centroidXRange,q.centroidYRange);
})()`;
new Function(...Object.keys(args),code)(...Object.values(args)).catch(e=>{console.error(e);process.exit(1)});
