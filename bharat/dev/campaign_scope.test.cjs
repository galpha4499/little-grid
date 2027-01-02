const fs=require('fs'),assert=require('node:assert/strict'),h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
for(const m of h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))new Function(m[1]);
new Function(e+`
{
 const ck=(v,m)=>{if(!v)throw Error(m)};
 newGame(0,1,0,1);while(openingLocked())dismissStory();
 const expected=['city','farm','camp','mine','store','well','barracks','fort','wall','gate','coal','power','pylon','plant','factory'];ck(campaignActive(),'Campaign not active');
 ck(Object.keys(B).filter(k=>!cut('b',k)).sort().join()===expected.sort().join(),'Building whitelist differs');
 const troops=['citizen','para','scout','truck','heli','atgm','van','merchant'];ck(Object.keys(U).filter(k=>!cut('u',k)).sort().join()===troops.sort().join(),'Training whitelist differs');
 ck(!cut('t','stone')&&!cut('sch','sch')&&Object.keys(T).filter(k=>!cut('t',k)).sort().join()==='age,stone','Research whitelist differs');
 ck(['m','sat','ai','l'].every(k=>cut(k,'nuke')),'Strategic queue types exposed');
 newGame(0,1,0,2,true);let city=cities(0)[0],silo=erect(0,'silo',city.x+110,city.y,1),id=silo.i;silo.miss=['nuke','cruise'];
 let bar=built(0,'barracks')[0],before=S.u.length;bar.q.push({ty:'u',k:'gun',c:cost(0,'u','gun'),t:0,T:1});
 let r=researchBase(0);N(0).res.food=1000;N(0).res.know=1000;ck(order(r,'t','age'),'Civic expansion blocked');complete(r,r.q.shift());ck(age(N(0))===2&&cut('b','silo')&&cut('b','atom')&&cut('u','tank')&&cut('m','nuke'),'Age unlocked strategic tech');
 let missiles=S.m.length;ck(launch(silo,'nuke',city.x,city.y)&&launch(silo,'cruise',city.x,city.y)&&S.m.length===missiles&&silo.miss.length===2,'Old silo bypass');
 ck(whyStrike(0,'hijack')&&strike(0,'blackout',city.x,city.y)&&!sortie({s:0},{k:'jet',rest:0},city),'Legacy aircraft/AI bypass');
 ck(!order(silo,'m','nuke')&&!order(silo,'t','shield')&&!order(silo,'sat','sat'),'Forbidden queues accepted');
 ck(unpack(pack()),'Legacy save failed');silo=byId.get(id);bar=built(0,'barracks')[0];
 ck(silo&&silo.miss.length===2&&bar.q[0].k==='gun','Old objects/orders stripped');
 structure(bar,2);ck(S.u.length===before&&bar.q[0].t===0,'Forbidden legacy queue completed');
 cancel(bar,0);ck(!bar.q.length,'Cannot cancel old queue');S.sc.safe=1;ck(SINDH_TRAIN.every(k=>!cut('u',k)),'Alliance roster locked');
 testGame(1);ck(!campaignActive()&&!cut('u','gun')&&!cut('t','para')&&!cut('b','silo')&&!cut('b','airbase')&&!cut('m','nuke'),'Sandbox restricted');
 console.log('Exact construction/production whitelist, restricted research, no old strategic bypass, old objects/queues retained, sandbox intact.');
}
`)();
assert(h.includes("if(b.miss&&!campaignActive())")&&h.includes("if(b.planes&&!campaignActive())")&&h.includes("if(b.k==='data'&&!campaignActive())"));
assert(h.includes("Expand settlement administration")&&h.includes("No new strategic technology."));
