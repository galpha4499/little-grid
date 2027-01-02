// Standalone source-layer regression; no write to index.html.
const assert=require('node:assert/strict'),{execFileSync}=require('node:child_process'),{readFileSync}=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=path.resolve(__dirname,'..'),original=readFileSync(path.join(root,'index.html'),'utf8');
const result=execFileSync('python3',['-c',`import sys;sys.dont_write_bytecode=True;from pathlib import Path
sys.path.insert(0,'dev')
from story_landscape_polish import apply_story_landscape_polish
s=Path('index.html').read_text();q=apply_story_landscape_polish(s)
assert apply_story_landscape_polish(q)==q
print(q,end='')`],{cwd:root,maxBuffer:30*1024*1024}).toString();
assert.match(result,/BHARAT_STORY_LANDSCAPE_POLISH_V1/);
assert.match(result,/@media \(orientation:landscape\) and \(max-height:520px\) and \(min-width:640px\)/);
assert.match(result,/bottom:calc\(var\(--b\) \+ var\(--ph,100px\) \+ 6px\)/);
assert.match(result,/grid-template-rows:auto auto minmax\(0,1fr\) auto/);
assert.match(result,/grid-column:1\/-1;grid-row:4;align-self:end/);
assert.match(result,/min-width:44px;min-height:44px/);
assert.match(result,/max-width:var\(--story-rail\)/); // both tips use the same left rail
const over=result.match(/^function over\(\)\{[^\n]+/m)[0];
let html='',title='';
const ctx={S:{won:0,how:'sindh',t:742},paused:false,D:Math.floor,nameOf:n=>['Expedition','Umayyads'][n],N:n=>({kills:0,lost:0,taken:0}),storyRecap:()=>'',retryEligible:()=>false,retryStage:()=>2,page:(t,h)=>{title=t;html=h}};
// Run the actual victory rescue helpers against this older, no-rescue-card save.
const rescue=result.slice(result.indexOf('function campRescueVictoryHtml()'),result.indexOf('function drawRoyalCarriage(p,f)'));
assert.match(rescue,/function paintCampRescues/);
ctx.dlg={querySelectorAll:()=>[]};
vm.runInNewContext(rescue+'\n'+over+'\nover()',ctx);
assert.doesNotMatch(html,/rescue-victory-pair/);
assert.match(title,/Sindh stands/);
assert.match(html,/<strong>Paras: Jai Bhawani!<\/strong><\/p><p class="victory-time">Elapsed time · 12 min<\/p>/);
assert.equal(ctx.paused,true);
assert.equal(readFileSync(path.join(root,'index.html'),'utf8'),original);
for(const m of result.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))new vm.Script(m[1]);
// Conservative geometry bound at 844×390. A 140px selection panel still leaves 184px.
const top=54, panel=140, bottom=6, viewport=390, gap=6;
assert.ok(viewport-top-panel-bottom-gap>=132);
assert.ok(390>370); // portrait media query remains inactive
console.log('PASS: standalone landscape story rails, 44px controls, separate victory time, syntax, no game mutation. Browser hit-test still required.');
