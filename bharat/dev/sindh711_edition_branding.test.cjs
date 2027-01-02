// Actual full page startup/title/reset using repository DOM/canvas stand-in.
// Not a real browser layout or physical iPhone claim.
const fs=require('fs'),path=require('path'),assert=require('node:assert/strict');
const stub=process.env.BHARAT_PAGE_STUB||path.join(__dirname,'page_stub.cjs'),page=require(stub);
const root=process.argv[2]||'.',h=fs.readFileSync(path.join(root,'bharat/index.html'),'utf8');
const KEY='akhandBharat711.world.v1',name='Akhand Bharat: Sindh 711 Edition';
assert(h.includes('<title>'+name+'</title>'));
assert(h.includes('name="apple-mobile-web-app-title" content="Bharat"'));
assert(h.includes("HOME_='akhandBharat711'"));
assert(h.includes("I · THE LAST EXPEDITION · "),'Original opening chapter label retained');
const m=JSON.parse(fs.readFileSync(path.join(root,'bharat/manifest.json'),'utf8'));
assert.equal(m.name,name);assert.equal(m.short_name,'Bharat');
assert.equal(m.id,'./');assert.equal(m.start_url,'./');assert.equal(m.scope,'./');assert.equal(m.display,'standalone');
const newTitle=q=>{
 assert(q.innerHTML.includes('<span class=film-title>Akhand Bharat</span>'));
 assert(q.innerHTML.includes('<span class=film-subtitle>Sindh 711 Edition</span>'));
 assert(q.innerHTML.includes('<span class=film-eyebrow>Alternate history campaign</span>'));
 assert(!q.innerHTML.includes('class=film-subtitle>The Last Expedition'));
};
(async()=>{
 for(const [w,ht] of [[390,844],[844,390],[960,540]]){
  const p=page(root,{w,h:ht,touch:w<960}),E=p.E,dlg=p.q('#dlg');await p.settle();
  assert(E('pageReady&&paused&&dlg.open&&!started'));newTitle(dlg);
  assert(!p.st.store.has(KEY));assert(dlg.innerHTML.includes('Play Map 1'));assert(dlg.innerHTML.includes('Map 2 · Sindh demo'));
  E("act('begin');act('historycontinue')");assert(E('started&&openingLocked()&&!dlg.open'));
  assert(p.q('#msg').innerHTML.includes('I · THE LAST EXPEDITION · 1/3'));
  const t=E('S.t');for(let i=0;i<3;i++){E("act('storynext')");assert.equal(E('S.t'),t)}
  assert(E('!openingLocked()&&!paused'));E('save()');
  assert.equal(JSON.parse(p.st.store.get(KEY)).sc.map,1);
  E("menu();act('new')");newTitle(dlg);assert(dlg.innerHTML.includes('Continue ·'));assert(dlg.innerHTML.includes('New campaign'));
  const existing=p.st.store.get(KEY);
  E("act('begin2')");assert.equal(dlg.dataset.k,'replace-campaign');
  E("act('confirmcancel')");newTitle(dlg);assert.equal(p.st.store.get(KEY),existing);
  E("act('begin2');act('confirmbegin:begin2')");assert(E('S.sc.royalIntro&&!paused&&!dlg.open'));
  assert(JSON.parse(p.st.store.get(KEY)).sc.royalIntro);
  E("menu();act('new')");newTitle(dlg);assert(dlg.innerHTML.includes('Map 2 · Raja Dahir and the rescue'));
  // Real saved Map2 resumes into the same edition title and existing slot.
  const q=page(root,{w,h:ht,touch:w<960,store:new Map(p.st.store)});await q.settle();
  assert(q.E('S.sc.royalIntro&&started&&paused&&dlg.open'));newTitle(q.q('#dlg'));
  q.E("act('resume')");assert(q.E('!paused&&!dlg.open'));assert(q.st.store.has(KEY));
  console.log(w+'×'+ht+': branded title, existing chapter opening, Map1 Continue, cancel/confirm replacement, Map2 title/resume, same saved slot PASS');
 }
})().catch(e=>{console.error(e);process.exit(1)});
