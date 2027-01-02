const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8');
const e=h.split('<script id=engine>')[1].split('</script>')[0];
new Function('assert',e+`
let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
for(const d of [1,2]){
 newGame(0,d,0,2,true);while(S.dialogue?.length)dismissStory();N(0).autoLv=0;
 const P=S.u.filter(u=>u.k==='para'&&!u.s&&u.hp>0),site=RIVERSIDE_SITE;
 assert(riversideAvailable());assert(!riversideIntent(P));assert(!riversideThreat());
 assert.equal(secureRiverside(P),false);assert.equal(S.sc.riversideLiberated,undefined);
 send(P,site.x,site.y,'move');
 for(let i=0;i<1000&&!riversideIntent(P);i++){tick(.1);while(S.dialogue?.length)dismissStory()}
 assert(riversideIntent(P),'Actual grounded contact');assert(riversideSeen());
 const before=JSON.stringify(N(0).res),cap=popCap(N(0)),pop=popOf(0),bl0=Array.from(bl),enemy=cities(1).map(b=>b.i);
 const par=P.filter(riversideGround);assert(par.length);
 const near=spawn(1,'uspear',site.x+55,site.y+20);assert(riversideThreat());assert(!secureRiverside(P));near.hp=0;
 assert(secureRiverside(P));const c=byId.get(S.sc.riversideLiberated);
 assert.equal(JSON.stringify(N(0).res),before);assert.equal(c.name,'Riverside village');assert.equal(c.s,0);assert.equal(c.h.length,8);
 assert.deepEqual(Array.from(bl),bl0);assert.deepEqual(cities(1).map(b=>b.i),enemy);
 assert(popCap(N(0))>cap);assert.equal(popOf(0),pop+2);assert.equal(S.b.filter(b=>b.city===c.i&&b.k==='farm').length,2);
 assert.equal(S.u.filter(u=>u.riversideCivic===c.i&&u.o?.a==='work').length,2);
 let hp=c.hp;hurt(c,999,null,1);capture(c,1);assert.equal(c.hp,hp);assert.equal(c.s,0);assert(!secureRiverside(P));
 let farms=S.b.filter(b=>b.city===c.i&&b.k==='farm');
 for(let j=0;j<300&&!farms.every(b=>ships(b)&&S.u.some(u=>u.o?.id===b.i&&u.at));j++)tick(.1);
 assert(farms.every(b=>ships(b)&&S.u.some(u=>u.o?.id===b.i&&u.at)));
 assert.equal(farms.reduce((sum,b)=>sum+perWorker(0,b.k,b),0),30);
 const id=c.i;assert(unpack(pack()));assert.equal(S.sc.riversideLiberated,id);assert(!secureRiverside(S.u.filter(u=>u.k==='para'&&!u.s)));
 console.log(JSON.stringify({d,contact:S.t,cap:popCap(N(0))-cap,pop:popOf(0)-pop,farm:cities(0).find(b=>b.i===id).h.length,enemy:cities(1).length}));
}
// A protected local cannot function as a free, invulnerable scout.
seed=1337;newGame(0,1,0,2,true);N(0).autoLv=0;while(S.dialogue?.length)dismissStory();
const escorts=S.u.filter(u=>!u.s&&u.k==='para'&&u.hp>0);
send(escorts,590,875,'move');
for(let j=0;j<1000&&!riversideIntent(escorts);j++){tick(.1);while(S.dialogue?.length)dismissStory()}
assert(secureRiverside(escorts));
const farmer=S.u.find(riversideCivic);send([farmer],275,825,'move');
for(let j=0;j<180;j++){tick(.1);while(S.dialogue?.length)dismissStory()}
assert(gap(farmer,RIVERSIDE_SITE)>300);fog();
const on=Array.from(vis),all=S.u;S.u=all.filter(u=>u!==farmer);fog();
assert(on.every((lit,i)=>lit===vis[i]),'Protected farmers must not scout through fog');
S.u=all;
newGame(0,1,0,1,true);assert(!riversideAvailable());
`)(assert);
const {resolve,dirname}=require('node:path');
const root=dirname(dirname(resolve(process.argv[2]||'bharat/index.html')));
if(resolve(process.argv[2]||'bharat/index.html')===root+'/bharat/index.html')(async()=>{
 for(const [w,h,d] of [[390,844,1],[844,390,2],[1366,768,1]]){
  let page=require('./page_stub.cjs')(root,{w,h,touch:w<1000});await page.settle();
  const r=page.E(`(()=>{
    let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
    newGame(0,${d},0,2,true);started=true;paused=false;dlg.open=false;N(0).autoLv=0;
    while(S.dialogue?.length)dismissStory();
    const P=S.u.filter(u=>!u.s&&u.k==='para'&&u.hp>0),button=()=>$('#acts').innerHTML.includes('secure-riverside');
    choose(P.map(u=>u.i));ui(true);if(button())throw Error('distant action');
    send(P,590,875,'move');for(let j=0;j<1000&&!riversideIntent(P);j++){tick(.1);while(S.dialogue?.length)dismissStory()}
    choose(P.map(u=>u.i));ui(true);if(!button())throw Error('missing actual dock action');
    let i=tcell(590,875),before=pack();vis[i]=0;ui(true);if(button())throw Error('fogged action');act('secure-riverside');if(pack()!==before)throw Error('fog action mutation');vis[i]=1;
    choose([]);act('secure-riverside');if(pack()!==before)throw Error('stale selection mutation');
    choose(P.map(u=>u.i));ui(true);act('secure-riverside');
    if(!S.sc.riversideLiberated)throw Error('actual dock action failed');
    ui(true);if(button())throw Error('duplicate dock action');
    // The player cannot demolish the refuge or leave invulnerable orphan farms.
    const district=S.b.filter(riversideCivic);
    if(district.length!==4)throw Error('Riverside district incomplete');
    for(const b of district){
      choose([b.i]);ui(true);
      if(!razeProblem(b)||$('#head').innerHTML.includes('data-a=raze'))throw Error('Riverside raze offered: '+b.k);
      act('raze');if(dlg.open&&dlg.dataset.k==='raze-confirm')throw Error('Riverside raze modal');
      // Re-check even a stale confirmation, not the selection alone.
      dlg.open=true;dlg.dataset.k='raze-confirm';dlg.dataset.razeTarget=String(b.i);
      act('razeyes:'+b.i);if(!S.b.includes(b)||byId.get(b.i)!==b)throw Error('Riverside razed: '+b.k);
      dlg.open=false;
    }
    const ordinary=S.b.find(b=>!b.s&&!riversideCivic(b)&&b.k==='farm');
    if(!ordinary||razeProblem(ordinary))throw Error('ordinary farm regressed');
    return S.sc.riversideLiberated;
  })()`);
  assert(r);console.log('Riverside actual UI viewport '+w+'x'+h+' PASS');
 }
})().catch(e=>{console.error(e);process.exitCode=1});
