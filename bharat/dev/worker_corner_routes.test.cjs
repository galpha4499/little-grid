const fs=require('fs'),h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
const prior=e.replace("campaignActive()&&u.s===0&&(u.o?.a==='go'&&wl[cell(a,b)]||u.k==='citizen'&&['build','work'].includes(u.o?.a))","campaignActive()&&u.s===0&&u.o?.a==='go'&&wl[cell(a,b)]");
if(prior===e)throw Error('Worker corner layer absent');
const body=`{
let summary={total:0,failed:[],wall:0,blocked:0,wet:0,maxWorkError:0,saved:0};
for(let k of ['well','camp','mine'])for(let id of [3,5,7,10,11,12,13,14,18,19])for(let action of ['work','build']){
 let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
 newGame(0,1,0,2,true);S.calm=1;S.tut=null;S.dialogue=[];Object.assign(S.sc,{dahirMet:1,dahirSafe:1,met:1,safe:1,united:1,rally:1e9});S.u=S.u.filter(u=>!u.s);for(let b of S.b)if(b.s===1)b.cd=1e9;N(0).auto=N(0).autoLv=0;N(0).res.oil=9999;N(0).dry=0;
 let p=suggest(0,k,k==='mine'?620:450,1100,180);if(!p||place(0,k,...p))throw Error('Legal site fixture failed');let b=erect(0,k,...p,action==='work'?1:0),u=byId.get(id),bid=b.i,ok=false,saved=false;
 const rate=perWorker(0,k,b),cap=slots(b);give(u,{a:action,id:b.i});summary.total++;
 for(let i=0;i<1000;i++){tick(.1);if(wl[cell(u.x,u.y)]&&!step(domain(u),cell(u.x,u.y)))summary.wall++;if(!step(domain(u),cell(u.x,u.y)))summary.blocked++;if(at(u.x,u.y)===1||u.boat)summary.wet++;
  if(!saved&&u.dryCorner!=null){if(!unpack(pack()))throw Error('Worker corner save failed');u=byId.get(id);b=byId.get(bid);if(!u||!b||!u.o)throw Error('Worker job lost on save');for(let b of S.b)if(b.s===1)b.cd=1e9;saved=true;summary.saved++;}
  if(action==='build'?b.done>=1:u.at&&u.o?.id===b.i){ok=true;break}if(!u.o||u.o.id!==b.i)break
 }
 let err=dist(u.x,u.y,...workSpot(b,0,u));if(action==='work'&&ok)summary.maxWorkError=Math.max(summary.maxWorkError,err);
 if(!ok||action==='work'&&err>20)summary.failed.push({k,id,action,ok,err,time:S.t});
 if(rate!==perWorker(0,k,b)||cap!==slots(b)||!workerCan(u,b))throw Error('Worker rate/cap/eligibility changed');
}
return summary
}`;
let before=new Function(prior+body)(),after=new Function(e+body)();
if(before.failed.length<8||before.wall<40||after.failed.length||after.wall||after.blocked||after.wet||after.maxWorkError>20||!after.saved)throw Error(JSON.stringify({before,after}));
console.log(JSON.stringify({before,after}));
