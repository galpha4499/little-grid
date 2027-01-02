// Test actual engine and UI action functions with lightweight DOM stubs.
// No dependency on Chromium or native canvas; not a browser layout test.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
scripts.forEach(s=>new Function(s));
const [engine,ui]=scripts;
assert(h.includes('// BHARAT_ADDITIVE_SELECTION_V1'));


class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},events:{},addEventListener(k,f){(this.events[k]??=[]).push(f)},showModal(){this.open=true},close(){this.open=false;for(const f of this.events.close||[])f()},getContext(){return new Ctx()},setPointerCapture(){},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,v)},removeItem(k){this.data.delete(k)}};
let held=null;const keys=[];
const args={fireHold:()=>held?.(),key:k=>keys.forEach(f=>f({key:k,target:{closest:()=>null},preventDefault(){}})),navigator:{vibrate(){}},document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(k,f){if(k==='keydown')keys.push(f)},requestAnimationFrame(){},setTimeout(f,ms){if(!ms)f();if(ms===380)held=f;return ms},clearTimeout(ms){if(ms===380)held=null},assert};
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+`
 // This isolated UI fixture deliberately omits asynchronous boot; exercise post-ready input.
 pageReady=true;
 const event=(a,b,pointerType='mouse',button=0,id=1,type='pointerup')=>({clientX:a,clientY:b,pointerType,button,pointerId:id,isPrimary:id===1,type});
 const screen=(a,b)=>[(a-cx)*z+vw/2,(b-cy)*z+vh/2];
 const box=(o,type='mouse',holdFirst=false,finish=true,r=5)=>{
  let a=screen(o.x-r,o.y-r),b=screen(o.x+r,o.y+r);
  cv.onpointerdown(event(...a,type));if(holdFirst)fireHold();cv.onpointermove(event(...b,type));if(finish)cv.onpointerup(event(...b,type));return b
 };
 const state=()=>JSON.stringify([S.t,S.b.map(b=>[b.i,b.s,b.hp,b.done]),S.u.map(u=>[u.i,u.x,u.y,u.o]),N(0).res]);
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
  newGame(0,1,0,1);started=true;paused=false;sel=[];mode=null;boxMode=false;vw=w;vh=h;z=1.7;dlg.open=false;
  while(openingLocked())dismissStory();look(235,1080);
  const p=S.u.find(u=>u.s===0&&u.k==='para'),scout=S.u.filter(u=>u.s===0&&u.k==='scout').at(-1),worker=S.u.find(u=>u.s===0&&u.k==='citizen'&&!u.villager);
  assert(p&&scout&&worker);choose([p.i]);assert($('#acts').innerHTML.includes('Select more'));
  const initial=state(),beforeCam=[cx,cy,z];act('box');assert(boxMode);assert.deepEqual(sel,[p.i],'existing selection must survive Select more');assert.deepEqual([cx,cy,z],beforeCam);
  assert($('#head').innerHTML.includes('Add to 1 selected')&&$('#head').innerHTML.includes('data-a=boxcancel'));assert(!$('#panel').hidden&&$('#acts').hidden);
  const q=screen(scout.x,scout.y);cv.onpointerdown(event(...q,'touch'));cv.onpointerup(event(...q,'touch'));assert(boxMode&&sel.length===1);assert.equal(state(),initial);
  // Pointer cancellation must not select or issue commands; persistent Cancel remains.
  const endpoint=box(scout,'touch',false,false);cv.onpointercancel(event(...endpoint,'touch',0,1,'pointercancel'));assert(boxMode&&sel.length===1);assert.equal(state(),initial);
  // An empty worker-only box cannot pollute army selection or issue work/move orders.
  box(worker,'touch',false,true,4);assert(boxMode&&sel.length===1&&sel[0]===p.i);assert($('#toast').textContent.includes('No additional'));
  // Right-drag is still a camera pan even during explicit add mode; a right-click does not order.
  const priorCam=[cx,cy];cv.onpointerdown(event(w/2,h/2,'mouse',2));cv.onpointermove(event(w/2+20,h/2+20,'mouse',2));cv.onpointerup(event(w/2+20,h/2+20,'mouse',2));
  assert(boxMode&&sel[0]===p.i);assert.notDeepEqual([cx,cy],priorCam);assert.equal(state(),initial);look(235,1080);
  const ctr=screen(scout.x,scout.y);cv.onpointerdown(event(...ctr,'mouse',2));cv.onpointerup(event(...ctr,'mouse',2));assert(boxMode&&sel[0]===p.i);assert.equal(state(),initial);
  act('boxcancel');assert(!boxMode&&sel[0]===p.i);assert.equal(state(),initial);
  act('box');let heldEnd=box(scout,'mouse',false,false);key('Escape');assert(!boxMode&&sel[0]===p.i);cv.onpointerup(event(...heldEnd));assert.equal(state(),initial);assert.deepEqual(sel,[p.i]);
  // Correct additive selection of different combat roles with actual pointer handlers.
  act('box');box(scout,w===960?'mouse':'touch');assert(!boxMode);assert.deepEqual(sel,[p.i,scout.i]);assert($('#head').innerHTML.includes('2 units'));assert.equal(state(),initial);
  // Default box gesture continues to REPLACE, not append, on desktop and touch.
  choose([p.i]);box(scout,'mouse');assert.deepEqual(sel,[scout.i]);assert.equal(state(),initial);
  choose([p.i]);box(scout,'touch',true);assert.deepEqual(sel,[scout.i]);assert.equal(state(),initial);
  // Map2 royal characters are not included in add-selection and cannot initiate it.
  newGame(0,1,0,2,true);started=true;paused=false;sel=[];mode=null;boxMode=false;vw=w;vh=h;z=1.7;dlg.open=false;
  const king0=king(),p2=S.u.find(u=>u.s===0&&u.k==='para');
  choose([king0.i]);assert(!$('#acts').innerHTML.includes('Select more'));act('box');assert(!boxMode&&sel[0]===king0.i);
  choose([p2.i]);act('box');look(king0.x,king0.y);box(king0,'mouse',false,true,8);assert(!sel.includes(king0.i)&&sel.includes(p2.i));
  if(boxMode)act('boxcancel');assert(!boxMode);
  console.log(w+'×'+h+': actual pointer mode retains selection, short tap/cancel/worker exclusion/Escape no orders, mixed Paras+scout addition, normal mouse and long-press replacement, royal exclusion PASS');
 }
`;
new Function(...Object.keys(args),body)(...Object.values(args));
