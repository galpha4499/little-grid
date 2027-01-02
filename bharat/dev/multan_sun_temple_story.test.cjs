// Actual fictional game's UI and engine functions in a lightweight viewport/DOM model.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);scripts.forEach(s=>new Function(s));const [engine,ui]=scripts;
class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function node(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},events:{},addEventListener(k,f){(this.events[k]??=[]).push(f)},showModal(){this.open=true},close(){this.open=false;for(const f of this.events.close||[])f()},getContext(){return new Ctx()},setPointerCapture(){},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const nodes=new Map(),document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,String(v))},removeItem(k){this.data.delete(k)}};
const args={navigator:{vibrate(){}},document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage,matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},setTimeout(f,t){if(!t)f();return t},clearTimeout(){},assert};
const body=engine+'\n'+ui.slice(0,ui.indexOf('let resumed=false'))+`

 pageReady=true;
 const oldE='Both villages are safe. Word has reached Raja Dahir. But the king is surrounded. He needs you now.';
 const oldD='I am Raja Dahir of Sindh. Your strange weapons saved my life. Now I beg you to save theirs. Surya Devi and Parimal Devi are sheltering in the fortified village across the river. Bring my daughters home.';
 const oldM='The king is safe. The princesses are across the river, at the fortified royal village. Bring them home under Para escort.';
 const oldP='Surya Devi. Parimal Devi. Stay with the Paras in your royal carriage. We will lead you south to your father at the Expedition Fort.';
 const canon=()=>S.dialogue.map(d=>d.text);
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
  newGame(0,1,0,1);started=true;paused=false;sel=[];mode=null;boxMode=false;vw=w;vh=h;dlg.open=false;
  assert(canon()[0].includes('Bhagwati Chamunda'));const t=S.t;for(let i=0;i<3;i++){act('storynext');assert.equal(S.t,t)}
  assert(goal().t.includes('Devi temple'));ui(true);assert($('#msg').innerHTML.includes('Devi temple')&&!$('#msg').innerHTML.includes('Multan Sun Temple'));
  firstVillageContact(true);assert(canon().some(s=>s.includes('Devi temple at the heart')));
  let X=S.sc,V=arrivalVillages();assert(V[0].y>800&&V[1].y>800,'Both Map1 villages are on same side');
  S.u=S.u.filter(u=>u.s!==1);rehash();X.wave=1;X.found[0]=1;arrivalStory();
  assert(canon().some(s=>s.includes('protected the Devi temple as though it were your own')));
  while(arrivalWorksPending()&&S.dialogue.length)dismissStory();assert(!arrivalWorksPending());
  X.wave=2;X.found[1]=1;arrivalStory();assert(X.secured.every(Boolean));assert(canon().includes(MULTAN_ELDER));
  assert(MULTAN_ELDER.includes('Multan’s priests')&&MULTAN_ELDER.includes('Raja Dahir'));
  const other={speaker:'Village elder',text:oldE,extra:1};S.dialogue=[other,{speaker:'East Village elder',text:oldE,tag:7}];
  assert(unpack(pack()));assert.equal(S.dialogue[0].text,oldE);assert.equal(S.dialogue[1].text,MULTAN_ELDER);assert.equal(S.dialogue[1].tag,7);
  arrivalCompletePage();assert(dlg.innerHTML.includes('Multan’s priests')&&dlg.innerHTML.includes('across the river at the Sun Temple'));dlg.close();
  newGame(0,1,0,2,true);started=true;paused=false;sel=[];mode=null;dlg.open=false;X=S.sc;
  const k=king(),p=S.u.find(u=>u.s===0&&u.k==='para'),fort=byId.get(X.fort),ladies=S.u.filter(u=>VIPS.includes(u.k));
  assert(fort.y<800&&royalHome().y>800);assert.equal(royalSanctuaryName(fort),'Multan Sun Temple');
  S.dialogue=[];S.u=S.u.filter(u=>!X.royalGuard.includes(u.i));rehash();p.x=p.px=k.x;p.y=p.py=k.y;royalStory();
  assert(X.dahirMet&&canon().includes(MULTAN_DAHIR));assert(canon().some(s=>s.includes('Caliph')),'Existing Qasim dialogue untouched');
  k.x=k.px=royalHome().x;k.y=k.py=royalHome().y;royalStory();
  assert(X.dahirSafe&&canon().includes(MULTAN_RESCUE));assert(goal().t.includes('Multan Sun Temple'));assert.equal(goal().at(),ladies[0]);
  ui(true);assert($('#msg').innerHTML.includes('Protect Multan Sun Temple'));
  choose([fort.i]);assert($('#head').innerHTML.includes('Multan Sun Temple'));
  p.x=p.px=ladies[0].x;p.y=p.py=ladies[0].y;story();assert(X.met&&canon().includes(MULTAN_ESCORT));
  assert(MULTAN_RESCUE.includes('Aditya')&&MULTAN_DAHIR.includes('Surya'));
  // Canonical old pending cards migrate by speaker plus exact original text;
  // altered cards, Qasim, custom metadata and card count survive unchanged.
  S.dialogue=[{speaker:'Raja Dahir',text:oldD},{speaker:'Major Meghnadh',text:oldM,tag:2},{speaker:'Major Meghnadh',text:oldP},{speaker:'Muhammad ibn al-Qasim · Umayyad camp',text:oldD},{speaker:'Major Meghnadh',text:oldM+' Extra.'}];
  assert(unpack(pack()));assert.deepEqual(canon(),[MULTAN_DAHIR,MULTAN_RESCUE,MULTAN_ESCORT,oldD,oldM+' Extra.']);assert.equal(S.dialogue[1].tag,2);
  assert(unpack(pack()));assert.deepEqual(canon(),[MULTAN_DAHIR,MULTAN_RESCUE,MULTAN_ESCORT,oldD,oldM+' Extra.']);
  help();assert(dlg.innerHTML.includes('compressed alternate-history map')&&dlg.innerHTML.includes('Chamunda Mata’s lightning'));dlg.close();
  newGame(0,1,0,2,false);assert.equal(royalSanctuaryName(byId.get(S.sc.fort)),'Fortified royal village');
  console.log(w+'×'+h+': actual Map1 local Devi trust and priests report, Map2 northern sanctuary/Dahir/escort progression, exact save-card migration and legacy location PASS');
 }
`;
new Function(...Object.keys(args),body)(...Object.values(args));
