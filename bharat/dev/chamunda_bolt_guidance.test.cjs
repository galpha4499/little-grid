// Actual fictional game menu and controller, lightweight viewport DOM model.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);scripts.forEach(s=>new Function(s));const [engine,ui]=scripts;
assert(h.includes('<button value="3">Bolt<small>45</small></button>'));
assert(h.includes('<div id=toast class=wood role=status aria-live=polite hidden>'));
class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},events:{},addEventListener(k,f){(this.events[k]??=[]).push(f)},showModal(){this.open=true},close(){this.open=false;for(const f of this.events.close||[])f()},getContext(){return new Ctx()},getBoundingClientRect(){return {bottom:100,x:0,y:0,width:100,height:100}},setPointerCapture(){},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,String(v))},removeItem(k){this.data.delete(k)}};
const args={navigator:{vibrate(){}},document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},setTimeout(f,t){if(!t)f();return t},clearTimeout(){},assert};
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+`
 pageReady=true;
 const divineButton=value=>({target:{closest(){return {value:String(value),hasAttribute(){return true}}}}});
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
  newGame(0,1,0,1);started=true;paused=false;sel=[];mode=null;boxMode=false;vw=w;vh=h;dlg.open=false;godSelect(-1);
  const opening=JSON.stringify(S.dialogue);divine.onclick(divineButton(3));assert.equal(powerGod,-1);assert.equal(JSON.stringify(S.dialogue),opening);
  while(openingLocked())dismissStory();const stored=JSON.stringify(S.dialogue),resources=JSON.stringify(N(0).res),grace=S.grace;
  divine.onclick(divineButton(3));assert.equal(powerGod,3);assert.equal($('#toast').textContent,'Chamunda Mata’s lightning · tap visible enemy troops');
  assert.equal(JSON.stringify(S.dialogue),stored);assert.equal(JSON.stringify(N(0).res),resources);assert.equal(S.grace,grace);
  // Actual existing spell: it still consumes 45 grace once and changes no nearby allied HP.
  S.reveal=true;S.grace=60;const ally=S.u.find(u=>u.s===0&&u.hp>0);assert(ally);const enemy=spawn(1,'uspear',ally.x+12,ally.y);assert(enemy&&enemy.s===1);
  const foeHP=enemy.hp,allyHP=ally.hp;castGod({i:3,a:enemy.x,b:enemy.y,reason:''});
  assert(enemy.hp<foeHP);assert.equal(ally.hp,allyHP);assert.equal(S.grace,15);assert($('#toast').textContent.includes('Lightning'));
  const remaining=enemy.hp;castGod({i:3,a:enemy.x,b:enemy.y,reason:''});assert.equal(enemy.hp,remaining);assert.equal(S.grace,15);assert($('#toast').textContent.includes('recharge'));
  godSelect(1);assert.equal($('#toast').textContent,'Touch wounded allies to restore 35% health');
  godSelect(-1);help();assert(dlg.innerHTML.includes('Bolt channels Chamunda Mata’s lightning against visible enemy troops'));assert(dlg.innerHTML.includes('Back to the campaign'));assert.equal(JSON.stringify(S.dialogue),stored);
  console.log(w+'×'+h+': actual Bolt menu and status/help attribution, unchanged opening lock, 45 grace and Mend guidance PASS');
 }
`;
new Function(...Object.keys(args),body)(...Object.values(args));
