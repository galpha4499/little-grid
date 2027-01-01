const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict');
// Run from repository root with a tested historical v42 HTML export as input.
// Generates its own scripted synthetic saves via actual orders/ticks. It never reads user saves.
if(!process.argv[2]){console.error('Usage: node bharat/dev/v42_migration_audit.cjs PATH_TO_V42_HTML [CURRENT_HTML]');process.exit(2)}
const oldHtml=fs.readFileSync(process.argv[2],'utf8'),newHtml=fs.readFileSync(process.argv[3]||'bharat/index.html','utf8');
const engine=h=>h.split('<script id=engine>')[1].split('</script>')[0],old=engine(oldHtml),now=engine(newHtml);
const ctx=(code,seed=1337)=>{let s0=seed;const M=Object.create(Math);for(const k of Object.getOwnPropertyNames(Math))M[k]=Math[k];M.random=()=>{s0=(s0+0x6D2B79F5)|0;let t=Math.imul(s0^s0>>>15,1|s0);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};let q={Math:M,console,toast(){}};vm.createContext(q);new vm.Script(code).runInContext(q);return {q,E:s=>vm.runInContext(s,q)}};
let a=ctx(old);a.E(`
globalThis.snapshots={};
const record=k=>snapshots[k]=pack(),read=()=>{while(S.dialogue?.length)dismissStory()},army=()=>S.u.filter(u=>u.s===0&&u.hp>0&&armed(u.k)&&u.k!=='citizen'&&!royalUnit(u)),move=(p,mode='attack')=>send(army(),p.x,p.y+38,mode);
newGame(0,1,0,1);dismissStory();record('opening');read();let last=-999,phase=-1;
for(let i=0;i<6000&&!S.sc.complete&&S.won==null;i++){
 let X=S.sc,V=arrivalVillages(),p=!X.secured[0]?0:X.resourceTime?2:1;
 if(p!==phase){phase=p;last=-999;if(p===1)record('commissioned');if(p===2)record('reward');}
 if(S.t-last>=8){move(V[p===2?1:0]);last=S.t}
 read();tick(.1);
}
if(S.sc.complete)record('checkpoint');
newGame(0,1,0,2,true);record('map2_start');read();last=-999;phase=-1;
for(let i=0;i<2600&&!snapshots.pursuit&&S.won==null;i++){let X=S.sc,h=royalHome(),k=king(),L=S.u.filter(u=>VIPS.includes(u.k)),p=!X.dahirMet?0:!X.dahirSafe?1:!X.met?2:3;
 if(p!==phase){phase=p;last=-999;if(p===2)record('king_safe')}
 if(X.pursuit){record('pursuit');break}
 if(S.t-last>=8){move(p===0?k:p===1?h:p===2?L[0]:h,p===1||p===3?'move':'attack');last=S.t}
 read();tick(.1)
}
console.log('old actual snapshots',Object.fromEntries(Object.entries(snapshots).map(([k,v])=>[k,{t:JSON.parse(v).t,bytes:v.length}])));
`);
let fixtures=a.q.snapshots;assert.equal(Object.keys(fixtures).length,7,'old actual progression did not produce seven fixtures');
let b=ctx(now);b.q.fixtures=fixtures;
b.E(`
const ck=(v,m)=>{if(!v)throw Error(m)},read=()=>{while(S.dialogue?.length)dismissStory()};
for(const [k,v] of Object.entries(fixtures)){
 const q=JSON.parse(v);ck(unpack(v),'v42 save refused '+k);
 ck(S.t===q.t&&S.diff===q.diff&&S.u.length===q.u.length&&S.b.length===q.b.length,'v42 world identity changed '+k);
 ck(S.sc.map===q.sc.map,'stage changed '+k);ck(S.u.every(u=>Number.isFinite(u.x)&&Number.isFinite(u.y)&&Number.isFinite(u.hp)),'bad coords '+k);
 ck(unpack(pack()),'v44 roundtrip failed '+k);console.log('v42→candidate '+k,'t='+S.t,'units='+S.u.length,'buildings='+S.b.length);
}
ck(unpack(fixtures.opening)&&S.sc.opening===2&&S.t===0,'old opening 2 cards not restored');
read();ck(!openingLocked(),'old gate stuck');
ck(unpack(fixtures.commissioned)&&!arrivalWorksPending()&&S.sc.worksStarted,'old commissioned works reopened pledge gate');
let ids=S.b.filter(b=>['well','mine','barracks'].includes(b.k)).map(b=>b.i).join();read();arrivalStartWorks();ck(ids===S.b.filter(b=>['well','mine','barracks'].includes(b.k)).map(b=>b.i).join(),'duplicate commissioned works');
ck(unpack(fixtures.reward)&&S.sc.resourceTime,'old reward timer changed');let count=S.u.filter(u=>u.k==='heli').length;host();ck(S.u.filter(u=>u.k==='heli').length===count,'old reward duplicated');
ck(unpack(fixtures.checkpoint)&&S.sc.complete&&!arrivalWorksPending(),'old complete checkpoint reopened');
ck(unpack(fixtures.pursuit)&&S.sc.pursuit&&!S.sc.escortPara,'old pursuit fixture');
let L=S.u.filter(u=>VIPS.includes(u.k));followRoyalPair(S.sc,L);ck(S.sc.escortPara&&byId.get(S.sc.escortPara)?.hp>0,'old escort not recovered');
let before=S.sc.pursuitIds.join();rescuePursuit(S.sc,L);ck(S.sc.pursuitIds.join()===before,'old pursuit duplicated');
console.log('All 7 genuine v42 snapshots loaded and roundtripped; pending opening, previous commissioning, one-shot reward, checkpoint and pursuit migrations PASS');
`);
