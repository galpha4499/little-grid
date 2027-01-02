// Test actual engine and UI action functions with lightweight DOM stubs.
// No dependency on Chromium or native canvas; not a browser layout test.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
scripts.forEach(s=>new Function(s));
const [engine,ui]=scripts;



class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},events:{},addEventListener(k,f){(this.events[k]??=[]).push(f)},showModal(){this.open=true},close(){this.open=false;for(const f of this.events.close||[])f()},getContext(){return new Ctx()},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,v)},removeItem(k){this.data.delete(k)}};
const args={document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},setTimeout(f,ms){if(!ms)f();return 0},clearTimeout(){},assert};
assert(h.includes('// BHARAT_WORKER_DOCK_TRUTH_V1'));
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+`
 const state=()=>JSON.stringify([S.t,S.sc,S.b.map(b=>[b.i,b.s,b.done,b.hp]),S.u.map(u=>[u.i,u.x,u.y,u.o]),N(0).res]);
 const badge=()=>$('#side').innerHTML.includes('data-a="idle"');
 const screen=(a,b)=>[(a-cx)*z+vw/2,(b-cy)*z+vh/2];
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
  newGame(0,1,0,1);pageReady=true;started=true;paused=false;sel=[];mode=null;vw=w;vh=h;z=1.55;dlg.open=false;while(openingLocked())dismissStory();
  choose([]);look(600,900);ui(true);
  const lock=S.u.filter(waitingEngineer),local=S.u.find(u=>u.s===0&&u.villager);
  assert(lock.length===3&&local&&lock.every(u=>!u.o));assert.equal(idleWorkers().length,0);assert(!badge());
  const before=state(),cam=[cx,cy,z];act('idle');assert.deepEqual(sel,[]);assert.deepEqual([cx,cy,z],cam);assert.equal(state(),before);
  assert($('#toast').textContent.includes('release engineers'));
  choose([lock[0].i]);assert($('#head').innerHTML.includes('Expedition engineers'));assert($('#head').innerHTML.includes('first village'));assert($('#acts').hidden&&!$('#panel').hidden);
  act('auto');assert.deepEqual(sel,[lock[0].i]);assert.equal(state(),before);act('menu:build');assert.equal(menuPage,'');assert.equal(state(),before);
  look(lock[0].x,lock[0].y);const p=suggest(0,'wall',lock[0].x,lock[0].y,180);assert(p);tap(...screen(p[0],p[1]),false,false);
  assert(!lock[0].o);assert.deepEqual(sel,[lock[0].i]);assert.equal(state(),before);assert($('#toast').textContent.includes('release engineers'));
  // Local workers remain available even before the expedition's release.
  give(local,null);choose([]);assert.equal(idleWorkers().length,1);assert(badge());assert($('#side').innerHTML.includes('aria-label="Idle 1"'));
  act('idle');assert.deepEqual(sel,[local.i]);assert($('#head').innerHTML.includes('Sindhi villagers'));assert($('#head').innerHTML.includes('Farm and gather timber'));assert($('#acts').innerHTML.includes('Find work')&&$('#acts').innerHTML.includes('Build'));
  act('auto');assert(local.o&&['work','build'].includes(local.o.a));assert(workerCan(local,byId.get(local.o.id)));assert($('#toast').textContent.includes('1 of 1 worker groups assigned'));assert(lock.every(u=>!u.o));
  // First village secured but the existing rebuilding dialogue remains unacknowledged.
  S.sc.secured[0]=1;S.sc.worksPending=1;choose([lock[0].i]);assert($('#head').innerHTML.includes('dialogue is complete'));assert($('#acts').hidden);
  choose([]);assert(!lock.some(u=>idleWorkers().includes(u)));assert(!badge());
  // The established release path remains intact, including role and build controls.
  S.dialogue=[{speaker:'Expedition engineer',text:'Begin rebuilding',releaseWorks:1}];act('storynext');assert(!arrivalWorksPending()&&S.sc.worksStarted);
  give(lock[0],null);choose([]);assert(idleWorkers().includes(lock[0])&&badge());act('idle');assert.deepEqual(sel,[lock[0].i]);
  assert($('#head').innerHTML.includes('Expedition engineers')&&$('#head').innerHTML.includes('maintain expedition facilities'));
  assert($('#acts').innerHTML.includes('Find work')&&$('#acts').innerHTML.includes('Build'));
  // Controlled fixture: no worker sites available, Find Work cannot imply success.
  const buildings=S.b;S.b=S.b.filter(b=>b.k==='city');choose([lock[0].i]);act('auto');assert.deepEqual(sel,[lock[0].i]);assert(!lock[0].o);assert($('#toast').textContent.includes('No available work sites'));S.b=buildings;
  choose([local.i]);assert($('#head').innerHTML.includes('mine local ore'));
  // Fresh Map2 has normal expedition engineers; locals arrive through existing recruiting.
  newGame(0,1,0,2,true);pageReady=true;started=true;paused=false;sel=[];mode=null;dlg.open=false;
  const e2=S.u.find(u=>u.s===0&&u.k==='citizen'&&!u.villager);assert(e2);
  choose([e2.i]);assert($('#head').innerHTML.includes('Expedition engineers'));assert($('#acts').innerHTML.includes('Find work'));
  testGame(1);pageReady=true;started=true;sel=[];mode=null;dlg.open=false;const worker=S.u.find(u=>u.s===0&&u.k==='citizen');assert(worker);give(worker,null);choose([worker.i]);assert($('#head').innerHTML.includes('Worker group'));assert($('#acts').innerHTML.includes('Find work'));
  console.log(w+'×'+h+': locked engineer no false Idle/Build/Find work or camera jump; real local assignment, rebuilding release, no-site feedback, Map2/sandbox PASS');
 }
`;
new Function(...Object.keys(args),body)(...Object.values(args));
