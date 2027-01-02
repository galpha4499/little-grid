// Actual fictional game's UI and engine functions in a lightweight viewport/DOM model.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);scripts.forEach(s=>new Function(s));const [engine,ui]=scripts;
class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},events:{},addEventListener(k,f){(this.events[k]??=[]).push(f)},showModal(){this.open=true},close(){this.open=false;for(const f of this.events.close||[])f()},getContext(){return new Ctx()},setPointerCapture(){},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,String(v))},removeItem(k){this.data.delete(k)}};
const args={navigator:{vibrate(){}},document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},setTimeout(f,t){if(!t)f();return t},clearTimeout(){},assert};
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+`
 pageReady=true;
 const oldE='You stood between our families and the invading army. Black oil seeps from the ground nearby, and there is ore in the hills. Make your base here.';
 const oldM='Engineers, work with the farmers and timber workers. We will start the oil well, mine and military base. Keep the well and mine staffed and connected to a storehouse.';
 const priest='You carry weapons we cannot comprehend. Yet you protected the Devi temple as though it were your own. We trust you.';
 const expected=[ARRIVAL_FUEL_ASK,ARRIVAL_FUEL_ELDER,ARRIVAL_FUEL_ENGINEER,ARRIVAL_FUEL_BUILD,REBUILD_PLEDGE];
 const terms=['well','mine','barracks'];
 const structures=()=>S.b.filter(b=>terms.includes(b.k));
 const pending=()=>arrivalWorksPending()&&!S.sc.worksStarted&&!structures().length;
 const texts=()=>S.dialogue.map(d=>d.text);
 function reachTrust(diff,w,h){
  newGame(0,diff,0,1);started=true;paused=false;sel=[];mode=null;boxMode=false;vw=w;vh=h;dlg.open=false;
  for(let i=0;i<3;i++)act('storynext');
  assert(!openingLocked());
  S.t=40;host();assert.equal(S.sc.wave,1);
  S.u=S.u.filter(u=>u.s!==1);rehash();story();
  assert(S.sc.secured[0]&&pending());
  assert.equal(S.dialogue.filter(d=>d.releaseWorks).length,1);
  assert.equal(texts().filter(t=>t===priest).length,1,'Grok priest cue changed');
  assert.deepEqual(texts().slice(-5),expected);
  assert.deepEqual(S.dialogue.slice(-5).map(d=>d.speaker),['Major Meghnadh','Village elder','Expedition engineer','Major Meghnadh','Sindhi farmer']);
  while(S.dialogue[0]&&S.dialogue[0].text!==ARRIVAL_FUEL_ASK)act('storynext');
  assert(pending());
 }
 for(const [w,h,diff] of [[390,844,1],[844,390,2],[1366,768,1]]){
  reachTrust(diff,w,h);
  assert(ARRIVAL_FUEL_ASK.includes('oil seep')&&ARRIVAL_FUEL_ELDER.includes('Beyond the fields'));
  assert(ARRIVAL_FUEL_ENGINEER.includes('converter')&&ARRIVAL_FUEL_ENGINEER.includes('scouts and helicopters'));
  for(let i=0;i<expected.length;i++){
   assert.equal(S.dialogue[0].text,expected[i]);
   const before=JSON.stringify(S.dialogue);
   assert(unpack(pack())&&pending());assert.equal(JSON.stringify(S.dialogue),before);
   const html=storyHtml();
   assert(html.includes(expected[i]));
   assert(html.includes(i===4?'Begin rebuilding':'Continue'));
   assert.equal(!!S.dialogue[0].releaseWorks,i===4);
   if(i<4){
    assert.equal(S.u.filter(waitingEngineer).length,3);
    assert(why(0,'b','well').includes('rebuilding dialogue')&&campaignSupplyAdvice()===null);
    const stock=JSON.stringify(N(0).res);act('storynext');assert(pending());assert.equal(JSON.stringify(N(0).res),stock);
   }else act('storynext');
  }
  assert(!arrivalWorksPending()&&S.sc.worksStarted);
  assert.equal(structures().length,3);assert.equal(new Set(structures().map(b=>b.k)).size,3);
  const ids=structures().map(b=>b.i);arrivalStartWorks();assert.deepEqual(structures().map(b=>b.i),ids);assert(unpack(pack()));assert.deepEqual(structures().map(b=>b.i),ids);
  // Existing v61 pending authored cards migrate exactly, marker and metadata intact.
  reachTrust(diff,w,h);
  S.dialogue=[{speaker:'Village priest',text:priest},{speaker:'Village elder',text:oldE,tag:'elder'},{speaker:'Major Meghnadh',text:oldM,tag:'major'},{speaker:'Sindhi farmer',text:REBUILD_PLEDGE,releaseWorks:1,tag:'release'}];
  assert(unpack(pack()));assert.deepEqual(texts(),[priest,...expected]);assert.equal(S.dialogue[2].tag,'elder');assert.equal(S.dialogue[4].tag,'major');assert.equal(S.dialogue[5].tag,'release');assert(pending());
  const restored=JSON.stringify(S.dialogue);assert(unpack(pack()));assert.equal(JSON.stringify(S.dialogue),restored);
  // If the elder has already been read, do not replay her line or the question.
  S.dialogue=[{speaker:'Major Meghnadh',text:oldM,tag:'major'},{speaker:'Sindhi farmer',text:REBUILD_PLEDGE,releaseWorks:1}];
  assert(unpack(pack()));assert.deepEqual(texts(),expected.slice(2));assert.equal(S.dialogue[1].tag,'major');
  S.dialogue=[{speaker:'Sindhi farmer',text:REBUILD_PLEDGE,releaseWorks:1}];
  assert(unpack(pack()));assert.deepEqual(texts(),[REBUILD_PLEDGE]);assert(pending());
  // Arbitrary altered text and a cue in the wrong speaker are untouched.
  S.dialogue=[{speaker:'Major Meghnadh',text:oldM+' Altered.'},{speaker:'Village elder',text:oldM},{speaker:'Sindhi farmer',text:REBUILD_PLEDGE,releaseWorks:1}];
  const arbitrary=JSON.stringify(S.dialogue);assert(unpack(pack()));assert.equal(JSON.stringify(S.dialogue),arbitrary);
  act('storynext');act('storynext');act('storynext');assert(S.sc.worksStarted&&!arrivalWorksPending());
  // Already released saves and Map2 do not repeat the fuel discovery.
  S.dialogue=[{speaker:'Major Meghnadh',text:oldM},{speaker:'Sindhi farmer',text:REBUILD_PLEDGE,releaseWorks:1}];
  const started=JSON.stringify(S.dialogue);assert(unpack(pack()));assert.equal(JSON.stringify(S.dialogue),started);
  newGame(0,diff,0,2,true);assert(!texts().some(t=>expected.includes(t)));assert(S.dialogue.some(d=>d.text.includes('supplies are operational')));assert(mine(0,'well').length===1&&mine(0,'mine').length===1);
  assert(unpack(pack()));assert(!texts().some(t=>expected.includes(t)));
  console.log(w+'×'+h+' diff '+diff+': actual post-defence fuel conversation, Continue and final rebuild release, each pending card save, legacy partial migration, Map2 supply continuity PASS');
 }
`;
new Function(...Object.keys(args),body)(...Object.values(args));
