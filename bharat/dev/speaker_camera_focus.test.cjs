// Actual fictional game's UI and engine functions in a lightweight viewport/DOM model.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);scripts.forEach(s=>new Function(s));const [engine,ui]=scripts;
class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},events:{},addEventListener(k,f){(this.events[k]??=[]).push(f)},showModal(){this.open=true},close(){this.open=false;for(const f of this.events.close||[])f()},getContext(){return new Ctx()},setPointerCapture(){},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,String(v))},removeItem(k){this.data.delete(k)}};
let reduced=false;const args={setReduced:v=>{reduced=v},navigator:{vibrate(){}},document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:reduced}),addEventListener(){},requestAnimationFrame(){},setTimeout(f,t){if(!t)f();return t},clearTimeout(){},assert};
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+`

 pageReady=true;
 const camera=()=>[cx,cy,z],screen=(a,b)=>[(a-cx)*z+vw/2,(b-cy)*z+vh/2],nowAt=10000;
 const state=()=>pack(),event=(a,b,type)=>({clientX:a,clientY:b,pointerId:1,pointerType:'touch',button:0,isPrimary:true,type});
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
  newGame(0,1,0,1);started=true;paused=false;sel=[];mode=null;boxMode=false;vw=w;vh=h;dlg.open=false;setReduced(true);delete view.ord;
  const initial=state();cineFrame(nowAt);assert.equal(state(),initial);
  for(let i=0;i<3;i++)act('storynext');const v=arrivalVillages()[0],p=S.u.find(u=>u.k==='para'&&u.leader);
  // Existing actual commander is near the discovery scene, not a generated portrait.
  p.x=p.px=v.x-54;p.y=p.py=v.y+44;seen[tcell(v.x,v.y)]=seen[tcell(p.x,p.y)]=1;S.sc.found[0]=1;sel=[];firstVillageContact(true);ui(true);
  let elder=storyFocus(S.dialogue[0]);assert(elder.target===v.i&&elder.z<2.1);cineFrame(nowAt+100);
  act('storynext');assert(S.dialogue[0].speaker==='Major Meghnadh');const major=storyFocus(S.dialogue[0]);assert(major.target===p.i&&major.z>elder.z);
  const pre=state();cineFrame(nowAt+200);assert.equal(state(),pre);assert(Math.abs(cx-p.x)<3);assert(z>elder.z);
  let [sx,sy]=screen(p.x,p.y-15);assert(sx>0&&sx<w&&sy>0&&sy<h);
  // Actual selected combat yields to player, same card is not retried when combat ends.
  p.show=3;choose([p.i]);S.dialogue=[{speaker:'Major Meghnadh',text:'We stand here.'}];const held=camera();cineFrame(nowAt+300);assert.deepEqual(camera(),held);assert(!cineMove);p.show=0;cineFrame(nowAt+800);assert.deepEqual(camera(),held);
  // A genuine camera gesture cancels the one shot.
  choose([]);S.dialogue=[{speaker:'Major Meghnadh',text:'A second shot.'}];look(v.x+160,v.y);setReduced(false);
  cineFrame(nowAt+1000);assert(cineMove);cv.onpointerdown(event(w/2,h/2,'pointerdown'));cv.onpointermove(event(w/2+30,h/2,'pointermove'));cv.onpointerup(event(w/2+30,h/2,'pointerup'));const manual=camera();cineFrame(nowAt+1800);assert(!cineMove);assert.deepEqual(camera(),manual);
  // Actual named Map2 speaker: close-up, not the establishing shot of the king's battle.
  newGame(0,1,0,2,true);started=true;paused=false;sel=[];mode=null;boxMode=false;dlg.open=false;delete view.ord;
  const kingUnit=king(),intro=storyFocus(S.dialogue[0]);assert(intro.target===kingUnit.i&&intro.z<2.1);
  S.dialogue=[{speaker:'Raja Dahir',text:'An ordinary existing royal speech.'}];const royal=storyFocus(S.dialogue[0]);assert(royal.target===kingUnit.i&&royal.z>intro.z);
  setReduced(true);cineFrame(nowAt+2000);assert(z>intro.z);assert(Math.abs(cx-kingUnit.x)<3);
  // A visible enemy commander gets an actual close-up; loss of live visibility
  // mid-tween cancels it without forcing a wider reveal or repeating the card.
  const q=S.u.find(u=>u.k==='qasim'&&u.s===1);S.reveal=0;seen[tcell(q.x,q.y)]=vis[tcell(q.x,q.y)]=1;
  S.dialogue=[{speaker:'Muhammad ibn al-Qasim · Umayyad camp',text:'Existing speech.'}];setReduced(false);
  const enemy=storyFocus(S.dialogue[0]);assert(enemy.target===q.i&&enemy.z>=2.4);
  cineFrame(nowAt+2300);assert(cineMove);cineFrame(nowAt+2450);const partial=camera();vis[tcell(q.x,q.y)]=0;cineFrame(nowAt+2500);assert(!cineMove);assert.deepEqual(camera(),partial);
  vis[tcell(q.x,q.y)]=1;cineFrame(nowAt+3000);assert.deepEqual(camera(),partial);
  // A carried speaker is not independently shown or a reason to move map.
  const leader=S.u.find(u=>u.k==='para'&&u.leader);leader.ride=S.u.find(u=>u.s===0&&u.k==='scout').i;assert(!storyFocus({speaker:'Major Meghnadh',text:'An ordinary speech.'}));delete leader.ride;
  console.log(w+'×'+h+': actual village establishing and nearby commander close-up, royal actor close-up, combat/manual cancellation, enemy visibility loss and carried-speaker exclusion PASS');
 }
`;
new Function(...Object.keys(args),body)(...Object.values(args));
