// Test actual engine and UI action functions with lightweight DOM stubs.
// No dependency on Chromium or native canvas; not a browser layout test.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
scripts.forEach(s=>new Function(s));
const [engine,ui]=scripts;
assert(h.includes('// BHARAT_CAMPAIGN_UI_GUARDRAILS_V1'));


class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},events:{},addEventListener(k,f){(this.events[k]??=[]).push(f)},showModal(){this.open=true},close(){this.open=false;for(const f of this.events.close||[])f()},getContext(){return new Ctx()},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,v)},removeItem(k){this.data.delete(k)}};
const args={document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},setTimeout(f,ms){if(!ms)f();return 0},clearTimeout(){},assert};
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+`
 // This extracted controller fixture represents the post-startup state.
 pageReady=true;
 const state=()=>JSON.stringify([S.t,S.sc,S.won,S.b.map(b=>[b.i,b.s,b.hp,b.done]),S.u.map(u=>[u.i,u.x,u.y,u.o]),S.n.map(n=>n.res)]);
 // Verify actual title handler: impossible Close removed, active resume
 // title still has a genuine close action.
 newGame(0,1,0,1);started=false;paused=true;sel=[];mode=null;vw=390;vh=844;z=1.55;startPage();
 assert(!dlg.innerHTML.includes('data-a=close'));assert(dlg.open);act('close');assert(dlg.open&&dlg.dataset.k==='start');
 started=true;startPage();assert(dlg.innerHTML.includes('data-a=close'));act('close');assert(!dlg.open);
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
  newGame(0,1,0,1);started=true;paused=false;sel=[];mode=null;vw=w;vh=h;z=1.55;dlg.open=false;ui(true);
  const before=state();assert(openingLocked());assert($('#side').hidden&&$('#stat').hidden&&$('#panel').hidden);
  assert($('#res').innerHTML.includes('data-a="res:food" disabled'));assert(!$('#msg').innerHTML.includes('data-a=tips'));
  assert($('#msg').innerHTML.includes('data-a=storynext')&&$('#msg').innerHTML.includes('Continue'));
  act('army');act('pause');tick(.1);assert.equal(state(),before);assert.equal(sel.length,0);
  for(let i=0;i<2;i++){act('storynext');assert(openingLocked());assert($('#stat').hidden&&$('#side').hidden);assert($('#msg').innerHTML.includes('data-a=storynext'))}
  act('storynext');assert(!openingLocked());assert(!$('#stat').hidden);assert(!$('#res').innerHTML.includes(' disabled'));
  assert($('#msg').innerHTML.includes('data-a=tips'));assert.equal(S.t,0);assert.equal(S.sc.wave,0);
  const hq=byId.get(S.sc.hq),V=arrivalVillages();
  for(const b of [hq,...V]){
   choose([b.i]);assert(!$('#head').innerHTML.includes('data-a=raze'));const pre=state();
   act('raze');assert(!dlg.open);assert.equal(state(),pre);
   act('razeyes:'+b.i);assert(byId.get(b.i)===b);assert.equal(state(),pre);
  }
  const farms=S.b.filter(b=>b.s===0&&b.k==='farm');assert(farms.length>1);
  const a=farms[0],b=farms[1];choose([a.i]);assert($('#head').innerHTML.includes('data-a=raze'));
  const ordinary=state();act('razeyes:'+a.i);assert.equal(state(),ordinary,'No destructive action without explicit modal');
  act('raze');assert(dlg.open&&dlg.dataset.k==='raze-confirm'&&dlg.dataset.razeTarget===String(a.i));
  act('razeyes:'+b.i);assert.equal(state(),ordinary,'Wrong target ignored');assert(dlg.open);
  act('close');assert(!dlg.open);assert.equal(state(),ordinary,'Keep it preserved structure');
  // Stale ownership change while confirmation is displayed: revalidation
  // must refuse rather than destroy the now non-owned object.
  act('raze');a.s=1;const changed=state();act('razeyes:'+a.i);assert(!dlg.open);assert(byId.get(a.i)===a);assert.equal(state(),changed);
  a.s=0;choose([a.i]);act('raze');act('razeyes:'+a.i);assert(!dlg.open);assert(!byId.has(a.i));assert(!S.b.includes(a));
  assert(V.every(v=>byId.get(v.i)===v));arrivalStory();assert.equal(S.won,null);
  // Scenario-required royal village and both captured tracked bases retain
  // their world IDs; ordinary existing buildings remain removable.
  newGame(0,1,0,2,true);started=true;sel=[];mode=null;dlg.open=false;
  const royal=byId.get(S.sc.fort);choose([royal.i]);assert(!$('#head').innerHTML.includes('data-a=raze'));act('raze');assert(!dlg.open&&byId.get(royal.i)===royal);
  for(const id of S.sc.finalBases){const base=byId.get(id);capture(base,0);choose([id]);assert(!$('#head').innerHTML.includes('data-a=raze'));act('raze');assert(!dlg.open);act('razeyes:'+id);assert(byId.get(id)===base)}
  help();assert(dlg.innerHTML.includes('right-drag the map')&&dlg.innerHTML.includes('left-drag a selection box')&&dlg.innerHTML.includes('rebuilding dialogue is complete'));act('close');assert(!dlg.open);
  // Sandbox retains ordinary confirmed razing.
  testGame(1);started=true;mode=null;sel=[];dlg.open=false;
  const normal=S.b.find(b=>b.s===0&&b.k!=='city'&&!b.cap0);assert(normal);choose([normal.i]);act('raze');assert(dlg.open);act('razeyes:'+normal.i);assert(!byId.has(normal.i));
  console.log(w+'×'+h+': actual title, opening controls, mandatory structures, stale modal/ownership and ordinary/sandbox Raze, Help copy pass.');
 }

`;
new Function(...Object.keys(args),body)(...Object.values(args));
