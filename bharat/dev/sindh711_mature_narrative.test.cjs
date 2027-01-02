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
 const args={document,Image,CanvasRenderingContext2D:Ctx,Path2D:class{},window:{},localStorage:storage,matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},setTimeout(){return 0},clearTimeout(){},assert,engine,KEY_PREF,sourceRecords};
 return new Function(...Object.keys(args),engine+'\n'+controller.slice(0,controller.indexOf('let resumed=false'))+'\npageReady=true;\n{'+body+'\n}')(...Object.values(args));
}
const memory=()=>({data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,String(v))},removeItem(k){this.data.delete(k)}});
const storage=memory();
const docs=fs.readFileSync('bharat/dev/mature_sources.md','utf8');
const sourceRecords=[...docs.matchAll(/^## Beat (\d+): (\w+)[^\n]*\n\n> ([^\n]+)\n\n- \*\*Translation:\*\* ([^\n]+)\n- \*\*Location:\*\* ([^\n]+)\n- \*\*Source:\*\* (https:\/\/archive\.org\/[^\n]+)/gm)].map(m=>({number:+m[1],id:m[2],quote:m[3],translation:m[4],location:m[5],url:m[6]}));
run(storage,String.raw`const esc=v=>String(v).replace(/[<>&]/g,c=>({'<':'&lt;','>':'&gt;','&':'&amp;'}[c]));
const beat=id=>SINDH_MATURE_BEATS.find(b=>b.id===id);
const has=id=>S.dialogue?.some(d=>d.speaker===beat(id).speaker&&d.text===beat(id).cue);
const begin=map=>{dlg.close();newGame(0,1,0,map,map===2);started=true;paused=false;sel=[];mode=null;vw=390;vh=844;z=1.55;};
const pos=(u,x,y)=>{u.x=u.px=x;u.y=u.py=y};

begin(1);
assert.equal(sindhMatureEnabled,false,'Default must be off');
assert.equal(SINDH_MATURE_BEATS.length,15);
assert.equal(new Set(SINDH_MATURE_BEATS.map(b=>b.id)).size,15);
for(const b of SINDH_MATURE_BEATS){
 assert(engine.includes(b.cue),'Missing canonical event cue: '+b.id);
 assert(b.extra.length>0&&b.extra.length<=300,'Brief mobile dialogue: '+b.id);
 const added=b.extra+' '+(b.quote||'');
 assert(!/[<>&]/.test(added),'Unexpected markup: '+b.id);
 assert(!/\b(sex|sexual|naked|rape|raped|undress|bed)\b/i.test(added),'Explicit wording: '+b.id);
 assert(!/archive\.org|https?:|Chachnam|Elliot|Dowson|Kalichbeg|PDF|translation|p\.\s*\d/i.test(added),'Citation shown in game: '+b.id);
 assert(!/(?:head of Dahir|Dahir(?:’s|'s)? head|Dahir (?:is|was|has) (?:dead|killed|captured)|death of (?:R[aá]i )?Dahir|Dáhar’s head|Ladi|Ládí|Ráwar|Rawar|Brahminábád)/i.test(added),'Contradicts rescued king or timeline: '+b.id);
 assert(!/[<>&]/.test(b.extra),'Unexpected markup: '+b.id);
 assert(!/\b(sex|sexual|naked|rape|raped|undress|bed)\b/i.test(b.extra),'Explicit wording: '+b.id);
}
assert(SINDH_MATURE_BEATS.some(b=>b.extra.includes('Caliph’s harem')));
assert.equal(sourceRecords.length,9,'Each source passage must be documented');
for(const [i,b] of SINDH_MATURE_BEATS.entries()){
 const records=sourceRecords.filter(r=>r.id===b.id);
 assert.equal(records.length,(b.sources||[]).length,'Source record count: '+b.id);
 assert.equal(!!b.quote,records.length>0,'Undocumented quote: '+b.id);
 for(const r of records){
  assert.equal(r.number,i+1);
  assert(b.quote.includes('“'+r.quote+'”'),'Quote differs from documented source: '+b.id);
  assert(/PDF pp?\. \d+|p\. \d+/.test(r.location),'Missing page: '+b.id);
  assert(!b.extra.includes(r.quote),'Quote should be presented in its in-world framing: '+b.id);
 }
}
for(const id of ['plea','shrine','orders'])assert(/women|wives|sisters|family|families/i.test(beat(id).extra+' '+(beat(id).quote||'')),id);
assert(beat('plea').extra.includes('Every woman of Sindh'));
assert(beat('orders').extra.includes('women of every village'));
assert(beat('dahir').extra.includes('every woman'));
assert(beat('pilgrims').extra.includes('women taken from raided settlements'));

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
S.dialogue=[];firstVillageContact(true);
assert(has('plea'),'Initial village plea missing');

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
 if(b.quote)assert.equal(html.includes(esc(b.quote)),b.map===map,'Quote gating: '+b.id);
 for(const legacy of b.legacy||[]){
  const old=storyLine({speaker:b.speaker,text:legacy},esc,'p');
  assert.equal(old.includes(esc(b.extra)),b.map===map,'Legacy card: '+b.id);
  if(b.quote)assert.equal(old.includes(esc(b.quote)),b.map===map,'Legacy quote: '+b.id);
 }
  assert.equal(sindhMatureText({speaker:'Other speaker',text:b.cue}),'');
  assert.equal(sindhMatureText({speaker:b.speaker,text:b.cue+' changed'}),'');
 }
 const recap=storyRecap();
 for(const b of SINDH_MATURE_BEATS.filter(b=>b.map===map)){
  assert(recap.includes(esc(b.extra)),'Recap missing: '+b.id);
  if(b.quote)assert(recap.includes(esc(b.quote)),'Recap quote missing: '+b.id);
 }
 const saved=pack();
 assert(!saved.includes('sindhMature')&&!saved.includes(KEY_PREF));
 localStorage.setItem(KEY,saved);
 const beforeStorage=[...localStorage.data.entries()].filter(([k])=>k!==KEY_PREF);
 menu();assert(dlg.innerHTML.includes('data-a="sindhmature"'));
 act('sindhmature');assert.equal(sindhMatureEnabled,false);
 assert.equal(pack(),saved,'Disabling changed saved state');
 for(const r of sourceRecords)assert(!storyRecap().includes(esc(r.quote)),'Disabled recap leaked a quote');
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
assert(X.safe&&has('homeSurya')&&has('rally')&&has('kingRally'),'Return home cues missing');
assert(king()&&king().hp>0,'Dahir must survive to join the expedition');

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
assert(sindhMatureText(S.dialogue[0]).includes('invading column'));
act('sindhmature');assert.equal(sindhMatureEnabled,false);assert.equal(pack(),before);`);
const layer=h.slice(h.indexOf('// BHARAT_SINDH711_MATURE_NARRATIVE_V1'),h.indexOf('function storyLine(d,safe,tag){'));
assert(layer.length>0&&!engine.includes('BHARAT_SINDH711_MATURE_NARRATIVE_V1'));
assert(!/Audio|speechSynthesis|\.play\(/.test(layer),'Narrative layer must not add sound');
console.log('Sindh 711 mature narrative: 15 beats, 9 documented in-world quotes, legacy cards, actual campaign cues, default off, title/menu toggle, recap, saved dialogue, practice/test isolation and unavailable storage PASS');
