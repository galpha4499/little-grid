// Campaign tracers are thin and muted; timing, other effects and practice rendering stay unchanged.
const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const h=fs.readFileSync('bharat/index.html','utf8');
const start=h.indexOf('function drawFx(f){');
const end=h.indexOf('// The national border is the zero line',start);
assert(start>=0&&end>start);
const current=h.slice(start,end);
const original="function drawFx(f){\n let p=1-f.l/f.m;if(p<0||p>=.67||['boom','ruin','nuke','dustfall'].includes(f.k))return\n let q=p*1.5,far=Math.hypot(f.c-f.a,f.d-f.b),lift=f.k==='shell'||f.k==='stone'?min(86,18+far*.32):f.k==='rocket'?far*.07:0,at_=v=>[f.a+(f.c-f.a)*v,f.b+(f.d-f.b)*v-Math.sin(v*Math.PI)*lift],[a,b]=at_(q)\n if(f.k==='arrow'){for(let j=0;j<5;j++){let e=q*1.15-j*.05;if(e<0||e>1)continue;let o=(j-2)*3,h=Math.sin(e*Math.PI)*16,X=f.a+(f.c-f.a)*e+o,Y=f.b+(f.d-f.b)*e-3-h,e2=min(1,e+.05),h2=Math.sin(e2*Math.PI)*16;stroke([[X,Y],[f.a+(f.c-f.a)*e2+o,f.b+(f.d-f.b)*e2-3-h2]],'#3b2a18',.9)}return}\n if(f.k==='gunfire'){x.globalCompositeOperation='lighter';for(let j=0;j<4;j++){let e=q*1.3-j*.13;if(e<0||e>1)continue;let o=(j%2?1:-1)*(1.4+j*.5);stroke([[f.a+(f.c-f.a)*e+o,f.b+(f.d-f.b)*e-3],[f.a+(f.c-f.a)*min(1,e+.09)+o,f.b+(f.d-f.b)*min(1,e+.09)-3]],'#ffdc8a',1.05)}x.globalCompositeOperation='source-over';return}\n if(f.k==='torp'){for(let j=0;j<7;j++){let [u,v]=at_(max(0,q-j*.05));disc(u,v,1.6+j*.5,.8+j*.25,'#e6fbff',.7-j*.09)}return}\n if(f.k==='stone'){disc(f.a+(f.c-f.a)*q,f.b+(f.d-f.b)*q,2.5,1.3,'#302b22',.3);disc(a,b,2.8,2.3,'#6d6252');return}\n if(f.k==='shell'){disc(f.a+(f.c-f.a)*q,f.b+(f.d-f.b)*q,2.6,1.4,'#0c0d0a',.3);for(let j=1;j<7;j++){let [u,v]=at_(max(0,q-j*.022));puff(u,v,2.2+j*.35,'#e9e2d2',.34-j*.05)}disc(a,b,1.8,1.8,'#17120d');x.globalCompositeOperation='lighter';puff(a,b,5,'#ff9a3c',.6);x.globalCompositeOperation='source-over';return}\n if(f.k==='rocket'){for(let j=1;j<13;j++){let [u,v]=at_(max(0,q-j*.032));puff(u,v,2+j*.55,'#e8e4da',.55-j*.04)}x.globalCompositeOperation='lighter';puff(a,b,8,'#ffb14f',.95);puff(a,b,3.4,'#fff4cf',1);x.globalCompositeOperation='source-over';return}\n let [c,d]=at_(max(0,q-.12));x.globalCompositeOperation='lighter';stroke([[c,d],[a,b]],'#ff9d3a',2.6);stroke([[(a+c)/2,(b+d)/2],[a,b]],'#fff3c4',1.4);puff(a,b,6,'#ffb65a',.7);x.globalCompositeOperation='source-over'\n}";

function renderer(src,campaign){
 const calls=[];
 const stack=[];
 const x={globalAlpha:.8,globalCompositeOperation:'source-over',strokeStyle:'',lineWidth:1};
 // Copy only drawing state; methods remain on the context.
 x.save=function(){stack.push([this.globalAlpha,this.globalCompositeOperation,this.strokeStyle,this.lineWidth]);};
 x.restore=function(){const s=stack.pop();assert(s);[this.globalAlpha,this.globalCompositeOperation,this.strokeStyle,this.lineWidth]=s;};
 const ctx={x,Math,min:Math.min,max:Math.max,campaignActive:()=>campaign,
  stroke:(p,c,w)=>calls.push({type:'stroke',p:Array.from(p,v=>Array.from(v)),c,w,alpha:x.globalAlpha,op:x.globalCompositeOperation}),
  puff:(...a)=>calls.push({type:'puff',a}),
  disc:(...a)=>calls.push({type:'disc',a})};
 vm.createContext(ctx);vm.runInContext(src,ctx);
 return (f)=>{
  calls.length=0;const before=JSON.stringify(f);
  ctx.drawFx(f);
  assert.equal(JSON.stringify(f),before,'Drawing must not mutate the effect');
  assert.equal(stack.length,0,'Canvas state balanced');
  return {calls:JSON.parse(JSON.stringify(calls)),state:[x.globalAlpha,x.globalCompositeOperation]};
 };
}
const now=renderer(current,true),old=renderer(original,true);
const practice=renderer(current,false),oldPractice=renderer(original,false);
const length=c=>Math.hypot(c.p[1][0]-c.p[0][0],c.p[1][1]-c.p[0][1]);
let checked=0;
for(const [dx,dy] of [[180,0],[0,160],[-120,90],[-20,-15],[15,8],[0,0]]){
 for(const k of ['gunfire','shot','arrow','torp','stone','shell','rocket','boom','ruin','nuke','dustfall']){
  for(const p of [-.1,0,.05,.1,.2,.3,.4,.5,.6,.669,.67,.8,1]){
   const f={k,a:30,b:40,c:30+dx,d:40+dy,l:.36*(1-p),m:.36};
   const a=now(f),b=old(f),pr=practice(f),po=oldPractice(f);
   assert.deepEqual(pr.calls,po.calls,'Practice/test rendering unchanged: '+k);
   if(!['gunfire','shot'].includes(k)){assert.deepEqual(a.calls,b.calls,'Other effects unchanged: '+k);continue;}
   assert.equal(a.calls.length>0,b.calls.length>0,'Same visible effect timing: '+k+' at '+p);
   for(const c of a.calls){
    assert.equal(c.type,'stroke','No added glow');
    assert.equal(c.op,'source-over');
    assert(c.w>0&&c.w<=1.8,'Thin tracer');
    assert(c.alpha>.0&&c.alpha<=.8*.94+1e-9,'Muted opacity');
    for(const v of c.p.flat())assert(Number.isFinite(v));
   }
   assert.equal(a.state[0],.8,'Canvas opacity restored');
   assert.equal(a.state[1],'source-over');
   if(a.calls.length){
    assert.equal(a.calls.length%3,0);
    const count=k==='gunfire'?b.calls.length:1;
    assert.equal(a.calls.length/3,count,'Same number of tracers');
    for(let i=0;i<count;i++){
     const edge=a.calls[i*3],tail=a.calls[i*3+1],head=a.calls[i*3+2];
     assert(tail.w<1.05&&head.w<=1.05,'Thin tracer core');
     assert.deepEqual(edge.p,[tail.p[0],head.p[1]],'Contrast edge matches tracer');
     assert(length(tail)+length(head)<=(k==='gunfire'?10:11)+1e-9,'Bounded tracer length');
     assert.deepEqual(tail.p[1],head.p[0],'Continuous tapered tracer');
    }
   }
   checked++;
  }
 }
}
assert(checked>0);
assert(fs.readFileSync('bharat/dev/patch.py','utf8').includes("run_path('bharat/dev/campaign_crisp_tracers.py')['apply_campaign_crisp_tracers']"));

const {createCanvas}=require('@napi-rs/canvas');
// Real canvas rendering and live game integration at phone size.
(async()=>{
 const p=require('./page_stub.cjs')(require('node:path').resolve(__dirname,'../..'),{w:390,h:844,touch:true});
 await p.settle();
 const E=p.E;
 for(const map of [1,2]){
  E('newGame(0,1,0,'+map+','+(map===2)+');started=true;while(openingLocked())dismissStory();');
  assert(E('campaignActive()'));
  const native=createCanvas(200,100);
  p.g.__tracerTestCanvas=native;
  const result=E(`(()=>{
   const before=JSON.stringify(S);
   const oldX=x;
   const c=globalThis.__tracerTestCanvas;
   let out;
   try{
    x=c.getContext('2d');
    drawFx({k:'gunfire',a:20,b:25,c:180,d:25,l:.36*.8,m:.36});
    drawFx({k:'shot',a:20,b:70,c:180,d:70,l:.36*.8,m:.36});
    const data=x.getImageData(0,0,200,100).data;
    let pixels=0,maxAlpha=0;
    for(let i=3;i<data.length;i+=4){if(data[i])pixels++;maxAlpha=Math.max(maxAlpha,data[i]);}
    out={pixels,maxAlpha,alpha:x.globalAlpha,op:x.globalCompositeOperation};
   }finally{x=oldX}
   return {...out,unchanged:before===JSON.stringify(S)};
  })()`);
  assert(result.pixels>0,'Visible tracers on map '+map);
  assert(result.maxAlpha<=245,'Understated canvas pixels');
  assert.equal(result.alpha,1);
  assert.equal(result.op,'source-over');
  assert(result.unchanged,'Rendering leaves game state unchanged');
  for(const flag of ['test','prac']){
   E('S.'+flag+'=1');assert(!E('campaignActive()'));E('delete S.'+flag);
  }
 }
 console.log('Campaign tracers: '+checked+' directional/timing cases; both maps render at phone size; practice, other effects and game state preserved.');
 process.exit(0);
})().catch(e=>{console.error(e);process.exit(1);});
