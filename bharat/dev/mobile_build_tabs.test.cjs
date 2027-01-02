// Portrait phone Build categories: CSS targets and actual category markup.
const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8');
const css=h.match(/<style>([\s\S]*?)<\/style>/)[1];
const marker='/* BHARAT_MOBILE_BUILD_TABS_V1';
assert.equal(css.split(marker).length,2,'One mobile Build category style block');
const block=css.slice(css.indexOf(marker));
const mediaRe=/@media\s*([^{}]+)\{([\s\S]*?\n)\}/g;
const media=[...block.matchAll(mediaRe)];
assert.deepEqual(media.map(m=>m[1].trim()),[
 '(max-width:600px) and (orientation:portrait)',
 '(max-width:350px) and (orientation:portrait)'
],'Only portrait phones change; desktop and landscape retain their layout');
assert.equal(block.replace(mediaRe,'').replace(/\/\*[\s\S]*?\*\//g,'').trim(),'','New styles are confined to portrait phone media queries');
function rules(text){
 const out=new Map();
 for(const m of text.matchAll(/([^{}]+)\{([^{}]+)\}/g)){
   const d=Object.fromEntries(m[2].split(';').filter(Boolean).map(p=>{const i=p.indexOf(':');return [p.slice(0,i).trim(),p.slice(i+1).trim()]}));
   out.set(m[1].trim(),d);
 }
 return out;
}
const phone=rules(media[0][2]),small=rules(media[1][2]);
const tab=phone.get('#head .n .btab'),rail=phone.get('#head .n>span:has(>.btab)');
assert(tab&&rail,'Styles match the actual Build header structure');
assert(parseFloat(tab['min-height'])>=44,'Build categories need at least 44px touch height');
assert(parseFloat(tab['min-width'])>=44,'Build categories need at least 44px touch width');
assert.equal(tab.display,'inline-flex');
assert.equal(tab['align-items'],'center');
assert.equal(tab['justify-content'],'center');
assert.equal(tab.margin,'0');
assert.equal(rail.display,'flex');
assert.equal(rail['flex-wrap'],'wrap','Additional testing-ground categories remain reachable');
assert(parseFloat(rail.gap)>=3,'Adjacent categories have separate touch areas');
const compact=small.get('#head .n .btab');
assert(compact);
for(const d of [tab,compact]){
 if(d['min-height'])assert(parseFloat(d['min-height'])>=44);
 if(d['min-width'])assert(parseFloat(d['min-width'])>=44);
 if(d['font-size'])assert(parseFloat(d['font-size'])>=12.5,'Category labels do not become smaller');
}
assert(css.slice(0,css.indexOf(marker)).includes('.btab{display:inline-block;'),'Original desktop category styling retained');
const patch=fs.readFileSync('bharat/dev/patch.py','utf8');
assert(patch.includes("run_path('bharat/dev/mobile_build_tabs.py')['apply_mobile_build_tabs']"),'Regeneration includes mobile Build tabs');

const p=require('./page_stub.cjs')(require('node:path').resolve(__dirname,'../..'),{w:390,h:844,touch:true});
(async()=>{
 await p.settle();
 const E=p.E;
 for(const testing of [false,true]){
  E('newGame(0,1,0,1);started=true;while(openingLocked())dismissStory();sel=[];mode=null;act("menu:build")');
  E('S.test='+testing+';ui(true)');
  const before=E('JSON.stringify([S.t,S.n.map(n=>n.res),S.u.length,S.b.length])');
  const ids=Array.from(E('buildTabs().map(([i])=>i)'));
  assert(ids.length>=3);
  for(const id of ids){
   E('act("btab:'+id+'")');
   const head=p.q('#head').innerHTML;
   assert(head.includes('<div class=n data-a=unfold><strong>Build</strong><span><button class="btab'),'Rendered tabs match the styled CSS selector');
   const label=E('BTABS['+id+'][0]');
   assert(head.includes('class="btab on" data-a="btab:'+id+'">'+label+'</button>'),'Selected category is highlighted');
   assert.equal((head.match(/class="btab on"/g)||[]).length,1);
   assert.equal((head.match(/<button class="btab/g)||[]).length,ids.length);
   const buildings=Array.from(E('buildTabs().find(([i])=>i==='+id+')[1]'));
   for(const k of buildings)assert(p.q('#acts').innerHTML.includes(E('B['+JSON.stringify(k)+'][0]')),'Category displays '+k);
   assert.equal(E('JSON.stringify([S.t,S.n.map(n=>n.res),S.u.length,S.b.length])'),before,'Category switching does not change the game');
  }
 }
 console.log('Portrait phone Build categories have 44px targets; campaign and testing-ground categories switch without changing the game.');
 process.exit(0);
})().catch(e=>{console.error(e);process.exit(1)});
