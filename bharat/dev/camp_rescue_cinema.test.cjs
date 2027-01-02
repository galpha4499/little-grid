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
 pageReady=true;started=true;paused=false;vw=390;vh=844;dlg.open=false;
 function reseed(seed){Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296}}
 for(const [d,seed] of [[1,1337],[2,2027]]){
 reseed(seed);newGame(0,d,0,2,true);let h=royalHome(),K=king(),f=byId.get(S.sc.fort),camp=cities(1)[0],ids=S.u.filter(v=>!v.s&&v.k==='para').map(v=>v.i),P=()=>S.u.filter(u=>ids.includes(u.i)),A=()=>S.u.filter(u=>!u.s&&!civ(u.k)&&!VIPS.includes(u.k)&&u.k!=='dahir'&&armed(u.k)&&u.hp>0),bar=built(0,'barracks')[0],phase=0,nextAction=0;
 for(let i=0;i<4;i++)order(bar,'u','para');
 for(let i=0;i<9000&&S.won==null;i++){
 tick(.1);let X=S.sc;if(S.t<nextAction)continue;nextAction=S.t+1;
 if(phase===0){if(!X.dahirMet){send(A(),K.x+20,K.y+40,'attack');continue}phase=1;send(P(),h.x,h.y+65,'move')}
 if(phase===1&&X.dahirSafe){phase=2;send(P(),f.x+10,f.y+55,'move')}
 if(phase===2&&X.met){phase=3;send(P(),h.x,h.y+65,'move')}
 if(phase===3&&X.safe){phase=4;send(A(),camp.x,camp.y+55,'attack')}
 if(phase===4){
 if(camp.s===0&&cities(1).length){camp=cities(1)[0];send(A(),camp.x,camp.y+55,'attack')}
 let reserve=S.u.filter(u=>!u.s&&u.k==='para'&&!ids.includes(u.i)&&gap(h,u)<200&&!u.o);
 if(reserve.length>=4)send(reserve,camp.x,camp.y+55,'attack');
 if(reserve.length<4&&(bar.q?.length||0)<3)order(bar,'u','para');
 if(camp.hp<=0){let near=A().filter(u=>['inf','at','foot','horse'].includes(cls(u.k))&&gap(camp,u)<180&&!u.o);if(near.length)send(near,camp.x,camp.y+10,'move')}
 }}
 assert.equal(S.won,0);assert.equal(S.how,'sindh');
 const cards=S.dialogue.filter(d=>d.rescueCamp!=null);assert.equal(cards.length,4);
 const pure=pack();for(const c of cards){const scene=campRescueScene(c);assert(scene,JSON.stringify({c,site:c.rescueLeg==='depart'?byId.get(c.rescueCamp):royalHome()}));assert.equal(scene.pads.length,2);assert(storyFocus(c));}
 assert.equal(pack(),pure);const html=campRescueVictoryHtml();
 assert.equal((html.match(/data-rescue-shot=/g)||[]).length,4);assert.equal((html.match(/Two carriages safely returned/g)||[]).length,2);
 assert(unpack(pure));assert.equal(S.dialogue.filter(d=>d.rescueCamp!=null).length,4);
 const b=byId.get(S.sc.finalBases[0]);capture(b,1);capture(b,0);assert.equal(S.dialogue.filter(d=>d.rescueCamp!=null).length,4);
 // Legacy saved first-capture flag, without newly introduced narrative card metadata.
 S.dialogue=S.dialogue.filter(d=>d.rescueCamp==null);assert(unpack(pack()));const old=byId.get(S.sc.finalBases[0]);capture(old,1);capture(old,0);assert.equal(S.dialogue.filter(d=>d.rescueCamp!=null).length,0);
 console.log('Normal/Hard '+d+' seed '+seed+': actual campaign win, 4 cards, 2 dry pads per shot, both pairs in terminal recap, reload/recapture/legacy non-repeat PASS');
 }
}
new Function(...Object.keys(args),engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+'\n('+testBody.toString()+')()')(...Object.values(args));
