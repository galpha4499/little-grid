// Test actual engine and UI action functions with lightweight DOM stubs.
// No dependency on Chromium or native canvas; not a browser layout test.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
scripts.forEach(s=>new Function(s));
const [engine,ui]=scripts;
assert(h.includes('// BHARAT_ROYAL_RESCUE_FEEDBACK_V1'));
class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},addEventListener(){},getContext(){return new Ctx()},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,v)},removeItem(k){this.data.delete(k)}};
const args={document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},setTimeout(){return 0},clearTimeout(){},assert};
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+`
 // This extracted controller fixture represents the post-startup state.
 pageReady=true;
 const state=()=>JSON.stringify([S.t,S.sc,S.u.map(u=>[u.i,u.x,u.y,u.hp,u.o]),S.b.map(b=>[b.i,b.s,b.hp,b.grab]),S.n.map(n=>n.res)]);
 const pos=(u,x,y)=>{u.x=u.px=x;u.y=u.py=y};
 const coords=o=>[(o.x-cx)*z+vw/2,(o.y-cy)*z+vh/2];
 const begin=(w,h)=>{newGame(0,1,0,2,true);started=true;paused=false;sel=[];mode=null;vw=w;vh=h;z=1.55;look(king().x,king().y);};
 for(const [w,h] of [[390,844],[960,540]]){
  begin(w,h);const X=S.sc,hq=royalHome(),ladies=S.u.filter(u=>VIPS.includes(u.k)),paras=S.u.filter(u=>u.s===0&&u.k==='para');
  assert(campaignAdvice()[0].includes('8/8'));
  // Controlled phase fixture: the king is rescued. Use the actual
  // followRoyalPair to assign the one eligible shared escort.
  X.dahirMet=X.dahirSafe=1;S.dialogue=[];news=[];assert(campaignAdvice()[0].includes('both princesses'));
  const [a,b]=ladies;pos(paras[0],a.x+5,a.y+5);rehash();followRoyalPair(X,ladies);
  assert(X.met&&X.escortPara===paras[0].i);
  assert(campaignAdvice()[0].includes('0/2 safe'));
  choose([paras[1].i]);ui(true);
  assert(!$('#msg').innerHTML.includes('data-a=escortlocate'),'No extra chip during active dialogue');
  S.dialogue=[];ui(true);assert($('#msg').innerHTML.includes('data-a=escortlocate'));
  // Even with a recent ordinary alert, the key contextual control stays
  // available; select it explicitly, retaining all game state and orders.
  say(0,'Pursuit nearby',a.x,a.y,'war');ui(true);assert($('#msg').innerHTML.includes('data-a=escortlocate'));
  const pre=state();act('escortlocate');assert.deepEqual(sel,[paras[0].i]);assert.equal(state(),pre);
  assert(onscreen(paras[0].x,paras[0].y,0));assert($('#head').innerHTML.includes('Royal escort selected'));
  assert(!$('#msg').innerHTML.includes('data-a=escortlocate'));
  act('tips');assert.deepEqual(sel,[paras[0].i]);assert.equal(state(),pre);assert(onscreen(hq.x,hq.y,0));
  // Normal existing player action: tapping the Expedition Fort now orders
  // the assigned escort squad, whose actual shared follower ID is unchanged.
  assert(hitTest(hq.x,hq.y)?.i===hq.i);tap(...coords(hq),false,false);
  assert(paras[0].o?.a==='go');assert.equal(X.escortPara,paras[0].i);
  // Progress tracks the same safe radius as the actual story gate.
  pos(a,hq.x+5,hq.y+5);assert(campaignAdvice()[0].includes('1/2 safe'));
  pos(b,hq.x+10,hq.y+5);assert(campaignAdvice()[0].includes('2/2 safe'));
  X.safe=1;X.united=1;S.dialogue=[];news=[];ui(true);
  assert(!currentRoyalEscort());assert(!$('#msg').innerHTML.includes('data-a=escortlocate'));
  assert(campaignAdvice()[0].includes('0/2 taken'));
  const first=byId.get(X.finalBases[0]);first.hp=first.mx/2;vis[tcell(first.x,first.y)]=1;
  assert(campaignAdvice()[0].includes('Walls 50%'));
  vis[tcell(first.x,first.y)]=0;assert(!campaignAdvice()[0].includes('Walls 50%'),'No exact unseen wall HP reveal');
  vis[tcell(first.x,first.y)]=1;first.hp=0;
  assert(campaignAdvice()[0].includes('Send Paras or Sindhi spearmen'));
  // Isolate the real siege accumulator; actual around()/siege()/capture()
  // do the work. The test fixture removes defenders near this stronghold.
  for(let u of S.u)if(u.s===1&&gap(u,first)<100)u.hp=0;
  pos(paras[0],first.x,first.y+20);rehash();
  assert(campaignAdvice()[0].includes('Clear defenders and hold position'));
  siege(first,1.1);assert(first.grab>0&&first.s===1);assert(campaignAdvice()[0].includes('Occupying'));assert(campaignAdvice()[0].includes('Hold for ~2s'));
  siege(first,2.1);assert(first.s===0);const second=byId.get(X.finalBases[1]);const m=campaignAdvice();
  assert(m[0].includes('1/2 taken'));assert.equal(m[1],'see:'+second.i);assert(!m[0].includes('Occupying'));
  // UI assistance never issues a forced new order or rewinds campaign.
  const post=state();ui(true);assert.equal(state(),post);
  console.log(w+'×'+h+': correct escort selection and fort locator, 0/2→2/2 rescue, 0/2→1/2 actual capture progression.');
 }

`;
new Function(...Object.keys(args),body)(...Object.values(args));
