const fs=require('fs'),path=require('path'),assert=require('node:assert/strict'),crypto=require('crypto');
const {createCanvas,Image:NativeImage,Path2D,DOMMatrix}=require('@napi-rs/canvas');
// Actual portable HTML + native Canvas and stand-in DOM, not a browser or device test.
const file=process.argv[2],out=process.argv[3];if(!file||!out)throw Error('Usage: node bharat/dev/continuous_offline_render_check.cjs <portable.html> <output-dir>');fs.mkdirSync(out,{recursive:true});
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
 // Reveal only for art inspection; actual scenario layout and worker jobs are untouched.
 newGame(0,1,0,1);started=true;paused=true;layout();look(230,1000);for(let i=0;i<3;i++)dismissStory();S.reveal=1;paused=false;
 for(let i=0;i<100;i++)tick(.1);
 let V=arrivalVillages();snap('river.png',V[0].x+20,V[0].y+48,1.7);snap('east.png',V[1].x,V[1].y+28,1.7);
 const farm=S.b.find(b=>b.k==='farm'&&b.traditional&&S.u.some(u=>u.o?.id===b.i&&u.at&&u.dig));
 if(farm){snap('workers-a.png',farm.x,farm.y,2.15);for(let i=0;i<4;i++)tick(.1);snap('workers-b.png',farm.x,farm.y,2.15);console.log('farm workers',S.u.filter(u=>u.o?.id===farm.i&&u.at).map(u=>u.i))}
 newGame(0,1,0,2,true);started=true;paused=false;sel=[];S.reveal=1;const fort=byId.get(S.sc.fort);snap('royal.png',fort.x,fort.y,2.15);
 const bases=S.sc.finalBases.map(id=>byId.get(id));assert(bases.length===2);snap('camp.png',bases[0].x,bases[0].y,1.7);snap('outpost.png',bases[1].x,bases[1].y,2.15);
 const helicopter=S.u.find(u=>u.s===0&&u.k==='heli');assert(helicopter);snap('helicopter.png',helicopter.x,helicopter.y,2.15);assert(heliRenderCache.size>0&&heliRenderCache.size<=12,'Helicopter layer decode or bounded cache failed');
 assert(!missing.length,'non-embedded image loads attempted: '+missing);assert(ART.grandTemple&&ART.grandGateway);if(BH_PREVIEW_ASSETS['deviTemple.webp'])assert(ART.deviTemple&&ART.deviTemple.width===132&&ART.deviTemple.height===180,'Refined Devi temple failed offline decode');if(BH_PREVIEW_ASSETS['pastTownLife.webp'])assert(ART.pastTownLife,'Period house variants failed offline decode');if(BH_PREVIEW_ASSETS['royalResidence.webp'])assert(ART.royalResidence&&ART.royalResidence.width===132&&ART.royalResidence.height===180,'Royal residence failed offline decode');assert(Object.values(PAST).every(q=>q.i));console.log('offline actual embedded game: both maps rendered, all historical atlases loaded, zero external image attempts',Object.keys(BH_PREVIEW_ASSETS).length);
})()`;
new Function(...Object.keys(args),code)(...Object.values(args)).catch(e=>{console.error(e);process.exit(1)});
