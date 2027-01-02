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
 function eq(a,b){assert(Math.abs(a-b)<1e-6)}
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
  newGame(0,1,0,2,true);while(S.dialogue?.length)dismissStory();started=true;paused=false;sel=[];mode=null;vw=w;vh=h;z=1.55;
  const n=N(0),store=built(0,'store')[0];choose([store.i]);act('menu:trade');
  n.price.oil=99.6;n.res.wealth=99;n.res.oil=20;ui(true);
  assert.match($('#acts').innerHTML,/class="act off" data-a="buy:oil" aria-label="Buy 100 Oil · Need 100 wealth"/);
  assert.match($('#acts').innerHTML,/class="act off" data-a="sell:oil" aria-label="Sell 100 Oil · Need 100 oil to sell"/);
  let before=JSON.stringify(n.res);act('buy:oil');assert.equal(JSON.stringify(n.res),before);assert.equal($('#toast').textContent,'Need 100 wealth');
  n.res.wealth=100;ui(true);assert.match($('#acts').innerHTML,/class="act" data-a="buy:oil"/);
  let beforeOil=n.res.oil;act('buy:oil');eq(n.res.oil,beforeOil+100);eq(n.res.wealth,0);eq(n.price.oil,99.6*1.14);
  assert.equal($('#toast').textContent,'Bought 100 oil · 100 wealth paid');
  let sell=Math.round(n.price.oil*.55);act('sell:oil');eq(n.res.oil,beforeOil);eq(n.res.wealth,sell);eq(n.price.oil,99.6*1.14*.88);
  assert.equal($('#toast').textContent,'Sold 100 oil · '+sell+' wealth received');
  before=JSON.stringify(n.res);n.embargo=9;ui(true);assert.match($('#acts').innerHTML,/class="act off" data-a="buy:oil"/);act('sell:oil');assert.equal(JSON.stringify(n.res),before);assert.equal($('#toast').textContent,'Trade embargo for 9s');
  n.embargo=0;S.b=S.b.filter(b=>b.k!=='store'||b.s!==0);act('buy:oil');assert.equal(JSON.stringify(n.res),before);assert.equal($('#toast').textContent,'No completed storehouse is available');
  assert.equal(campaignTradeReason('oil',true),'No completed storehouse is available');
  console.log(w+'x'+h+': actual exact rounded purchase/sale, visible blocked costs, dynamic prices, embargo and stale store feedback PASS');
 }
 `;
new Function(...Object.keys(args),body)(...Object.values(args));
