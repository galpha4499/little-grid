// Actual game handlers and state, lightweight DOM/viewport model, not a physical browser.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
scripts.forEach(s=>new Function(s));
const [engine,ui]=scripts;
class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},events:{},addEventListener(k,f){(this.events[k]??=[]).push(f)},showModal(){this.open=true},close(){this.open=false;for(const f of this.events.close||[])f()},getContext(){return new Ctx()},setPointerCapture(){},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
let hit=null;const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},elementFromPoint(){return hit},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,String(v))},removeItem(k){this.data.delete(k)}};
const events={};let ms=2000;const args={navigator:{vibrate(){}},document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(k,f){(events[k]??=[]).push(f)},requestAnimationFrame(){},setTimeout(f,t){if(!t)f();return t},clearTimeout(){},performance:{now:()=>ms},assert,advance:n=>ms+=n,setHit:b=>hit=b,emit:(type,e)=>events[type]?.forEach(f=>f({...e,type}))};
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+`
 pageReady=true;
 const button=(a,disabled=false)=>{let b={dataset:{a},disabled};b.closest=()=>b;return b};
 const ev=(target,clientX=30,clientY=40,pointerId=1,detail=1,button=0)=>({target,clientX,clientY,pointerId,isPrimary:pointerId===1,button,pointerType:'touch',detail});
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
  newGame(0,1,0,1);started=true;paused=false;sel=[];mode=null;boxMode=false;vw=w;vh=h;dlg.open=false;
  while(openingLocked())dismissStory();
  const p=S.u.find(u=>u.s===0&&u.k==='para');p.fortified=0;choose([p.i]);const initial=JSON.stringify([N(0).res,S.t]);
  let a=button('fortify'),fresh=button('fortify'),other=button('explore');
  // A second finger releasing near the first touch must not fortify or explore.
  advance(500);setHit(a);emit('pointerdown',ev(a));emit('pointerdown',ev(other,33,40,2));emit('pointerup',ev(other,33,40,2));emit('click',ev(other,33,40,2));assert.equal(p.fortified,0);assert(!p.explore);
  emit('pointerup',ev(a));emit('click',ev(a));assert.equal(p.fortified,0,'multi-touch must not trigger either action');
  // Dragging out and back across a horizontal dock does not turn into a tap.
  advance(500);setHit(a);emit('pointerdown',ev(a));emit('pointermove',ev(a,70,40));emit('pointermove',ev(a,30,40));emit('pointerup',ev(a));emit('click',ev(a));assert.equal(p.fortified,0,'drag-back must not trigger');
  // A release over a newly visible different action must not trigger the old action.
  advance(500);setHit(a);emit('pointerdown',ev(a));setHit(other);emit('pointerup',ev(a));emit('click',ev(other));assert.equal(p.fortified,0);assert(!p.explore);
  // Native cancellation suppresses the subsequent stale click.
  advance(500);setHit(a);emit('pointerdown',ev(a));emit('pointercancel',ev(a));emit('click',ev(a));assert.equal(p.fortified,0);
  // Ordinary single tap is accepted on the exact same action even after node redraw.
  advance(500);setHit(a);emit('pointerdown',ev(a));setHit(fresh);emit('pointerup',ev(a,31,41));assert.equal(p.fortified,1);emit('click',ev(fresh));assert.equal(p.fortified,1,'pointerup + click exactly once');
  // Keyboard/screen-reader generated click remains available immediately.
  emit('click',ev(fresh,31,41,1,0));assert.equal(p.fortified,0);
  // Browser release over a disabled action is ignored.
  advance(500);setHit(a);emit('pointerdown',ev(a));setHit(button('fortify',true));emit('pointerup',ev(a));assert.equal(p.fortified,0);
  assert.equal(JSON.stringify([N(0).res,S.t]),initial);
  console.log(w+'×'+h+': actual action handlers reject multitouch/dragback/changed target/cancel/disabled release, accept same-action redraw exactly once, keyboard works');
 }
`;
new Function(...Object.keys(args),body)(...Object.values(args));
