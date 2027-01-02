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
{
 reset(2);while(S.dialogue?.length)dismissStory();S.sc.safe=1;S.sc.met=1;
 let {p,s}=pair();
 // Explicitly controlled transport fixture on a clear dry corridor, to exercise only generic ride lifecycle.
 let goal=null;
 for(let y=1050;y<=1450&&!goal;y+=10)for(let x=120;x<=800&&!goal;x+=10){
  if(!rideDry(x,y))continue;
  for(let t=0;t<16;t++){
   const bx=x+Math.cos(t*TAU/16)*260,by=y+Math.sin(t*TAU/16)*260/YK, sx=x+Math.cos(t*TAU/16)*30,sy=y+Math.sin(t*TAU/16)*30/YK;
   if(rideDry(bx,by)&&rideDry(sx,sy)&&clearLine(0,x,y,bx,by,true)&&clearLine(0,sx,sy,bx,by,true)){
    p.x=p.px=x;p.y=p.py=y;s.x=s.px=sx;s.y=s.py=sy;goal={a:'go',x:bx,y:by,gx:bx,gy:by,atk:false};break
   }
  }
 }
 assert(goal,'actual clear dry corridor');
 give(s,null);s.post=null;s.explore=0;s.mv=0;s.tg=0;give(p,goal);rehash();const ids=[p.i,s.i];
 assert(beginAutoRide(p,goal,[p]),'long move reserves nearby transport');assert(p.autoRide&&p.autoRide.phase==='approach');assert(!carriedPara(p));
 const approach=pack();assert(unpack(approach));[p,s]=ids.map(i=>byId.get(i));assert(p.autoRide?.phase==='approach');
 give(p,null);advanceAutoRides();assert(!p.autoRide&&!carriedPara(p),'Stop during approach must cancel');
 assert(unpack(approach));[p,s]=ids.map(i=>byId.get(i));const newOrder={a:'go',x:p.x,y:p.y,gx:p.x,gy:p.y,atk:false};give(p,newOrder);advanceAutoRides();assert(!p.autoRide&&!carriedPara(p));assert.deepEqual(p.o,newOrder,'new order must not be silently overwritten');
 assert(unpack(approach));[p,s]=ids.map(i=>byId.get(i));const c=byId.get(p.autoRide.c);assert(c);const pid=p.i;
 advanceAutoRides();assert(carriedPara(p),'near ground group boards after approach');assert(p.autoRide?.phase==='aboard');
 const midway=pack();assert(unpack(midway));p=byId.get(pid);assert(carriedPara(p)&&p.autoRide?.phase==='aboard');
 const v=byId.get(p.ride);assert(v&&scoutPassenger(v));
 assert.equal(disembarkScout(v,p),'','manual dismount during auto ride');assert(!carriedPara(p)&&!p.autoRide);advanceAutoRides();assert(!carriedPara(p)&&!p.autoRide,'manual dismount must not reboard');
 console.log('Auto ride: durable approach + aboard save, Stop/redirect cancellation and manual dismount no reboard PASS');
}
`;
new Function(...Object.keys(args),body)(...Object.values(args));
