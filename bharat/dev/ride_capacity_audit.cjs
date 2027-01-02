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
 const nearPair=()=>S.u.filter(x=>x.s===0&&x.k==='para'&&x.hp>0).flatMap(p=>S.u.filter(x=>x.s===0&&x.k==='scout'&&x.hp>0).map(s=>({p,s}))).find(({p,s})=>!scoutBoardReason(p,s));
 const state=()=>pack();
 function reset(map){
  let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
  newGame(0,1,0,map,true);started=true;paused=false;sel=[];mode=null;vw=390;vh=844;z=1.55;S.calm=1;N(0).autoLv=0;S.sc.next=1e9;while(openingLocked())dismissStory();seen.fill(1);
 }
 const keep=(u)=>({id:u.i,hp:u.hp,leader:u.leader});
 const same=(u,k)=>assert.deepEqual(keep(u),k);
 function dry(u){assert(rideDry(u.x,u.y)&&!u.boat)}
 function ticks(n){for(let i=0;i<n;i++)tick(.1)}
 function pair(){let a=nearPair();assert(a,'actual nearby clear board pair');return a}
 function fresh(p,s){assert(unpack(pack()));return {p:byId.get(p.i),s:byId.get(s.i)}}
 function clearGoal(s,r=160){for(let i=0;i<16;i++)for(let d=r;d<=r+80;d+=20){let x=s.x+Math.cos(i*TAU/16)*d,y=s.y+Math.sin(i*TAU/16)*d/YK;if(!rideDry(x,y)||!clearLine(0,s.x,s.y,x,y,true))continue;let field0=field(0,x,y);if(field0&&field0[cell(s.x,s.y)]<OUT)return {x,y}}throw Error('no clear destination')}
 for (const type of ['scout','atgm']){
  reset(2);
  const s0=S.u.find(u=>u.s===0&&u.hp>0&&u.k===type);assert(s0,'actual '+type+' vehicle');
  let s=s0,p,q,r;const P=S.u.filter(u=>u.s===0&&u.hp>0&&u.k==='para');assert(P.length>=3);
  // Place the real groups at three distinct legal close cells. Skip the initial battle; isolate boarding/unloading.
  const pts=[];for(let d of [14,18,22,26,30])for(let i=0;i<16;i++){let x=s.x+Math.cos(i*TAU/16)*d,y=s.y+Math.sin(i*TAU/16)*d/YK;if(rideDry(x,y)&&clearLine(0,s.x,s.y,x,y,true)&&pts.every(a=>dist(x,y,a[0],a[1])>=7))pts.push([x,y])}
  assert(pts.length>=3);[p,q,r]=P;
  [p,q,r].forEach((u,i)=>{u.x=u.px=pts[i][0];u.y=u.py=pts[i][1];give(u,null)});rehash();
  const ids=[p.i,q.i,r.i,s.i],keys=[p,q,r].map(keep),pop=popOf(0),count=S.u.length;
  function reload(){assert(unpack(pack()));[p,q,r,s]=ids.map(i=>byId.get(i))}
  function stateCheck(){assert.equal(S.u.length,count);assert.equal(popOf(0),pop);[p,q,r].forEach((u,i)=>same(u,keys[i]));assert.equal(new Set(S.u.map(u=>u.i)).size,S.u.length)}
  function riders(){return S.u.filter(u=>carriedPara(u)&&u.ride===s.i)}
  assert.equal(boardScout(p,s),'','first board '+type);assert.equal(riders().length,1);reload();assert.equal(riders().length,1);assert.equal(p.ride,s.i);stateCheck();
  assert.equal(boardScout(q,s),'','second board '+type);assert.equal(riders().length,2);reload();assert.equal(riders().length,2);assert.equal(q.ride,s.i);assert.equal(p.ride,s.i);stateCheck();
  assert(boardScout(r,s),'third group rejected');assert(boardScout(p,s),'duplicate rejected');assert.equal(riders().length,2);
  assert.equal(disembarkScout(s,p),'','first group dismount '+type);assert(!carriedPara(p));dry(p);assert.equal(q.ride,s.i);assert.equal(riders().length,1);reload();assert.equal(riders().length,1);
  assert.equal(disembarkScout(s,q),'','second group dismount '+type);assert(!carriedPara(q));dry(q);assert.equal(riders().length,0);stateCheck();reload();assert.equal(riders().length,0);stateCheck();
  // Legacy single passenger with no new capacity metadata must restore through existing ride ID.
  [p,q,r].forEach((u,i)=>{u.x=u.px=pts[i][0];u.y=u.py=pts[i][1];give(u,null)});rehash();
  assert.equal(boardScout(p,s),'','legacy single fixture board');const raw=JSON.parse(pack());
  // Orphan/malformed and over-capacity data must not create duplicate passengers.
  const single=JSON.stringify(raw);assert(unpack(single));[p,q,r,s]=ids.map(i=>byId.get(i));assert.equal(riders().length,1);
  raw.u.find(u=>u.i===q.i).ride=s.i;raw.u.find(u=>u.i===r.i).ride=s.i;assert(unpack(JSON.stringify(raw)));[p,q,r,s]=ids.map(i=>byId.get(i));assert.equal(riders().length,2);stateCheck();
  // Health-based carrier loss should eject both existing groups to valid ground.
  const carried=riders().map(u=>u.i);
  s.hp=0;syncScoutRides();rehash();assert.equal(riders().length,0);
  for(const id of carried){const u=byId.get(id);assert(u&&!carriedPara(u));dry(u);assert.equal(S.u.filter(v=>v.i===id).length,1)}
  console.log(type+': two groups boarded/roundtrip, third/duplicate rejected, individual dismounts, single and over-capacity save restoration, destroyed carrier ejection PASS');
 }
`;
new Function(...Object.keys(args),body)(...Object.values(args));
