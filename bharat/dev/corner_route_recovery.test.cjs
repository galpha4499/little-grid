const fs=require('fs'),h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
for(const m of h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))new Function(m[1]);
const old=e.replace('u.dryCorner=c;','');if(old===e)throw Error('Recovery hook missing');
const full=`
{
function run(x,y,save){
 newGame(0,1,0,1);while(openingLocked())dismissStory();S.calm=1;S.tut=null;N(0).res.oil=9999;N(0).dry=0;let P=S.u.filter(u=>u.k==='para'||u.k==='scout'),ids=P.map(u=>u.i);
 send(P,x,y,'move');const target=P.map(u=>[u.o.x,u.o.y]);let saved=false,marks=0,done=[];
 for(let i=0;i<1500;i++){
  tick(.1);for(let j=0;j<P.length;j++){let u=P[j];if(at(u.x,u.y)===1||u.boat)throw Error('Dry movement violated');if(!u.o&&done[j]==null)done[j]=dist(u.x,u.y,...target[j])}
  if(P.some(u=>u.dryCorner!=null)){marks++;if(!saved&&save){let a=P.find(u=>u.dryCorner!=null).i;if(!unpack(pack()))throw Error('Corner save rejected');P=ids.map(i=>byId.get(i));if(P.find(u=>u.i===a).dryCorner==null)throw Error('Pending corner state lost');saved=true}}
  if(P.every(u=>!u.o))break
 }
 return {t:S.t,left:P.filter(u=>u.o).length,saved,marks,maxError:Math.max(...done.filter(Number.isFinite))}
}
if(caseList)return [[500,675],[100,755],[180,755],[260,755],[340,755],[820,755]].map(([x,y])=>[x,y,run(x,y,true)]);
return run(500,675,false)
}
`;
function run(code,caseList){let seed=1337,oldRandom=Math.random;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};try{return new Function('caseList',code+full)(caseList)}finally{Math.random=oldRandom}}
const baseline=run(old,false),candidate=run(e,false);
if(baseline.left<1||candidate.left||candidate.t>45||candidate.maxError>4)throw Error('Corner route regression: '+JSON.stringify({baseline,candidate}));
console.log('Actual engine convoy [500,675]: baseline stalled '+baseline.left+' at '+baseline.t.toFixed(1)+'s, all six arrive '+candidate.t.toFixed(1)+'s, max error '+candidate.maxError.toFixed(2));
for(const [x,y,r] of run(e,true)){
 if(r.left||!r.saved||r.maxError>5)throw Error('Off-axis corner/save regression '+JSON.stringify([x,y,r]));
 console.log('Off-axis '+x+','+y+': six arrive '+r.t.toFixed(1)+'s, corner state restored, no wet steps');
}
new Function(e+`
{
 newGame(0,1,0,1);while(openingLocked())dismissStory();S.calm=1;S.tut=null;N(0).res.oil=9999;N(0).dry=0;
 let P=S.u.filter(u=>u.k==='para'||u.k==='scout');send(P,500,675,'move');let marked=null;
 for(let i=0;i<1000&&!marked;i++){tick(.1);marked=P.find(u=>u.dryCorner!=null)}
 if(!marked)throw Error('No corner state to test changed order');
 let id=marked.i,oldCell=marked.dryCorner,[x,y]=snap(0,marked.x,marked.y+65);send([marked],x,y,'move');
 for(let i=0;i<500&&marked.o;i++){tick(.1);if(at(marked.x,marked.y)===1||marked.boat)throw Error('Changed order entered water')}
 if(marked.o||marked.dryCorner!=null||dist(marked.x,marked.y,x,y)>35)throw Error('Changed order retained corner state or failed');
 let raw=JSON.parse(pack());for(let u of raw.u)delete u.dryCorner;if(!unpack(JSON.stringify(raw)))throw Error('Legacy save requires corner field');marked=byId.get(id);
 if(marked.dryCorner!=null)throw Error('Legacy save created unexpected corner state');
 console.log('Changed order clears optional corner hint on arrival; legacy save without hint opens');
}
`)();
