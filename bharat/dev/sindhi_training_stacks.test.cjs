const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),root=process.argv[2]||'.';
const read=(E,s)=>JSON.parse(E('JSON.stringify('+s+')'));
const act=(E,s)=>E('act('+JSON.stringify(s)+')');
function batch(p,k){return p.q('#acts').innerHTML.match(new RegExp('data-a="(train-stack:'+k+':[0-9]+:[2-3])"'))?.[1]}
function single(p,k){assert(p.q('#acts').innerHTML.includes('data-a="q:u:'+k+'"'));return 'q:u:'+k}
function cancelOne(p,i){const a=p.q('#acts').innerHTML.match(new RegExp('data-a="(cancel:'+i+':[0-9]+)"'));assert(a);return a[1]}
function exact(before,after,c,m){for(const k in before)assert(Math.abs(after[k]-before[k]-(c[k]||0)*m)<1e-8,k)}
(async()=>{
for(const [w,h] of [[390,844],[844,390],[1366,768]]){
 const a=page(root,{w,h,touch:w<960});await a.settle();
 a.E("act('begin');act('historycontinue');while(openingLocked())dismissStory();S.sc.secured[0]=1;S.sc.worksStarted=1;S.sc.worksPending=0;const b=erect(0,'barracks',royalHome().x+100,royalHome().y+80,1);choose([b.i])");assert(!batch(a,'sspear'));
 const m1=a.E('pack()');act(a.E,'train-stack:sspear:'+a.E('b.i')+':3');assert.equal(a.E('pack()'),m1);
 const p=page(root,{w,h,touch:w<960}),E=p.E;await p.settle();E("act('begin2');S.dialogue=[];started=true;paused=false;choose([built(0,'barracks')[0].i])");const bid=E("built(0,'barracks')[0].i");assert(!batch(p,'sspear'));
 if(w===390){
 E("let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};newGame(0,1,0,2,true);const h64=royalHome(),k64=king(),f64=byId.get(S.sc.fort),pid64=S.u.filter(v=>!v.s&&v.k==='para').map(v=>v.i),a64=()=>S.u.filter(u=>!u.s&&!civ(u.k)&&!VIPS.includes(u.k)&&u.k!=='dahir'&&armed(u.k)&&u.hp>0),p64=()=>S.u.filter(u=>pid64.includes(u.i)&&u.hp>0);let stage64=0;for(let i=0;i<2200&&!S.sc.safe&&S.won==null;i++){tick(.1);if(i%50)continue;if(stage64===0){if(!S.sc.dahirMet){send(a64(),k64.x+20,k64.y+40,'attack');continue}stage64=1;send(p64(),h64.x,h64.y+65,'move')}if(stage64===1&&S.sc.dahirSafe){stage64=2;send(p64(),f64.x+10,f64.y+55,'move')}if(stage64===2&&S.sc.met){stage64=3;send(p64(),h64.x,h64.y+65,'move')}}");
 assert(E('S.sc.safe&&S.sc.dahirSafe'));console.log('Actual alliance '+E('S.t').toFixed(1)+'s');
 }else E('S.sc.safe=1');
 E("S.dialogue=[];Object.keys(N(0).res).forEach(k=>N(0).res[k]=10000);choose(["+bid+"])");
 const old=batch(p,'sspear'),bow=batch(p,'sbow');assert.equal(old,'train-stack:sspear:'+bid+':3');assert(bow);assert(p.q('#acts').innerHTML.includes('Train 1 Sindhi spearmen · cost: '));assert(p.q('#acts').innerHTML.includes('Train 3 Sindhi spearmen · total cost: '));single(p,'sbow');single(p,'eleph');single(p,'para');
 const quote=read(E,"cost(0,'u','sspear')"),stock=read(E,'N(0).res');act(E,single(p,'sspear'));assert.equal(E('byId.get('+bid+').q.length'),1);exact(stock,read(E,'N(0).res'),quote,-1);act(E,cancelOne(p,0));exact(stock,read(E,'N(0).res'),quote,0);
 E('choose([royalHome().i])');const stale=E('pack()');act(E,old);assert.equal(E('pack()'),stale);E('choose(['+bid+'])');
 const living=E("S.u.filter(u=>!u.s&&u.k==='sspear').length");act(E,old);assert.equal(E('byId.get('+bid+').q.length'),3);assert.equal(E("S.u.filter(u=>!u.s&&u.k==='sspear').length"),living);exact(stock,read(E,'N(0).res'),quote,-3);assert(read(E,'byId.get('+bid+').q').every(q=>q.T===5&&q.t===0));
 assert(p.q('#acts').innerHTML.includes('Cancel one Sindhi spearmen · 3 in stack'));
 E('structure(byId.get('+bid+'),1);ui(true)');const prog=E('byId.get('+bid+').q[0].t'),tail=cancelOne(p,2);act(E,tail);assert.equal(E('byId.get('+bid+').q[0].t'),prog);assert.equal(E('byId.get('+bid+').q.length'),2);exact(stock,read(E,'N(0).res'),quote,-2);
 act(E,batch(p,'sbow'));assert.equal(E('byId.get('+bid+').q.length'),5);assert(!batch(p,'sspear'));const now=E('pack()');act(E,old);assert.equal(E('pack()'),now);act(E,single(p,'sspear'));assert.equal(E('byId.get('+bid+').q.length'),6);
 assert.deepEqual(read(E,'sindhiQueueStacks(byId.get('+bid+')).map(x=>[x.q.k,x.count])'),[['sspear',2],['sbow',3],['sspear',1]]);
 const queue=read(E,'byId.get('+bid+').q');E('save()');const r=page(root,{w,h,touch:w<960,store:new Map(p.st.store)});await r.settle();const R=r.E;act(R,'resume');R('choose(['+bid+'])');assert.deepEqual(read(R,'byId.get('+bid+').q'),queue);const refundBefore=read(R,'N(0).res');act(R,cancelOne(r,1));exact(refundBefore,read(R,'N(0).res'),quote,1);
 R('while(byId.get('+bid+').q.length)cancel(byId.get('+bid+'),0);Object.keys(N(0).res).forEach(k=>N(0).res[k]=10000);const lc=cost(0,"u","sbow"),lk=Object.keys(lc)[0];N(0).res[lk]=2*lc[lk];ui(true)');const two=batch(r,'sbow');assert.equal(two,'train-stack:sbow:'+bid+':2');act(R,single(r,'sbow'));assert.equal(R('byId.get('+bid+').q.length'),1);R('cancel(byId.get('+bid+'),0);N(0).res[lk]=10000;ui(true)');act(R,two);assert.equal(R('byId.get('+bid+').q.length'),2,'Old ×2 cannot expand to three');
 R('S.prac=1;ui(true)');assert(!batch(r,'sspear'));console.log('PASS '+w+'x'+h+' single & optional batch; exact payments/refunds; actual queue; saved FIFO');
}
})().catch(e=>{console.error(e);process.exitCode=1});
