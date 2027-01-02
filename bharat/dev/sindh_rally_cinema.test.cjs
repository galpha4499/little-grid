// Actual fictional game's UI and engine functions in a lightweight viewport/DOM model.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);scripts.forEach(s=>new Function(s));const [engine,ui]=scripts;
class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},events:{},addEventListener(k,f){(this.events[k]??=[]).push(f)},showModal(){this.open=true},close(){this.open=false;for(const f of this.events.close||[])f()},getContext(){return new Ctx()},setPointerCapture(){},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,String(v))},removeItem(k){this.data.delete(k)}};
let reduced=false;const args={setReduced:v=>{reduced=v},navigator:{vibrate(){}},document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:reduced}),addEventListener(){},requestAnimationFrame(){},setTimeout(f,t){if(!t)f();return t},clearTimeout(){},assert};
function testBody(){
 pageReady=true;
 function reseed(seed){Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296}}
 for(const [w,h,d,seed] of [[350,780,1,1337],[390,844,2,2027],[844,390,1,2027],[1366,768,2,1337]]){
 reseed(seed);newGame(0,d,0,2,true);started=true;paused=false;sel=[];mode=null;boxMode=false;vw=w;vh=h;dlg.open=false;delete view.ord;setReduced(true);
 let home=royalHome(),K=king(),fort=byId.get(S.sc.fort),ids=S.u.filter(v=>!v.s&&v.k==='para').map(v=>v.i),original=new Set(S.u.map(u=>u.i)),P=()=>S.u.filter(u=>ids.includes(u.i)&&u.hp>0),A=()=>S.u.filter(u=>!u.s&&!civ(u.k)&&!VIPS.includes(u.k)&&u.k!=='dahir'&&armed(u.k)&&u.hp>0),phase=0,actAt=0;
 for(let i=0;i<9000&&!S.sc.safe&&S.won==null;i++){
 tick(.1);if(S.sc.safe)break;if(S.t<actAt)continue;actAt=S.t+1;let X=S.sc;
 if(phase===0){if(!X.dahirMet){send(A(),K.x+20,K.y+40,'attack');continue}phase=1;send(P(),home.x,home.y+65,'move')}
 if(phase===1&&X.dahirSafe){phase=2;send(P(),fort.x+10,fort.y+55,'move')}
 if(phase===2&&X.met){phase=3;send(P(),home.x,home.y+65,'move')}
 }
 assert(S.sc.safe&&S.sc.united);
 const actors=S.u.filter(u=>!original.has(u.i)&&u.s===0&&['sspear','sbow','eleph'].includes(u.k)&&Math.hypot(u.x-(home.x+50),u.y-(home.y+90))<120);
 assert.equal(actors.length,8);assert(actors.every(storyVisible));
 const i=S.dialogue.findIndex(c=>c.speaker==='Major Meghnadh'&&c.text.startsWith('Sindh stands with us.'));
 assert(i>=0);const rally=S.dialogue[i+1];assert.equal(rally.speaker,'Sindhi villagers');assert.equal(rally.text,'Jai Bhawani! We will fight for our motherland!');
 const pure=pack(),wide=storyFocus(S.dialogue[i]),close=storyFocus(rally);
 assert(wide&&close&&close.z>wide.z+.18,JSON.stringify({w,h,wide,close}));assert.equal(pack(),pure);
 for(let j=0;j<i;j++)act('storynext');cineFrame(10000);
 for(const u of actors){const x=(u.x-cx)*z+vw/2,y=(u.y-cy)*z+vh/2;assert(x>12&&x<w-12&&y>40&&y<h-40,JSON.stringify({w,h,x,y}))}
 assert($('#msg').innerHTML.includes('Continue'));act('storynext');cineFrame(11000);assert.equal(S.dialogue[0],rally);
 for(const u of actors){const x=(u.x-cx)*z+vw/2,y=(u.y-cy)*z+vh/2;assert(x>12&&x<w-12&&y>40&&y<h-40);if(w>h&&h<=520)assert(x<w*.48);}
 look(home.x+120,home.y-60);const manual=[cx,cy,z];cineFrame(12000);assert.deepEqual([cx,cy,z],manual);
 assert(unpack(pack()));assert.equal(S.dialogue[0].text,rally.text);assert(rallyCinematicShot(false));
 home=royalHome();for(const u of S.u.filter(u=>u.s===0&&['sspear','sbow','eleph'].includes(u.k)&&Math.hypot(u.x-(home.x+50),u.y-(home.y+90))<120)){u.x=u.px=home.x+300;u.y=u.py=home.y-150}
 assert.equal(rallyCinematicShot(false),null);assert.equal(storyFocus(S.dialogue[0]).target,home.i);
 console.log(w+'×'+h+' Normal/Hard '+d+' seed '+seed+': whole real reunion, 8 actual groups wide/close clear framing, Continue, state, manual camera, reload and dispersed fallback PASS');
 }
}
new Function(...Object.keys(args),engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+'\n('+testBody.toString()+')()')(...Object.values(args));
