const fs=require('fs'),path=require('path'),assert=require('node:assert/strict'),crypto=require('crypto');
const {createCanvas,Image:NativeImage,Path2D,DOMMatrix}=require('@napi-rs/canvas');
// Paired actual portable East village render benchmark using native Canvas and stand-in DOM. Host timing, not browser or device FPS.
const file=process.argv[2],out=process.argv[3];if(!file||!out)throw Error('Usage: node bharat/dev/sindh_gateway_native_performance_audit.cjs <portable.html> <output-dir>');fs.mkdirSync(out,{recursive:true});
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
 // Paired same-page native Canvas draws, actual East village zoom and
 // packed state, with the old source and prewarmed replacement alternating.
 newGame(0,1,0,1);started=true;paused=true;layout();while(openingLocked())dismissStory();S.reveal=1;
 let V=arrivalVillages();const east=V[1],source=sindhGatewayRelief;
 assert(sindhGatewayReliefCache?.art===ART.grandGateway,'Expected startup-prepared cache');
 z=1.7;look(east.x,east.y+28);fog();paintFog();ui(true);draw(1);
 const packed=pack(),cache=sindhGatewayReliefCache.canvas,results={old:[],current:[]};
 for(let r=0;r<10;r++)for(const mode of r%2?['current','old']:['old','current']){
  sindhGatewayRelief=mode==='current'?source:art=>art;
  draw(1);
  for(let i=0;i<8;i++){
   const t=performance.now();draw(1);results[mode].push(performance.now()-t)
  }
 }
 sindhGatewayRelief=source;
 assert(packed===pack()&&cache===sindhGatewayReliefCache.canvas,'Visual audit leaves packed state and cache exact');
 const stats=list=>{const a=list.slice().sort((x,y)=>x-y),q=f=>a[Math.floor(f*(a.length-1))];return {n:a.length,mean:a.reduce((s,v)=>s+v,0)/a.length,median:q(.5),p95:q(.95),max:a.at(-1)}};
 console.log('390x844 native Canvas whole scene, stable gate cache',cache.width*cache.height*4,'bytes, exact pack:',JSON.stringify(Object.fromEntries(Object.entries(results).map(([k,v])=>[k,stats(v)]))));
 assert(!missing.length&&Object.keys(BH_PREVIEW_ASSETS).length===59);
})()`;
new Function(...Object.keys(args),code)(...Object.values(args)).catch(e=>{console.error(e);process.exit(1)});
