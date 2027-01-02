const fs=require('fs'),assert=require('node:assert/strict'),h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
global.toast=()=>{};
global.reseed=seed=>{Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296}};
new Function(e+`
const ck=(v,m)=>{if(!v)throw Error(m)};
function prepare(legacy){
 reseed(1337);newGame(0,1,0,1);while(openingLocked())dismissStory();ck(why(0,'u','heli').includes('first village'),'First village gate changed');
 let v=arrivalVillages()[0],army=()=>S.u.filter(u=>u.s===0&&!ANCIENT.has(u.k)&&!civ(u.k)&&armed(u.k)&&u.hp>0);
 send(army(),v.x+20,v.y+45,'attack');
 for(let i=0;i<2500&&!S.sc.secured[0]&&S.won==null;i++)tick(.1);
 ck(S.sc.secured[0]&&!S.sc.resourceTime,'First defense failed');
 while(arrivalWorksPending()&&S.dialogue?.length)dismissStory();
 let n=N(0),w=mine(0,'well')[0],eng=S.u.find(u=>!u.s&&!u.villager&&u.o?.id===w.i);
 ck(w&&eng,'Commissioned well/crew missing');n.auto=0;
 let pos=suggest(0,'plant',v.x,v.y+120,700);ck(pos,'No legal Auto plant placement');
 let a=construct(0,'plant',...pos,[eng]);ck(a,'Could not build legal Auto plant');
 for(let i=0;i<2500&&a.done<1&&S.won==null;i++)tick(.1);
 ck(a.done>=1,'Auto plant not built');ck(!S.sc.resourceTime&&!arrivalResourcesReady(),'Well unexpectedly live');
 ck(trade(0,'oil',true),'Ordinary oil purchase failed');
 let before={...n.res};ck(why(0,'u','heli',a).includes('oil and metal')&&campaignBuildingNote('plant').includes('oil and metal'),'Milestone/UI reason missing');
 ck(!order(a,'u','heli')&&helicopterCount(0)===0&&n.res.oil===before.oil&&n.res.metal===before.metal,'New training slipped through or charged');
 let aid=a.i,eid=eng.i,wid=w.i;
 if(legacy){
  // Reproduce a paid pre-milestone v45 queue exactly, without authorizing any
  // new orders via the now-closed route. The earlier build accepted all three
  // ordinary orders after a single oil purchase; load this old-save shape.
  a.k='airbase';a.hp=a.mx=B.airbase[2];a.planes=[];block();
  for(let i=0;i<3;i++){let c={...cost(0,'u','heli')};delete c.food;pay(n,c);a.q.push({ty:'u',k:'heli',c,t:0,T:duration(0,'u','heli')})}
  let oldQueue=JSON.stringify(a.q),stock=n.res.oil;ck(helicopterCount(0)===3,'Legacy fixture');
  ck(unpack(pack()),'Legacy queued save refused');a=byId.get(aid);eng=byId.get(eid);w=byId.get(wid);n=N(0);
  ck(JSON.stringify(a.q)===oldQueue&&helicopterCount(0)===3&&Math.abs(n.res.oil-stock)<.011,'Legacy paid queue changed');
 }
 give(eng,{a:'build',id:w.i});
 for(let i=0;i<2500&&!S.sc.resourceTime&&S.won==null;i++)tick(.1);
 ck(S.sc.resourceTime&&arrivalResourcesReady()&&n.rate.oil>0&&n.rate.metal>0,'Actual live milestone failed');
 ck(Math.abs(S.sc.next-S.t-35)<.2,'Committed invasion delay changed');
 ck(S.u.some(u=>u.k==='atgm')&&S.u.filter(u=>!u.s&&u.k==='scout').length===3,'Other reward changed');
 ck(helicopterCount(0)===(legacy?3:1),'Reward exceeded cap or normal gift missing');
 ck(S.dialogue.some(d=>d.text.startsWith('The oil well is operational')&&(legacy?d.text.includes('slots are already assigned'):d.text.includes('helicopter can fly'))),'Reward briefing does not reflect actual units');
 let count=helicopterCount(0);host();ck(helicopterCount(0)===count,'Reward repeated');
 ck(unpack(pack())&&helicopterCount(0)===count,'Post-milestone save/cap failed');a=byId.get(aid);
 if(!legacy){ck(!why(0,'u','heli',a)&&order(a,'u','heli')&&order(a,'u','heli'),'Heli training did not unlock');ck(helicopterCount(0)===3&&!order(a,'u','heli'),'Post-milestone cap failed')}
 else ck(!order(a,'u','heli'),'Old full queue allowed new order');
 console.log((legacy?'Legacy 3 paid queued':'Fresh normal reward')+': actual defence/build/oil rates, no early training, one-shot cap and saved timer PASS');
}
prepare(false);prepare(true);
newGame(0,1,0,2,true);ck(arrivalHelicopterUnlocked()&&!why(0,'u','heli',built(0,'plant')[0]),'Map 2 training gate changed');
newGame(0,1,0,1);while(openingLocked())dismissStory();S.sc.secured[0]=1;S.sc.wave=2;delete S.sc.resourceTime;ck(arrivalHelicopterUnlocked()&&unpack(pack())&&arrivalHelicopterUnlocked(),'Older post-wave save relocked');
testGame(1);ck(arrivalHelicopterUnlocked(),'Sandbox gated');
console.log('Map2, earlier wave-two saves and sandbox unchanged');
`)();
assert(h.includes("off:b.q.length>=6||!!why(0,ty,k,b)")&&h.includes("let w=why(0,k,q,b);if(w)return toast(w)"),'UI no longer follows exact engine gate/reason');
for(const m of h.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g))new Function(m[1]);
console.log('Existing train action and UI use exact affordability/lock reason; scripts parse PASS');
