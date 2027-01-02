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
 function reseed(seed){Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296}}
 for(const [w,h] of [[390,844],[844,390],[1366,768]]){
  reseed(1337);newGame(0,1,0,1);started=true;paused=false;sel=[];mode=null;boxMode=false;vw=w;vh=h;dlg.open=false;delete view.ord;
  while(openingLocked())act('storynext');
  const V=arrivalVillages(),v=V[0],A=()=>S.u.filter(u=>u.s===0&&!ANCIENT.has(u.k)&&!civ(u.k)&&armed(u.k)&&u.hp>0);
  send(A(),v.x+20,v.y+45,'attack');
  for(let i=0;i<4200&&!S.sc.secured[0]&&S.won==null;i++)tick(.1);
  assert(S.sc.secured[0]);assert(arrivalWorksPending());
  while(S.dialogue.length&&S.dialogue[0].text!==ARRIVAL_FUEL_ASK)act('storynext');
  const P=S.u.find(u=>u.leader&&u.s===0&&u.k==='para');assert(P&&storyVisible(P)&&gap(P,v)<165);
  const shots=[];
  for(let i=0;i<4;i++){
   const d=S.dialogue[0],f=storyFocus(d);assert(f);
   assert.equal(f.target,i===0||i===3?P.i:v.i);
   assert(storyHtml().includes('Continue'));
   shots.push(d);
   act('storynext');
  }
  assert(storyHtml().includes('Begin rebuilding'));
  // Existing actual visible party can be back at its fort by the time the
  // conversation is read: these two local speech cards must not cut to it.
  const home=byId.get(S.sc.hq);P.x=P.px=home.x;P.y=P.py=home.y+22;assert(gap(P,v)>165);assert(storyVisible(P));
  for(const d of [shots[0],shots[3]])assert.equal(storyFocus(d).target,v.i);
  // Ordinary, non-village named commander lines still frame the actual actor.
  assert.equal(storyFocus({speaker:'Major Meghnadh',text:'We must stand together.'}).target,P.i);
  assert(arrivalWorksPending()&&!S.sc.worksStarted);
  act('storynext');assert(!arrivalWorksPending()&&S.sc.worksStarted);
  const planned=mine(0,'well')[0];assert(planned&&planned.x===560&&planned.y===1075);
  assert(v.y<planned.y&&S.b.some(b=>b.k==='farm'&&gap(b,v)<150&&v.y<b.y&&b.y<planned.y));
  console.log(w+'×'+h+': real defence→4 fuel cards, local actor / establishing framing, distant fallback, existing oil site beyond farms, final rebuilding gate PASS');
 }
`;
new Function(...Object.keys(args),body)(...Object.values(args));
