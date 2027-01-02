// Test actual engine and UI action functions with lightweight DOM stubs.
// No dependency on Chromium or native canvas; not a browser layout test.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
scripts.forEach(s=>new Function(s));
const [engine,ui]=scripts;
assert(h.includes('// BHARAT_STORY_VIGNETTE_MOTION_V1'));


class Ctx{constructor(){this.ops=[];this.depth=0}
 roundRect(){} clearRect(...a){this.ops.push(['clear',...a])} save(){this.depth++} restore(){this.depth--} scale(...a){this.ops.push(['scale',...a])} fillRect(){} createRadialGradient(...a){this.ops.push(['glow',...a]);return {addColorStop(){}}} beginPath(){} ellipse(){} fill(){} moveTo(){} lineTo(){} closePath(){} stroke(){} quadraticCurveTo(...a){this.ops.push(['cloth',...a])} drawImage(i,...a){this.ops.push(['art',i.name,...a])}
}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},events:{},addEventListener(k,f){(this.events[k]??=[]).push(f)},showModal(){this.open=true},close(){this.open=false;for(const f of this.events.close||[])f()},getContext(){return new Ctx()},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,v)},removeItem(k){this.data.delete(k)}};
let reduced=false;const args={document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:reduced}),addEventListener(){},requestAnimationFrame(){},setTimeout(f,ms){if(!ms)f();return 0},clearTimeout(){},assert,setReduced:v=>{reduced=v}};
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+`
 pageReady=true;
 // Production story markup and a single connected decorative canvas are
 // modelled. Real game draw helper chooses original atlas keys; the context
 // records calls and balanced canvas state, not physical device painting.
 const msg=$('#msg'),ctx=new CanvasRenderingContext2D(),canvas={dataset:{p:'qasim-scene'},width:108,hidden:false,getContext:()=>ctx};
 let present=false,searches=0;
 msg.querySelector=q=>{if(q==='.story-vignette'){searches++;return present?canvas:null}return null};
 ART.motor={};for(const k of ['uhorse','qasim','sspear','sbow'])PAST[k].i=[{name:k},{name:k}];
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
  newGame(0,1,0,2,true);started=true;paused=false;sel=[];mode=null;vw=w;vh=h;dlg.open=false;setReduced(false);
  S.dialogue=[{speaker:'Muhammad ibn al-Qasim',text:'An existing scene.'}];ui(true);
  assert(msg.innerHTML.includes('data-p="qasim-scene"'));present=true;canvas.dataset.p='qasim-scene';
  const card=S.dialogue[0],before=pack(),markup=msg.innerHTML;
  cutawayAt=-Infinity;ctx.ops=[];cutawayFrame(1000);
  const one=ctx.ops.slice();assert.equal(one.filter(a=>a[0]==='art').map(a=>a[1]).join(','),'uhorse,uhorse,qasim');
  assert.equal(ctx.depth,0);cutawayFrame(1100);assert.deepEqual(ctx.ops,one,'Do not redraw above 8 Hz');
  cutawayFrame(1250);const two=ctx.ops.slice(one.length);assert.notDeepEqual(one,two,'Existing cloth and light shift');
  assert.equal(ctx.depth,0);assert.equal(pack(),before);assert.equal(S.dialogue[0],card);assert.equal(msg.innerHTML,markup);
  const count=ctx.ops.length;document.hidden=true;cutawayFrame(1500);document.hidden=false;
  dlg.open=true;cutawayFrame(1750);dlg.open=false;setReduced(true);cutawayFrame(2000);setReduced(false);
  assert.equal(ctx.ops.length,count,'Background, modal and reduced motion never animate');
  act('storynext');assert(!msg.innerHTML.includes('qasim-scene'));present=false;cutawayFrame(2250);assert.equal(ctx.ops.length,count,'No stale canvas after dismiss');
  S.dialogue=[{speaker:'Sindhi villagers',text:'An existing rally.'}];ui(true);assert(msg.innerHTML.includes('data-p="rally-scene"'));
  present=true;canvas.dataset.p='rally-scene';ctx.ops=[];cutawayFrame(2500);
  assert.equal(ctx.ops.filter(a=>a[0]==='art').map(a=>a[1]).join(','),'sbow,sspear,sspear');assert.equal(ctx.depth,0);
  console.log(w+'×'+h+': existing scenes use correct atlas, tiny paced cutaway redraw, unchanged story/state, modal/hidden/reduced motion and dismissed canvas pass');
 }
`;
new Function(...Object.keys(args),body)(...Object.values(args));
