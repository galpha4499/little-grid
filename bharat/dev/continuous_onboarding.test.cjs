// Test actual engine and UI action functions with lightweight DOM stubs.
// No dependency on Chromium or native canvas; not a browser layout test.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
scripts.forEach(s=>new Function(s));
const [engine,ui]=scripts;
assert(h.includes('// BHARAT_CONTINUOUS_ONBOARDING_V1'));
assert(h.includes('min-height:44px;height:44px;white-space:nowrap'));
class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},addEventListener(){},getContext(){return new Ctx()},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,v)},removeItem(k){this.data.delete(k)}};
const args={document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},setTimeout(){return 0},clearTimeout(){},assert};
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+`
 // This extracted controller fixture represents the post-startup state.
 pageReady=true;
 const state=()=>JSON.stringify([S.t,S.sc.wave,S.sc.secured,S.sc.worksPending,S.sc.worksStarted,S.sc.found,S.u.map(u=>[u.i,u.x,u.y,u.hp,u.o]),S.n.map(n=>n.res)]);
 const coords=o=>[(o.x-cx)*z+vw/2,(o.y-cy)*z+vh/2];
 const current=()=>JSON.stringify(sel);
 const start=(w,h)=>{newGame(0,1,0,1);started=true;paused=false;sel=[];mode=null;vw=w;vh=h;z=1;look(230,1000);for(let i=0;i<3;i++)act('storynext')};
 start(390,844);
 assert.equal(sel.length,4);assert(units().every(u=>!onscreen(u.x,u.y,0)));
 assert(offscreenOpeningParas(units()));assert($('#head').innerHTML.includes('At the fort, off-screen.'));
 assert($('#head').innerHTML.includes('data-a=locateparas'));
 assert($('#msg').innerHTML.includes('Tap to locate'));
 const initial=state(),ids=current(),camera=[cx,cy,z];
 act('locateparas');assert.notDeepEqual([cx,cy,z],camera);assert.equal(state(),initial);assert.equal(current(),ids);
 assert(units().every(u=>onscreen(u.x,u.y,0)));assert(!$('#head').innerHTML.includes('data-a=locateparas'));
 act('tips');assert.deepEqual([cx,cy,z],camera);assert.equal(current(),ids);assert.equal(state(),initial);
 // The actual temple click works with the pre-existing orderGoal mechanism,
 // so the new clue does not require any novel action or order path.
 const v=arrivalVillages()[0];assert.equal(hitTest(v.x,v.y)?.i,v.i);
 tap(...coords(v),false,false);assert(units().every(u=>u.o?.a==='go'));assert.equal(current(),ids);
 ui(true);assert($('#head').innerHTML.includes('Paras advancing'));
 // A selected idle squad auto-dugs in after time; that must not hide the
 // critical at-fort clue. Controlled fixture only.
 start(390,844);for(let u of units())u.still=6;ui(true);assert($('#head').innerHTML.includes('At the fort, off-screen.'));
 // Rebuild gate remains separate: no early action, no offscreen panel.
 S.sc.secured[0]=1;S.sc.worksPending=1;S.sc.worksStarted=0;const rebuild=state();ui(true);
 assert(!firstArrivalBattle());assert(!$('#head').innerHTML.includes('data-a=locateparas'));assert(campaignAdvice()[0].includes('rebuilding dialogue'));
 act('locateparas');assert.equal(state(),rebuild);
 // Existing desktop/landscape HQ opening camera and empty selection retained.
 for(let [w,h] of [[844,390],[960,540]]){
  start(w,h);assert.equal(sel.length,0);assert($('#msg').innerHTML.includes('Select Army, then locate the village'));assert($('#msg').innerHTML.includes('Tap to locate'));
  const v=arrivalVillages()[0],before=state();act('army');assert.equal(sel.length,4);const ids=current();
  act('tips');assert.equal(current(),ids);assert(onscreen(v.x,v.y,0));assert.equal(state(),before);
  assert(!$('#head').innerHTML.includes('data-a=locateparas'));
 }
 // Map2 siege: only eight scripted besiegers are counted.
 newGame(0,1,0,2,true);started=true;sel=[];vw=390;vh=844;z=1.56;look(king().x,king().y);
 assert.equal(S.sc.royalGuard.length,8);const g=campaignAdvice();assert(g[0].includes('8/8'));assert.equal(g[1],'see:'+king().i);
 byId.get(S.sc.royalGuard[0]).hp=0;assert(campaignAdvice()[0].includes('7/8'));
 for(let id of S.sc.royalGuard)byId.get(id).hp=0;
 assert(campaignAdvice()[0].includes('Besiegers defeated · Approach Dahir with Paras'));
 assert(S.u.some(u=>u.s===1&&u.hp>0),'Other enemies must not count as siege guards');
 const before=state();ui(true);assert.equal(state(),before);assert($('#msg').innerHTML.includes('Besiegers defeated'));
 S.sc.dahirMet=1;assert(campaignAdvice()[0].includes('Expedition Fort'));
 console.log('Actual UI/engine: 390×844 selected/offscreen/focus/temple order; rebuild gate; 844×390/960×540 locator; 8→7→0 siege guards; no simulation mutation from new UI.');
`;
new Function(...Object.keys(args),body)(...Object.values(args));
