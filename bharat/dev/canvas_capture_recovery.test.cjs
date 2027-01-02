// Test actual engine and UI action functions with lightweight DOM stubs.
// No dependency on Chromium or native canvas; not a browser layout test.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
scripts.forEach(s=>new Function(s));
const [engine,ui]=scripts;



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
 const lose=(a,b,id=1)=>cv.onlostpointercapture?.(event(a,b,id,'lostpointercapture'));
 const testTouch=(a,b,id=1)=>{cv.onpointerdown(event(a,b,id));cv.onpointerup(event(a,b,id));lose(a,b,id);advance(50)};
 function prepareFixture(w,h){
  newGame(0,1,0,1);while(openingLocked())dismissStory();started=true;paused=false;sel=[];mode=null;boxMode=false;vw=w;vh=h;z=1.7;dlg.open=false;look(235,1080);lastTap={t:0,x:0,y:0};pts.clear();drag=null;flash0=0;
  const p=S.u.find(u=>u.s===0&&u.k==='scout');
  choose([p.i]);let pos=null;
  for(let y=950;y<1140&&!pos;y+=10)for(let x=160;x<300&&!pos;x+=10){if(at(x,y)===0&&step(0,cell(x,y))&&!hitTest(x,y)){let q=screen(x,y);if(q[0]>40&&q[0]<vw-40&&q[1]>100&&q[1]<vh-200)pos=q;}}
  if(!pos)throw Error('No real ground');return {p,pos};
 }

 let out=[];
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
  for(const scenario of ['ordinary','single loss','pinch loss','unknown release']){
   const {p,pos}=prepareFixture(w,h),[a,b]=pos;testTouch(a,b);
   assert(p.o?.atk,'initial attack move');const initial=p.o;
   if(scenario==='single loss'){
    cv.onpointerdown(event(a+40,b+25,7));lose(a+40,b+25,7);advance(20);
   }else if(scenario==='pinch loss'){
    cv.onpointerdown(event(a+40,b+25,7));cv.onpointerdown(event(a+90,b+25,8));
    lose(a+90,b+25,8);cv.onpointerup(event(a+40,b+25,7));lose(a+40,b+25,7);advance(20);
   }else if(scenario==='unknown release'){
    cv.onpointerdown(event(a+40,b+25,7));cv.onpointerup(event(a,b,99));lose(a,b,99);lose(a+40,b+25,7);advance(20);
   }
   // No cancelled finger issues an order, and the next real finger can act.
   const before=p.o;assert.equal(before,initial,'Interrupted capture must issue no command');
   const stale=pts.size;
   testTouch(a,b,3);
   const clean=pts.size===0,newOrder=p.o!==before;
   const order=p.o?.a,atk=p.o?.atk,selected=sel.includes(p.i),start=[p.x,p.y];
   for(let i=0;i<8;i++)tick(.1);
   out.push({w,h,scenario,atk,selected,order,stale,clean,newOrder,moved:dist(p.x,p.y,...start)>0.1});
  }
 }
 return out;
`;
const run=b=>new Function(...Object.keys(args),b)(...Object.values(args));
const fixed=run(body);
if(h.includes('// BHARAT_CANVAS_CAPTURE_RECOVERY_V1')){
 for(const x of fixed){assert.equal(x.stale,0);assert(x.clean&&x.newOrder&&x.selected&&x.order==='go'&&x.moved);assert.equal(x.atk,x.scenario!=='ordinary',JSON.stringify(x))}
 console.log('Actual canvas controller: 3 viewports × 4 scenarios, no phantom pointers, intentional normal double tap preserved; next real touch issues a new go and moves.');
}else{
 for(const x of fixed)if(x.scenario!=='ordinary')assert(x.stale||!x.newOrder||!x.atk,JSON.stringify(x));
 console.log('Original baseline reproduced lost capture or stray release',JSON.stringify(fixed));
}
