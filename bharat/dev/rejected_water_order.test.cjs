// Test actual engine and UI action functions with lightweight DOM stubs.
// No dependency on Chromium or native canvas; not a browser layout test.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
scripts.forEach(s=>new Function(s));
const [engine,ui]=scripts;
assert(h.includes('BHARAT_REJECTED_WATER_ORDER_V1'));


class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},events:{},addEventListener(k,f){(this.events[k]??=[]).push(f)},showModal(){this.open=true},close(){this.open=false;for(const f of this.events.close||[])f()},getContext(){return new Ctx()},setPointerCapture(){},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,v)},removeItem(k){this.data.delete(k)}};
let held=null;const keys=[];
const args={fireHold:()=>held?.(),key:k=>keys.forEach(f=>f({key:k,target:{closest:()=>null},preventDefault(){}})),navigator:{vibrate(){}},document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(k,f){if(k==='keydown')keys.push(f)},requestAnimationFrame(){},setTimeout(f,ms){if(!ms)f();if(ms===380)held=f;return ms},clearTimeout(ms){if(ms===380)held=null},assert};
const old=ui.replace("if(campaignActive()&&at(wx,wy)===1&&!mineU.some(u=>naval(u.k)||flies(u.k))&&!has(0,'dock'))return toast('Ground units cross at bridges · choose a land destination');",'');assert.notEqual(old,ui);
const checks=`
 pageReady=true;const event=(a,b,id=1,type='pointerup')=>({clientX:a,clientY:b,pointerType:'touch',button:0,pointerId:id,isPrimary:true,type});
 const screen=(a,b)=>[(a-cx)*z+vw/2,(b-cy)*z+vh/2];
 const click=(a,b)=>{const q=screen(a,b);assert(q[0]>0&&q[0]<vw&&q[1]>0&&q[1]<vh);cv.onpointerdown(event(...q));cv.onpointerup(event(...q))};
 for(const [w,h] of [[390,844],[844,390],[960,540]])for(const map of [1,2]){
   newGame(0,1,0,map,true);started=true;paused=false;sel=[];mode=null;boxMode=false;vw=w;vh=h;z=1.7;dlg.open=false;
   while(S.dialogue?.length)dismissStory();S.calm=1;S.tut=null;S.sc.next=1e9;N(0).res.oil=9999;N(0).dry=0;
   const scout=S.u.find(u=>u.s===0&&u.k==='scout');assert(scout);choose([scout.i]);
   assert(!campaignAllowed('b','dock')&&!has(0,'dock'));act('explore');assert(scout.explore);
   for(let i=0;i<20&&!scout.o;i++)tick(.1);assert(scout.o?.a==='go');
   const goal=scout.o,prior=pack();look(600,805);assert(at(600,805)===1&&!hitTest(600,805));click(600,805);
   assert.equal(scout.explore,expected?1:0);assert.equal(scout.o,goal);
   assert($('#toast').textContent.includes(expected?'cross at bridges':'Build a dock'));
   if(expected)assert.equal(pack(),prior,'rejected tap does not mutate saved command state');
   // Existing assigned path completes; exploration must resume rather than silently stop.
   let id=scout.i;assert(unpack(pack()));let u=byId.get(id),priorGoal=u.o,arrived=0,newOrder=0;
   for(let i=0;i<1400;i++){tick(.1);assert(at(u.x,u.y)!==1);assert(u.hp>0);if(!u.o)arrived=1; if(arrived&&u.o?.a==='go'){newOrder=1;break}if(!expected&&arrived)break}
   if(expected)assert(newOrder,'ongoing exploration resumes after rejected water tap');else assert(arrived&&!newOrder&&!u.explore);
   // A subsequent explicit legal land order still replaces the exploration.
   choose([u.i]);const [rx,ry]=snap(0, map===1?330:750,map===1?1000:1320);look(rx,ry);assert(at(rx,ry)!==1&&!hitTest(rx,ry));click(rx,ry);assert(!u.explore&&u.o?.a==='go');const target=[u.o.x,u.o.y];
   for(let i=0;i<1000&&u.o;i++){tick(.1);assert(at(u.x,u.y)!==1)}assert(!u.o&&u.hp>0&&dist(u.x,u.y,...target)<8);
   // Mixed air/ground order remains available; helicopter may go over water while the ground unit receives a dry destination.
   if(map===2){let heli=S.u.find(v=>v.s===0&&v.k==='heli');assert(heli);choose([u.i,heli.i]);look(600,805);click(600,805);assert(heli.o?.a==='go'&&u.o?.a==='go');assert(at(heli.o.x,heli.o.y)===1&&at(u.o.x,u.o.y)!==1);tick(.1);assert(at(u.x,u.y)!==1)}
   console.log(w+'x'+h+' Map'+map+': rejected water tap '+(expected?'retained':'cancelled')+' Explore; legal redirected ground order arrives');
 }
`;
function run(code,expected){let seed=1337,prev=Math.random;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};try{return new Function(...Object.keys(args),'expected',engine+'\n'+code.slice(0,code.indexOf('let resumed=false'))+checks)(...Object.values(args),expected)}finally{Math.random=prev}}
run(old,false);run(ui,true);
