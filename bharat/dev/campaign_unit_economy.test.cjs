const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'../..'),html=fs.readFileSync(path.join(root,'bharat/index.html'),'utf8'),engine=html.split('<script id=engine>')[1].split('</script>')[0];
const prices={para:{food:70,metal:30,oil:4},scout:{food:4,metal:30,oil:20},atgm:{food:35,metal:30,oil:4},heli:{food:4,metal:60,oil:55},truck:{food:20,metal:20,oil:10},sspear:{food:26,timber:4},sbow:{food:23,timber:10}};
const old={para:{food:70,metal:30},scout:{metal:30,oil:20},atgm:{food:35,metal:30},heli:{metal:60,oil:55},truck:{timber:50,wealth:30},sspear:{food:30},sbow:{food:25,timber:12}};
new Function('assert','prices','old',engine+`
const keys=Object.keys(prices),match=(a,b,m)=>assert.deepEqual(a,b,m),near=(a,b)=>Math.abs(a-b)<.021,total=c=>Object.values(c).reduce((a,b)=>a+b,0);
const scaled=(k,base)=>{const own=S.u.filter(u=>u.s===0&&u.k===k).length;return Object.fromEntries(Object.entries(base).map(([r,v])=>[r,Math.round(v*(1+own*.035))]))};
const producerKey=k=>typeof campaignUnitProducer==='function'?campaignUnitProducer(0,k):U[k][1];
const producer=k=>['scout','truck'].includes(k)?cities(0).find(expeditionHQ):built(0,producerKey(k))[0];
for(const d of [1,2]){
 newGame(0,d,0,1,true);let n=N(0);
 assert(n.res.oil>=150,'initial expedition fuel');
 for(const k of keys)match(cost(0,'u',k),scaled(k,prices[k]),'Map1 '+k);
 for(const k of ['para','scout'])assert.equal(why(0,'u',k),'');
 for(const k of ['truck','heli','atgm'])assert(why(0,'u',k).includes('first village'));
 for(const k of ['sspear','sbow','eleph'])assert(cut('u',k));
 assert(can(n,cost(0,'u','citizen')));
 newGame(0,d,0,2,true);n=N(0);
 for(const k of ['sspear','sbow','eleph'])assert(cut('u',k));
 S.sc.safe=1;
 for(const k of ['para','truck','heli','atgm','sspear','sbow'])match(U[k][2],old[k]);
 match(U.scout[2],{food:30,timber:25});
 match(cost(0,'u','eleph'),scaled('eleph',{food:110,wealth:40}));
 match(cost(0,'u','citizen'),{food:Math.round(25*(1+S.u.filter(u=>u.s===0&&u.k==='citizen').length*.025))});
 match(cost(0,'u','van'),{timber:35,wealth:20});match(cost(0,'u','merchant'),{timber:30,wealth:40});
 const costs=Object.fromEntries(keys.map(k=>[k,cost(0,'u',k)]));
 for(const k of ['sspear','sbow'])for(const m of ['para','scout','atgm','truck','heli'])assert(total(costs[k])<total(costs[m]),k+' cheaper than '+m);
 for(const k of keys){
  let b=producer(k);assert(b,'actual producer '+k);const id=b.i;
  for(const r in n.res)n.res[r]=10000;
  const c=cost(0,'u',k);match(c,scaled(k,prices[k]));
  for(const r in c){const prev=n.res[r];n.res[r]=0;assert(why(0,'u',k,b).includes(RNAME[r].toLowerCase()),k+' shortage '+r);assert(!order(b,'u',k));n.res[r]=prev}
  const start={...n.res};assert(order(b,'u',k),k);match(b.q.at(-1).c,c);
  for(const r in start)assert(near(n.res[r],start[r]-(c[r]||0)),k+' actual debit '+r);
  assert(unpack(pack()));b=byId.get(id);n=N(0);match(b.q.at(-1).c,c);cancel(b,b.q.length-1);
  for(const r in start)assert(near(n.res[r],start[r]),k+' refund '+r);
  const legacy=scaled(k,old[k]),before={...n.res};let legacyB=b;
  if(k==='heli'&&producerKey(k)!==U[k][1]){
   const h=royalHome();legacyB=built(0,U[k][1])[0]||erect(0,U[k][1],h.x+190,h.y+160,1);
   assert(legacyB&&legacyB.k===U[k][1]&&legacyB.k!==b.k);
   assert(why(0,'u',k,legacyB).includes('Auto plant')&&!order(legacyB,'u',k));
  }
  const legacyId=legacyB.i;pay(n,legacy);legacyB.q.push({ty:'u',k,c:legacy,t:0,T:duration(0,'u',k)});
  assert(unpack(pack()));b=byId.get(legacyId);n=N(0);match(b.q.at(-1).c,legacy);cancel(b,b.q.length-1);
  for(const r in before)assert(near(n.res[r],before[r]),k+' legacy refund '+r);
 }
 for(const k of keys){
  const b=producer(k),c=cost(0,'u',k),n=N(0),start={...n.res},count=S.u.filter(u=>u.s===0&&u.k===k).length;
  assert(order(b,'u',k));complete(b,b.q.shift());assert.equal(S.u.filter(u=>u.s===0&&u.k===k).length,count+1);
  for(const r in start)assert(near(n.res[r],start[r]-(c[r]||0)),k+' no second debit');
 }
 console.log('Normal/Hard difficulty '+d+' current and legacy prices, debit/refund, production and gates',JSON.stringify(costs));
}
testGame(1);for(const k of keys)match(cost(0,'u',k),{});
`)(assert,prices,old);
const page=require('./page_stub.cjs');
(async()=>{
 for(const [w,h] of [[390,844],[844,390],[1366,768]]){
  const p=page(root,{w,h,touch:w<1000});await p.settle();const E=p.E;
  E("newGame(0,1,0,2,true);started=true;paused=false;S.tut=null;S.dialogue=[];S.sc.safe=1;for(const r in N(0).res)N(0).res[r]=10000;");
  if(E("typeof campaignUnitProducer==='function'&&campaignUnitProducer(0,'heli')==='plant'")){
   E("choose([]);act('menu:train')");assert(p.q('#acts').innerHTML.includes('data-a="open:plant"'));assert(!p.q('#acts').innerHTML.includes('data-a="open:airbase"'));
   E("act('open:plant')");assert(p.q('#acts').innerHTML.includes('data-a="q:u:heli"'));assert(p.q('#acts').innerHTML.includes(E("'<span class=c>'+costs(cost(0,'u','heli'))+'</span>'")));
  }
  for(const k of Object.keys(prices)){
   const bId=E(`(['scout','truck'].includes('${k}')?cities(0).find(expeditionHQ):built(0,typeof campaignUnitProducer==='function'?campaignUnitProducer(0,'${k}'):U['${k}'][1])[0])?.i`);
   assert(bId,'producer '+k);E('choose(['+bId+'])');
   const options=[{action:'q:u:'+k,count:1,total:E(`costs(cost(0,'u','${k}'))`)}];
   if(E(`typeof sindhiStackType==='function'&&sindhiStackType('${k}')&&campaignActive()`)){
    const preview=JSON.parse(E(`JSON.stringify(sindhiBatchPreview(byId.get(${bId}),'${k}'))`));
    assert.equal(preview.count,3);
    options.push({action:'train-stack:'+k+':'+bId+':'+preview.count,count:preview.count,total:E(`costs(sindhiBatchPreview(byId.get(${bId}),'${k}').total)`)});
   }
   for(const {action,count,total:c} of options){
    const act=p.q('#acts').innerHTML,i=act.indexOf('data-a="'+action+'"');assert(i>=0,'actual button '+k+' '+action);
    const btn=act.slice(i,act.indexOf('</button>',i));assert(btn.includes('<span class=c>'+c+'</span>'),'UI central quote '+k);
    const before=JSON.parse(E('JSON.stringify(N(0).res)')),cost=JSON.parse(E(`JSON.stringify(cost(0,'u','${k}'))`));
    const existing=E(`byId.get(${bId}).q.length`);E('act('+JSON.stringify(action)+')');
    const q=JSON.parse(E(`JSON.stringify(byId.get(${bId}).q.slice(${existing}))`));
    assert.equal(q.length,count);for(const z of q){assert.equal(z.k,k);assert.deepEqual(z.c,cost)}
    for(const r in before)assert.equal(E(`N(0).res['${r}']`),before[r]-count*(cost[r]||0));
    E(`cancel(byId.get(${bId}),byId.get(${bId}).q.length-1);ui(true)`);
    for(const r in before)assert.equal(E(`N(0).res['${r}']`),before[r]-(count-1)*(cost[r]||0));
    for(let j=1;j<count;j++)E(`cancel(byId.get(${bId}),byId.get(${bId}).q.length-1);ui(true)`);
    for(const r in before)assert.equal(E(`N(0).res['${r}']`),before[r]);
   }
  }
  E('help()');assert(p.q('#dlg').innerHTML.includes('military units and supply trucks need food, metal and oil'));assert(p.q('#dlg').innerHTML.includes('cheaper local food and timber'));assert(!p.st.bad.length,p.st.bad.join(';'));
 }
 console.log('Actual phone portrait/landscape and desktop training quotes, paid orders and resource split PASS (DOM stand-in)');
})().catch(e=>{console.error(e);process.exit(1)});
