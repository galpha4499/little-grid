const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const path=process.argv[2];
const h=fs.readFileSync(path,'utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]),[engine,ui]=scripts;
const KEY_PREF='akhandBharat711.sindh711.matureNarrative';
const boot=ui.slice(ui.indexOf('let resumed=false'),ui.indexOf("addEventListener('resize',()=>{layout()"));
assert(boot.includes('resumed=unpack(q)'));
class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function run(storage,w,h,diff,body,parameters={}){
 const nodes=new Map();
 const node=(id='')=>{const n={id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},events:{},addEventListener(k,f){(this.events[k]??=[]).push(f)},getContext(){return new Ctx()},offsetHeight:132,clientWidth:104,scrollLeft:0,scrollTop:0,open:false,hidden:false,innerHTML:'',textContent:''};n.showModal=()=>{n.open=true};n.close=()=>{n.open=false;for(const f of n.events.close||[])f()};return n};
 const document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
 const args={document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},navigator:{vibrate(){}},localStorage:storage,matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},setTimeout(f,t){if(!t)f();return t},clearTimeout(){},assert,w,h,diff,KEY_PREF,...parameters};
 const prefix=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+'\n'+boot+'\nvw=w;vh=h;z=1.55;pageReady=true;startPage();\n';
 let seed=1337;const old=Math.random;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
 try{return new Function(...Object.keys(args),prefix+body)(...Object.values(args))}finally{Math.random=old}
}
const memory=()=>({data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,String(v))},removeItem(k){this.data.delete(k)}});
for(const [w,h,diff] of [[390,844,1],[844,390,2],[1366,768,1]]){
 const storage=memory();
 const result=run(storage,w,h,diff,`
 assert(!resumed&&!sindhMatureEnabled);act('sindhmature');assert(sindhMatureEnabled&&localStorage.getItem(KEY_PREF)==='1');
 // User-facing Start action and three Continue cards. Engine movement to known objective.
 act('diff:'+diff);act('begin');assert(dlg.open&&dlg.dataset.k==='history-opening'&&paused);act('historycontinue');assert(started&&S.sc.map===1&&!dlg.open);
 for(let i=0;i<3;i++)act('storynext');assert(!openingLocked());
 const V=arrivalVillages(),army=S.u.filter(u=>u.s===0&&!ANCIENT.has(u.k)&&!civ(u.k)&&armed(u.k)&&u.hp>0);
 send(army,V[0].x+20,V[0].y+45,'attack');
 for(let i=0;i<2200&&!S.sc.secured[0]&&S.won==null;i++)tick(.1);
 assert(S.sc.secured[0]&&arrivalWorksPending()&&S.won==null,'Actual first village defence');
 const expected=[ARRIVAL_FUEL_ASK,ARRIVAL_FUEL_ELDER,ARRIVAL_FUEL_ENGINEER,ARRIVAL_FUEL_BUILD,REBUILD_PLEDGE];
 const priest=SINDH_MATURE_BEATS.find(b=>b.id==='shrine');
 assert(S.dialogue.some(d=>d.text===priest.cue));
 while(S.dialogue[0]?.text!==priest.cue)act('storynext');
 assert(storyHtml().includes(sindhMatureText(S.dialogue[0])));
 save();assert(storageOK);
 return {slot:slotKey(),prior:localStorage.getItem(slotKey()),expected,priest:priest.cue,t:S.t,actors:S.u.map(u=>u.i),b:S.b.map(b=>b.i)};
 `);
 // A fresh controller boot reads the exact durable slot for every story card.
 let raw=result.prior;
 for(let j=-1;j<result.expected.length;j++){
  const state=run(storage,w,h,diff,`
   assert(resumed&&started&&sindhMatureEnabled&&arrivalWorksPending());
   assert.equal(localStorage.getItem(slot),before);
   assert.deepEqual(S.u.map(u=>u.i),actors);assert.deepEqual(S.b.map(b=>b.i),buildings);
   assert.equal(S.dialogue[0].text,expected);
   assert.equal(S.dialogue.filter(d=>d.releaseWorks).length,1);
   const canon=JSON.stringify(S.dialogue),packed=pack(),htmlOn=storyHtml();
   const extras=sindhMatureHtml(S.dialogue[0],x=>x);
   assert(!canon.includes('matureNarrative')&&!('sindhMatureEnabled' in JSON.parse(packed)));
   // Toggle using actual title menu controls before Continue and back again.
   act('sindhmature');assert(!sindhMatureEnabled&&localStorage.getItem(KEY_PREF)==='0');assert.equal(pack(),packed);assert.equal(localStorage.getItem(slot),before);
   const htmlOff=storyHtml();assert.equal(JSON.stringify(S.dialogue),canon);if(extras)assert.notEqual(htmlOn,htmlOff);else assert.equal(htmlOn,htmlOff);
   act('sindhmature');assert(sindhMatureEnabled&&localStorage.getItem(KEY_PREF)==='1');assert.equal(pack(),packed);assert.equal(localStorage.getItem(slot),before);
   act('resume');assert(!dlg.open&&started);
   const isLast=!!S.dialogue[0].releaseWorks;assert.equal(isLast,final);
   assert.equal(S.b.filter(b=>['well','mine','barracks'].includes(b.k)).length,0);
   assert(why(0,'b','well').includes('rebuilding dialogue'));
   act('storynext');assert(storageOK);
   const data=JSON.parse(localStorage.getItem(slot));
   assert(!JSON.stringify(data).includes('matureNarrative'));
   assert(!data.dialogue.some(d=>d.extra||d.quote||d.mature));
   if(final){assert(S.sc.worksStarted&&!arrivalWorksPending());assert.equal(S.b.filter(b=>['well','mine','barracks'].includes(b.k)).length,3);}
   else {assert(arrivalWorksPending()&&!S.sc.worksStarted);assert.equal(S.b.filter(b=>['well','mine','barracks'].includes(b.k)).length,0);}
   return {raw:localStorage.getItem(slot),actors:S.u.map(u=>u.i),buildings:S.b.map(b=>b.i)};
  `,{slot:result.slot,before:raw,actors:result.actors,buildings:result.b,expected:j<0?result.priest:result.expected[j],final:j===result.expected.length-1});
  raw=state.raw;
 }
 run(storage,w,h,diff,`
  assert(resumed&&sindhMatureEnabled&&S.sc.worksStarted&&!arrivalWorksPending());
  assert.equal(localStorage.getItem(slot),before);assert.equal(S.b.filter(b=>['well','mine','barracks'].includes(b.k)).length,3);
  const stock=pack();const d=JSON.stringify(S.dialogue);act('sindhmature');assert(!sindhMatureEnabled);assert.equal(pack(),stock);assert.equal(JSON.stringify(S.dialogue),d);assert.equal(localStorage.getItem(slot),before);
 `,{slot:result.slot,before:raw});
 console.log(w+'×'+h+' diff'+diff+': real defence → narrative-on priest/fuel/farmer cards, six fresh durable reloads, toggle purity, one final reconstruction gate and three original sites PASS');
 // Independent direct starts of both maps, live board action and durable preference checks.
 for(const map of [1,2]){
  const mem=memory();
  const data=run(mem,w,h,diff,`
   assert(!resumed&&!sindhMatureEnabled);act('sindhmature');act('diff:'+diff);act(map===1?'begin':'begin2');
   if(map===1){assert(dlg.open&&dlg.dataset.k==='history-opening');act('historycontinue')}
   assert(started&&!dlg.open&&(S.sc.map===1?1:2)===map);
   for(let n=0;n<3&&openingLocked();n++)act('storynext');assert(!openingLocked());
   const pair=S.u.filter(u=>u.s===0&&u.k==='para').map(u=>scoutBoardIntent([u])).find(v=>v?.ready);assert(pair);
   const {para:p,scout:s}=pair,id=p.i,cid=s.i;
   const ids=S.u.map(u=>u.i),hp=p.hp,pop=popOf(0),canonical=JSON.stringify(S.dialogue);
   choose([p.i]);act('board-scout:'+id+':'+cid);assert(carriedPara(p)&&storageOK&&scoutPassenger(s)===p);
   assert.deepEqual(S.u.map(u=>u.i),ids);assert.equal(popOf(0),pop);assert.equal(JSON.stringify(S.dialogue),canonical);
   const raw=localStorage.getItem(slotKey()),durable=JSON.parse(raw);
   assert.equal(durable.u.find(u=>u.i===id).ride,cid);assert.equal(durable.u.filter(u=>u.i===id).length,1);assert(!raw.includes('matureNarrative'));
   return {slot:slotKey(),raw,id,cid,ids,hp,pop,canonical};
  `,{map});
  run(mem,w,h,diff,`
   assert(resumed&&sindhMatureEnabled);
   const p=byId.get(id),s=byId.get(cid);assert(carriedPara(p)&&scoutPassenger(s)===p);
   assert.deepEqual(S.u.map(u=>u.i),ids);assert.equal(popOf(0),pop);assert.equal(p.hp,hp);assert.equal(JSON.stringify(S.dialogue),canonical);
   const packed=pack();act('sindhmature');assert(!sindhMatureEnabled);assert.equal(pack(),packed);assert.equal(localStorage.getItem(slot),before);
  `,{...data,before:data.raw});
  const last=run(mem,w,h,diff,`
   assert(resumed&&!sindhMatureEnabled);const p=byId.get(id),s=byId.get(cid);
   assert(carriedPara(p)&&scoutPassenger(s)===p);assert.deepEqual(S.u.map(u=>u.i),ids);
   const packed=pack();act('sindhmature');assert(sindhMatureEnabled);assert.equal(pack(),packed);assert.equal(localStorage.getItem(slot),before);
   act('resume');choose([cid]);assert(scoutDisembarkIntent([s])?.ready);act('disembark-scout:'+cid+':'+id);
   assert(!carriedPara(p)&&storageOK&&p.hp===hp&&popOf(0)===pop);assert.deepEqual(S.u.map(u=>u.i),ids);assert.equal(JSON.stringify(S.dialogue),canonical);
   const afterRaw=localStorage.getItem(slot);assert(!JSON.parse(afterRaw).u.find(u=>u.i===id).ride);return afterRaw;
  `,{...data,before:data.raw});
  run(mem,w,h,diff,`
   assert(resumed&&sindhMatureEnabled&&localStorage.getItem(slot)===before);
   assert(!carriedPara(byId.get(id)));assert.deepEqual(S.u.map(u=>u.i),ids);assert.equal(JSON.stringify(S.dialogue),canonical);
  `,{...data,before:last});
  console.log(w+'×'+h+' map'+map+': real Board and Disembark actions, fresh durable reload with preference on/off/on, same IDs/HP/population/dialogue PASS')
 }
}
console.log('Verified input SHA256 '+crypto.createHash('sha256').update(h).digest('hex'));
