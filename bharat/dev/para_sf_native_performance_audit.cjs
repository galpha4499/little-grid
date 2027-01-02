// Optional native profiling, not a physical browser benchmark.
const fs=require('fs'),path=require('path'),assert=require('node:assert/strict');
const {createCanvas,Image:NativeImage,Path2D,DOMMatrix}=require('@napi-rs/canvas');
const file=process.argv[2],out=process.argv[3],root=process.argv[4]||path.dirname(path.resolve(file));fs.mkdirSync(out,{recursive:true});
const h=fs.readFileSync(file,'utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]),[e,u]=scripts;assert(scripts.length===2);
const width=390,height=844;
function dom(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},addEventListener(){},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const cv=Object.assign(createCanvas(width,height),dom('cv'));
const mini=Object.assign(createCanvas(192,220),dom('mini'));
const map=new Map([['#cv',cv],['#mini',mini]]);
const document={querySelector(q){if(!map.has(q))map.set(q,dom(q.slice(1)));return map.get(q)},createElement(k){return k==='canvas'?createCanvas(1,1):dom(k)},body:dom('body'),hidden:false,title:'',addEventListener(){}};
const missing=[];class Image extends NativeImage{set src(s){if(typeof s!=='string'){missing.push(String(s));throw Error('bad image '+s)}if(s.startsWith('data:'))super.src=Buffer.from(s.slice(s.indexOf(',')+1),'base64');else try{super.src=fs.readFileSync(path.join(root,s))}catch(e){missing.push(s);throw e}}get src(){return super.src}get naturalWidth(){return this.width}}
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,v)},removeItem(k){this.data.delete(k)}};
const args={missing,fetch:(url,...args)=>{if(typeof url!=='string'||!url.startsWith('data:')){missing.push(String(url));return Promise.reject(Error('non-embedded fetch'))}return global.fetch(url,...args)},window:{},document,Image,Path2D,DOMMatrix,CanvasRenderingContext2D:Object.getPrototypeOf(cv.getContext('2d')).constructor,localStorage,
 matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},assert,write:(n,buf)=>fs.writeFileSync(path.join(out,n),buf),text:(n,s)=>fs.writeFileSync(path.join(out,n),s),
 innerWidth:width,innerHeight:height,devicePixelRatio:1,perf:()=>performance.now()};
const code=e+'\n'+u.slice(0,u.indexOf('let resumed=false'))+`
return (async()=>{
 await artReady;for(let i=0;i<100&&(!Object.values(PAST).every(q=>q.i)||PEOPLE.slice(1,6).filter(Boolean).length<5);i++)await new Promise(r=>setTimeout(r,125));
 assert(Object.values(PAST).every(q=>q.i),'Historical art decode');
 let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};

 const summarize=a=>{const b=a.slice().sort((x,y)=>x-y);return {n:a.length,mean:+(a.reduce((x,y)=>x+y,0)/a.length).toFixed(2),p50:+b[Math.floor(.5*b.length)].toFixed(2),p95:+b[Math.floor(.95*b.length)].toFixed(2),max:+b.at(-1).toFixed(2)}};
 const count={hit:0,miss:0};
 const hasDress=typeof paraDressCell==='function';
 if(hasDress){const orig=paraDressCell;paraDressCell=function(source,row,bearing){const key=row*16+bearing;if(paraDressCells.has(key))count.hit++;else count.miss++;return orig(source,row,bearing)}}
 const reset=()=>{count.hit=count.miss=0;if(hasDress)paraDressCells.clear()};
 const cache=()=>({hit:count.hit,miss:count.miss,entries:hasDress?paraDressCells.size:0});
 newGame(0,1,0,2,true);started=true;paused=true;layout();while(openingLocked())dismissStory();S.reveal=1;paused=false;sel=[];
 let P=S.u.filter(q=>q.k==='para'&&!q.s);
 console.log('actual Map2 original Para groups',P.length);
 const chosen=P[0];z=1.7;look(chosen.x,chosen.y);fog();paintFog();ui(true);
 const frame=()=>{const before=pack();const t=perf();draw(1);const ms=perf()-t;assert.equal(pack(),before);return ms};
 reset();const initial=[frame()];for(let i=0;i<8;i++)initial.push(frame());
 console.log('actual static initial and repeated whole draw',summarize(initial),cache());
 const target=king();send(P,target.x+20,target.y+40,'move');
 const route=[];count.hit=count.miss=0;
 for(let i=0;i<100;i++){tick(.1);while(openingLocked())dismissStory();look(chosen.x,chosen.y);fog();paintFog();route.push(frame());}
 console.log('actual route whole native draw',summarize(route),cache(),{heading:chosen.a,pos:[chosen.x,chosen.y],groupCount:P.length});
 // Focused native drawPeople worst-case geometry deliberately represents
 // many simultaneous existing-style squad records, all 16 bearings. Real
 // decoded atlas, real renderer, deterministic fixture visual samples only.
 // The copies are not inserted into gameplay or its save.
 for(const n of [P.length,16,32]){
  reset();
  const groups=Array.from({length:n},(_,i)=>({...P[i%P.length],i:1000+i,leader:i===0?'Hero':null,show:0,a:(i%16)*Math.PI/8,mv:0,x:90+(i%8)*30,y:100+Math.floor(i/8)*35,px:90+(i%8)*30,py:100+Math.floor(i/8)*35}));
  const baseline=pack(),cold=[],warm=[],stress=[],misses=[];
  const one=(frames,rotate=false)=>{
   const start=perf(); x.save();x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,390,844);
   for(let i=0;i<groups.length;i++){
    const u=groups[i],t=S.t+.1*frames;
    // Diverse gait positions and smooth heading changes, one per group.
    u.px=u.x;u.py=u.y;
    const a=u.a+(rotate? .15*Math.sin(frames*.43+i*1.9):0);
    u.a=a;u.x+=.85*Math.sin(a);u.y-=.574*.85*Math.cos(a);u.mv=1;
    drawPeople(u,u.x,u.y,(frames%10)/10,false);
   }
   x.restore();
   return perf()-start
  };
  // Rendering clock interpolation is bounded; advance only the view-time
  // sample using the original S.t and restore it after each measured draw.
  function stage(f,rotate){const saveT=S.t;S.t+=f*.065;const ms=one(f,rotate);S.t=saveT;return ms}
  const startMiss=count.miss;
  for(let i=0;i<12;i++)cold.push(stage(i,false));
  const coldCache=cache();
  for(let i=12;i<60;i++){const prev=count.miss;warm.push(stage(i,false));misses.push(count.miss-prev)}
  const warmCache=cache();
  for(let i=60;i<120;i++)stress.push(stage(i,true));
  assert.equal(pack(),baseline,'render-only fixture changed actual campaign');
  console.log('focused',n,'groups 5 members each',{'cold':summarize(cold),'warm':summarize(warm),'rotate':summarize(stress),coldCache,warmCache,stressCache:cache(),steadyMisses:summarize(misses)});
 }
 assert(!missing.length,'missing assets: '+missing);
})()`;
new Function(...Object.keys(args),code)(...Object.values(args)).catch(e=>{console.error(e);process.exit(1)});
