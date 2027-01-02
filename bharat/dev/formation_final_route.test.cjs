const fs=require('fs'),h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0],old=e.replace('if(order)order.routeFinal=1;','');if(old===e)throw Error('Final-route latch absent');
for(const m of h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))new Function(m[1]);
const grid=`
{
newGame(0,1,0,1);while(openingLocked())dismissStory();N(0).res.oil=9999;N(0).dry=0;let P=S.u.filter(u=>u.k==='para'||u.k==='scout'),start=P.map(u=>[u.x,u.y]),bad=[],stucks=[],n=0,maxError=0;
for(let y=675;y<1170;y+=80)for(let x=100;x<1090;x+=80){
 if(at(x,y)!==0||!step(0,cell(x,y)))continue;
 P.forEach((u,i)=>{[u.x,u.y]=start[i];u.o=null;u.boat=0;u.pace=0;delete u.dryCorner});fields.clear();send(P,x,y,'move');let done=new Map();n+=P.length;
 for(let t=0;t<1500;t++){budget=15;for(let u of P){if(!u.o)continue;let o=u.o;if(go(u,o.x,o.y,.1,o.gx,o.gy)){done.set(u.i,dist(u.x,u.y,o.x,o.y));give(u,null)}if(at(u.x,u.y)===1||u.boat)throw Error('Dry unit entered water')}if(P.every(u=>!u.o))break}
 P.forEach((u,i)=>{let q=done.get(u.i);if(q>10)bad.push([x,y,i,q]);else if(u.o)stucks.push([x,y,i]);if(Number.isFinite(q))maxError=Math.max(maxError,q)})
}
return {n,bad,stucks,maxError}
}
`;
let before=new Function(old+grid)(),after=new Function(e+grid)();
if(before.n!==414||before.stucks.length<17||after.stucks.length||after.bad.length)throw Error('Formation final-route regression '+JSON.stringify({before,after}));
console.log('414 exact direct routes: baseline '+before.stucks.length+' stuck, '+before.bad.length+' >10 error; candidate all arrive, max error '+after.maxError.toFixed(2));
const game=`
{
let result=[];
for(let [x,y] of [[500,835],[580,915],[820,915],[260,995],[900,1075],[660,915]]){
 newGame(0,1,0,1);while(openingLocked())dismissStory();S.calm=1;S.tut=null;N(0).res.oil=9999;N(0).dry=0;let P=S.u.filter(u=>u.k==='para'||u.k==='scout'),ids=P.map(u=>u.i);send(P,x,y,'move');
 let target=P.map(u=>[u.o.x,u.o.y]),done=[],saved=false;
 for(let t=0;t<1500;t++){tick(.1);if(P.some(u=>u.o?.routeFinal)&&!saved){let id=P.find(u=>u.o?.routeFinal).i;if(!unpack(pack()))throw Error('Final-route save invalid');P=ids.map(i=>byId.get(i));if(!byId.get(id).o?.routeFinal)throw Error('Final route hint lost');saved=true}
  for(let i=0;i<P.length;i++){let u=P[i];if(!u.o&&done[i]==null)done[i]=dist(u.x,u.y,...target[i]);if(at(u.x,u.y)===1||u.boat)throw Error('Wet full tick')}
  if(P.every(u=>!u.o))break
 }
 result.push({x,y,left:P.filter(u=>u.o).length,time:S.t,saved,maxError:Math.max(...done.filter(Number.isFinite))})
}
return result
}
`;
for(let r of new Function(e+game)()){if(r.left||!r.saved||r.maxError>12)throw Error('Full tick route failed '+JSON.stringify(r));console.log('Full tick '+r.x+','+r.y+': six arrive '+r.time.toFixed(1)+'s after save, max arrival error '+r.maxError.toFixed(2))}
new Function(e+`
{
 newGame(0,1,0,1);while(openingLocked())dismissStory();S.calm=1;S.tut=null;N(0).res.oil=9999;N(0).dry=0;let P=S.u.filter(u=>u.k==='para'||u.k==='scout');send(P,820,915,'move');
 let u=null;for(let i=0;i<1000&&!u;i++){tick(.1);u=P.find(v=>v.o?.routeFinal)}
 if(!u)throw Error('No actual final-route state');
 let id=u.i,prior=u.o;send([u],800,1030,'move');if(u.o===prior||u.o.routeFinal)throw Error('Redirect retained old final-route hint');
 let raw=JSON.parse(pack());for(let v of raw.u)if(v.o)delete v.o.routeFinal;if(!unpack(JSON.stringify(raw)))throw Error('Legacy save without route hint fails');
 u=byId.get(id);for(let i=0;i<600&&u.o;i++)tick(.1);if(u.o)throw Error('Redirected order stalled');
 console.log('Redirect drops old hint; legacy save without hint opens and completes redirected order');
}
`)();
