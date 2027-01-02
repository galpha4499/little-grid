// Native software Canvas only, actual Riverside contact and compact village art; no browser claim.
// node bharat/dev/riverside_visual_native_review.cjs bharat/index.html bharat outdir
const fs=require('fs'),path=require('path'),assert=require('node:assert/strict');
const {createCanvas,Image:NativeImage,Path2D,DOMMatrix}=require('@napi-rs/canvas');
const [file,root,out]=process.argv.slice(2);if(!out)throw Error('usage: <html> <asset root> <outdir>');
fs.mkdirSync(out,{recursive:true});
const h=fs.readFileSync(file,'utf8'),[engine,controller]=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
const width=390,height=844;
function dom(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},addEventListener(){},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const cv=Object.assign(createCanvas(width,height),dom('cv')),mini=Object.assign(createCanvas(192,220),dom('mini')),elements=new Map([['#cv',cv],['#mini',mini]]);
const document={querySelector(q){if(!elements.has(q))elements.set(q,dom(q.slice(1)));return elements.get(q)},createElement(k){return k==='canvas'?createCanvas(1,1):dom(k)},body:dom('body'),hidden:false,title:'',addEventListener(){}};
const missing=[];class Image extends NativeImage{set src(s){try{super.src=s.startsWith('data:')?Buffer.from(s.slice(s.indexOf(',')+1),'base64'):fs.readFileSync(path.join(root,s))}catch(e){missing.push(s);throw e}}get src(){return super.src}get naturalWidth(){return this.width}}
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,v)},removeItem(k){this.data.delete(k)}};
let clock=1000;const args={width,height,missing,window:{},document,Image,Path2D,DOMMatrix,CanvasRenderingContext2D:Object.getPrototypeOf(cv.getContext('2d')).constructor,localStorage,matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},assert,write:(n,buf)=>fs.writeFileSync(path.join(out,n),buf),innerWidth:width,innerHeight:height,devicePixelRatio:1,performance:{now:()=>clock},advance:()=>clock+=16.667};
const code=engine+'\n'+controller.slice(0,controller.indexOf('let resumed=false'))+`
return(async()=>{
 await artReady;for(let i=0;i<100&&(!Object.values(PAST).every(q=>q.i)||PEOPLE.slice(1,6).filter(Boolean).length<5);i++)await new Promise(r=>setTimeout(r,125));
 assert(Object.values(PAST).every(q=>q.i));
 let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
 newGame(0,1,0,2,true);started=true;paused=false;sel=[];mode=null;layout();
 while(S.dialogue?.length)dismissStory();
 const para=S.u.find(u=>u.s===0&&u.k==='para'),valid=()=>typeof riversideIntent==='function'?riversideIntent([para]):riversideVisible()&&!riversideReason(para);
 send([para],590,910,'move');
 for(let i=0;i<600&&!valid();i++){tick(.1);while(S.dialogue?.length)dismissStory()}
 assert(valid(),'Actual grounded nearby Para reached visible site');
 sel=[];z=1.7;look(590,875+15);fog();paintFog();ui(true);draw(1);
 write('before-riverside.png',cv.toBuffer('image/png'));
 if(typeof secureRiverside==='function'){assert(secureRiverside([para]))}
 else{const r=liberateRiverside(para);assert(r&&typeof r!=='string')}
 const v=byId.get(S.sc.riversideLiberated);assert(v?.s===0&&v.x===590&&v.y===875);
 sel=[];fog();paintFog();ui(true);const packed=pack();draw(1);write('after-riverside.png',cv.toBuffer('image/png'));
 assert(packed===pack()&&!missing.length);
 const data={contact:[para.x,para.y],cityId:v.i,center:[v.x,v.y],ownership:v.s,realHomes:district(v).blocks.length,farms:S.b.filter(b=>b.k==='farm'&&b.city===v.i).length,cache:[paintCache.get('period-market-courtyard-textiles-v1').width,paintCache.get('period-market-courtyard-textiles-v1').height],missing};
 const variant=riversideVillageArt,calls={};
 for(const k of ['defaultMajor','compact']){
  riversideVillageArt=k==='compact'?variant:()=>false;
  let n=0,old=x.drawImage;x.drawImage=function(...a){n++;return old.apply(x,a)};
  try{drawCity(v)}finally{x.drawImage=old}calls[k]=n
 }
 riversideVillageArt=variant;assert(pack()===packed);data.centerDrawCalls=calls;data.exactPack=true;
 write('riverside-native.json',JSON.stringify(data,null,2));console.log(data)
})()`;
new Function(...Object.keys(args),code)(...Object.values(args)).catch(e=>{console.error(e);process.exit(1)});
