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
 const confirmDisabled=()=>$('#confirm').innerHTML.includes('data-a=yes disabled');
 const screen=(a,b)=>[(a-cx)*z+vw/2,(b-cy)*z+vh/2];
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
  newGame(0,1,0,1);started=true;paused=false;sel=[];mode=null;boxMode=false;vw=w;vh=h;dlg.open=false;while(openingLocked())dismissStory();
  const early=S.u.find(u=>u.s===0&&u.k==='para');choose([early.i]);
  assert($('#acts').innerHTML.includes('class="act off" data-a="rope-deploy"'),'campaign action discoverable but locked at opening');
  act('rope-deploy');assert(!mode);assert($('#toast').textContent.includes('after village rebuilding'));
  newGame(0,1,0,2,true);started=true;paused=false;sel=[];mode=null;boxMode=false;dlg.open=false;while(openingLocked())dismissStory();
  const heli=S.u.find(u=>u.s===0&&u.k==='heli'),para=S.u.find(u=>u.s===0&&u.k==='para');assert(heli&&para);seen.fill(1);
  para.x=para.px=heli.x;para.y=para.py=heli.y;const beforeUnits=S.u.length,stock=JSON.stringify(N(0).res);
  choose([heli.i]);assert($('#acts').innerHTML.includes('class="act" data-a="rope-deploy"'));assert($('#acts').innerHTML.indexOf('rope-deploy')<$('#acts').innerHTML.indexOf('stop'));
  act('rope-deploy');assert(mode?.craft===heli.i&&mode.rope&&mode.ids.includes(para.i));assert(confirmDisabled());assert($('#head').innerHTML.includes('Tap open ground you have seen'));
  let good=null,bad=null;
  for(let x=30;x<W-30&&(!good||!bad);x+=20)for(let y=30;y<H-30&&(!good||!bad);y+=20)if(inRegion(x,y)){if(dropGround(x,y)&&!good&&dist(x,y,heli.x,heli.y)>100&&!hitTest(x,y))good=[x,y];else if(!dropGround(x,y)&&!bad)bad=[x,y]}
  assert(good&&bad);look(...good);tap(...screen(...good));assert(mode.x&&mode.y);assert(!confirmDisabled());assert($('#head').innerHTML.includes('will deploy here'));
  look(...bad);tap(...screen(...bad));assert(!mode.x&&confirmDisabled(),'invalid new preview must disarm earlier valid target');
  look(...good);tap(...screen(...good));assert(!confirmDisabled());
  heli.fly={t:0,T:1};ui(true);assert(confirmDisabled());assert($('#head').innerHTML.includes('Deployment changed'));
  act('yes');assert(mode&&!para.fly&&!heli.rope,'stale confirmation must not dispatch a changed group');
  delete heli.fly;ui(true);assert(!confirmDisabled());let requested=mode.ids.slice();para.att=1;act('yes');assert(!mode&&heli.rope&&para.fly?.rope===heli.i);assert.deepEqual(sel,requested);assert.equal(S.u.length,beforeUnits);assert.equal(JSON.stringify(N(0).res),stock);
  assert($('#head').innerHTML.includes('ready to command after landing'));assert($('#acts').hidden);
  // No new destination or hidden queued movement from a tap during flight.
  const state=JSON.stringify(units().map(u=>u.o));look(...good);tap(...screen(...good));assert.equal(JSON.stringify(units().map(u=>u.o)),state);assert($('#toast').textContent.includes('wait until they land'));
  for(let i=0;i<200;i++){if(heli.rope)ropeThink(heli,.1);for(const id of requested){let u=byId.get(id);if(u?.fly?.rope)ropePassenger(u,.1)}}
  assert(!heli.rope&&!para.fly&&para.dropT>S.t);assert.deepEqual(sel,requested);ui(true);assert($('#acts').innerHTML.includes('class="act off" data-a="rope-deploy"'));act('rope-deploy');assert(!mode&&$('#toast').textContent.includes('recharges'));
  console.log(w+'×'+h+': locked early, helicopter command first, valid/invalid target, stale readiness, real deployment and landing selection/cooldown PASS');
 }
`;
new Function(...Object.keys(args),body)(...Object.values(args));
