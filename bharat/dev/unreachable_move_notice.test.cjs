// Test actual engine and UI action functions with lightweight DOM stubs.
// No dependency on Chromium or native canvas; not a browser layout test.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
scripts.forEach(s=>new Function(s));
const [engine,ui]=scripts;
assert(h.includes('BHARAT_UNREACHABLE_MOVE_NOTICE_V1'));


class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},events:{},addEventListener(k,f){(this.events[k]??=[]).push(f)},showModal(){this.open=true},close(){this.open=false;for(const f of this.events.close||[])f()},getContext(){return new Ctx()},setPointerCapture(){},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,v)},removeItem(k){this.data.delete(k)}};
let held=null;const keys=[];
const args={fireHold:()=>held?.(),key:k=>keys.forEach(f=>f({key:k,target:{closest:()=>null},preventDefault(){}})),navigator:{vibrate(){}},document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(k,f){if(k==='keydown')keys.push(f)},requestAnimationFrame(){},setTimeout(f,ms){if(!ms)f();if(ms===380)held=f;return ms},clearTimeout(ms){if(ms===380)held=null},assert};
const old=engine.replace("if(campaignActive()&&u.s===0&&dry&&step(dom,c)&&u.o?.a==='go'&&u.o.x===x&&u.o.y===y){const txt='No land route to that destination';if(!news.some(q=>q.txt===txt&&S.t-q.t<2)){say(0,txt,u.x,u.y);try{const m=document.getElementById?.('msg')||document.querySelector?.('#msg');if(m){const b=document.createElement('button');b.className='tip';b.textContent=txt;b.style.pointerEvents='none';(m.prepend||m.appendChild).call(m,b);setTimeout(()=>b.remove?.(),2200)}}catch(e){}}}",'');assert.notEqual(old,engine);
const checks=`
 const snapshots=[];pageReady=true;const event=(a,b,id=1,type='pointerup')=>({clientX:a,clientY:b,pointerType:'touch',button:0,pointerId:id,isPrimary:true,type});
 const screen=(a,b)=>[(a-cx)*z+vw/2,(b-cy)*z+vh/2];
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
   newGame(0,1,0,2,true);started=true;paused=false;sel=[];mode=null;boxMode=false;vw=w;vh=h;z=1.7;dlg.open=false;
   while(S.dialogue?.length)dismissStory();S.calm=1;S.tut=null;S.sc.next=1e9;N(0).res.oil=9999;N(0).dry=0;
   const scout=S.u.find(u=>u.s===0&&u.k==='scout'),para=S.u.find(u=>u.s===0&&u.k==='para'),heli=S.u.find(u=>u.s===0&&u.k==='heli');
   assert(scout&&para&&heli);look(1245,735);choose([scout.i,para.i,heli.i]);
   const q=screen(1245,735);assert(q[0]>0&&q[0]<w&&q[1]>0&&q[1]<h);assert(!hitTest(1245,735));
   cv.onpointerdown(event(...q));cv.onpointerup(event(...q));
   assert(scout.o?.a==='go'&&para.o?.a==='go'&&heli.o?.a==='go');assert(field(0,scout.o.x,scout.o.y)[cell(scout.x,scout.y)]>=OUT);
   const p=[scout.x,scout.y],hp=scout.hp;
   tick(.1);assert(!scout.o&&!para.o&&heli.o?.a==='go');assert(dist(...p,scout.x,scout.y)<3);assert.equal(hp,scout.hp);
   const found=news.filter(n=>n.txt==='No land route to that destination');assert.equal(found.length,expected?1:0);ui(true);
   if(expected)assert($('#msg').innerHTML.includes('No land route to that destination'));snapshots.push(pack());
   // A later valid command for the selected ground group still arrives after real full ticks and reload.
   choose([scout.i,para.i]);look(750,1320);let zq=screen(750,1320);cv.onpointerdown(event(...zq));cv.onpointerup(event(...zq));
   assert(scout.o?.a==='go'&&para.o?.a==='go');let ids=[scout.i,para.i],goals=[scout.o,para.o].map(o=>[o.x,o.y]);
   for(let i=0;i<15;i++)tick(.1);assert(unpack(pack()));let L=ids.map(i=>byId.get(i));let done=[];
   for(let i=0;i<900&&L.some(u=>u.o);i++){tick(.1);L.forEach((u,j)=>{if(!u.o&&done[j]==null)done[j]=dist(u.x,u.y,...goals[j]);assert(at(u.x,u.y)!==1)})}
   assert(L.every(u=>!u.o&&u.hp>0));assert(done.every(d=>d<8));
   console.log(w+'x'+h+': mixed destination tap, ground unchanged/one notice '+found.length+', helicopter continues, redirection after save completes');
 }
 return snapshots;
`;
function run(code,expected){let seed=1337,prev=Math.random;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};try{return new Function(...Object.keys(args),'expected',code+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+checks)(...Object.values(args),expected)}finally{Math.random=prev}}
assert.deepEqual(run(old,false),run(engine,true),'Unreachable feedback must not mutate simulation save');
