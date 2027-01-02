// CSS declaration and real full-page controller regressions. This is NOT a
// Chromium layout test; run mobile_topbar_browser_audit.cjs for actual boxes.
const fs=require('node:fs'),assert=require('node:assert/strict'),path=require('node:path');
const h=fs.readFileSync('bharat/index.html','utf8'),css=h.match(/<style>([\s\S]*?)<\/style>/)[1];
const mark='/* BHARAT_MOBILE_TOPBAR_FIT_V1',end='/* END BHARAT_MOBILE_TOPBAR_FIT_V1 */';
assert.equal(css.split(mark).length,2);
const block=css.slice(css.indexOf(mark),css.indexOf(end)+end.length);
const mediaRe=/@media\s*([^{}]+)\{([\s\S]*?\n)\}/g,media=[...block.matchAll(mediaRe)];
assert.deepEqual(media.map(m=>m[1].trim()),[...[600,450,410,340].map(w=>'(max-width:'+w+'px) and (orientation:portrait) and (pointer:coarse)'),'(max-width:480px) and (pointer:fine)']);
assert.equal(block.replace(mediaRe,'').replace(/\/\*[\s\S]*?\*\//g,'').trim(),'');
function rules(s){const r=new Map();for(const m of s.replace(/\/\*[\s\S]*?\*\//g,'').matchAll(/([^{}]+)\{([^{}]+)\}/g)){const d=Object.fromEntries(m[2].split(';').filter(Boolean).map(p=>{const i=p.indexOf(':');return[p.slice(0,i).trim(),p.slice(i+1).trim()]}));r.set(m[1].trim(),d)}return r}
const [portrait,stack,auto,narrow]=media.map(m=>rules(m[2]));
const rb=portrait.get('#top #res button'),sb=portrait.get('#top #stat button:is(*)'),top=portrait.get('#top');
for(const b of [rb,sb])for(const k of ['min-width','min-height','height'])assert.equal(parseFloat(b[k]),44);
assert.equal(parseFloat(sb.width),44);
assert.equal(sb.flex,'none');
assert.equal(stack.get('#top #res button')['flex-direction'],'column');
assert.equal(parseFloat(stack.get('#top #res button span')['font-size']),13);
assert.equal(stack.get('#top #res button')['align-items'],'center');
assert.equal(auto.get('#top:not(.opening-stock):has(#stat .auto) #res').flex,'1 0 100%');
assert.equal(narrow.get('#top:not(.opening-stock) #res').flex,'1 0 100%');
const hud=parseFloat(portrait.get(':root')['--hud-msg-top']);
const wrapHud=parseFloat(auto.get(':root:has(#top:not(.opening-stock) #stat .auto)')['--hud-msg-top']);
assert.equal(wrapHud,parseFloat(narrow.get(':root:has(#top:not(.opening-stock))')['--hud-msg-top']));
assert.equal(top.padding,'3px 4px');
assert.equal(top.gap,'4px');
assert(css.includes('#mini,#msg{top:calc(var(--t) + var(--hud-msg-top))}'));
assert(css.includes('--l:max(6px,env(safe-area-inset-left));--r:max(6px,env(safe-area-inset-right))'));
assert(css.includes('#stat{gap:0;background:#ffffff0d;border:1px solid var(--hair)'));
assert(css.includes('#top{padding:3px 4px 3px 8px;border-radius:14px;max-width:500px;gap:6px}'));
assert(css.includes('.wood{background:var(--glass);border:1px solid var(--glassline)'));
assert(fs.readFileSync('bharat/dev/patch.py','utf8').includes("run_path('bharat/dev/mobile_topbar_fit.py')['apply_mobile_topbar_fit']"));
// Check the declared flex geometry under portrait's ordinary 6px safe rails.
// Distinct from browser measurement: no actual DOM/CSS computation here.
for(const width of [320,340,341,350,375,390,410,411,450,451,600])for(const [opening,on] of [[true,false],[true,true],[false,false],[false,true]]){
 const inner=Math.min(width-12,500)-10,wrap=!opening&&(width<=340||on&&width<=410),statWidth=opening?0:44*(on?3:2)+2;
 const resourceWidth=wrap||opening?inner:inner-statWidth-4;
 assert(resourceWidth/5>=44,JSON.stringify({width,opening,on,resourceWidth}));
 if(!opening)assert(statWidth<=inner);
 const height=(wrap?44+4+46:opening?44:46)+8;
 assert((wrap?wrapHud:hud)>=height+8,{width,opening,on,height});
}
const root=path.resolve(__dirname,'../..');
(async()=>{
 for(const [w,h] of [[350,780],[375,812],[390,844],[1366,768]]){
  const p=require('./page_stub.cjs')(root,{w,h,touch:w<600,dpr:1});
  await p.settle();const E=p.E;
  E('act("begin")');
  assert(E('openingLocked()'));
  const res=p.q('#res'),stat=p.q('#stat');
  assert.equal((res.innerHTML.match(/data-a="res:/g)||[]).length,5);
  assert.equal((res.innerHTML.match(/ disabled/g)||[]).length,5);
  assert(stat.hidden&&p.q('#top').classList.contains('opening-stock'));
  for(let i=0;i<3;i++)E('act("storynext")');
  assert(!stat.hidden&&!p.q('#top').classList.contains('opening-stock'));
  assert(!res.innerHTML.includes(' disabled'));
  assert(stat.innerHTML.includes('data-a=pause')&&stat.innerHTML.includes('data-a=menu')&&!stat.innerHTML.includes('data-a=autolv'));
  E('act("pause");ui(true)');assert(E('paused'));assert(stat.innerHTML.includes('aria-label="Resume"'));
  E('act("menu");act("autolv");ui(true)');assert(E('N(0).autoLv')>0);assert(stat.innerHTML.includes('data-a=autolv class=auto'));
  E('act("resume");act("pause");ui(true)');assert(E('paused'));
  E('Object.assign(N(0).res,{food:999,metal:9900,timber:12000,wealth:999000,oil:125000});ui(true)');
  for(const val of ['999','9.9k','12k','999k','125k'])assert(res.innerHTML.includes('>'+val+'</span>'),val);
  const raw=E('JSON.stringify(N(0).res)');
  E('act("res:oil")');assert(/^Oil(?: \+|\/30s now:)/.test(p.q('#toast').textContent));assert.equal(E('JSON.stringify(N(0).res)'),raw);
  for(let i=0;i<10&&E('N(0).autoLv');i++)E('act("autolv");ui(true)');
  assert(!E('N(0).autoLv'));assert(!stat.innerHTML.includes('data-a=autolv'));assert.equal((res.innerHTML.match(/data-a="res:/g)||[]).length,5);
  E('act("pause");ui(true)');assert(!E('paused'));
  E('act("menu")');assert(p.q('#dlg').open&&p.q('#dlg').dataset.k==='menu');
  console.log(w+'x'+h+': actual title/start, five stocks, opening lock, pause/resume, resource tap + Auto control presence/removal PASS');
 }
 console.log('Declared portrait 44px geometry and known overflow breakpoints checked; actual browser boxes require separate Chromium audit.');
})().catch(e=>{console.error(e);process.exit(1)});
