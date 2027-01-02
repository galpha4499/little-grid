// Actual paid legal second well, construction tick, idle/working/pause advice.
const fs=require('fs'),assert=require('node:assert/strict'),h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];global.assert=assert;
new Function(e+`{
 const a=global.assert;
 let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
 newGame(0,1,0,2,true);S.calm=1;S.tut=null;N(0).auto=0;
 const home=royalHome(),first=mine(0,'well')[0],p=suggest(0,'well',home.x,home.y,700);
 a(p);a.equal(place(0,'well',...p),'');
 const cr=S.u.filter(u=>u.s===0&&u.k==='citizen'&&u.o?.id!==first.i&&workerCan(u,'well')).slice(0,3),price=cost(0,'b','well'),beforeRes={...N(0).res};
 const spare=construct(0,'well',...p,cr);a(spare);
 for(const k in price)a.equal(N(0).res[k],beforeRes[k]-price[k]);
 for(let i=0;i<1400&&(spare.done<1||!ships(spare));i++)tick(.1);
 a(spare.done>=1&&ships(spare)&&ships(first));a.equal(workers(first),1);
 const u=S.u.find(u=>u.s===0&&u.o?.id===spare.i);a(u);give(u,null);a.equal(workers(spare),0);
 N(0).res.oil=0;let before=pack(),advice=campaignSupplyAdvice('oil');console.log('Paid spare built',S.t.toFixed(1),'s; advice',advice);
 a.equal(advice[1],'see:'+spare.i);a.match(advice[0],/staff your spare/);a.equal(pack(),before);
 // Actual legal worker order, as directed by the advice, reaches spare and doubles oil.
 give(u,{a:'work',id:spare.i});
 a.match(campaignSupplyAdvice('oil')[0],/crew on the way/);
 for(let i=0;i<300&&!u.at;i++)tick(.1);
 a(u.at);economy(N(0));a.equal(N(0).rate.oil,76);
 // Pause both active staffed wells; advice may not claim operating output or suggest extra workers.
 first.off=15;spare.off=10;economy(N(0));a.equal(N(0).rate.oil,0);
 before=pack();advice=campaignSupplyAdvice('oil');a.match(advice[0],/site offline/);a.equal(pack(),before);
 first.off=0;spare.off=0;economy(N(0));a.equal(N(0).rate.oil,76);
 N(0).res.oil=20;advice=campaignSupplyAdvice('oil');a.match(advice[0],/buy 100/);
 console.log('Actual paid spare staffing raised oil 38→76/30s; paused site not mislabeled, buy remains when all operating capacity full; nonmutation PASS');
}`)();
