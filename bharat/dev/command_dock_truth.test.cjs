// Test actual engine and UI action functions with lightweight DOM stubs.
// No dependency on Chromium or native canvas; not a browser layout test.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
scripts.forEach(s=>new Function(s));
const [engine,ui]=scripts;



class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},events:{},addEventListener(k,f){(this.events[k]??=[]).push(f)},showModal(){this.open=true},close(){this.open=false;for(const f of this.events.close||[])f()},getContext(){return new Ctx()},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,v)},removeItem(k){this.data.delete(k)}};
const args={document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},setTimeout(f,ms){if(!ms)f();return 0},clearTimeout(){},assert};
assert(h.includes('// BHARAT_COMMAND_DOCK_TRUTH_V1'));
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+`
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
  newGame(0,1,0,2,true);pageReady=true;started=true;paused=false;sel=[];mode=null;vw=w;vh=h;z=1.55;dlg.open=false;
  const p=S.u.find(u=>u.s===0&&u.k==='para'),p2=S.u.filter(u=>u.s===0&&u.k==='para')[1],heli=S.u.find(u=>u.s===0&&u.k==='heli'),king0=king();
  assert(p&&p2&&heli&&king0);choose([p.i,heli.i]);
  const cam=[cx,cy,z],world=S,resources=JSON.stringify(N(0).res),heliBefore=JSON.stringify(heli.o);
  assert($('#acts').innerHTML.includes('data-a="explore"')&&!$('#acts').innerHTML.includes('Stop exploring'));
  act('explore');assert.equal(p.explore,1);assert(!heli.explore);assert.equal(JSON.stringify(heli.o),heliBefore);
  assert($('#acts').innerHTML.includes('class="act on" data-a="explore"')&&$('#acts').innerHTML.includes('Stop exploring'));
  assert($('#head').innerHTML.includes('Ground units exploring'));
  act('explore');assert.equal(p.explore,0);assert(!$('#acts').innerHTML.includes('Stop exploring'));
  act('explore');assert(p.explore);let c=nearest(cities(0),p.x,p.y).o,orderTarget=[c.x,c.y+50];
  act('home');assert(!p.explore&&!heli.explore);assert.equal(p.o.a,'go');assert.equal(p.o.atk,false);
  assert.deepEqual([p.o.gx,p.o.gy],orderTarget);assert($('#toast').textContent.includes('Falling back to '+c.name));assert(!$('#acts').innerHTML.includes('Stop exploring'));
  assert.deepEqual([cx,cy,z],cam);assert.equal(S,world);assert.equal(JSON.stringify(N(0).res),resources);
  // A stale Fall back with nothing selected is safely ignored, no crash.
  choose([]);act('home');assert($('#toast').textContent.includes('No selected units'));
  // A royal character remains under the existing explicit escort rules only.
  choose([king0.i]);const royalBefore=JSON.stringify(king0);assert(!$('#acts').innerHTML.includes('data-a="explore"'));
  act('explore');assert.equal(JSON.stringify(king0),royalBefore);assert($('#toast').textContent.includes('ground army'));
  if(waitingVIP(king0)){act('home');assert.equal(JSON.stringify(king0),royalBefore)}
  // Controlled airborne deployment fixture uses the game's fly flag;
  // the test exercises real display and handler, not a substitute simulator.
  const oldP=JSON.stringify(p);p.fly={t:0,T:4,x0:p.x,y0:p.y,x1:p.x,y1:p.y};p.fortified=0;choose([p.i]);
  assert(!$('#acts').innerHTML.includes('data-a="fortify"'));assert(!$('#acts').innerHTML.includes('data-a="explore"'));
  const flying=JSON.stringify(p);act('fortify');assert.equal(JSON.stringify(p),flying);assert($('#toast').textContent.includes('grounded special forces'));
  // Grounded Para can still fortify in mixed selection; airborne squad untouched.
  choose([p2.i,p.i]);assert($('#acts').innerHTML.includes('data-a="fortify"'));assert(!$('#acts').innerHTML.includes('Leave fortification'));
  act('fortify');assert.equal(p2.fortified,1);assert(!p.fortified);assert.equal(JSON.stringify(p),flying);
  assert($('#acts').innerHTML.includes('class="act on" data-a="fortify"')&&$('#acts').innerHTML.includes('Leave fortification'));
  act('fortify');assert.equal(p2.fortified,0);assert(!$('#acts').innerHTML.includes('Leave fortification'));
  // Explore can run for grounded Para only while another is airborne.
  act('explore');assert.equal(p2.explore,1);assert(!p.explore);assert($('#acts').innerHTML.includes('Stop exploring'));act('explore');assert.equal(p2.explore,0);
  // Existing single-ground controls still toggle normally on Map1.
  newGame(0,1,0,1);pageReady=true;started=true;paused=false;sel=[];mode=null;dlg.open=false;while(openingLocked())dismissStory();
  const q=S.u.find(u=>u.s===0&&u.k==='para');choose([q.i]);act('fortify');assert.equal(q.fortified,1);act('fortify');assert.equal(q.fortified,0);
  act('explore');assert(q.explore&&$('#acts').innerHTML.includes('Stop exploring'));act('home');assert(!q.explore&&q.o?.a==='go');
  console.log(w+'×'+h+': mixed ground/heli Explore labels/behavior, Fall back cancels explore at unchanged target, royal exclusion, airborne fortify/Explore, single Paras PASS');
 }
`;
new Function(...Object.keys(args),body)(...Object.values(args));
