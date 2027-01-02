const fs=require('fs'),path=require('path'),assert=require('node:assert/strict'),crypto=require('crypto');
const {createCanvas,Image:NativeImage,Path2D,DOMMatrix}=require('@napi-rs/canvas');
// Native Canvas north temple 390x844 benchmark, host results, not browser/device FPS.
const file=process.argv[2],out=process.argv[3];if(!file||!out)throw Error('Usage: node bharat/dev/multan_precinct_native_performance_audit.cjs <portable.html> <output-dir>');fs.mkdirSync(out,{recursive:true});
const h=fs.readFileSync(file,'utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]),[assets,e,u]=scripts;assert(scripts.length===3);
const width=390,height=844;
function dom(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},addEventListener(){},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const cv=Object.assign(createCanvas(width,height),dom('cv'));
const mini=Object.assign(createCanvas(192,220),dom('mini'));
const map=new Map([['#cv',cv],['#mini',mini]]);
const document={querySelector(q){if(!map.has(q))map.set(q,dom(q.slice(1)));return map.get(q)},createElement(k){return k==='canvas'?createCanvas(1,1):dom(k)},body:dom('body'),hidden:false,title:'',addEventListener(){}};
const missing=[]; class Image extends NativeImage{set src(s){if(typeof s!=='string'||!s.startsWith('data:')){missing.push(String(s));throw Error('non-embedded image '+s)} super.src=Buffer.from(s.slice(s.indexOf(',')+1),'base64')}get src(){return super.src}get naturalWidth(){return this.width}}
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,v)},removeItem(k){this.data.delete(k)}};
const args={missing,fetch:(url,...args)=>{if(typeof url!=='string'||!url.startsWith('data:')){missing.push(String(url));return Promise.reject(Error('non-embedded fetch'))}return global.fetch(url,...args)},window:{},document,Image,Path2D,DOMMatrix,CanvasRenderingContext2D:Object.getPrototypeOf(cv.getContext('2d')).constructor,localStorage,
 matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},assert,write:(n,buf)=>fs.writeFileSync(path.join(out,n),buf),
 innerWidth:width,innerHeight:height,devicePixelRatio:1};

const code=assets+'\n'+e+'\n'+u.slice(0,u.indexOf('let resumed=false'))+`
return (async()=>{
 await artReady;for(let i=0;i<100&&(!Object.values(PAST).every(q=>q.i)||PEOPLE.slice(1,6).filter(Boolean).length<5);i++)await new Promise(r=>setTimeout(r,125));
 assert(Object.values(PAST).every(q=>q.i),'Historical art decode');
 const snap=(file,a,b,zoom=1.7)=>{z=zoom;look(a,b);fog();paintFog();ui(true);draw(1);write(file,cv.toBuffer('image/png'))};
 // Whole native 390×844 northern court scene, prewarmed before timing.
 newGame(0,1,0,2,true);started=true;paused=true;sel=[];S.reveal=1;layout();
 const fort=byId.get(S.sc.fort);z=1.7;look(fort.x,fort.y);fog();paintFog();ui(true);
 const t0=performance.now();draw(1);const cold=performance.now()-t0;
 const cache=paintCache.get('north-multan-sun-court-v1'),sprite=sunTempleCache.canvas,packed=pack(),samples=[];
 for(let n=0;n<10;n++){draw(1);for(let i=0;i<8;i++){const t=performance.now();draw(1);samples.push(performance.now()-t)}}
 assert(cache===paintCache.get('north-multan-sun-court-v1')&&sprite===sunTempleCache.canvas&&pack()===packed,'No repeated court painting or state change');
 const a=samples.slice().sort((a,b)=>a-b),q=f=>a[Math.floor(f*(a.length-1))];
 console.log(JSON.stringify({native:'390x844 host canvas, not browser FPS',monumental:!!sunTempleCache.monumental,courtBytes:cache.width*cache.height*4,spriteBytes:sprite.width*sprite.height*4,cold,n:a.length,mean:a.reduce((s,v)=>s+v,0)/a.length,median:q(.5),p95:q(.95),max:a.at(-1),exactPack:true,assets:Object.keys(BH_PREVIEW_ASSETS).length}));
 assert(!missing.length&&Object.keys(BH_PREVIEW_ASSETS).length===59);
})()`;
new Function(...Object.keys(args),code)(...Object.values(args)).catch(e=>{console.error(e);process.exit(1)});
