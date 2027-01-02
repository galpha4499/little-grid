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
 function eq(a,b){assert(Math.abs(a-b)<1e-6)}
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
  newGame(0,1,0,2,true);while(S.dialogue?.length)dismissStory();started=true;paused=false;sel=[];mode=null;vw=w;vh=h;z=1.55;
  let b=built(0,'airbase')[0],n=N(0),p=built(0,'power')[0],price=cost(0,'u','heli'),prev={...n.res};
  assert.equal(helicopterCount(0),1);choose([b.i]);act('q:u:heli');assert.equal(b.q.length,1);assert.equal(helicopterCount(0),2);
  for(const k in price)eq(n.res[k],prev[k]-price[k]);
  const q=b.q[0],duration=q.T;assert.equal(duration,16);
  p.fuel=0;grid();assert.equal(b.pw,0);assert.equal(b.gr,1);
  structure(b,1);assert.equal(q.t,0);ui(true);assert.match($('#head').innerHTML,/paused: no electricity · check power/);
  const state=pack();campaignQueueStatus(b);assert.equal(pack(),state);
  // Partial supply moves this same paid queue at the actual existing fractional rate.
  b.pw=.5;structure(b,2);eq(q.t,1);ui(true);assert.match($('#head').innerHTML,/50% power/);
  b.pw=0;b.gr=0;structure(b,1);eq(q.t,1);ui(true);assert.match($('#head').innerHTML,/paused: off grid · add a pylon/);
  b.off=5;b.pw=1;structure(b,1);eq(q.t,1);ui(true);assert.match($('#head').innerHTML,/paused: offline/);
  b.off=0;p.fuel=16;grid();assert.equal(b.pw,1);for(let i=0;i<duration+1&&b.q.length;i++)structure(b,1);
  assert.equal(b.q.length,0);assert.equal(helicopterCount(0),2);assert.equal(N(0).res.oil,prev.oil-price.oil);assert.equal(N(0).res.metal,prev.metal-price.metal);
  // Legacy unavailable and assimilating queues show their distinct blockers, without editing save data.
  b.q=[{ty:'u',k:'tank',c:{metal:10},t:0,T:8}];ui(true);assert.match($('#head').innerHTML,/paused: unavailable order/);b.q=[];
  const hq=royalHome();assert(order(hq,'u','citizen'));hq.as=8;choose([hq.i]);ui(true);assert.match($('#head').innerHTML,/paused: town assimilating/);
  console.log(w+'x'+h+': actual paid helicopter queue, true no-power/partial/off-grid/offline progress, original 16s completion, legacy and assimilation messages PASS');
 }
 `;
new Function(...Object.keys(args),body)(...Object.values(args));
