// Actual fictional game's UI and engine functions in a lightweight viewport/DOM model.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);scripts.forEach(s=>new Function(s));const [engine,ui]=scripts;
class Ctx{constructor(){this.ops=[];this.fillStyle=''}
 roundRect(){} clearRect(){} save(){} restore(){} drawImage(){} translate(){} scale(){} beginPath(){} arc(){} fill(){} stroke(){} strokeRect(){} moveTo(){} lineTo(){} closePath(){} fillText(...a){this.ops.push(['text',...a])} fillRect(...a){this.ops.push(['rect',this.fillStyle,...a])}
}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},events:{},addEventListener(k,f){(this.events[k]??=[]).push(f)},showModal(){this.open=true},close(){this.open=false;for(const f of this.events.close||[])f()},getContext(){return this.ctx??=new Ctx()},setPointerCapture(){},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),fail:false,getItem(k){return this.data.get(k)??null},setItem(k,v){if(this.fail)throw Error('Storage quota');this.data.set(k,String(v))},removeItem(k){this.data.delete(k)}};
const args={navigator:{vibrate(){}},document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},setTimeout(f,t){if(!t)f();return t},clearTimeout(){},assert};
assert(ui.includes('BHARAT_SCOUT_TRANSPORT_SAVE_NOTICE_V1'));
const old=ui.replace(/ if\(!storageOK\)\{const done=d\.kind==='board'[^\n]+\n/,'');assert.notEqual(old,ui);
const checks=`
 pageReady=true;const action=(name)=>$('#acts').innerHTML.match(new RegExp('data-a="('+name+':[0-9]+:[0-9]+)"'))?.[1];
 for(const [w,h] of [[390,844],[844,390],[960,540]])for(const map of [1,2]){
  localStorage.data.clear();localStorage.fail=false;slotSeen=null;slotConflict=false;storageOK=true;
  newGame(0,1,0,map,true);started=true;paused=false;sel=[];mode=null;boxMode=false;menuPage='';vw=w;vh=h;z=1.7;dlg.open=false;while(S.dialogue?.length)dismissStory();
  const d=S.u.filter(u=>u.s===0&&u.k==='para').map(u=>scoutBoardIntent([u])).find(v=>v?.ready);assert(d);
  const {para:p,scout:s}=d,ids=[p.i,s.i],hp=p.hp,stock=JSON.stringify(N(0).res),population=popOf(0);save();let prior=localStorage.getItem(slotKey());assert(prior&&!JSON.parse(prior).u.find(u=>u.i===p.i).ride);
  choose([p.i]);const board=action('board-scout');assert(board);
  localStorage.fail=true;act(board);assert(carriedPara(p)&&scoutPassenger(s)===p&&!storageOK&&!slotConflict);assert.deepEqual(sel,[s.i]);assert.equal(localStorage.getItem(slotKey()),prior);
  assert($('#toast').textContent.includes(expected?'not saved':'transport selected'));if(expected)assert($('#toast').textContent.includes('Free browser storage'));
  // Play remains valid and a later successful write persists the same existing group.
  localStorage.fail=false;save();assert(storageOK&&!slotConflict);let saved=localStorage.getItem(slotKey());assert.equal(JSON.parse(saved).u.find(u=>u.i===p.i).ride,s.i);
  const leave=action('disembark-scout');assert(leave);const newer=JSON.parse(saved);newer.t+=1;const newerRaw=JSON.stringify(newer);localStorage.data.set(slotKey(),newerRaw);
  act(leave);assert(!carriedPara(p)&&!scoutPassenger(s)&&!storageOK&&slotConflict);assert.deepEqual(sel,[p.i]);assert.equal(localStorage.getItem(slotKey()),newerRaw);
  assert($('#toast').textContent.includes(expected?'another tab changed':'Paras selected'));if(expected)assert($('#toast').textContent.includes('not saved'));
  assert.equal(p.hp,hp);assert.equal(popOf(0),population);assert.equal(JSON.stringify(N(0).res),stock);assert.equal(S.u.filter(u=>u.i===p.i).length,1);assert(at(p.x,p.y)!==1);
  // Reload the newer slot: transport relationship exactly as saved by that tab, not today's local unload.
  assert(unpack(localStorage.getItem(slotKey())));const [rp,rs]=ids.map(i=>byId.get(i));assert(carriedPara(rp)&&scoutPassenger(rs)===rp);
  console.log(w+'×'+h+' Map'+map+': actual Board quota and Disembark cross-tab '+(expected?'truthful not-saved notice':'baseline overwritten notice')+'; durable slots, identity and reload intact');
 }
`;
function run(code,expected){let seed=1337,prev=Math.random;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};try{new Function(...Object.keys(args),'expected',engine+'\n'+code.slice(0,code.indexOf('let resumed=false'))+checks)(...Object.values(args),expected)}finally{Math.random=prev}}
run(old,false);run(ui,true);
