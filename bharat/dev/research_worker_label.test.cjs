// Actual controller and research dialog, lightweight DOM model.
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
 const rows=()=>[...dlg.innerHTML.matchAll(/<div class=row><div style="flex:1">([^<]*)<div class=prog>/g)].map(m=>m[1]);
 function reopen(){dlg.dataset={};libraryPage();return rows()}
 for(const map of [1,2]){
  dlg.open=false;dlg.dataset={};newGame(0,1,0,map);started=true;paused=false;sel=[];mode=null;
  while(openingLocked())dismissStory();
  Object.keys(N(0).res).forEach(k=>N(0).res[k]=10000);
  for(const b of S.b)b.q.length=0;
  let hq=cities(0).find(expeditionHQ);assert(hq);
  choose([hq.i]);act('q:u:citizen');
  assert.equal(hq.q.length,1);
  assert(order(hq,'u','scout'));
  assert(order(hq,'sch','sch'));
  assert(order(hq,'t','age'));
  assert.equal(researchBase(0),hq);
  const before=JSON.stringify([hq.q,N(0).res]);
  assert.deepEqual(reopen(),['Engineers','Scout car','Research engineer','Settlement administration'],'Map '+map+' research dialog');
  choose([hq.i]);
  for(const name of ['Engineers','Scout car','Research engineer'])assert($('#acts').innerHTML.includes('aria-label="Cancel '+name+'"'));
  assert.equal(JSON.stringify([hq.q,N(0).res]),before,'rendering does not change queues or resources');

  const id=hq.i;assert(unpack(pack()));hq=byId.get(id);
  assert.deepEqual(reopen(),['Engineers','Scout car','Research engineer','Settlement administration'],'labels after save/load');
  const refund={...hq.q[0].c},stock={...N(0).res};
  act([...dlg.innerHTML.matchAll(/data-a="(lcancel:[^"]+)"/g)][0][1]);
  for(const k in refund)assert.equal(N(0).res[k],stock[k]+refund[k]);
  assert.deepEqual(reopen(),['Scout car','Research engineer','Settlement administration']);

  // Forts use the same engineer label when they are the research base.
  const fort=erect(0,'fort',hq.x+80,hq.y+80,1);assert(fort);
  hq.q.length=0;hq.as=1;
  for(const b of built(0,'fort'))if(b!==fort)b.as=1;
  fort.old=0;fort.as=0;
  assert.equal(researchBase(0),fort);
  fort.q.push({ty:'u',k:'citizen',c:cost(0,'u','citizen'),t:0,T:8});
  assert.deepEqual(reopen(),['Engineers']);
  fort.q.length=0;hq.as=0;

  for(const flag of ['test','prac']){
   hq.q.push({ty:'u',k:'citizen',c:cost(0,'u','citizen'),t:0,T:8});
   S[flag]=1;assert(!campaignActive());
   assert.deepEqual(reopen(),[U.citizen[0]],flag+' retains generic worker label');
   delete S[flag];hq.q.length=0;
  }
  console.log('Map '+map+': research dialog worker labels consistent; cancellation and non-campaign labels preserved');
 }
`;
new Function(...Object.keys(args),body)(...Object.values(args));
