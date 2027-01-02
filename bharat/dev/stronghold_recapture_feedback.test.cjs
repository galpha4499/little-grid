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
 const pos=(u,x,y)=>{u.x=u.px=x;u.y=u.py=y};
 for(const [w,h] of [[390,844],[844,390],[960,540]])for(const target of [0,1]){
  newGame(0,2,0,2,true);started=true;paused=false;sel=[];mode=null;vw=w;vh=h;z=1.55;
  const X=S.sc,first=byId.get(X.finalBases[target]),second=byId.get(X.finalBases[1-target]),para=S.u.find(u=>!u.s&&u.k==='para');
  X.dahirMet=X.dahirSafe=X.met=X.safe=X.united=1;S.dialogue=[];news=[];
  // Controlled phase fixture with real original units: walls have fallen,
  // and nearby surviving invaders are held outside this isolated siege.
  const enemies=S.u.filter(u=>u.s===1&&gap(u,first)<110),pair=enemies.filter(u=>u.k==='uspear').slice(0,2);
  assert.equal(pair.length,2);
  const origins=enemies.map(u=>[u,u.x,u.y]);
  for(const [u,x,y] of origins)pos(u,second.x,second.y+50);
  pos(para,first.x,first.y+20);first.hp=0;rehash();
  vis[tcell(first.x,first.y)]=1;
  siege(first,3.1);assert.equal(first.s,0);assert.equal(first.as,60);
  assert.equal(campaignAdvice()[1],'see:'+second.i);
  choose([first.i]);ui(true);
  assert($('#head').innerHTML.includes('Securing · 60s · can be retaken'));
  // Reintroduce two actual opposing groups; existing engine siege computes
  // the real accumulator. Player sees the threatened held camp rather
  // than being sent to the next objective.
  for(let i=0;i<pair.length;i++)pos(pair[i],first.x+(i?10:-10),first.y+20);
  rehash();siege(first,1.1);assert.equal(first.s,0);assert(first.grab>0);
  vis[tcell(first.x,first.y)]=1;ui(true);
  assert(campaignAdvice()[0].includes('1/2 taken')&&campaignAdvice()[0].includes('being retaken'));assert.equal(campaignAdvice()[1],'see:'+first.i);
  assert($('#msg').innerHTML.includes('being retaken'));assert($('#head').innerHTML.includes('Being retaken'));
  const p=pack();act('tips');assert.equal(pack(),p);assert(onscreen(first.x,first.y,0));
  // Never expose the exact contest through fog. Withdrawal really resets
  // the same accumulator, and the next objective returns.
  vis[tcell(first.x,first.y)]=0;assert.equal(campaignAdvice()[1],'see:'+second.i);
  vis[tcell(first.x,first.y)]=1;
  for(const u of pair)pos(u,second.x,second.y+50);rehash();siege(first,.1);
  assert.equal(first.grab,0);assert.equal(campaignAdvice()[1],'see:'+second.i);
  for(let i=0;i<pair.length;i++)pos(pair[i],first.x+(i?10:-10),first.y+20);
  rehash();siege(first,3.1);assert.equal(first.s,1);assert.equal(first.as,1);
  assert(campaignAdvice()[0].includes('0/2 taken'));assert.equal(campaignAdvice()[1],'see:'+X.finalBases[0]);
  console.log(w+'x'+h+' recapture news: '+news[0].txt);
  assert(news[0].txt.includes('Invaders retook:')&&news[0].txt.includes('0/2 taken'));
  assert(!news[0].txt.includes('60s'),'Actual returning owner assimilates for one second, not 60');
  const snapshot=pack();ui(true);assert.equal(pack(),snapshot);
  assert(unpack(snapshot));assert.equal(byId.get(first.i).s,1);assert(campaignAdvice()[0].includes('0/2 taken'));
  console.log('  actual siege capture → threatened → withdrawn → recaptured, objective and news, saved state PASS');
 }
`;
new Function(...Object.keys(args),body)(...Object.values(args));
