const assert=require('node:assert/strict'),{execFileSync}=require('node:child_process'),{readFileSync}=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=path.resolve(__dirname,'..'),original=readFileSync(path.join(root,'index.html'),'utf8');
const result=execFileSync('python3',['-c',`import sys;sys.dont_write_bytecode=True;from pathlib import Path
sys.path.insert(0,'dev');from compact_infrastructure import apply_compact_infrastructure
s=Path('index.html').read_text();q=apply_compact_infrastructure(s);assert apply_compact_infrastructure(q)==q;print(q,end='')`],{cwd:root,maxBuffer:30*1024*1024}).toString();
assert.match(result,/BHARAT_COMPACT_INFRASTRUCTURE_V1/);
assert.match(result,/if\(compactInfraScenario\(k,s\)\)return compactInfraFrame\(g,k,a,b,f\)/);
assert.match(result,/if\(compactInfraScenario\(b.k,b.s\)\)return drawCompactInfrastructure\(b\)/);
assert.match(result,/else if\(compactInfraScenario\(k,s\)\)compactInfraIcon\(g,k\)/);
assert.match(result,/coal pit beside a mountain/i);
assert.match(result,/generator. Burns coal and makes 40 MW/);
assert.match(result,/\['mine','coal'\].includes\(a.k\)&&!b.sea\)\{villageLane\(l.path\);continue\}/);
for(const m of result.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))new vm.Script(m[1]);
const block=result.slice(result.indexOf('const COMPACT_INFRA='),result.indexOf('function house(k,s,a,b',result.indexOf('const COMPACT_INFRA=')));
const ctx={S:{sc:{},test:false,prac:false},B:{coal:['Coal mine'],power:['Power station'],well:['Oil well']},Object,artReady:{then:()=>{}},min:Math.min};
vm.createContext(ctx);vm.runInContext(block,ctx);
assert.equal(vm.runInContext("compactInfraScenario('coal',0)",ctx),true);
assert.equal(vm.runInContext("compactInfraScenario('power',0)",ctx),true);
assert.equal(vm.runInContext("compactInfraScenario('well',0)",ctx),false);
assert.equal(vm.runInContext("compactInfraScenario('power',1)",ctx),false);
assert.equal(vm.runInContext("compactInfraLabel('power')",ctx),'Field generator');
ctx.S.prac=true;assert.equal(vm.runInContext("compactInfraScenario('coal',0)",ctx),true); // checkpoint/practice visuals remain compact
ctx.S.test=true;assert.equal(vm.runInContext("compactInfraLabel('power')",ctx),'Power station');
assert.equal(vm.runInContext("compactInfraScenario('coal',0)",ctx),false);
ctx.S.test=false;ctx.S.sc=null;assert.equal(vm.runInContext("compactInfraScenario('power',0)",ctx),false);
assert.match(result,/q.i\?q.crop:q.fallbackCrop/);
assert.match(result,/return decal\('compact-infra-fallback-'\+k,94,82/);
// Exact legacy coal and power specs, energy/fuel calculations, and link types are preserved.
for(const re of [/coal:\['Coal mine',[^\n]+/,/power:\['Power station',[^\n]+/,/const BELTMAX=430,BY=\{[^\n]+/,/if\(b.k==='power'&&b.fuel>0&&\!\(b.off>0\)\)g.gen\+=MW[^\n]+/,/for\(let g of grids\)if\(g.gen\)for\(let b of g.n\)if\(b.k==='power'[^\n]+/]){
 const q=original.match(re)?.[0];assert.ok(q,re);assert.ok(result.includes(q),q);
}
assert.equal(readFileSync(path.join(root,'index.html'),'utf8'),original);
console.log('PASS compact coal/generator render, ghost/icon scope, original power fuel/link rules and no game mutation.');
