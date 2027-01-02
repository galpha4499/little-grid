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
 let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
 newGame(0,1,0,2,true);while(S.dialogue?.length)dismissStory();started=true;paused=false;sel=[];mode=null;vw=390;vh=844;z=1.55;
 let P=S.u.filter(u=>u.s===0&&u.k==='para'),heli=S.u.find(u=>u.s===0&&u.k==='heli'),kingUnit=king(),ids=P.map(u=>u.i),hid=heli.i;
 const guards=()=>S.sc.royalGuard.map(i=>byId.get(i)).filter(u=>u?.hp>0);
 assert.equal(guards().length,8);assert(dropGround(kingUnit.x,kingUnit.y));assert(P.every(dropReady));assert.equal(helicopterCount(0),1);
 const oil=N(0).res.oil,metal=N(0).res.metal,n=dropUnits(P).length;
 choose(ids);const action=$('#acts').innerHTML.includes('data-a="rope-deploy"')?'rope-deploy':'drop';assert($('#acts').innerHTML.includes('data-a="'+action+'"'));act(action);assert.equal(mode.m,'drop');
 cx=kingUnit.x;cy=kingUnit.y;tap(vw/2,vh/2);assert.equal(mode.x,kingUnit.x);assert.equal(mode.y,kingUnit.y);act('yes');
 assert(P.every(p=>p.fly?.rope===hid));assert(heli.rope);assert.equal(helicopterCount(0),1);eq(N(0).res.oil,oil);eq(N(0).res.metal,metal);
 let airborne=0,roundtrip=false,guardBefore=guards().length;
 while(P.some(p=>p.fly)&&airborne<120){
  tick(.1);airborne++;
  if(airborne===10){assert(unpack(pack()));P=ids.map(i=>byId.get(i));heli=byId.get(hid);kingUnit=king();roundtrip=true}
 }
 assert(roundtrip);assert(P.every(p=>!p.fly&&p.hp>0&&p.dropT>S.t));assert(!heli.rope);assert.equal(helicopterCount(0),1);
 assert(P.every(p=>at(p.x,p.y)!==1&&!p.boat));assert(!dropReady(P[0]));assert.equal(airdrop(P,kingUnit.x,kingUnit.y),0);
 const atArrival=guards().length;assert(atArrival>0,'Deployment must land during an active encounter');
 console.log('Actual user-facing deploy into active game encounter:',guardBefore,'guards initially;',atArrival,'remaining at landing; landed',n,'groups at t=',S.t.toFixed(1),'single helicopter, resource and cooldown locks PASS');
 for(let i=0;i<150;i++)tick(.1);
 assert(guards().length<atArrival,'Actual encounter advances after the deployed groups land');assert(P.every(p=>p.hp>0),'Deployed Paras remain alive in representative encounter');assert(king().hp>0);console.log('15s after landing',guards().length,'guards,',P.filter(p=>p.hp>0).length,'Paras, king health',king().hp);
 `;
new Function(...Object.keys(args),body)(...Object.values(args));
