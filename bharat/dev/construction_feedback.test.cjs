// Test actual engine and UI action functions with lightweight DOM stubs.
// No dependency on Chromium or native canvas; not a browser layout test.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
scripts.forEach(s=>new Function(s));
const [engine,ui]=scripts;
assert(h.includes('// BHARAT_CONSTRUCTION_FEEDBACK_V1'));


class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},events:{},addEventListener(k,f){(this.events[k]??=[]).push(f)},showModal(){this.open=true},close(){this.open=false;for(const f of this.events.close||[])f()},getContext(){return new Ctx()},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,v)},removeItem(k){this.data.delete(k)}};
const args={document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},setTimeout(f,ms){if(!ms)f();return 0},clearTimeout(){},assert};
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+`
 // This extracted controller fixture represents the post-startup state.
 pageReady=true;
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
  newGame(0,1,0,1);started=true;paused=false;sel=[];mode=null;vw=w;vh=h;z=1.55;dlg.open=false;
  while(openingLocked())dismissStory();
  const hq=byId.get(S.sc.hq),local=S.u.find(u=>u.s===0&&u.villager),eng=S.u.find(waitingEngineer);
  const wall=S.b.find(b=>b.s===0&&b.k==='wall'&&!place(0,'gate',b.x,b.y));assert(wall&&local&&eng);
  const pre=()=>JSON.stringify([S.seq,S.b.map(b=>[b.i,b.s,b.k]),S.u.map(u=>[u.i,u.o]),N(0).res]);
  const orig=pre(),old=S.b.filter(b=>b.s===0&&b.k==='wall'&&abs(b.x-wall.x)<17&&abs(b.y-wall.y)<10);
  for(const id of [local.i,eng.i]){
   mode={m:'build',k:'gate',x:wall.x,y:wall.y,crew:[id],a:null};ui(true);
   assert.equal(place(0,'gate',wall.x,wall.y),'');assert($('#head').innerHTML.includes('Secure the first village'));
   assert($('#confirm').innerHTML.includes('data-a=yes disabled'));act('yes');
   assert.equal(pre(),orig,'Failed gate must not demolish any walls, charge resources, allocate ID or order builders');
   assert(old.every(b=>byId.get(b.i)===b));assert($('#toast').textContent.includes('Secure the first village'));act('nope');assert.equal(mode,null)
  }
  S.sc.secured[0]=1;S.sc.worksPending=1;mode={m:'build',k:'gate',x:wall.x,y:wall.y,crew:[eng.i],a:null};ui(true);
  assert($('#head').innerHTML.includes('Finish the village rebuilding dialogue'));assert($('#confirm').innerHTML.includes(' disabled'));
  S.sc.worksPending=0;arrivalStartWorks();
  // valid site, invalid selected local role automatically uses same nearby eligible fallback as original construct().
  mode={m:'build',k:'gate',x:wall.x,y:wall.y,crew:[local.i],a:null};ui(true);
  assert.equal(placementProblem(mode),'');assert(placementCrew(mode).every(u=>!u.villager));assert(!$('#confirm').innerHTML.includes(' disabled'));
  const b0=S.b.length,c=cost(0,'b','gate'),res={...N(0).res};act('yes');assert.equal(mode,null);
  const gate=S.b.find(b=>b.k==='gate'&&b.x===wall.x&&b.y===wall.y);assert(gate);
  assert(old.every(b=>!byId.has(b.i)));assert.equal(S.b.length,b0+1-old.length);
  for(const r in c)assert.equal(N(0).res[r],res[r]-c[r]);assert(S.u.some(u=>u.o?.id===gate.i&&u.o.a==='build'&&!u.villager));
  // Short wall at a real geometric site. Fund exactly two of at least five valid pieces.
  let pt;
  for(let r=20;r<225&&!pt;r+=12)for(let a=0;a<6.28&&!pt;a+=.35){
   const xx=hq.x+Math.cos(a)*r,yy=hq.y+Math.sin(a)*r;
   mode={m:'build',k:'wall',x:xx+60,y:yy,crew:[eng.i],a:[xx,yy]};
   if(wallPts().filter(p=>p[2]).length>=5)pt=[xx,yy];
  }
  assert(pt);let full=wallPts().filter(p=>p[2]).length,price=cost(0,'b','wall');for(let r in price)N(0).res[r]=price[r]*2;
  ui(true);const p=wallPreview();assert.equal(p.legal,full);assert.equal(p.n,2);assert.equal(p.points.filter(p=>p[2]).length,2);
  assert($('#head').innerHTML.includes('2 of '+full+' affordable'));assert($('#confirm').innerHTML.includes('Build 2 pieces'));
  const b1=S.b.length;act('yes');assert.equal(mode,null);assert.equal(S.b.length,b1+2);
  for(let r in price)assert.equal(N(0).res[r],0);assert($('#toast').textContent.includes('Built 2 of '+full));
  // Repeated/stale confirmation cannot charge, construct, or throw after mode cleared.
  const after=pre();act('yes');assert.equal(pre(),after);
  // Zero-budget wall preview says why and disables confirm, no orders or build.
  const p2=suggest(0,'wall',hq.x,hq.y,300);mode={m:'build',k:'wall',x:p2[0],y:p2[1],crew:[eng.i],a:null};ui(true);
  assert($('#confirm').innerHTML.includes(' disabled'));assert($('#head').innerHTML.includes('Needs more'));const stop=pre();act('yes');assert.equal(pre(),stop);
  console.log(w+'×'+h+': locked/stale gate atomicity, eligible fallback, exact gate replacement/cost, two-piece partial wall/preview/cost/toast, zero resources pass.');
 }
`;
new Function(...Object.keys(args),body)(...Object.values(args));
