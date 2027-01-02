// Actual controller and quantized scroll pane fixture; no browser CSS claim.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);scripts.forEach(s=>new Function(s));const [engine,ui]=scripts;
assert(h.includes('// BHARAT_STORY_AUTO_SCROLL_V1'));assert(h.includes('if(storyAuto?.active)storyAutoFrame(now)'));
class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return{id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},events:{},addEventListener(k,f){(this.events[k]??=[]).push(f)},showModal(){this.open=true},close(){this.open=false;for(const f of this.events.close||[])f()},getContext(){return new Ctx()},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,String(v))},removeItem(k){this.data.delete(k)}};
let now=1000,reduced=false,observeCount=0,disconnectCount=0;
class ResizeObserver{constructor(f){this.f=f}observe(){observeCount++}disconnect(){disconnectCount++}}
const args={setNow:v=>now=v,setReduced:v=>reduced=v,ResizeObserver,counts:()=>[observeCount,disconnectCount],performance:{now:()=>now},document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:reduced}),addEventListener(){},requestAnimationFrame(){},setTimeout(f,t){if(!t)f();return t},clearTimeout(){},assert};
const msg=document.querySelector('#msg'),children=[];
function child(markup){
 const isStory=markup.startsWith('<div class="story cinematic-card');
 const text=(markup.match(/<p[^>]*>([\s\S]*?)<\/p>/)||[])[1]||'';
 let top=0,writes=0;
 const pane={isConnected:true,clientHeight:120,scrollHeight:text.length>250?420:100,events:{},tabIndex:-1,
  addEventListener(k,f){(this.events[k]??=[]).push(f)},fire(k,e={}){for(const f of this.events[k]||[])f(e)},
  removeAttribute(k){if(k==='tabindex')this.tabIndex=-1},
  get scrollTop(){return top},set scrollTop(v){writes++;top=Math.round(Math.max(0,Math.min(v,Math.max(0,this.scrollHeight-this.clientHeight))))},
  get writes(){return writes}
 };
 const obj={markup,parentNode:msg,prose:pane,continueButton:{focused:false},querySelector:q=>isStory&&q==='p'?pane:null};
 Object.defineProperties(obj,{previousSibling:{get(){return children[children.indexOf(obj)-1]||null}},nextSibling:{get(){return children[children.indexOf(obj)+1]||null}}});
 obj.remove=()=>{const i=children.indexOf(obj);if(i>=0){children.splice(i,1);obj.parentNode=null;obj.prose.isConnected=false;obj.continueButton.focused=false}};
 obj.insertAdjacentHTML=(where,html)=>{const i=children.indexOf(obj);assert(i>=0);children.splice(i+(where==='afterend'?1:0),0,child(html))};
 return obj
}
Object.defineProperty(msg,'innerHTML',{get(){return children.map(c=>c.markup).join('')},set(html){
 for(const c of [...children])c.remove();
 const match=html.match(/<div class="story cinematic-card[\s\S]*?<div class="story-actions">[\s\S]*?<\/div><\/div>/);
 if(!match){if(html)children.push(child(html));return}
 if(match.index)children.push(child(html.slice(0,match.index)));
 children.push(child(match[0]));const tail=html.slice(match.index+match[0].length);if(tail)children.push(child(tail))
}});
msg.querySelector=q=>q==='.story'?children.find(c=>c.markup.startsWith('<div class="story cinematic-card'))||null:null;
function testBody(){
 pageReady=true;
 const pane=()=>$('#msg').querySelector('.story').prose;
 const frameAt=v=>{setNow(v);if(storyAuto?.active)storyAutoFrame(v)};
 const advance=(a,b,step=80)=>{for(let t=a;t<=b;t+=step)frameAt(t)};
 let when=10000;
 function mount(text){
  setNow(when+=100000);S.dialogue=[{speaker:'Major Meghnadh',text}];ui(true);
  return {p:pane(),at:when,card:S.dialogue[0],st:storyAuto};
 }
 const long='A fictional story reading fixture. '.repeat(20),short='Short card.';
 for(const [w,h] of [[350,780],[390,844],[844,390],[1366,768]]){
  setReduced(false);ease=0;document.hidden=false;dlg.open=false;newGame(0,1,0,2,true);started=true;paused=true;sel=[];mode=null;vw=w;vh=h;ui(true);
  // Actually short scene: no auto frame work or additional writes.
  let r=mount(short);assert(!r.st.active);assert.equal(r.p.tabIndex,-1);
  advance(r.at,r.at+20000);assert.equal(r.p.writes,0);
  // Existing real optional mature card through the actual story controller.
  sindhMatureEnabled=true;const b=SINDH_MATURE_BEATS.find(b=>b.map===2&&b.speaker==='Major Meghnadh'&&(b.extra?.length||0)+(b.quote?.length||0)>180);assert(b);
  setNow(when+=100000);S.dialogue=[{speaker:b.speaker,text:b.cue}];ui(true);
  let p=pane(),st=storyAuto,at=when,canonical=S.dialogue[0];
  assert(p.scrollHeight>p.clientHeight);assert(st.active&&p.tabIndex===0);
  const saved=pack(),text=JSON.stringify(S.dialogue);
  advance(at,at+2400);assert.equal(p.scrollTop,0);assert.equal(p.writes,0);
  advance(at+2500,at+7500);assert(p.scrollTop>=58&&p.scrollTop<=61,'12 pixels per second after initial delay');
  p.fire('scroll');assert(st.active,'asynchronous own scroll event does not cancel');
  const activePane=p;ui(true);assert.equal(pane(),activePane);assert(storyAuto===st);
  advance(at+7580,at+35000);assert.equal(p.scrollTop,p.scrollHeight-p.clientHeight);assert(!st.active&&st.blocked);
  const writes=p.writes;advance(at+35080,at+39000);assert.equal(p.writes,writes);
  assert.equal(pack(),saved);assert.equal(JSON.stringify(S.dialogue),text);assert.equal(S.dialogue[0],canonical,'bottom never advances scene');
  for(const event of ['wheel','pointerdown','touchstart']){
   r=mount(long);if(event!=='wheel')advance(r.at+2500,r.at+3300);
   const y=r.p.scrollTop;r.p.fire(event);assert(r.st.blocked&&!r.st.active);
   advance(r.at+3400,r.at+14000);assert.equal(r.p.scrollTop,y);
   ui(true);assert.equal(storyAuto,r.st);assert(!r.st.active);
  }
  r=mount(long);advance(r.at+2500,r.at+4500);r.p.scrollTop=72;r.p.fire('scroll');assert(r.st.blocked&&!r.st.active);advance(r.at+4600,r.at+14000);assert.equal(r.p.scrollTop,72);
  r=mount(long);let stopped=0,prevented=0;r.p.fire('keydown',{key:'PageDown',stopPropagation(){stopped++},preventDefault(){prevented++}});assert.equal(stopped,1);assert.equal(prevented,0);assert(!r.st.active);advance(r.at+2500,r.at+14000);assert.equal(r.p.scrollTop,0);
  // Same cue content, distinct queue identity: Continue only via existing action.
  sindhMatureEnabled=false;setNow(when+=100000);S.dialogue=[{speaker:'Major Meghnadh',text:long},{speaker:'Major Meghnadh',text:long}];ui(true);let old=pane(),oldState=storyAuto;advance(when+2500,when+3500);
  setNow(when+3500);act('storynext');assert.notEqual(pane(),old);assert(!old.isConnected);assert.notEqual(storyAuto.card,oldState.card);assert.equal(pane().scrollTop,0);assert(storyAuto.active);
  let oldY=old.scrollTop;advance(when+3600,when+5900);assert.equal(old.scrollTop,oldY);assert.equal(pane().scrollTop,0);
  act('storynext');assert.equal(storyAuto,null);assert(!$('#msg').querySelector('.story'));
  // While a modal/hidden tab is present, no unseen travel or catch-up jump.
  r=mount(long);advance(r.at+2500,r.at+3500);let y=r.p.scrollTop;
  dlg.open=true;frameAt(r.at+3600);assert(!r.st.active&&r.st.waiting);advance(r.at+3700,r.at+10000);assert.equal(r.p.scrollTop,y);
  dlg.open=false;setNow(r.at+10100);ui(true);assert(r.st.active);advance(r.at+10200,r.at+12500);assert.equal(r.p.scrollTop,y);
  advance(r.at+12600,r.at+13600);assert(r.p.scrollTop>y);y=r.p.scrollTop;
  document.hidden=true;frameAt(r.at+13700);assert(!r.st.active);advance(r.at+13800,r.at+20000);assert.equal(r.p.scrollTop,y);document.hidden=false;
  // Reduced motion and rendering fallback: no automatic scroll, native focus remains.
  setReduced(true);r=mount(long);assert(!r.st.active&&r.st.blocked&&r.p.tabIndex===0);advance(r.at+2500,r.at+14000);assert.equal(r.p.scrollTop,0);setReduced(false);
  // Slower device effects reduce scroll DOM writes rather than defeating
  // the user's reading affordance. Actual reduced-motion preference alone
  // suppresses it. Compare equal wall-clock movement at each cadence.
  const countsByEffect=[];
  for(let effect=0;effect<3;effect++){
   ease=effect;r=mount(long);assert(r.st.active&&!r.st.blocked);
   advance(r.at+2500,r.at+7500);assert(r.p.scrollTop>=57&&r.p.scrollTop<=61);
   countsByEffect.push(r.p.writes)
  }
  assert(countsByEffect[1]<countsByEffect[0]&&countsByEffect[2]<countsByEffect[1],countsByEffect);
  ease=0;r=mount(long);advance(r.at+2500,r.at+3500);const d=r.p.scrollTop;ease=2;advance(r.at+3580,r.at+4500);assert(r.st.active&&r.p.scrollTop>d);ease=0;
  setReduced(true);frameAt(r.at+4900);assert(!r.st.active&&r.st.blocked);setReduced(false);
  // A previously fitting card can become scrollable on rotation.
  r=mount(short);assert(!r.st.active);r.p.scrollHeight=300;storyAutoResize();ui(true);assert(r.st.active&&r.p.tabIndex===0);r.p.fire('wheel');
  storyAutoResize();ui(true);assert(!r.st.active&&r.st.blocked);
  assert(counts()[0]>0);const before=counts()[0];ui(true);assert.equal(counts()[0],before);
  // Opening gate remains intact, even if its paragraph overflows after rotation.
  newGame(0,1,0,1);started=true;paused=false;setNow(when+=100000);ui(true);assert(openingLocked());const t=S.t;
  let op=pane();op.scrollHeight=350;storyAutoResize();ui(true);assert(storyAuto.active);
  advance(when+2500,when+3500);assert.equal(S.t,t);act('storynext');assert(openingLocked()&&S.t===t&&pane()!==op);
  act('storynext');act('storynext');assert(!openingLocked()&&S.t===t&&storyAuto===null);
  console.log(w+'×'+h+': actual controller + quantized prose fixture: delay, 12px/s, short, bottom, manual scroll/input, identity, modal/hidden, reduced settings, rotation and Continue gate PASS');
 }
}
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+'\n('+testBody.toString()+')()';
new Function(...Object.keys(args),body)(...Object.values(args));
