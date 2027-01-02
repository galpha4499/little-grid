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
 const pos=(u,x,y)=>{u.x=u.px=x;u.y=u.py=y};
 const problems=[];
 function check(ok,msg){if(!ok)problems.push(msg)}
 function newRun(w,h,m,royal=true){
   let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
   localStorage.data.clear();slotSeen=null;newGame(0,1,0,m,royal);
   started=true;paused=false;mode=null;sel=[];boxMode=false;menuPage='';vw=w;vh=h;z=1.55;dlg.open=false;
   S.dialogue=[];news=[];N(0).autoLv=0
 }
 function pair(){return S.u.filter(u=>u.s===0&&u.k==='para').map(u=>scoutBoardIntent([u])).find(i=>i?.ready)}
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
  newRun(w,h,2);let X=S.sc,f=byId.get(X.fort),L=S.u.filter(u=>VIPS.includes(u.k)),{para:p,scout:s}=pair(),pid=p.i,sid=s.i;
  const state=pack();choose([f.i]);ui(true);
  check($('#head').innerHTML.includes('Fortified sanctuary · royal refuge')&&!$('#head').innerHTML.includes('trains engineers'),'north sanctuary misleading caption '+w);
  assert($('#head').innerHTML.includes('Multan Sun Temple'));assert.equal($('#acts').innerHTML,'','Old fort really has no training controls');assert.equal(pack(),state);
  choose([royalHome().i]);ui(true);assert($('#head').innerHTML.includes('Expedition headquarters'));assert($('#acts').innerHTML.includes('Engineers'));
  // Existing functioning Map2 well shows its real live output plus a fictional
  // conversion label. Its rate, crew, costs and capacity remain identical.
  const oil=mine(0,'well')[0],site=campaignResourceSiteStatus(oil),oilStock=pack();
  choose([oil.i]);ui(true);
  check($('#head').innerHTML.includes(site)&&$('#head').innerHTML.includes('vehicle-fuel converter'),'oil well role caption missing '+w);
  assert.equal(pack(),oilStock);assert.equal(site,'1/1 on site · +38 oil/30s');assert.equal(slots(oil),1);
  check(campaignBuildingNote('well').includes('Dark oil patch')&&campaignBuildingNote('well').includes('integrated fuel converter'),'oil placement note missing '+w);
  S.test=true;assert.equal(campaignBuildingNote('well'),B.well[7]);S.test=false;
  choose([f.i]);ui(true);
  // Isolate post-king contact at the real starting, connected scout/Para site.
  // Actual follower assignment and Board action -- not setting the escort id or ride field by hand.
  X.dahirMet=X.dahirSafe=1;pos(L[0],p.x-1,p.y);pos(L[1],p.x+1,p.y);rehash();followRoyalPair(X,L);assert.equal(X.escortPara,pid);assert(X.met);
  S.dialogue=[];news=[];choose([pid]);assert(currentRoyalEscort()===p);
  assert(campaignAdvice()[0].includes('Return escort'));
  const beforeHP=p.hp,counts=S.u.length,stock=JSON.stringify(JSON.parse(pack()).n[0].res);
  act('board-scout:'+pid+':'+sid);assert(carriedPara(p));assert.deepEqual(sel,[sid]);assert.equal(X.escortPara,pid,'Existing story tick will reassign only on next follow pass');
  assert.equal(currentRoyalEscort(),null);
  let a=campaignAdvice();check(!a[0].includes('Return escort')&&a[1]==='see:'+L[0].i,'stale royal advice immediately after actual board '+w);
  assert(unpack(pack()));X=S.sc;p=byId.get(pid);s=byId.get(sid);L=S.u.filter(u=>VIPS.includes(u.k));assert(carriedPara(p)&&!currentRoyalEscort());
  a=campaignAdvice();check(!a[0].includes('Return escort')&&a[1]==='see:'+L[0].i,'stale royal advice after reload '+w);
  choose([sid]);assert(scoutDisembarkIntent([s])?.ready);
  act('disembark-scout:'+sid+':'+pid);assert(!carriedPara(p)&&p.hp===beforeHP&&S.u.length===counts&&JSON.stringify(N(0).res)===stock);
  followRoyalPair(X,L);assert(currentRoyalEscort()&&campaignAdvice()[0].includes('Return escort'));
  // Isolated actual capture phase: only carried infantry is near the real northern camp.
  // The direct position fixture represents an arrived occupied scout; engine siege and board/release actions remain real.
  newRun(w,h,2);X=S.sc;X.dahirMet=X.dahirSafe=X.met=X.safe=X.united=1;({para:p,scout:s}=pair());let c=byId.get(X.finalBases[0]);
  choose([p.i]);act('board-scout:'+p.i+':'+s.i);assert(carriedPara(p));
  let spot;
  for(let r of [50,55,60,65])for(let j=0;j<16&&!spot;j++){
   let x=c.x+Math.cos(j*Math.PI/8)*r,y=c.y+Math.sin(j*Math.PI/8)*r;
   if(!rideDry(x,y)||bl[cell(x,y)]||wl[cell(x,y)])continue;
   pos(s,x,y);syncScoutRides();let q=scoutReleaseSpot(s,p);
   if(q&&gap(c,{x:q[0],y:q[1]})<78&&gap(c,s)<78)spot=[x,y]
  }
  assert(spot,'Expected real clear camp perimeter spot');pos(s,...spot);syncScoutRides();rehash();assert(gap(c,p)<78);
  c.hp=0;c.grab=0;vis[tcell(c.x,c.y)]=1;
  assert(!S.u.some(u=>u.s===0&&!carriedPara(u)&&['inf','at','foot','horse'].includes(cls(u.k))&&gap(u,c)<78),'Only passenger is nearby');
  let hint=campaignAdvice()[0];check(hint.includes('occupy it')&&!hint.includes('Clear defenders'),'carried passenger falsely satisfies occupation advice '+w);
  siege(c,1.1);assert.equal(c.grab,0,'Actual siege excludes hidden passenger');
  assert(unpack(pack()));X=S.sc;c=byId.get(X.finalBases[0]);p=byId.get(p.i);s=byId.get(s.i);vis[tcell(c.x,c.y)]=1;
  hint=campaignAdvice()[0];check(hint.includes('occupy it')&&!hint.includes('Clear defenders'),'carried passenger falsely satisfies occupation advice after reload '+w);
  choose([s.i]);assert(scoutDisembarkIntent([s])?.ready);act('disembark-scout:'+s.i+':'+p.i);assert(!carriedPara(p)&&gap(c,p)<78);
  assert(campaignAdvice()[0].includes('Clear defenders'));
  // Scope: legacy old south refuge and the Map1 expedition UI remain unchanged.
  newRun(w,h,2,false);f=byId.get(S.sc.fort);choose([f.i]);ui(true);assert($('#head').innerHTML.includes('Fortified royal village'));assert($('#head').innerHTML.includes('trains engineers'));assert(!$('#head').innerHTML.includes('Fortified sanctuary'));
  newRun(w,h,1);while(openingLocked())dismissStory();choose([cities(0)[0].i]);ui(true);assert($('#head').innerHTML.includes('Expedition headquarters'));assert(!$('#head').innerHTML.includes('Fortified sanctuary'));
  // The existing build advice/validation remain authoritative (no placement changes).
  assert(campaignBuildingNote('well').includes('oil patch')||campaignBuildingNote('well').includes('Oil patch'));
  assert.equal(B.well[7],'Stands on a dark oil patch. One citizen runs it.');
  S.prac=true;assert.equal(campaignBuildingNote('well'),B.well[7]);S.prac=false;
  console.log(w+'×'+h+': actual Board / reload / disembark in isolated post-contact and camp states, northern current/legacy/Map1 role checks finished');
 }
 assert.deepEqual(problems,[],'Visible objective/dock regressions');
`;
new Function(...Object.keys(args),body)(...Object.values(args));
