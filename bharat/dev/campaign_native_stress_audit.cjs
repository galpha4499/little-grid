// Optional repeatable native software-Canvas/DOM stress gate. Not Chromium or
// a physical-device frame-rate claim. Run the exact same machine/browser-size
// samples on a verified baseline and candidate to flag *large* regressions.
// Set BHARAT_STRICT_NATIVE=1 only for matched idle-host runs; structural
// cache/save/raster failures always fail. Host load can dominate p95/max.
// node bharat/dev/campaign_native_stress_audit.cjs bharat/index.html bharat report.json [baseline-report.json]
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),crypto=require('node:crypto'),{spawnSync}=require('node:child_process');
const [file,root,out,base]=process.argv.slice(2);
if(!file||!root||!out)throw Error('usage: <html> <asset root> <report.json> [baseline-report.json]');
const h=fs.readFileSync(file,'utf8'),sha=crypto.createHash('sha256').update(h).digest('hex');
const cases=[[350,812,3],[375,812,3],[390,844,3],[1366,768,2]];
if(process.env.BHARAT_STRESS_CASE===undefined){
 const reports=cases.map(([w,h,dpr],i)=>{
  const tmp=out+'.'+i+'.tmp';
  const r=spawnSync(process.execPath,[__filename,file,root,tmp],{stdio:'inherit',env:{...process.env,BHARAT_STRESS_CASE:String(i)}});
  assert.equal(r.status,0,'Native case failed: '+w+'×'+h);
  const v=JSON.parse(fs.readFileSync(tmp,'utf8'));fs.unlinkSync(tmp);return v
 });
 const report={sha,host:{node:process.version,arch:process.arch,canvas:require('@napi-rs/canvas/package.json').version,kind:'native software Canvas with DOM/model, not browser'},cases:reports};
 // Timings depend on host scheduling. Fail only on a broad, repeated and material
 // median regression, never one p95/max spike. Keep all raw case summaries.
 if(base){
  const baseline=JSON.parse(fs.readFileSync(base,'utf8'));assert.deepEqual(baseline.host,report.host,'Compare on same runtime');
  const regressions=[];
  for(const c of reports){
   const b=baseline.cases.find(x=>x.view===c.view);assert(b,'Missing paired baseline viewport '+c.view);
   assert.equal(c.inputDpr,b.inputDpr);
   for(const name of ['map1','map2','villagePan','royalPan','stressWarm','stressRotate']){
    const x=c.metrics[name],y=b.metrics[name];
    if(!x||!y)throw Error('Missing paired stage '+name);
    if(x.p50>y.p50*1.65&&x.p50-y.p50>18)regressions.push({view:c.view,stage:name,old:y.p50,new:x.p50,ratio:+(x.p50/y.p50).toFixed(2)})
   }
  }
  report.baselineSha=baseline.sha;report.materialMedianRegressions=regressions;
 }
 fs.writeFileSync(out,JSON.stringify(report,null,2)+'\n');
 if(report.materialMedianRegressions){
  console.log('Material median regressions (>65% AND >18ms)',report.materialMedianRegressions);
  // Report all isolated changes; gate broad coherent slowdown in >=2 viewports.
  const byStage={};for(const r of report.materialMedianRegressions)(byStage[r.stage]??=new Set()).add(r.view);
  const repeated=Object.values(byStage).some(v=>v.size>=2);
  if(repeated)console.log('Repeated material slowdown: inspect evidence and repeat matched runs on idle host');
  if(process.env.BHARAT_STRICT_NATIVE==='1')assert(!repeated,'Repeated material slowdown in strict matched-host run')
 }
 console.log('Native stress report',sha,out);process.exit(0)
}
const [width,height,inputDpr]=cases[Number(process.env.BHARAT_STRESS_CASE)];
const {createCanvas,Image:NativeImage,Path2D,DOMMatrix}=require('@napi-rs/canvas');
const scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]),[e,u]=scripts;assert.equal(scripts.length,2);
function dom(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},addEventListener(){},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:'',showModal(){this.open=true},close(){this.open=false},getBoundingClientRect(){return {bottom:100,width:100,height:100}}}}
const cv=Object.assign(createCanvas(width,height),dom('cv')),mini=Object.assign(createCanvas(192,220),dom('mini'));
const elements=new Map([['#cv',cv],['#mini',mini]]);
const document={querySelector(q){if(!elements.has(q))elements.set(q,dom(q.slice(1)));return elements.get(q)},createElement(k){return k==='canvas'?createCanvas(1,1):dom(k)},body:dom('body'),hidden:false,title:'',addEventListener(){}};
const missing=[],imageSizes=new Map();class Image extends NativeImage{
 set src(s){if(typeof s!=='string'){missing.push(String(s));throw Error('bad image '+s)}this.auditName=s.startsWith('data:')?'embedded:'+crypto.createHash('sha256').update(s).digest('hex').slice(0,12):s;if(s.startsWith('data:'))super.src=Buffer.from(s.slice(s.indexOf(',')+1),'base64');else try{super.src=fs.readFileSync(path.join(root,s))}catch(e){missing.push(s);throw e}}
 async decode(){const v=await super.decode();const name=this.auditName;if(name&&this.width&&this.height){const old=imageSizes.get(name);imageSizes.set(name,{name,width:this.width,height:this.height,decodes:(old?.decodes||0)+1})}return v}
 get src(){return super.src}get naturalWidth(){return this.width}
}
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,v)},removeItem(k){this.data.delete(k)}};
let clock=0;const args={missing,window:{},document,Image,Path2D,DOMMatrix,CanvasRenderingContext2D:Object.getPrototypeOf(cv.getContext('2d')).constructor,localStorage,
 matchMedia:()=>({matches:false}),addEventListener(){},requestAnimationFrame(){},assert,navigator:{vibrate(){}},
 innerWidth:width,innerHeight:height,devicePixelRatio:inputDpr,performance:{now:()=>clock},advance:v=>{clock+=v},
 perf:()=>global.performance.now(),rss:()=>process.memoryUsage().rss,imageMetrics:()=>{const imgs=[...imageSizes.values()].sort((a,b)=>a.name.localeCompare(b.name));return {count:imgs.length,decodedPotentialBytes:imgs.reduce((s,q)=>s+q.width*q.height*4,0),imgs}},write:r=>fs.writeFileSync(out,JSON.stringify(r))};
const code=e+'\n'+u.slice(0,u.indexOf('let resumed=false'))+`
return (async()=>{
 await artReady;for(let i=0;i<100&&(!Object.values(PAST).every(q=>q.i)||PEOPLE.slice(1,6).filter(Boolean).length<5);i++)await new Promise(r=>setTimeout(r,125));
 assert(Object.values(PAST).every(q=>q.i),'Historical atlas decode');
 const summarize=a=>{const b=a.slice().sort((x,y)=>x-y);return {n:a.length,mean:+(a.reduce((x,y)=>x+y,0)/a.length).toFixed(2),p50:+b[Math.floor(.5*b.length)].toFixed(2),p95:+b[Math.floor(.95*b.length)].toFixed(2),max:+b.at(-1).toFixed(2)}};
 const seedGame=(map,diff=1)=>{let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};newGame(0,diff,0,map,map===2);started=true;paused=false;mode=null;sel=[];while(openingLocked())dismissStory();layout();slotSeen=localStorage.getItem(slotKey());save()};
 const cache=()=>({dressedCells:typeof paraDressCells==='undefined'?0:paraDressCells.size,dressedRows:typeof paraDressPages==='undefined'?0:paraDressPages.size,helmets:meghnadhHelmets.size,heli:heliRenderCache.size,paint:paintCache.size,houseShadows:homeShadowCache.size,houseCraft:sindhCraftCache.size,campCloth:campClothCache.size,campCourt:campCourtCache.size,fields:fields.size,scars:scars.length,motes:motes.length,treads:treads.length,trips:trips.size});
 const bounds=()=>{const c=cache();assert(c.dressedCells<=832&&c.dressedRows<=52&&c.helmets<=48&&c.heli<=13&&c.campCloth<=2&&c.campCourt<=2&&c.fields<=111&&c.scars<=110&&c.motes<=460&&c.treads<=460,'Unbounded known cache '+JSON.stringify(c));return c};
 const frame=(f=.65)=>{advance(16.667);const before=pack(),slot=localStorage.getItem(slotKey());const t0=perf();draw(f);const ms=perf()-t0;assert.equal(pack(),before,'Drawing mutated world');assert.equal(localStorage.getItem(slotKey()),slot,'Rendering rewrote actual slot');bounds();return ms};
 const metrics={},worlds=[],rssBefore=rss();
 // Real map1 and map2 starting maps. Existing units take ordinary orders. Seed
 // and camera identical; draw time excludes tick/pack to measure presentation.
 for(const map of [1,2]){
  seedGame(map,map===1?1:2);const P=S.u.filter(u=>u.s===0&&u.k==='para'),target=map===1?arrivalVillages()[0]:king();
  z=1.35;look(P[0].x,P[0].y);fog();paintFog();ui(true);
  for(let i=0;i<3;i++)frame();
  const drawTimes=[],tickTimes=[];send(P,target.x+20,target.y+40,'move');
  for(let i=0;i<18;i++){const t0=perf();tick(.1);tickTimes.push(perf()-t0);look(P[0].x,P[0].y);fog();paintFog();drawTimes.push(frame())}
  metrics['map'+map]=summarize(drawTimes);metrics['tick'+map]=summarize(tickTimes);
  // Durable saved slot is replaced only by explicit Save, then restored from
  // its exact raw bytes. ID/health and narrative arrays survive native drawing.
  save();const raw=localStorage.getItem(slotKey()),q=JSON.parse(raw);
  assert(unpack(raw));assert.deepEqual(S.u.map(u=>[u.i,u.hp]),q.u.map(u=>[u.i,u.hp]));assert.deepEqual(S.dialogue||[],q.dialogue||[]);
  const s=pack();frame();assert.equal(pack(),s);
  // Fixed visible-art observation only: actual existing buildings, not
  // changed geometry or simulated visibility. Use real map anchors.
  const wasReveal=S.reveal;S.reveal=1;
  const stops=map===1?arrivalVillages():[byId.get(S.sc.fort),...S.sc.finalBases.map(id=>byId.get(id))],pan=[];
  for(const b of stops){for(const zoom of [1.5,2.25]){z=zoom;look(b.x,b.y+20);fog();paintFog();frame();for(let j=0;j<3;j++)pan.push(frame())}}
  metrics[map===1?'villagePan':'royalPan']=summarize(pan);
  const sceneCache=bounds();
  if(wasReveal===undefined)delete S.reveal;else S.reveal=wasReveal;
  assert.equal(localStorage.getItem(slotKey()),raw,'Art observation never saves revealed scene');assert(unpack(raw));
  worlds.push({map,unitCount:S.u.length,buildingCount:S.b.length,saveChars:raw.length,cache:sceneCache});
 }
 const raster={width:cv.width,height:cv.height,pixels:cv.width*cv.height,dpr};
 assert(raster.pixels<=4206000&&dpr<=2.5,'Existing raster pixel cap was exceeded');
 // Render-only deliberately synthetic crowded formation: copy actual unit
 // silhouettes into a local scene. They never tick, earn resources, fight,
 // enter a durable save, or replace the original army.
 seedGame(2,2);const original=S.u,t0=S.t,reveal=S.reveal,actual=pack(),actualSlot=localStorage.getItem(slotKey());
 const P=original.filter(u=>u.s===0&&u.k==='para'),E=original.filter(u=>u.s===1&&['uspear','ubow','uhorse','ucamel'].includes(u.k));
 const groups=Array.from({length:48},(_,i)=>{const p=i<32?P[i%P.length]:E[(i-32)%E.length],x=390+(i%8)*22,y=1230+Math.floor(i/8)*22;return {...p,i:100000+i,leader:null,o:null,post:null,ride:undefined,fly:undefined,rope:undefined,boat:0,x,y,px:x,py:y,a:(i%16)*Math.PI/8,mv:0,show:0}});
 S.u=original.concat(groups);S.reveal=1;z=1.35;look(467,1290);fog();paintFog();
 const cold=[];for(let i=0;i<8;i++)cold.push(frame(1));
 metrics.stressCold=summarize(cold);const cacheCold=bounds();
 const warm=[];for(let i=0;i<16;i++)warm.push(frame(1));
 metrics.stressWarm=summarize(warm);const first=bounds();
 for(let i=0;i<5;i++)frame(1);
 const repeat=bounds();assert.equal(repeat.dressedRows,first.dressedRows,'Same stable scene lazily creating rows again');
 assert.equal(repeat.dressedCells,first.dressedCells,'Same stable scene lazily creating cells again');
 assert.equal(repeat.paint,first.paint,'Same stable scene growing paint cache');
 const rotate=[],rotatingMisses=[];for(let j=0;j<20;j++){
  S.t=t0+j*.067;for(let i=0;i<groups.length;i++){const p=groups[i];p.a=(i%16)*Math.PI/8+Math.sin(j*.32+i*.41)*.34;p.px=p.x;p.py=p.y;p.x+=Math.sin(p.a)*.6;p.y-=Math.cos(p.a)*.6*.62;p.mv=1}
  const before=bounds().dressedCells;rotate.push(frame(.75));rotatingMisses.push(bounds().dressedCells-before)
 }
 metrics.stressRotate=summarize(rotate);const cacheRotated=bounds();
 S.u=original;S.t=t0;if(reveal===undefined)delete S.reveal;else S.reveal=reveal;
 // fog() updates scene visibility in engine; restore world from actual
 // original save (it was never overwritten), and verify retained original IDs.
 assert.equal(localStorage.getItem(slotKey()),actualSlot);
 assert(unpack(actual));assert.deepEqual(S.u.map(u=>[u.i,u.hp]),JSON.parse(actual).u.map(u=>[u.i,u.hp]));
 assert(!S.u.some(u=>u.i>=100000));frame();
 assert(!missing.length,'Missing assets '+missing.join(','));
 const result={view:innerWidth+'x'+innerHeight,inputDpr:devicePixelRatio,raster,metrics,worlds,stress:{fixtureGroups:48,para:32,historical:16,cacheCold,cacheWarm:first,cacheRepeat:repeat,cacheRotated,rotatingMisses,finalCache:bounds()},images:imageMetrics(),rss:{start:rssBefore,end:rss()}};
 console.log(result.view,'raster',raster,'timings',Object.fromEntries(Object.entries(metrics).map(([k,v])=>[k,[v.p50,v.p95]])),'cache',result.stress.finalCache);
 write(result);
})()`;
new Function(...Object.keys(args),code)(...Object.values(args)).catch(e=>{console.error(e);process.exit(1)});
