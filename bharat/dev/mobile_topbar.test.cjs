// Portrait touch phone top bar: CSS targets and actual controls on both maps.
const fs=require('node:fs'),assert=require('node:assert/strict'),path=require('node:path');
const {execFileSync}=require('node:child_process');
const root=path.resolve(__dirname,'../..');
const file=process.argv[2]||path.join(root,'bharat/index.html');
const h=fs.readFileSync(file,'utf8');
const css=h.match(/<style>([\s\S]*?)<\/style>/)[1];
const marker='/* BHARAT_MOBILE_TOPBAR_V1',end='/* END BHARAT_MOBILE_TOPBAR_V1 */';
assert.equal(css.split(marker).length,2,'One mobile top-bar style block');
assert.equal(css.split(end).length,2,'One end marker for the mobile top bar');
const block=css.slice(css.indexOf(marker),css.indexOf(end)+end.length);
const mediaRe=/@media\s*([^{}]+)\{([\s\S]*?\n)\}/g;
const media=[...block.matchAll(mediaRe)];
assert.deepEqual(media.map(m=>m[1].trim()),[
 '(max-width:600px) and (orientation:portrait) and (pointer:coarse)',
 '(max-width:349px) and (orientation:portrait) and (pointer:coarse)'
],'Only portrait touch phones change; laptop and landscape retain their layout');
assert.equal(block.replace(mediaRe,'').replace(/\/\*[\s\S]*?\*\//g,'').trim(),'','New styles are confined to portrait touch phone media queries');
function rules(text){
 const out=new Map();
 for(const m of text.matchAll(/([^{}]+)\{([^{}]*)\}/g)){
  const d=Object.fromEntries(m[2].split(';').filter(Boolean).map(p=>{const i=p.indexOf(':');return [p.slice(0,i).trim(),p.slice(i+1).trim()]}));
  out.set(m[1].trim(),d);
 }
 return out;
}
const phone=rules(media[0][2]),narrow=rules(media[1][2]);
for(const selector of ['#top #res button','#top #stat button:is(*)']){
 const d=phone.get(selector);
 assert(d,'Style matches '+selector);
 for(const key of ['min-width','min-height','height'])assert(parseFloat(d[key])>=44,selector+' '+key+' needs at least 44px');
 assert.equal(d['box-sizing'],'border-box');
 assert.equal(d['touch-action'],'manipulation');
}
assert(parseFloat(phone.get('#top #stat button:is(*)').width)>=44);
for(const d of narrow.values())for(const key of ['min-width','min-height','height','width']){
 if(d[key]&&/^\d+(\.\d+)?px$/.test(d[key]))assert(parseFloat(d[key])>=44,'Narrow phones retain full-size targets');
}
const below=parseFloat(phone.get(':root')['--hud-msg-top']);
const before=css.slice(0,css.indexOf(marker));
assert(before.includes('#mini,#msg{top:calc(var(--t) + var(--hud-msg-top))}'));
assert(below>=parseFloat(before.match(/--hud-msg-top:(\d+)px/)[1])+8,'Minimap and messages move below the taller top bar');
assert.equal(narrow.get('#top')['flex-wrap'],'wrap','Very narrow phones wrap instead of overflowing');
assert.equal(narrow.get('#top #res').flex,'1 0 100%');
assert(parseFloat(narrow.get(':root')['--hud-msg-top'])>below+44,'Wrapped top bar leaves room for the minimap and messages');
assert.equal(parseFloat(narrow.get(':root:has(#top.opening-stock)')['--hud-msg-top']),below);
assert(before.includes('#res button{height:36px;'),'Original desktop resource styling retained');
assert(before.includes('#stat button,#stat button:is(*){width:40px;height:36px;'),'Original desktop Pause and Menu styling retained');
const patch=fs.readFileSync(path.join(root,'bharat/dev/patch.py'),'utf8');
assert(patch.includes("run_path('bharat/dev/mobile_topbar.py')['apply_mobile_topbar']"),'Regeneration includes mobile top bar');
assert(h.includes('<header id=top class=wood><div id=res>'),'Top bar contains the resource controls');
assert(h.includes('<div id=stat></div></header>'),'Top bar contains the Pause and Menu controls');
const python=[
 'import sys',
 'from runpy import run_path',
 "f=run_path(sys.argv[1])['apply_mobile_topbar']",
 's=open(sys.argv[2]).read()',
 'end=sys.argv[3]+chr(10)',
 'assert f(s)==s',
 "a=s.index('/* BHARAT_MOBILE_TOPBAR_V1')",
 'b=s.index(end)+len(end)',
 'assert f(s[:a]+s[b:])==s'
].join('\n');
execFileSync('python3',['-c',python,path.join(__dirname,'mobile_topbar.py'),file,end],{cwd:root});

const p=require('./page_stub.cjs')(root,{w:390,h:844,touch:true});
(async()=>{
 await p.settle();
 const E=p.E;
 for(const map of [1,2]){
  const reset=()=>E('dlg.open&&dlg.close();newGame(0,1,0,'+map+','+(map===2)+');started=true;paused=true;while(openingLocked())dismissStory();S.dialogue=[];choose([]);ui(true)');
  reset();
  const resources=p.q('#res').innerHTML,stat=p.q('#stat').innerHTML;
  assert(resources.includes('data-a="res:food"'),'Map '+map+' renders resource buttons');
  assert(stat.includes('data-a=pause aria-label="Resume"'));
  assert(stat.includes('data-a=menu aria-label="Menu"'));
  const state=E('JSON.stringify(S.n.map(n=>n.res))');
  E('act("pause")');
  assert.equal(E('paused'),false);
  assert(p.q('#stat').innerHTML.includes('data-a=pause aria-label="Pause"'));
  E('act("pause")');
  assert.equal(E('paused'),true);
  E('act("menu")');
  assert.equal(E('dlg.open'),true,'Menu opens on map '+map);
  E('dlg.close()');
  assert.equal(E('JSON.stringify(S.n.map(n=>n.res))'),state,'Top-bar controls preserve resources');
 }
 console.log('Portrait touch phone top-bar controls have 44px targets; Pause, Resume and Menu work on both maps. Laptop styling retained.');
 process.exit(0);
})().catch(e=>{console.error(e);process.exit(1)});
