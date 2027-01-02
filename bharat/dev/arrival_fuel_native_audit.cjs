const fs=require('fs'),path=require('path'),assert=require('node:assert/strict'),crypto=require('crypto');
const {createCanvas,Image:NativeImage,Path2D,DOMMatrix}=require('@napi-rs/canvas');
// Actual portable HTML + native Canvas and stand-in DOM, not a browser or device test.
const file=process.argv[2],out=process.argv[3];if(!file||!out)throw Error('Usage: node bharat/dev/continuous_offline_render_check.cjs <portable.html> <output-dir>');fs.mkdirSync(out,{recursive:true});
const h=fs.readFileSync(file,'utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]),[assets,e,u]=scripts;assert(scripts.length===3);
const width=+process.argv[4],height=+process.argv[5];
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
 let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
 newGame(0,1,0,1);started=true;paused=false;sel=[];mode=null;boxMode=false;layout();delete view.ord;
 while(openingLocked())dismissStory();
 const V=arrivalVillages(),v=V[0],A=()=>S.u.filter(u=>u.s===0&&!ANCIENT.has(u.k)&&!civ(u.k)&&armed(u.k)&&u.hp>0);
 send(A(),v.x+20,v.y+45,'attack');
 for(let i=0;i<4200&&!S.sc.secured[0]&&S.won==null;i++)tick(.1);
 assert(S.sc.secured[0]&&arrivalWorksPending());
 while(S.dialogue.length&&!S.dialogue[0].text.includes('oil seep'))dismissStory();
 const frames=[];
 for(let i=0;i<8&&S.dialogue.length&&arrivalWorksPending();i++){
  const d=S.dialogue[0],target=storyFocus(d);assert(target);cineFrame(10000+i*1000);paintFog();ui(true);draw(1);
  const frame='frame-'+i+'.png';
  write(frame,cv.toBuffer('image/png'));frames.push({frame,speaker:d.speaker,text:d.text,control:d.releaseWorks?'Begin rebuilding':'Continue',target:target.target,z,cx,cy});
  dismissStory();
 }
 // Existing actual well after release, no reveal.
 const well=mine(0,'well')[0];assert(well&&well.x===560&&well.y===1075);z=innerWidth<500?1.8:2;look(well.x,well.y);paintFog();ui(true);draw(1);write('well.png',cv.toBuffer('image/png'));
 frames.push({frame:'well.png',speaker:'Existing world',text:'The actual oil well at (560,1075), under construction only after final acknowledgment.',control:'Construction released',cx,cy,z});
 assert(!missing.length,'non-embedded asset');write('frames.json',JSON.stringify(frames,null,2));console.log(innerWidth,innerHeight,'first secured',S.t,'frames',frames.length,JSON.stringify(frames));
})()`;
new Function(...Object.keys(args),code)(...Object.values(args)).catch(e=>{console.error(e);process.exit(1)});
