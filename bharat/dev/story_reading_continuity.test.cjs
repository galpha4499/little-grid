// Test actual engine and UI action functions with lightweight DOM stubs.
// No dependency on Chromium or native canvas; not a browser layout test.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
scripts.forEach(s=>new Function(s));
const [engine,ui]=scripts;
assert(h.includes('// BHARAT_STORY_READING_CONTINUITY_V1'));


class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},events:{},addEventListener(k,f){(this.events[k]??=[]).push(f)},showModal(){this.open=true},close(){this.open=false;for(const f of this.events.close||[])f()},getContext(){return new Ctx()},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,v)},removeItem(k){this.data.delete(k)}};
const args={document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},setTimeout(f,ms){if(!ms)f();return 0},clearTimeout(){},assert};
// Model the direct-child operations of the real message DOM. This is not a browser
// layout test; it explicitly checks the production insertion/removal contracts
// and identity/scroll/focus preservation, with actual campaign objective updates.
const msg=document.querySelector('#msg');
const children=[];
function child(markup){
 const obj={markup,parentNode:msg,prose:{scrollTop:0},continueButton:{focused:false}};
 Object.defineProperties(obj,{previousSibling:{get(){return children[children.indexOf(obj)-1]||null}},nextSibling:{get(){return children[children.indexOf(obj)+1]||null}}});
 obj.remove=()=>{const i=children.indexOf(obj);if(i>=0){children.splice(i,1);obj.parentNode=null;obj.continueButton.focused=false}};
 obj.insertAdjacentHTML=(where,html)=>{const i=children.indexOf(obj);assert(i>=0);children.splice(i+(where==='afterend'?1:0),0,child(html))};
 return obj
}
Object.defineProperty(msg,'innerHTML',{get(){return children.map(c=>c.markup).join('')},set(html){
 for(const c of [...children])c.remove();
 const match=html.match(/<div class="story cinematic-card[\s\S]*?<div class="story-actions">[\s\S]*?<\/div><\/div>/);
 if(!match){if(html)children.push(child(html));return}
 if(match.index)children.push(child(html.slice(0,match.index)));
 children.push(child(match[0]));const tail=html.slice(match.index+match[0].length);if(tail)children.push(child(tail))
}});
msg.querySelector=q=>q==='.story'?children.find(c=>c.markup.startsWith('<div class="story cinematic-card'))||null:null;
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+`
 // This extracted controller fixture represents the post-startup state.
 pageReady=true;
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
  newGame(0,1,0,2,true);started=true;paused=false;sel=[];mode=null;vw=w;vh=h;z=1.55;dlg.open=false;ui(true);
  const box=$('#msg'),first=box.querySelector('.story'),d=S.dialogue[0],world=S;
  assert(first&&d&&box.innerHTML.includes('Besiegers remaining: 8/8'));first.prose.scrollTop=37;first.continueButton.focused=true;
  const guard=byId.get(S.sc.royalGuard[0]);assert(guard);guard.hp=0;ui(true);
  assert(box.innerHTML.includes('Besiegers remaining: 7/8'),'actual mission objective changed');
  assert.equal(box.querySelector('.story'),first,'progress change must retain same story DOM');
  assert.equal(first.prose.scrollTop,37);assert(first.continueButton.focused);assert.equal(S,world);assert.equal(S.dialogue[0],d);
  guard.hp=1;ui(true);assert.equal(box.querySelector('.story'),first);assert(box.innerHTML.includes('Besiegers remaining: 8/8'));
  // Fresh Continue is the existing action, not a new reading gate.
  act('storynext');const second=box.querySelector('.story');assert(second&&second!==first);assert.equal(second.prose.scrollTop,0);
  assert(!first.parentNode);assert.notEqual(S.dialogue[0],d);assert(S===world);
  // Even two identical consecutive cards have distinct queue identities.
  S.dialogue=[{speaker:'Major Meghnadh',text:'Same words.'},{speaker:'Major Meghnadh',text:'Same words.'}];ui(true);
  const old=box.querySelector('.story');old.prose.scrollTop=13;act('storynext');const next=box.querySelector('.story');assert(next!==old);assert.equal(next.prose.scrollTop,0);
  act('storynext');assert(!box.querySelector('.story'));
  // A new world with the same card text also gets a new element.
  newGame(0,1,0,1);started=true;ui(true);assert(openingLocked());const opening=box.querySelector('.story');assert(opening);
  assert(box.innerHTML.includes('1/3'));opening.prose.scrollTop=18;newGame(0,1,0,1);started=true;ui(true);
  assert.notEqual(box.querySelector('.story'),opening);assert.equal(box.querySelector('.story').prose.scrollTop,0);
  const time=S.t;for(let i=0;i<3;i++){act('storynext');assert.equal(S.t,time)}assert(!openingLocked());assert(!box.querySelector('.story'));
  console.log(w+'×'+h+': actual changing besieger objective, story DOM/scroll/focus stability, Continue, identical cards, world replacement and opening gate pass');
 }
`;
new Function(...Object.keys(args),body)(...Object.values(args));
