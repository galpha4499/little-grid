// Test actual engine and UI action functions with lightweight DOM stubs.
// No dependency on Chromium or native canvas; not a browser layout test.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
scripts.forEach(s=>new Function(s));
const [engine,ui]=scripts;


class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},addEventListener(){},getContext(){return new Ctx()},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,v)},removeItem(k){this.data.delete(k)}};
const args={document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},setTimeout(){return 0},clearTimeout(){},assert};
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+`
 pageReady=true;
 function start(){
  newGame(0,1,0,2,true);started=true;paused=false;sel=[];mode=null;vw=390;vh=844;z=1.55;
  Object.keys(N(0).res).forEach(k=>N(0).res[k]=10000);
  const h=royalHome(),existing=built(0,'airbase');
  if(existing.length)for(const b of existing){b.off=0;b.pw=0}
  const a=erect(0,'airbase',h.x+150,h.y+75,1),b=erect(0,'airbase',h.x+220,h.y+100,1);
  a.pw=0;b.pw=1;
  return [a,b]
 }
 let [a,b]=start();assert(order(b,'u','heli'),'Real paid helicopter queued');
 assert(b.q.length===1&&a.q.length===0);
 const state=()=>JSON.stringify([N(0).res,S.b.map(b=>[b.i,b.q]),S.u.map(u=>u.i)]);
 let prior=state();act('menu:train');act('open:airbase');
 console.log('Selected airbase', sel[0], 'working',b.i);
 assert.deepEqual(sel,[b.i],'Open actual powered airbase, not least queue without power');assert.equal(state(),prior,'Navigating Train does not alter paid queue or world');
 // Offline/legacy front orders and partial power use actual existing work-rate.
 a.pw=.5;b.pw=1;a.q=[{ty:'u',k:'heli',t:0,T:14,c:{}}];b.q[0].T=20;
 act('menu:train');act('open:airbase');assert.deepEqual(sel,[b.i],'20s full powered vs 28s half powered');
 a.off=8;a.q=[];act('menu:train');act('open:airbase');assert.deepEqual(sel,[b.i]);
 a.off=0;a.pw=1;a.q=[{ty:'u',k:'tank',t:0,T:1,c:{}}];
 act('menu:train');act('open:airbase');assert.deepEqual(sel,[b.i],'Legacy forbidden front cannot take precedence');
 choose([a.i]);assert.deepEqual(sel,[a.i],'Explicit direct selection unaffected');
 act('open:plant');assert.equal($('#toast').textContent,'No completed '+B.plant[0]+' is ready');
 console.log('Operational two-airbase Train shortcut, true FIFO powered timing, legacy/offline guard and stale missing building PASS');
 `;
new Function(...Object.keys(args),body)(...Object.values(args));
