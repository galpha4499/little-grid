// Declaration geometry + real controller model. Not actual browser layout.
const fs=require('node:fs'),assert=require('node:assert/strict'),path=require('node:path');
const css=fs.readFileSync('bharat/index.html','utf8').match(/<style>([\s\S]*?)<\/style>/)[1];
const mark='/* BHARAT_NARROW_FINE_TOPBAR_V1 */',end='/* END BHARAT_NARROW_FINE_TOPBAR_V1 */';
assert.equal(css.split(mark).length,2);assert.equal(css.split(end).length,2);
const block=css.slice(css.indexOf(mark),css.indexOf(end)+end.length);
const re=/@media\s*([^{}]+)\{([\s\S]*?\n)\}/g,media=[...block.matchAll(re)];
assert.deepEqual(media.map(m=>m[1].trim()),[420,360,330].map(w=>'(max-width:'+w+'px) and (orientation:portrait) and (pointer:fine)'));
assert.equal(block.replace(re,'').replace(/\/\*[\s\S]*?\*\//g,'').trim(),'');
assert(block.includes('flex-direction:column'));
assert(block.includes('width:40px;min-width:40px;flex:none;height:36px'));
assert(block.includes('width:46px;min-width:46px'));
assert.equal((block.match(/#res\{flex:1 0 100%\}/g)||[]).length,2);
assert.equal((block.match(/--hud-msg-top:98px/g)||[]).length,2);
// Crucial: touch selectors and desktop declarations stay unchanged.
assert(css.includes('(max-width:410px) and (orientation:portrait) and (pointer:coarse)'));
assert(css.includes('min-width:44px;min-height:44px;height:44px'));
assert(css.includes('#top{padding:3px 4px 3px 8px;border-radius:14px;max-width:500px;gap:6px}'));
assert(fs.readFileSync('bharat/dev/patch.py','utf8').includes("run_path('bharat/dev/narrow_fine_topbar.py')['apply_narrow_fine_topbar']"));
// Each stock label is now stacked. Declared cell width should fit a 5-character
// label at 12.5px with tabular numbers, plus 4px horizontal padding.
for(const w of [320,350,375,390,412])for(const opening of [false,true])for(const auto of [false,true]){
 const row=Math.min(w-12,500)-10,wrap=!opening&&(w<=330||auto&&w<=360),stat=opening?0:80+(auto?46:0)+2,res=row-(wrap||opening?0:stat+4);
 assert(res/5>=39,{w,opening,auto,res,wrap});
 assert((wrap?98:48)>=(wrap?36+38+4:38)+8,{w,opening,auto});
 console.log(w+' '+(opening?'opening':auto?'auto':'normal')+': '+(wrap?'two rows':'one row')+', '+(res/5).toFixed(1)+'px/stock (declared)');
}
const root=path.resolve(__dirname,'../..');
(async()=>{
 for(const w of [320,350,375,390,412]){
  const p=require('./page_stub.cjs')(root,{w,h:844,touch:false,dpr:1});await p.settle();const E=p.E;
  E('act("begin");act("historycontinue")');assert(E('openingLocked()'));
  const stock=p.q('#res'),stat=p.q('#stat');
  assert.equal((stock.innerHTML.match(/data-a="res:/g)||[]).length,5);assert(stat.hidden);
  for(let i=0;i<3;i++)E('act("storynext")');
  assert(!stat.hidden);
  E('N(0).autoLv=3;Object.assign(N(0).res,{food:999,metal:9900,timber:12000,wealth:999000,oil:125000});ui(true)');
  for(const v of ['999','9.9k','12k','999k','125k'])assert(stock.innerHTML.includes('>'+v+'</span>'));
  for(const v of ['data-a=pause','data-a=menu','data-a=autolv class=auto'])assert(stat.innerHTML.includes(v));
  E('act("pause");ui(true)');assert(E('paused'));
  E('act("pause");ui(true)');assert(!E('paused'));
  E('act("menu")');assert(p.q('#dlg').open&&p.q('#dlg').dataset.k==='menu');
 }
 console.log('Five fine-pointer controller widths PASS; actual CSS boxes require browser validation.');
})().catch(e=>{console.error(e);process.exit(1)});
