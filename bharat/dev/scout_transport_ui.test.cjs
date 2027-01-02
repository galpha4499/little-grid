// Actual fictional game's UI and engine functions in a lightweight viewport/DOM model.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);scripts.forEach(s=>new Function(s));const [engine,ui]=scripts;
class Ctx{constructor(){this.ops=[];this.fillStyle=''}
 roundRect(){} clearRect(){} save(){} restore(){} drawImage(){} translate(){} scale(){} beginPath(){} arc(){} fill(){} stroke(){} strokeRect(){} moveTo(){} lineTo(){} closePath(){} fillText(...a){this.ops.push(['text',...a])} fillRect(...a){this.ops.push(['rect',this.fillStyle,...a])}
}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},events:{},addEventListener(k,f){(this.events[k]??=[]).push(f)},showModal(){this.open=true},close(){this.open=false;for(const f of this.events.close||[])f()},getContext(){return this.ctx??=new Ctx()},setPointerCapture(){},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,String(v))},removeItem(k){this.data.delete(k)}};
const args={navigator:{vibrate(){}},document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},setTimeout(f,t){if(!t)f();return t},clearTimeout(){},assert};
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+`

 pageReady=true;
 const screen=(a,b)=>[(a-cx)*z+vw/2,(b-cy)*z+vh/2];
 const event=(a,b,type)=>({clientX:a,clientY:b,pointerId:1,pointerType:'mouse',button:0,isPrimary:true,type});
 const ctrl=()=>$('#acts').innerHTML;
 const boardBtn=()=>ctrl().match(/data-a="(board-scout:[0-9]+:[0-9]+)"/)?.[1];
 const leaveBtn=()=>ctrl().match(/data-a="(disembark-scout:[0-9]+:[0-9]+)"/)?.[1];
 const nearestPair=()=>{
  let pairs=[];
  for(const p of S.u.filter(u=>u.s===0&&u.k==='para')){
   let d=scoutBoardIntent([p]);if(d?.ready)pairs.push(d);
  }
  assert(pairs.length,'Expected genuine starting scout/Para pair');
  return pairs.sort((a,b)=>gap(a.para,a.scout)-gap(b.para,b.scout))[0]
 };
 for(const [w,h] of [[390,844],[844,390],[960,540]])for(const map of [1,2]){
  localStorage.data.clear();slotSeen=null;newGame(0,1,0,map,true);started=true;paused=false;sel=[];mode=null;boxMode=false;menuPage='';vw=w;vh=h;z=1.7;dlg.open=false;
  if(openingLocked()){
   const p=S.u.find(u=>u.k==='para'&&u.s===0),s=S.u.find(u=>u.k==='scout'&&u.s===0),old=pack();
   act('board-scout:'+p.i+':'+s.i);assert.equal(pack(),old);while(openingLocked())dismissStory();
  }
  let {para:p,scout:s}=nearestPair();const pId=p.i,sId=s.i,other=S.u.find(u=>u.s===0&&u.k==='para'&&u!==p),otherScout=S.u.find(u=>u.s===0&&u.k==='scout'&&u!==s);
  look(s.x,s.y);choose([pId]);const action=boardBtn();assert.equal(action,'board-scout:'+pId+':'+sId);assert(ctrl().includes(s.k==='scout'?'Board scout':'Board missile vehicle'));assert(!leaveBtn());
  // Ordinary friendly tap selects the scout; no implicit embarkation.
  tap(...screen(s.x,s.y-4),false,false);assert.deepEqual(sel,[sId]);assert(!carriedPara(p));const candidate=boardBtn();assert(candidate&&ctrl().includes('Board nearby Paras'));
  // A press prepared in a different selection must not dispatch.
  choose([other.i]);const old=pack();act(action);assert.equal(pack(),old);assert(!carriedPara(p));
  choose([pId]);assert.equal(boardBtn(),action);
  const unitsBefore=S.u.length,pop=popOf(N(0)),stock=JSON.stringify(N(0).res),hp=p.hp;
  act(action);assert(carriedPara(p)&&scoutPassenger(s)===p);assert.deepEqual(sel,[sId]);assert.equal(S.u.length,unitsBefore);assert.equal(popOf(N(0)),pop);assert.equal(JSON.stringify(N(0).res),stock);assert.equal(p.hp,hp);
  const free=scoutBoardIntent([s]);
  assert.equal(boardBtn(),free?.ready?'board-scout:'+free.para.i+':'+sId:undefined,'Half-filled carrier shows only the currently eligible second Board');
  const leave=leaveBtn();assert.equal(leave,'disembark-scout:'+sId+':'+pId);
  assert($('#head').innerHTML.includes('1 Para group aboard'));
  const held=pack();act(action);assert.equal(pack(),held,'Repeated stale Board must not duplicate or replace passenger');
  const mark=new CanvasRenderingContext2D();drawScoutRideMark(s,.5,mark);assert.equal(mark.ops.filter(a=>a[0]==='text'&&a[1]==='1').length,1);
  drawScoutRideMark(otherScout,.5,mark);assert.equal(mark.ops.filter(a=>a[0]==='text'&&a[1]==='1').length,1,'Empty scout has no extra marker');
  assert.equal(pack(),held,'Badge rendering is save pure');
  ART.land={width:1400,height:1600};mini.ctx=null;drawMini();
  const dotCount=mini.getContext('2d').ops.filter(a=>a[0]==='rect'&&a[1]==='#a6d6ff'&&a[4]===3&&a[5]===3).length;
  assert.equal(dotCount,S.u.filter(u=>u.s===0&&!carriedPara(u)).length,'No independent minimap dot for passenger');
  assert.equal(hitTest(s.x,s.y-4),s,'Carrier, not passenger, is tappable');
  choose([pId]);assert(!sel.includes(pId)&&!units().length&&!one());
  act('army');assert(!sel.includes(pId)&&!units().includes(p));
  choose([sId]);beginAddSelection();finishAddSelection([p,other]);assert(sel.includes(other.i)&&!sel.includes(pId));
  choose([other.i]);look(other.x,other.y);tap(...screen(other.x,other.y-4),true,false);assert(!sel.includes(pId),'Double tap excludes carried group');
  // Actual mouse/box handler, on this viewport, still excludes seated Paras.
  choose([sId]);look(s.x,s.y);beginAddSelection();let [ax,ay]=screen(s.x-24,s.y-25),[bx,by]=screen(s.x+24,s.y+25);
  cv.onpointerdown(event(ax,ay,'pointerdown'));cv.onpointermove(event(bx,by,'pointermove'));cv.onpointerup(event(bx,by,'pointerup'));assert(!sel.includes(pId));if(boxMode)cancelAddSelection();
  // A carried Para is not independently eligible for the existing rope UI.
  assert.equal(ropeDockIntent([p]),null);
  // An injured passenger is not a ground spell target; repairing the car still works.
  vis.fill(1);seen.fill(1);p.hp=Math.max(1,p.hp-30);const injured=p.hp;S.grace=60;s.hp=maxHp(0,s.k)-10;
  castGod({a:s.x,b:s.y,i:1,reason:''});assert.equal(p.hp,injured);assert(s.hp>maxHp(0,s.k)-10);assert.equal(S.grace,35);
  // Reload exactly the existing same-ID passenger link and contextual controls.
  assert(unpack(pack()));p=byId.get(pId);s=byId.get(sId);assert(carriedPara(p)&&scoutPassenger(s)===p);
  choose([sId]);assert.equal(leaveBtn(),leave);
  choose([otherScout.i]);const stale=pack();act(leave);assert.equal(pack(),stale);
  choose([sId]);act(leave);assert(!carriedPara(p)&&!scoutPassenger(s));assert.deepEqual(sel,[pId]);assert.equal(S.u.length,unitsBefore);assert.equal(p.hp,injured);assert(at(p.x,p.y)!==1);assert(!leaveBtn());
  const unload=pack();act(leave);assert.equal(pack(),unload);
  const far=byId.get(otherScout.i);let distant=null;
  for(let x=90;x<W-90&&!distant;x+=35)for(let y=90;y<H-90&&!distant;y+=35)if(inRegion(x,y)&&at(x,y)===0&&step(0,cell(x,y))&&S.u.every(u=>u.k!=='para'||gap(u,{x,y})>100))distant=[x,y];
  assert(distant);far.x=far.px=distant[0];far.y=far.py=distant[1];rehash();choose([far.i]);
  assert(!boardBtn()&&!leaveBtn());assert($('#head').innerHTML.includes('space for two nearby Para groups'),'No far-away button or extra menu; concise scout hint');

  console.log(w+'×'+h+' Map'+map+': actual contextual actions, ordinary tap, stale exact IDs, occupancy badge/dot, Army/box/double-select, rope/Mend exclusion, same ID reload and unload PASS');
 }
 // Two available places are an actual UI capacity, not just a badge.
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
  let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
  localStorage.data.clear();slotSeen=null;newGame(0,1,0,2,true);while(S.dialogue?.length)dismissStory();started=true;paused=false;sel=[];mode=null;boxMode=false;menuPage='';vw=w;vh=h;z=1.7;dlg.open=false;S.calm=1;N(0).autoLv=0;
  const c=byId.get(56),a=byId.get(55),b=byId.get(54);
  const before={n:S.u.length,pop:popOf(N(0)),res:JSON.stringify(N(0).res)};
  choose([a.i]);assert.equal(boardBtn(),'board-scout:'+a.i+':'+c.i);act(boardBtn());assert.deepEqual(groundPassengers(c).map(v=>v.i),[a.i]);
  // Move the second group a short genuine ground route near the same carrier,
  // rather than auto-selecting the closer missile vehicle at the starting line.
  let dest=null;
  for(let rad of [18,24,30])for(let j=0;j<16;j++){
   const x=c.x+Math.cos(j*Math.PI/8)*rad,y=c.y+Math.sin(j*Math.PI/8)*rad/YK;
   if(!rideDry(x,y)||!clearLine(0,b.x,b.y,x,y,true)||hitTest(x,y))continue;
   if(S.u.some(v=>groundCarrier(v)&&v!==c&&v.s===0&&gap(v,{x,y})<=gap(c,{x,y})+6))continue;
   dest={x,y};break
  }
  assert(dest);choose([b.i]);look(dest.x,dest.y);tap(...screen(dest.x,dest.y),true,false);
  for(let j=0;j<100&&scoutBoardIntent([b])?.scout!==c;j++){tick(.1);while(S.dialogue?.length)dismissStory()}
  choose([b.i]);assert.equal(boardBtn(),'board-scout:'+b.i+':'+c.i);act(boardBtn());
  assert.equal(groundPassengers(c).length,2);assert.deepEqual(new Set(groundPassengers(c).map(v=>v.i)),new Set([a.i,b.i]));
  assert.equal(S.u.length,before.n);assert.equal(popOf(N(0)),before.pop);
  assert(!boardBtn());assert($('#head').innerHTML.includes('2 Para groups aboard'));
  const marker=new CanvasRenderingContext2D();drawScoutRideMark(c,.5,marker);assert.equal(marker.ops.filter(q=>q[0]==='text'&&q[1]==='2').length,1);
  const third=S.u.find(u=>u.s===0&&u.k==='para'&&u!==a&&u!==b);
  assert(scoutBoardReason(third,c).includes('two Para groups'));
  const ids=[a.i,b.i];assert(unpack(pack()));const craft=byId.get(c.i),P=ids.map(id=>byId.get(id));assert.equal(groundPassengers(craft).length,2);
  // Isolated fog fixture: the visibility bit changes, not the enemy location.
  // This tests automatic release without accidentally depending on AI timing.
  const enemy=S.u.find(v=>v.s===1&&v.hp>0&&armed(v.k)&&!civ(v.k)&&!royalUnit(v));
  enemy.x=craft.x+48;enemy.y=craft.y;S.reveal=0;vis.fill(0);
  advanceAutoRides();assert.equal(groundPassengers(craft).length,2);
  vis[tcell(enemy.x,enemy.y)]=1;advanceAutoRides();assert.equal(groundPassengers(craft).length,0);
  assert(P.every(v=>!carriedPara(v)&&at(v.x,v.y)!==1&&step(0,cell(v.x,v.y))));
  assert(gap(P[0],P[1])>0,'distinct landing positions');
  assert.equal(S.u.length,before.n);assert.equal(popOf(N(0)),before.pop);
  console.log(w+'×'+h+' Map2: two real UI Board actions, two-place badge, capacity, save link, hidden contact no effect, visible automatic dual disembark PASS');
 }

`;
new Function(...Object.keys(args),body)(...Object.values(args));
