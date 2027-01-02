// Test actual engine and UI action functions with lightweight DOM stubs.
// No dependency on Chromium or native canvas; not a browser layout test.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
scripts.forEach(s=>new Function(s));
const [engine,ui]=scripts;
class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},addEventListener(){},getContext(){return new Ctx()},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,v)},removeItem(k){this.data.delete(k)}};
const args={document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},setTimeout(){return 0},clearTimeout(){},assert};
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+`
 pageReady=true;
 {const coords=u=>[(u.x-cx)*z+vw/2,(u.y-cy)*z+vh/2];
 const live=k=>S.u.filter(u=>u.s===0&&u.k===k&&u.hp>0);
 const action=(x,p,s)=>x+':'+p.i+':'+s.i;
 const state=()=>pack();
 const bar=()=>$('#head').innerHTML+$('#acts').innerHTML;
 const target=s=>{
  for(let r of [75,90,105,120,55,65])for(let a=0;a<16;a++){
   const x=s.x+Math.cos(a*Math.PI/8)*r,y=s.y+Math.sin(a*Math.PI/8)*r;
   if(!inRegion(x,y)||at(x,y)===1||!step(domain(s),cell(x,y))||hitTest(x,y)||!seen[tcell(x,y)])continue;
   let ok=true;for(let j=1;j<20;j++){let q=s.x+(x-s.x)*j/20,t=s.y+(y-s.y)*j/20;if(at(q,t)===1||!step(domain(s),cell(q,t))){ok=false;break}}
   if(ok)return {x,y}
  }
 };
 for(const [w,h] of [[390,844],[844,390],[960,540]])for(const chapter of [1,2]){
  let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
  newGame(0,1,0,chapter,true);started=true;paused=false;sel=[];mode=null;vw=w;vh=h;z=1.55;S.calm=1;N(0).autoLv=0;
  if(openingLocked()){
   const p=live('para')[0],s=live('scout')[0],before=state();assert(boardScout(p,s));act(action('board-scout',p,s));assert.equal(state(),before);
   while(openingLocked())dismissStory()
  }
  const entry=chapter===1?live('para'):live('scout');
  let selected=entry.find(u=>scoutBoardIntent([u])?.ready),intent=scoutBoardIntent([selected]);
  assert(intent?.ready,'Actual starting groups have a nearby dry board pair');
  let p=intent.para,s=intent.scout,pid=p.i,sid=s.i;
  let other=live('para').find(u=>u!==p);
  const unchanged=state();
  assert(boardScout(live('citizen')[0],s));assert(boardScout(p,other));assert(boardScout({...p},s));assert(boardScout(p,{...s}));assert.equal(state(),unchanged);
  const distant=live('para').flatMap(a=>live('scout').map(b=>[a,b])).find(([a,b])=>gap(a,b)>SCOUT_BOARD_NEAR);
  assert(distant&&boardScout(...distant));assert.equal(state(),unchanged);
  if(chapter===1){
   const blocked=live('para').flatMap(a=>live('scout').map(b=>[a,b])).find(([a,b])=>gap(a,b)<=SCOUT_BOARD_NEAR&&scoutBoardReason(a,b).includes('Clear ground'));
   assert(blocked,'Actual nearby game terrain blocks direct boarding');assert(boardScout(...blocked));assert.equal(state(),unchanged)
  }else assert(boardScout(king(),s));
  // A normal friendly-unit tap still selects, never embarks.
  choose([p.i]);look(s.x,s.y);const scTap={x:s.x,y:s.y-4};assert(hitTest(scTap.x,scTap.y)===s);tap(...coords(scTap),false,false);assert.deepEqual(sel,[s.i]);assert(!p.ride);
  choose([selected.i]);ui(true);
  assert(bar().includes(action('board-scout',p,s)),'Contextual Board on actual selected pair');
  const initial={...N(0).res},ids=S.u.map(v=>v.i),hp=p.hp,lead=p.leader,cap=helicopterCount(0),vehHP=s.hp,
        scoutOrder=JSON.stringify(s.o);
  // Stale action cannot move an unintended unit; neither selection nor ordinary
  // friendly tap chooses/boards a group automatically.
  const bad=state();act(action('board-scout',other,s));assert.equal(state(),bad);
  act(action('board-scout',p,s));assert.equal(p.ride,sid);assert.equal(scoutPassenger(s),p);assert.deepEqual(sel,[sid]);
  assert.equal(JSON.stringify(s.o),scoutOrder);assert.equal(p.hp,hp);assert.equal(p.leader,lead);assert.equal(s.hp,vehHP);assert.equal(helicopterCount(0),cap);assert.deepEqual(S.u.map(v=>v.i),ids);assert.deepEqual(N(0).res,initial);
  assert(!p.o&&p.post==null&&!p.fortified&&!p.explore);assert.equal(p.x,s.x);assert.equal(p.y,s.y);
  const boarded=state();
  assert(boardScout(other,s));assert.equal(state(),boarded);assert(boardScout(p,s));assert.equal(state(),boarded);
  act(action('board-scout',p,s));assert.equal(state(),boarded);
  assert(bar().includes(action('disembark-scout',s,p)),'Only contextual Disembark for occupied scout');
  assert(!bar().includes(action('board-scout',p,s)));
  // Ordinary map move, no transport-specific target mode.
  look(s.x,s.y);fog();const dest=target(s);assert(dest,'Visible dry destination');tap(...coords(dest),false,false);
  assert(s.o?.a==='go');assert.equal(p.ride,sid);assert(!p.o);
  for(let i=0;i<5;i++)tick(.1);
  assert.equal(p.x,s.x);assert.equal(p.y,s.y);
  const mid=state();assert(unpack(mid));p=byId.get(pid);s=byId.get(sid);
  assert.equal(p.hp,hp);assert.equal(p.ride,sid);assert(scoutPassenger(s)===p);assert.equal(p.x,s.x);assert.equal(p.y,s.y);
  // Continue actual ordinary movement after save/reload.
  for(let i=0;i<200&&s.o;i++){tick(.1);assert.equal(p.ride,sid);assert.equal(p.x,s.x);assert.equal(p.y,s.y);assert(at(s.x,s.y)!==1)}
  assert(gap(s,dest)<12,'Transport reaches existing dry destination');
  choose([s.i]);ui(true);const unload=scoutDisembarkIntent([s]);assert(unload?.ready,'Clear dry disembark point exists');
  const beforeUnload={...N(0).res},count=S.u.length,carOrder=JSON.stringify(s.o);
  act(action('disembark-scout',s,other));assert.equal(p.ride,sid);
  act(action('disembark-scout',s,p));assert(!carriedPara(p));assert.equal(scoutPassenger(s),null);assert.deepEqual(sel,[pid]);
  assert.equal(S.u.length,count);assert(byId.get(pid)===p);assert.equal(p.hp,hp);assert.equal(p.leader,lead);assert.deepEqual(N(0).res,beforeUnload);
  assert(at(p.x,p.y)!==1&&step(domain(p),cell(p.x,p.y)));assert(gap(p,s)>0&&gap(p,s)<60);assert.equal(JSON.stringify(s.o),carOrder);
  assert(!p.o&&!p.explore);const done=state();act(action('disembark-scout',s,p));assert.equal(state(),done);
  console.log('Map '+chapter+' '+w+'x'+h+': actual contextual '+(chapter===1?'Para':'Scout')+' board → ordinary move → midride save/load → exact same Para unload, stale/full actions and economy PASS');
 }
 }
`;
new Function(...Object.keys(args),body)(...Object.values(args));
