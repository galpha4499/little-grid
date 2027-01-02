// Test actual engine and UI action functions with lightweight DOM stubs.
// No dependency on Chromium or native canvas; not a browser layout test.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
scripts.forEach(s=>new Function(s));
const [engine,ui]=scripts;
assert(h.includes('// BHARAT_PRODUCTION_MENU_CLARITY_V1'));
assert(h.includes('flex:0 0 76px;min-height:76px'));
class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},addEventListener(){},getContext(){return new Ctx()},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,v)},removeItem(k){this.data.delete(k)}};
const args={document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},setTimeout(){return 0},clearTimeout(){},assert};
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+`
 // This extracted controller fixture represents the post-startup state.
 pageReady=true;
 const state=()=>JSON.stringify([S.t,S.sc,S.u.map(u=>[u.i,u.x,u.y,u.hp,u.o]),S.n.map(n=>n.res),S.b.map(b=>[b.i,b.q])]);
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
  newGame(0,1,0,1);started=true;paused=false;sel=[];mode=null;vw=w;vh=h;z=1.55;
  const hq=cities(0).find(expeditionHQ),towns=cities(0).filter(c=>!expeditionHQ(c)),ids=JSON.stringify(S.u.map(u=>u.i)),start=state();
  act('train-role:engineer');assert.equal(state(),start,'No production during opening gate');
  while(openingLocked())dismissStory();act('menu:train');
  const html=$('#acts').innerHTML;
  assert(html.includes('data-a="train-role:engineer"')&&html.includes('data-a="train-role:villager"'));
  assert(html.indexOf('train-role:engineer')<html.indexOf('train-role:villager')&&html.indexOf('train-role:villager')<html.indexOf('open:hq'),'Role actions first in compact horizontal rail');
  assert(!html.includes('data-a="train"'));assert($('#head').innerHTML.includes('Engineers: fort · Villagers: towns'));
  const before={...N(0).res},price=cost(0,'u','citizen'),camera=[cx,cy,z];
  act('train-role:engineer');act('train-role:engineer');assert.equal(hq.q.length,2);assert(towns.every(c=>c.q.length===0));
  assert.equal($('#toast').textContent,'Queued Engineers at Expedition Fort');
  for(const k in price)assert.equal(N(0).res[k],before[k]-2*price[k]);
  act('train-role:villager');act('train-role:villager');assert.equal(hq.q.length,2);assert(towns.every(c=>c.q.length===1));
  assert($('#toast').textContent.includes('Queued Sindhi villagers'));assert.deepEqual([cx,cy,z],camera);
  assert.equal(JSON.stringify(S.u.map(u=>u.i)),ids,'No instant spawning');
  // Actual queue rendering distinguishes the two identical engine citizen orders.
  choose([hq.i]);assert($('#head').innerHTML.includes('Queue 2/6 · Engineers 0%'));
  assert($('#acts').innerHTML.includes('aria-label="Cancel Engineers"')&&$('#acts').innerHTML.includes('Queued · Cancel'));
  hq.q[0].t=hq.q[0].T*.5;ui(true);assert($('#head').innerHTML.includes('Engineers 50%'));
  const prior={...N(0).res};act('cancel:1');assert.equal(hq.q.length,1);
  for(const k in price)assert.equal(N(0).res[k],prior[k]+price[k]);
  assert($('#toast').textContent.includes('Cancelled Engineers'));
  choose([towns[0].i]);assert($('#acts').innerHTML.includes('aria-label="Cancel Sindhi villagers"')&&$('#acts').innerHTML.includes('data-p="village1"'));
  // Use real complete() to verify role flags from the existing engine.
  const q1=hq.q.shift(),q2=towns[0].q.shift(),old=S.u.length;
  complete(hq,q1);complete(towns[0],q2);assert.equal(S.u.length,old+2);
  assert(!S.u[old].villager&&S.u[old+1].villager);assert(waitingEngineer(S.u[old]));assert(!waitingEngineer(S.u[old+1]));
  // Full queue remains a role-specific block, even if civilian towns have room.
  Object.keys(N(0).res).forEach(k=>N(0).res[k]=10000);
  while(hq.q.length<6)assert(order(hq,'u','citizen'));choose([]);act('menu:train');
  assert($('#acts').innerHTML.includes('class="act off" data-a="train-role:engineer"'));
  const full=state();act('train-role:engineer');assert.equal(state(),full);assert.equal($('#toast').textContent,'The queue is full');
  choose([hq.i]);assert($('#head').innerHTML.includes('Queue 6/6 full'));
  assert($('#acts').innerHTML.includes('class="act off" data-a="q:u:citizen"'));
  const oldq=hq.q.length;act('q:u:citizen');assert.equal(hq.q.length,oldq);assert.equal($('#toast').textContent,'The queue is full');
  // Existing generic legacy action must not claim success if every city queue is full.
  for(const c of towns)while(c.q.length<6)assert(order(c,'u','citizen'));choose([]);act('menu:train');
  const allFull=state();act('train');assert.equal(state(),allFull);assert.equal($('#toast').textContent,'The queue is full');
  act('res:wealth');assert($('#toast').textContent.includes('No commerce limit'));assert(!$('#toast').textContent.includes('1000000000'));
  // Save format and existing queue structures remain unchanged.
  assert(unpack(pack()));assert(cities(0).find(expeditionHQ).q.length===6);
  console.log(w+'×'+h+': role orders, exact accounting/spawn, queue labels/status/full block, cap copy, save/load pass');
 }

`;
new Function(...Object.keys(args),body)(...Object.values(args));
