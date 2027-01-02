// Optional Sindh 711 mature narrative: event cues, opt-in controls and save compatibility.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8');
const scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
scripts.forEach(s=>new Function(s));
const [engine,controller]=scripts,KEY_PREF='akhandBharat711.sindh711.matureNarrative';
class Ctx{roundRect(){}}
class Image{set src(v){this.url=v}decode(){return Promise.resolve()}width=256;height=256;naturalWidth=256}
function run(storage,body){
 const nodes=new Map();
 const node=(id='')=>{const n={id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},addEventListener(){},getContext(){return new Ctx()},offsetHeight:132,clientWidth:104,scrollLeft:0,scrollTop:0,open:false,hidden:false,innerHTML:'',textContent:''};n.showModal=()=>{n.open=true};n.close=()=>{n.open=false};return n};
 const document={querySelector(q){if(!nodes.has(q))nodes.set(q,node(q.slice(1)));return nodes.get(q)},createElement:node,body:node('body'),hidden:false,title:'',addEventListener(){}};
 const args={document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage:storage,matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},setTimeout(){return 0},clearTimeout(){},assert,engine,KEY_PREF};
 return new Function(...Object.keys(args),engine+'\n'+controller.slice(0,controller.indexOf('let resumed=false'))+'\npageReady=true;\n{'+body+'\n}')(...Object.values(args));
}
const memory=()=>({data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,String(v))},removeItem(k){this.data.delete(k)}});
const storage=memory();
run(storage,String.raw`const esc=v=>String(v).replace(/[<>&]/g,c=>({'<':'&lt;','>':'&gt;','&':'&amp;'}[c]));
const beat=id=>SINDH_MATURE_BEATS.find(b=>b.id===id);
const has=id=>S.dialogue?.some(d=>d.speaker===beat(id).speaker&&d.text===beat(id).cue);
const begin=map=>{dlg.close();newGame(0,1,0,map,map===2);started=true;paused=false;sel=[];mode=null;vw=390;vh=844;z=1.55;};
const pos=(u,x,y)=>{u.x=u.px=x;u.y=u.py=y};

begin(1);
assert.equal(sindhMatureEnabled,false,'Default must be off');
assert.equal(SINDH_MATURE_BEATS.length,13);
assert.equal(new Set(SINDH_MATURE_BEATS.map(b=>b.id)).size,13);
for(const b of SINDH_MATURE_BEATS){
 assert(engine.includes(b.cue),'Missing canonical event cue: '+b.id);
 assert(b.extra.length>0&&b.extra.length<=220,'Brief mobile dialogue: '+b.id);
 assert(!/[<>&]/.test(b.extra),'Unexpected markup: '+b.id);
 assert(!/\b(sex|sexual|naked|rape|raped|undress|bed)\b/i.test(b.extra),'Explicit wording: '+b.id);
}
assert(SINDH_MATURE_BEATS.some(b=>b.extra.includes('Caliph’s harem')));

dlg.close();started=false;startPage();
assert(dlg.innerHTML.includes('data-a="sindhmature"'));
assert(dlg.innerHTML.includes('Mature narrative</span><b>Off'));
const initial=pack();
act('sindhmature');
assert.equal(sindhMatureEnabled,true);
assert.equal(localStorage.getItem(KEY_PREF),'1');
assert(dlg.innerHTML.includes('Mature narrative</span><b>On'));
assert.equal(pack(),initial,'Title toggle changed campaign');
act('sindhmature');assert.equal(sindhMatureEnabled,false);
assert.equal(localStorage.getItem(KEY_PREF),'0');

begin(1);
const opening=JSON.stringify(S.dialogue);
menu();act('sindhmature');assert(sindhMatureEnabled);
assert.equal(JSON.stringify(S.dialogue),opening);
for(const d of S.dialogue)assert.equal(sindhMatureText(d),'','Opening cards changed');
dlg.close();
act('sindhmature');assert(sindhMatureEnabled,'Closed dialog ignored');
dlg.open=true;dlg.dataset.k='help';act('sindhmature');assert(sindhMatureEnabled,'Unrelated dialog ignored');
dlg.close();

// Actual Map 1 events: shrine defence, engineer partnership and news to Dahir.
while(openingLocked())dismissStory();
S.dialogue=[];S.t=S.sc.next+1;arrivalHost();assert.equal(S.sc.wave,1);
S.u=S.u.filter(u=>u.s!==1);rehash();story();
assert(has('shrine')&&has('farmer'),'Shrine aftermath not emitted');
assert(arrivalWorksPending());
const first=S.dialogue.find(d=>d.text===beat('shrine').cue);
S.dialogue=S.dialogue.slice(S.dialogue.indexOf(first));
ui(true);assert($('#msg').innerHTML.includes(esc(beat('shrine').extra)),'Live card missing mature text');
while(arrivalWorksPending())dismissStory();
assert(S.sc.worksStarted,'Existing rebuilding gate changed');
S.sc.wave=2;S.u=S.u.filter(u=>u.s!==1);rehash();story();
assert(has('pilgrims'),'Pilgrim warning cue not emitted');

// Every beat renders only on its exact map, speaker and line; saves stay canonical.
for(const map of [1,2]){
 begin(map);if(map===1)while(openingLocked())dismissStory();
 S.dialogue=SINDH_MATURE_BEATS.filter(b=>b.map===map).map(b=>({speaker:b.speaker,text:b.cue}));
 const canonical=JSON.stringify(S.dialogue);
 for(const b of SINDH_MATURE_BEATS){
  const d={speaker:b.speaker,text:b.cue};
  const html=storyLine(d,esc,'p');
  assert(html.includes(esc(b.cue)),'Canonical text lost: '+b.id);
  assert.equal(html.includes(esc(b.extra)),b.map===map,'Map gating: '+b.id);
  assert.equal(sindhMatureText({speaker:'Other speaker',text:b.cue}),'');
  assert.equal(sindhMatureText({speaker:b.speaker,text:b.cue+' changed'}),'');
 }
 const recap=storyRecap();
 for(const b of SINDH_MATURE_BEATS.filter(b=>b.map===map))assert(recap.includes(esc(b.extra)),'Recap missing: '+b.id);
 const saved=pack();
 assert(!saved.includes('sindhMature')&&!saved.includes(KEY_PREF));
 localStorage.setItem(KEY,saved);
 const beforeStorage=[...localStorage.data.entries()].filter(([k])=>k!==KEY_PREF);
 menu();assert(dlg.innerHTML.includes('data-a="sindhmature"'));
 act('sindhmature');assert.equal(sindhMatureEnabled,false);
 assert.equal(pack(),saved,'Disabling changed saved state');
 for(const d of S.dialogue)assert.equal(storyLine(d,esc,'p'),'<p dir="auto">'+esc(d.text)+'</p>');
 act('sindhmature');assert.equal(sindhMatureEnabled,true);
 assert.equal(pack(),saved,'Enabling changed saved state');
 assert.deepEqual([...localStorage.data.entries()].filter(([k])=>k!==KEY_PREF),beforeStorage,'Toggle wrote other storage');
 dlg.close();
 assert(unpack(saved));assert.equal(JSON.stringify(S.dialogue),canonical,'Reload lost pending canonical dialogue');
 assert(storyHtml().includes(esc(SINDH_MATURE_BEATS.find(b=>b.map===map).extra)));

 S.test=1;menu();assert(!dlg.innerHTML.includes('data-a="sindhmature"'));
 assert.equal(sindhMatureText(S.dialogue[0]),'');act('sindhmature');assert(sindhMatureEnabled);
 S.test=0;S.prac=1;menu();assert(!dlg.innerHTML.includes('data-a="sindhmature"'));
 assert.equal(sindhMatureText(S.dialogue[0]),'');S.prac=0;dlg.close();
}

// Actual Map 2 progression emits the royal rescue, sanctuary and return cues.
begin(2);
assert(has('warning'),'Map 2 opening cue missing');
let X=S.sc,k=king(),para=S.u.find(u=>u.k==='para');
S.u=S.u.filter(u=>!X.royalGuard.includes(u.i));
pos(para,k.x+5,k.y);rehash();royalStory();
assert(has('orders')&&has('dahir'),'Dahir contact cues missing');
const home=cities(0).find(expeditionHQ)||cities(0)[0];
pos(k,home.x,home.y);rehash();royalStory();
assert(has('sanctuary'),'Crossing cue missing');
const ladies=S.u.filter(u=>VIPS.includes(u.k));
pos(para,ladies[0].x+5,ladies[0].y);rehash();X.dahirSafe=1;story();
assert(has('sisters'),'Princess contact cue missing');
for(const u of [para,...ladies])pos(u,home.x+5,home.y);
rehash();story();
assert(X.safe&&has('homeSurya')&&has('rally'),'Return home cues missing');

// If Qasim has already fallen, Dahir still conveys the threat without reviving Qasim.
begin(2);X=S.sc;k=king();
S.u=S.u.filter(u=>!X.royalGuard.includes(u.i)&&u.k!=='qasim');
para=S.u.find(u=>u.k==='para');pos(para,k.x+5,k.y);rehash();royalStory();
assert(!has('orders')&&has('dahir'));
assert(S.dialogue.some(d=>sindhMatureText(d).includes('Caliph’s harem')));
`);
// A new page restores the separate preference; old v43 preferences do not opt players in.
run(storage,"assert.equal(sindhMatureEnabled,true);");
const old=memory();old.setItem('akhandBharat711.mature','1');
run(old,"assert.equal(sindhMatureEnabled,false);");
const invalid=memory();invalid.setItem(KEY_PREF,'yes');
run(invalid,"assert.equal(sindhMatureEnabled,false);");
const blocked={getItem(){throw Error('blocked')},setItem(){throw Error('blocked')},removeItem(){throw Error('blocked')}};
run(blocked,String.raw`assert.equal(sindhMatureEnabled,false);
newGame(0,1,0,2,true);started=true;sel=[];mode=null;
menu();const before=pack();act('sindhmature');assert.equal(sindhMatureEnabled,true);
assert(sindhMatureText(S.dialogue[0]).includes('harem'));
act('sindhmature');assert.equal(sindhMatureEnabled,false);assert.equal(pack(),before);`);
const layer=h.slice(h.indexOf('// BHARAT_SINDH711_MATURE_NARRATIVE_V1'),h.indexOf('function storyLine(d,safe,tag){'));
assert(layer.length>0&&!engine.includes('BHARAT_SINDH711_MATURE_NARRATIVE_V1'));
assert(!/Audio|speechSynthesis|\.play\(/.test(layer),'Narrative layer must not add sound');
console.log('Sindh 711 mature narrative: 13 beats, actual campaign cues, default off, title/menu toggle, recap, saved dialogue, practice/test isolation and unavailable storage PASS');
