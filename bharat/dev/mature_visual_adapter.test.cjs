// Pure rendering regression, including visibility, scale, default-off and simulation RNG independence.
const assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs'),path=require('node:path'),{execFileSync}=require('node:child_process');
const root=path.resolve(__dirname,'..'),src=fs.readFileSync(path.join(__dirname,'mature-visual-adapter.js'),'utf8');
let count=0,depth=0,marks=[],dust=[],scans=0;
const g={save(){depth++},restore(){depth--},beginPath(){},ellipse(a,b,w,h,rot){marks.push({a,b,w,h,rot})},fill(){count++},createRadialGradient(a,b){dust.push([a,b]);return{addColorStop(){}}}};
const U={para:[,,,,,,,,,'inf'],uspear:[,,,,,,,,,'foot'],uhorse:[,,,,,,,,,'horse'],eleph:[,,,,,,,,,'eleph'],surya:[,,,,,,,,,'vip'],citizen:[,,,,,,,,,'civ'],scout:[,,,,,,,,,'light']};
const S={sc:{map:2},test:false,reveal:false,t:10,u:[]};
const graves=[
 {k:'uspear',s:1,x:20,y:20,t:2},
 {k:'para',s:0,x:30,y:30,t:9},
 {k:'uspear',s:1,x:90,y:20,t:9}, // hidden
 {k:'uspear',s:1,x:40,y:40,t:1,boat:true},
 {k:'surya',s:0,x:50,y:50,t:9},
 {k:'citizen',s:0,x:55,y:55,t:9}
];
S.u=[{k:'para',s:0,i:1,x:25,y:28,hit:9.8,hp:20},{k:'uspear',s:1,i:2,x:98,y:28,hit:9.8,hp:20},{k:'citizen',s:0,i:3,x:44,y:28,hit:9.8,hp:20}];
const MathSafe=Object.create(Math);MathSafe.random=()=>{throw Error('Game RNG called from mature rendering')};
const vis=Array.from({length:120},(_,i)=>i<80?1:0);
const ctx={window:{},S,graves,U,VIPS:['surya','parimal'],cls:k=>U[k][9],armed:k=>!['citizen','surya'].includes(k),civ:k=>['citizen','surya'].includes(k),naval:()=>false,flies:()=>false,at:()=>0,onscreen:()=>true,vis,tcell:a=>Math.floor(a),maxHp:()=>100,TAU:Math.PI*2,Math:MathSafe,g};
vm.createContext(ctx);vm.runInContext(src,ctx);
const before=JSON.stringify({S,graves});vm.runInContext('drawMatureAftermath(g)',ctx);assert.equal(count,0);assert.equal(depth,0);assert.equal(JSON.stringify({S,graves}),before);
ctx.window.MATURE=true;vm.runInContext('drawMatureAftermath(g)',ctx);assert.ok(count>0);assert.ok(dust.length>0);assert.equal(depth,0);assert.equal(JSON.stringify({S,graves}),before);
assert.ok(marks.every(q=>q.a<80&&q.w<15&&q.h<10),'No unseen effects or oversized ground marks');
const once=JSON.stringify(marks);marks=[];vm.runInContext('drawMatureAftermath(g)',ctx);assert.equal(JSON.stringify(marks),once,'repeatable independent RNG');
ctx.window.MATURE=false;count=0;vm.runInContext('drawMatureAftermath(g)',ctx);assert.equal(count,0);
ctx.window.MATURE=true;ctx.S.test=true;vm.runInContext('drawMatureAftermath(g)',ctx);assert.equal(count,0);
ctx.S.test=false;
// Compile full in-memory game with layer; idempotence and no write.
const original=fs.readFileSync(path.join(root,'index.html'),'utf8');
const patched=execFileSync('python3',['-c',`import sys;sys.dont_write_bytecode=True;from pathlib import Path
sys.path.insert(0,'dev');from mature_visual_adapter import apply_mature_visual_adapter
s=Path('index.html').read_text();q=apply_mature_visual_adapter(s);assert apply_mature_visual_adapter(q)==q;print(q,end='')`],{cwd:root,maxBuffer:30*1024*1024}).toString();
assert.match(patched,/drawMatureAftermath\(x\);\n for\(let g of graves\)/);
for(const script of patched.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))new vm.Script(script[1]);
assert.equal(fs.readFileSync(path.join(root,'index.html'),'utf8'),original);
console.log('PASS: default off, actual grave/hit data, visible-only, bounded scale, deterministic RNG, no mutation, test mode off, in-memory game syntax.');
