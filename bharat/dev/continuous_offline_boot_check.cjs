/* Full portable HTML startup, real native image decode/render, stand-in DOM/storage.
   This is intentionally not a real browser or physical-device test. */
const fs=require('fs'),assert=require('node:assert/strict');
const {createCanvas,Image:NativeImage,Path2D,DOMMatrix}=require('@napi-rs/canvas');
const file=process.argv[2];if(!file)throw Error('Usage: node bharat/dev/continuous_offline_boot_check.cjs <portable.html>');
const html=fs.readFileSync(file,'utf8'),scripts=[...html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);assert.equal(scripts.length,3);
const W=390,H=844;
function dom(id=''){
 const events={},classes=new Set();
 return {id,style:{setProperty(){}},dataset:{},classList:{toggle(k,v){if(v??!classes.has(k))classes.add(k);else classes.delete(k)},contains:k=>classes.has(k),add:k=>classes.add(k),remove:k=>classes.delete(k)},querySelectorAll(){return []},querySelector(){return null},addEventListener(k,f){(events[k]??=[]).push(f)},removeEventListener(){},offsetHeight:132,offsetWidth:104,clientWidth:104,scrollWidth:104,scrollLeft:0,scrollTop:0,open:false,hidden:false,innerHTML:'',textContent:'',value:'',showModal(){this.open=true},close(){if(this.open){this.open=false;for(const f of events.close||[])f()}},getBoundingClientRect(){return {left:0,top:0,bottom:50,right:104,x:0,y:0,width:104,height:50}},matches(){return false},focus(){},setPointerCapture(){},hasPointerCapture(){return false}}
}
const cv=Object.assign(createCanvas(W,H),dom('cv')),mini=Object.assign(createCanvas(192,220),dom('mini'));
const map=new Map([['#cv',cv],['#mini',mini]]);
const document={querySelector(q){if(!map.has(q))map.set(q,dom(q.slice(1)));return map.get(q)},createElement(k){return k==='canvas'?createCanvas(1,1):dom(k)},body:dom('body'),documentElement:dom('html'),hidden:false,title:'',addEventListener(){}};
const missing=[],frames=[];
class Image extends NativeImage{
 set src(s){if(typeof s!=='string'||!s.startsWith('data:')){missing.push(String(s));throw Error('non-embedded image '+s)}super.src=Buffer.from(s.slice(s.indexOf(',')+1),'base64')}
 get src(){return super.src}get naturalWidth(){return this.width}
}
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,String(v))},removeItem(k){this.data.delete(k)}};
const args={missing,frames,fetch:(url,...args)=>{if(typeof url!=='string'||!url.startsWith('data:')){missing.push(String(url));return Promise.reject(Error('non-embedded fetch'))}return global.fetch(url,...args)},window:{},document,Image,Path2D,DOMMatrix,CanvasRenderingContext2D:Object.getPrototypeOf(cv.getContext('2d')).constructor,localStorage,
 matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(f){frames.push(f);return frames.length},cancelAnimationFrame(){},setInterval(){return 1},assert,
 location:{protocol:'file:',href:'file:///offline.html',reload(){}},navigator:{},innerWidth:W,innerHeight:H,devicePixelRatio:1};
const code=scripts.join('\n')+`
return (async()=>{
 await artReady;
 const end=Date.now()+15000;
 while(!pageReady||!Object.values(PAST).every(q=>q.i)){if(Date.now()>end)throw Error('Actual portable boot timeout: '+$('#msg').innerHTML);await new Promise(r=>setTimeout(r,25))}
 assert(pageReady&&dlg.open&&!started&&paused,'Actual initial title');
 assert(dlg.innerHTML.includes('Play Map 1'),'Actual Play button rendered');
 assert(frames.some(f=>f.name==='frame'),'Actual game animation callback requested');
 assert(offline.includes('embedded artwork works offline'),'Actual offline setup message');
 assert(ART.deviTemple&&ART.grandTemple&&ART.royalResidence&&ART.umayyadCamp&&ART.umayyadOutpost);
 assert(Object.values(PAST).every(q=>q.i),'All historical sprites decoded');
 assert.equal(HOME_,'akhandBharat711OfflinePreview');
 act('begin');assert(dlg.open&&dlg.dataset.k==='history-opening'&&paused);act('historycontinue');assert(started&&openingLocked()&&!dlg.open);
 for(let i=0;i<3;i++)act('storynext');
 assert(!openingLocked()&&!paused);
 frame(last+120);assert(S.t>0,'Actual first map frame ticked');save();
 assert(JSON.parse(localStorage.getItem(KEY)).sc.map===1);
 assert(!localStorage.getItem('akhandBharat711.world.v1'),'Preview save namespace isolated');
 menu();act('new');assert(dlg.open);act('begin2');assert(dlg.dataset.k==='replace-campaign');
 act('confirmbegin:begin2');assert(S.sc.royalIntro&&!paused&&!dlg.open);
 frame(last+120);assert(S.t>0);save();
 assert(JSON.parse(localStorage.getItem(KEY)).sc.royalIntro);
 assert(!missing.length,'External asset requests: '+missing);
 console.log('Full native portable HTML startup, title, actual Map1 and Map2 button flows, draw+tick, offline save namespace and zero external images PASS');
})()`;
new Function(...Object.keys(args),code)(...Object.values(args)).catch(e=>{console.error(e);process.exit(1)});
