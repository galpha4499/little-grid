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
let fake=1000;const args={performance:{now:()=>fake},advance:n=>{fake+=n},fireHold:()=>held?.(),key:k=>keys.forEach(f=>f({key:k,target:{closest:()=>null},preventDefault(){}})),navigator:{vibrate(){}},document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(k,f){if(k==='keydown')keys.push(f)},requestAnimationFrame(){},setTimeout(f,ms){if(!ms)f();if(ms===380)held=f;return ms},clearTimeout(ms){if(ms===380)held=null},assert};
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+`
 pageReady=true;
 const event=(a,b,id=1,type='pointerup')=>({clientX:a,clientY:b,pointerType:'touch',button:0,pointerId:id,isPrimary:id===1,type});
 const screen=(a,b)=>[(a-cx)*z+vw/2,(b-cy)*z+vh/2];
 const testTouch=(a,b)=>{cv.onpointerdown(event(a,b));cv.onpointerup(event(a,b));advance(50)};
 function prepareFixture(w,h){
  newGame(0,1,0,1);while(openingLocked())dismissStory();started=true;paused=false;sel=[];mode=null;boxMode=false;vw=w;vh=h;z=1.7;dlg.open=false;look(235,1080);lastTap={t:0,x:0,y:0};
  const p=S.u.find(u=>u.s===0&&u.k==='scout');
  choose([p.i]);let pos=null;
  for(let y=950;y<1140&&!pos;y+=10)for(let x=160;x<300&&!pos;x+=10){if(at(x,y)===0&&step(0,cell(x,y))&&!hitTest(x,y)){let q=screen(x,y);if(q[0]>40&&q[0]<vw-40&&q[1]>100&&q[1]<vh-200)pos=q;}}
  if(!pos)throw Error('No real ground');return {p,pos};
 }
 let out=[];
 for(const [w,h] of [[390,844],[844,390],[960,540]])for(let scenario of ['ordinary','cancel','pinch','drag']){
  const {p,pos}=prepareFixture(w,h);const [a,b]=pos;testTouch(a,b);if(!p.o?.atk)throw Error('Expected ordinary first attack move');
  if(scenario==='cancel'){cv.onpointerdown(event(a+80,b+60));cv.onpointercancel(event(a+80,b+60,1,'pointercancel'));advance(30)}
  if(scenario==='pinch'){cv.onpointerdown(event(a+50,b+80,1));cv.onpointerdown(event(a+120,b+80,2));cv.onpointerup(event(a+120,b+80,2));cv.onpointerup(event(a+50,b+80,1));advance(30)}
  if(scenario==='drag'){cv.onpointerdown(event(a+50,b+80));cv.onpointermove(event(a+70,b+80));cv.onpointermove(event(a+50,b+80));cv.onpointerup(event(a+50,b+80));advance(30)}
  testTouch(a,b);
  const order=p.o?.a,atk=p.o?.atk,selected=sel.includes(p.i),start=[p.x,p.y];for(let i=0;i<8;i++)tick(.1);out.push({w,h,scenario,atk,selected,order,moved:dist(p.x,p.y,...start)>0.1});
 }
 return out;
`;
const mark="if(e.type==='pointercancel'||flash0||drag?.moved||drag?.box||boxMode)lastTap.t=-Infinity;",before=body.replace(mark,'');assert.notEqual(before,body,'Missing gesture termination');
const run=b=>new Function(...Object.keys(args),b)(...Object.values(args)),old=run(before),now=run(body);
for(const x of old){assert.equal(x.atk,false,'Expected stale double-tap baseline '+JSON.stringify(x));assert(x.selected&&x.order==='go'&&x.moved)}
for(const x of now){assert.equal(x.atk,x.scenario!=='ordinary','Intervening non-tap must end tap series '+JSON.stringify(x));assert(x.selected&&x.order==='go'&&x.moved)}
console.log('Actual canvas scout controls: 3 viewports × ordinary consecutive double tap, cancel, pinch and drag. Baseline stale dbl changes all three gestures to no-stop move; candidate keeps normal attack move. All twelve issue real go and move on eight ordinary engine ticks.');
