// Test actual engine and UI action functions with lightweight DOM stubs.
// No dependency on Chromium or native canvas; not a browser layout test.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
scripts.forEach(s=>new Function(s));
const [engine,ui]=scripts;
class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},addEventListener(){},getContext(){return new Ctx()},offsetHeight:132,showModal(){this.open=true},close(){this.open=false},clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,v)},removeItem(k){this.data.delete(k)}};
const args={document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},setTimeout(){return 0},clearTimeout(){},assert};
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+`
 pageReady=true;
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
  let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
  newGame(0,1,0,2,true);started=true;paused=false;sel=[];mode=null;vw=w;vh=h;z=1.55;S.calm=1;S.tut=null;N(0).auto=0;
  const home=royalHome(),first=mine(0,'well')[0],ore=mine(0,'mine')[0],p=suggest(0,'well',home.x,home.y,700);
  const u=S.u.find(u=>u.i===18),price=cost(0,'b','well'),stock={...N(0).res};assert(p&&workerCan(u,'well'));
  const spare=construct(0,'well',...p,[u]);assert(spare);
  for(const r in price)assert.equal(stock[r]-N(0).res[r],price[r]);
  for(let i=0;i<400;i++)tick(.1);
  assert(spare.done>=1&&ships(spare)&&workers(spare)>0);assert.equal(workers(first),1);assert.equal(workers(ore),1);
  economy(N(0));assert.equal(N(0).rate.oil,76);assert(N(0).rate.metal>0);
  const metal=N(0).rate.metal,initial={...N(0).res},n0=S.u.length;
  choose([home.i]);act('district');act('pray4');act('pray4');
  assert.equal(prayersAt(home).length,8);
  assert.equal(S.u.length,n0);
  assert.deepEqual(N(0).res,initial,'Prayer assignments do not charge resources');
  economy(N(0));
  console.log(w+'x'+h+' after two batches: oil='+N(0).rate.oil+', metal='+N(0).rate.metal);
  assert.equal(N(0).rate.metal,metal,'Do not remove sole live ore crew while spare oil crew is eligible');
  assert.equal(N(0).rate.oil,38,'One existing live oil producer remains');
  assert.equal(new Set(prayersAt(home).map(v=>v.o.slot)).size,8);
  assert(!$('#toast').textContent.includes('crew reassigned'));
  // Existing fallback is retained when the player deliberately asks for more.
  act('pray4');assert.equal(prayersAt(home).length,10);
  assert.match($('#toast').textContent,/crew reassigned; restaff/);
  economy(N(0));assert.equal(N(0).rate.oil,0);assert.equal(N(0).rate.metal,0);
  assert(prayersAt(home).length<=prayerLimit(home));assert.equal(faithCap(),60+10*S.faith.n);assert.equal(faithRate(),.5*S.faith.n);
  act('return4');assert.equal(prayersAt(home).length,6);
  assert.equal(new Set(prayersAt(home).map(v=>v.o.slot)).size,6);
  const savedPrayer=prayersAt(home).map(v=>[v.i,v.o.slot]);
  assert(unpack(pack()));assert.deepEqual(prayersAt(royalHome()).map(v=>[v.i,v.o.slot]),savedPrayer);
  console.log('  paid spare, actual Pray +4/Return actions, optional fallback warning, existing faith cap PASS');
 }
`;
new Function(...Object.keys(args),body)(...Object.values(args));
