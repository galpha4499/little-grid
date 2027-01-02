const fs=require('node:fs'),assert=require('node:assert/strict'),path=require('node:path');
const input=process.argv[2]||path.join(__dirname,'../index.html'),output=process.argv[3];
let html=fs.readFileSync(input,'utf8'),e=html.split('<script id=engine>')[1].split('</script>')[0];
assert(e);
const run=new Function('fs','assert','output','input',e+`
let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
newGame(0,1);const initial={...N(0).res},city=cities(0)[0],log=[],kind=k=>built(0,k)[0],alive=k=>S.u.filter(u=>u.s===0&&u.k===k);
const trace=(what,k,c)=>{log.push({t:+S.t.toFixed(1),what,k,c,res:Object.fromEntries(Object.entries(N(0).res).map(([r,v])=>[r,+v.toFixed(2)]))});console.log(JSON.stringify(log.at(-1)))};
assert(!S.test&&!S.demo&&!S.calm);
assert(!cut('u','sf')&&!cut('t','para'));assert(why(0,'u','sf').includes('Airborne')||why(0,'u','sf').includes('Modern'));assert.equal(age(N(0)),0);
function paidOrder(b,t,k){if(!b||why(0,t,k,b)||b.q.length>=6)return false;const c=cost(0,t,k),pre={...N(0).res};assert(Object.keys(c).length&&Object.values(c).every(x=>x>0));assert(order(b,t,k));for(const [r,x] of Object.entries(c))assert(Math.abs(pre[r]-N(0).res[r]-x)<1e-7);trace(t,k,c);return true}
const underway=(t,k)=>S.b.some(b=>b.s===0&&b.q.some(q=>q.ty===t&&q.k===k));
function paidBuild(k,x,y,limit=1){
 if(mine(0,k).length>=limit||why(0,'b',k))return false;const pos=suggest(0,k,x,y,360);
 if(!pos){console.log('NO LOCATION',k);return false}
 const crew=alive('citizen').filter(u=>u.o?.a!=='build').sort((a,b)=>(!!a.o)-(!!b.o)||dist(a.x,a.y,...pos)-dist(b.x,b.y,...pos));if(!crew.length)return false;
 const c=cost(0,'b',k),pre={...N(0).res};assert(!place(0,k,...pos)&&can(N(0),c));const b=construct(0,k,...pos,[crew[0]]);assert(b);for(const [r,x] of Object.entries(c))assert(Math.abs(pre[r]-N(0).res[r]-x)<1e-7);
 assert.equal(b.done,0);trace('b',k,c);return true
}
function assignOpen(k,maxN){const b=kind(k);if(!b)return;let count=workers(b);for(let u of alive('citizen').filter(v=>!v.o)){if(count>=Math.min(slots(b),maxN))break;give(u,{a:'work',id:b.i});count++}}
const milestones={};
for(let i=0;i<9000&&S.won==null;i++){
 tick(.1);if(i%10)continue;
 const n=N(0),a=age(n),uni=kind('univ'),lib=kind('library'),mil=kind('barracks'),air=kind('airbase');
 paidBuild('univ',410,1370);paidBuild('mine',520,1270);paidBuild('farm',550,1345,5);paidBuild('barracks',440,1250);paidBuild('well',540,1300);paidBuild('coal',510,1260);paidBuild('power',490,1320);
 // Keep worker growth real, and avoid exhausting the resources needed for age.
 if(alive('citizen').length+city.q.filter(q=>q.k==='citizen').length<(a?12:10)&&city.q.length<1&&n.res.food>(a?240:350))paidOrder(city,'u','citizen');
 if(uni&&uni.q.length<1&&!underway('sch','sch')&&(uni.sch||0)<6&&n.res.wealth>=cost(0,'sch','sch').wealth+8)paidOrder(uni,'sch','sch');
 assignOpen('mine',5);assignOpen('camp',4);assignOpen('farm',3);assignOpen('well',1);assignOpen('coal',2);
 if(a===0&&!underway('t','age')&&lib)paidOrder(lib,'t','age');
 if(a>=1){
  if(!milestones.modern){milestones.modern=S.t;assert(n.lv.mil>=3);trace('milestone','Modern',{})}
  if(mil&&!R(n,'para')&&!underway('t','para'))paidOrder(mil,'t','para');
  if(mil&&R(n,'para')&&!alive('sf').length&&!underway('u','sf'))paidOrder(mil,'u','sf');
  if(mil&&R(n,'para')&&alive('sf').length&&!alive('atgm').length&&!underway('u','atgm'))paidOrder(mil,'u','atgm');
  paidBuild('well',540,1300);paidBuild('coal',510,1260);paidBuild('power',490,1320);paidBuild('airbase',490,1250);
  if(air&&air.pw>0&&!alive('heli').length&&!underway('u','heli'))paidOrder(air,'u','heli');
 }
 if(process.env.EARTH_LOG && i%300===0)console.log('STATE',S.t,JSON.stringify({res:n.res,rate:n.rate,workers:alive('citizen').length,b:mine(0).map(b=>[b.k,+(b.done||0).toFixed(2),b.pw,workers(b)]),army:alive('sf').length}));
 if(a===1&&R(n,'para')&&alive('sf').length&&alive('atgm').length&&alive('heli').length){
  assert(!S.test&&!S.demo&&!S.calm&&S.won==null);assert(n.spent>0&&log.some(q=>q.k==='para'&&q.what==='t'));assert(kind('airbase').pw>0);assert(kind('barracks'));
  const raw=pack(),q=JSON.parse(raw);assert(q.u.some(u=>u.s===0&&u.k==='sf')&&q.u.some(u=>u.s===0&&u.k==='atgm')&&q.u.some(u=>u.s===0&&u.k==='heli'));if(output)fs.writeFileSync(output,raw);if(output)fs.writeFileSync(output+'.audit.json',JSON.stringify({input,initial,log,final:n.res,t:S.t,modern:milestones.modern,coords:q.u.filter(u=>u.s===0&&['sf','atgm','heli'].includes(u.k)).map(u=>[u.k,u.i,u.x,u.y]),pop:popOf(0),cap:popCap(n)},null,2));
  console.log('PASS',output,JSON.stringify(q.u.filter(u=>u.s===0&&['sf','atgm','heli'].includes(u.k)).map(u=>[u.k,u.i,u.x,u.y])));return;
 }
}
throw Error('Earned progression incomplete: '+JSON.stringify({t:S.t,won:S.won,age:age(N(0)),res:N(0).res,rate:N(0).rate,builds:mine(0).map(b=>[b.k,b.done,b.pw,b.q]),army:S.u.filter(u=>u.s===0).map(u=>u.k)}));
`);
run(fs,assert,output,input);
