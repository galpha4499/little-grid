// Actual game controller + full simulation tick, lightweight viewport DOM model.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);scripts.forEach(s=>new Function(s));const [engine,ui]=scripts;
class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},events:{},addEventListener(k,f){(this.events[k]??=[]).push(f)},showModal(){this.open=true},close(){this.open=false;for(const f of this.events.close||[])f()},getContext(){return new Ctx()},setPointerCapture(){},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
let hit=null;const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},elementFromPoint(){return hit},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){return this.data.set(k,String(v))},removeItem(k){return this.data.delete(k)}};
let ms=1000;const events={};const args={navigator:{vibrate(){}},document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(k,f){(events[k]??=[]).push(f)},requestAnimationFrame(){},setTimeout(f,t){if(!t)f();return t},clearTimeout(){},performance:{now:()=>ms},assert,advance:n=>ms+=n,setHit:b=>hit=b,emit:(type,e)=>events[type]?.forEach(f=>f({...e,type}))};
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+`
 pageReady=true;
 const button=a=>{let b={dataset:{a},disabled:false};b.closest=()=>b;return b};
 const ev=(target,detail=1)=>({target,clientX:30,clientY:40,pointerId:1,isPrimary:true,button:0,pointerType:'touch',detail});
 const actions=(html,kind)=>[...html.matchAll(new RegExp('data-a="('+kind+':[^"]+)"','g'))].map(m=>m[1]);
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
  newGame(0,1,0,1);started=true;paused=false;sel=[];mode=null;boxMode=false;vw=w;vh=h;dlg.open=false;while(openingLocked())dismissStory();
  const hq=cities(0).find(expeditionHQ);assert(order(hq,'u','citizen'));assert(order(hq,'u','citizen'));choose([hq.i]);
  const old=hq.q[0],second=hq.q[1],before=actions($('#acts').innerHTML,'cancel');assert.equal(before.length,2);
  const oldBtn=button(before[0]);setHit(oldBtn);advance(500);emit('pointerdown',ev(oldBtn));
  // Real simulation advances the queue while the original finger is still on the first row.
  old.t=old.T-.001;tick(.1);assert.equal(hq.q.length,1);assert.equal(hq.q[0],second);ui(true);
  const after=actions($('#acts').innerHTML,'cancel');assert.equal(after.length,1);let fresh=button(after[0]);setHit(fresh);
  const stock=JSON.stringify(N(0).res);emit('pointerup',ev(oldBtn));emit('click',ev(fresh));
  assert.equal(hq.q.length,1,'stale first-slot tap must not cancel the next paid order');assert.equal(hq.q[0],second);assert.equal(JSON.stringify(N(0).res),stock);
  assert.notEqual(before[0],after[0]);act(before[0]);assert.equal(hq.q[0],second);
  // Progress redraw of the same order keeps its action identity.
  second.t=second.T*.5;ui(true);assert.equal(actions($('#acts').innerHTML,'cancel')[0],after[0]);
  // A deliberate fresh tap refunds the actual remaining order once.
  const prior={...N(0).res},paid={...second.c};advance(500);setHit(fresh);emit('pointerdown',ev(fresh));emit('pointerup',ev(fresh));emit('click',ev(fresh));
  assert.equal(hq.q.length,0);for(const k in paid)assert.equal(N(0).res[k],prior[k]+paid[k]);
  // Research modal protects its live queue too, including stale direct callbacks.
  const lab=researchBase(0);assert(lab);assert(order(lab,'u','citizen'));assert(order(lab,'u','citizen'));libraryPage();
  let rs=actions(dlg.innerHTML,'lcancel');assert.equal(rs.length,2);const r1=lab.q[0],r2=lab.q[1];r1.t=r1.T-.001;tick(.1);assert.equal(lab.q[0],r2);libraryPage();
  const next=actions(dlg.innerHTML,'lcancel')[0];assert.notEqual(rs[0],next);act(rs[0]);assert.equal(lab.q[0],r2);act(next);assert.equal(lab.q.length,0);
  // Transient UI identities do not affect serialized save and load.
  assert(order(hq,'u','citizen'));let raw=pack();assert(unpack(raw));assert.equal(cities(0).find(expeditionHQ).q.length,1);
  console.log(w+'×'+h+': actual completed-row touch race prevented, stable progress identity, exact fresh refund, research and save/load PASS');
 }
`;
new Function(...Object.keys(args),body)(...Object.values(args));
