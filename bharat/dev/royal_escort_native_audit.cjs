// Native software Canvas only, actual Map2 royal rescue; no browser claim.
// node bharat/dev/royal_escort_native_audit.cjs bharat/index.html bharat outdir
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
 let h=royalHome(),K=king(),f=byId.get(S.sc.fort),ids=S.u.filter(u=>!u.s&&u.k==='para').map(u=>u.i),
 P=()=>S.u.filter(u=>ids.includes(u.i)&&u.hp>0),A=()=>S.u.filter(u=>!u.s&&!civ(u.k)&&!VIPS.includes(u.k)&&u.k!=='dahir'&&armed(u.k)&&u.hp>0),phase=0,actAt=0,contact=0;
 for(let i=0;i<1100&&S.won==null&&!S.sc.safe;i++){
  tick(.1);const X=S.sc;
  if(X.met&&!contact)contact=S.t;
  if(contact&&S.t-contact>11)break;
  if(S.t<actAt)continue;actAt=S.t+1;
  if(phase===0){if(!X.dahirMet){send(A(),K.x+20,K.y+40,'attack');continue}phase=1;send(P(),h.x,h.y+65,'move')}
  if(phase===1&&X.dahirSafe){phase=2;send(P(),f.x+10,f.y+55,'move')}
  if(phase===2&&X.met){phase=3;send(P(),h.x,h.y+65,'move')}
 }
 assert(phase===3&&currentRoyalEscort());const p=currentRoyalEscort(),L=S.u.filter(u=>VIPS.includes(u.k));
 sel=[];z=1.8;look(p.x,p.y);fog();paintFog();S.dialogue=[];ui(true);
 // Same actual world and camera, only marker function toggled for comparison.
 const marker=drawRoyalEscortMark,before=pack();drawRoyalEscortMark=()=>false;draw(1);write('without-escort-marker.png',cv.toBuffer('image/png'));
 drawRoyalEscortMark=marker;draw(1);write('royal-escort-marker.png',cv.toBuffer('image/png'));
 assert.equal(pack(),before,'Draw must not change campaign');
 const b=eased.get(p),info={map:2,t:S.t,escort:p.i,position:[p.x,p.y],renderPosition:[b.x,b.y],gap:L.map(v=>gap(v,p)),view:[width,height],z,cx,cy,missing};assert(!missing.length);
 write('escort-native.json',JSON.stringify(info,null,2));console.log(info)
})()`;
new Function(...Object.keys(args),code)(...Object.values(args)).catch(e=>{console.error(e);process.exit(1)});
