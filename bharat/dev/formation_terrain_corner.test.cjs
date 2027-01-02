const fs=require('fs'),h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
const prior=e.replace("||routeOrder&&!routeOrder.atk&&ground[cell(a,b)]>1",'');
if(prior===e)throw Error('Terrain corner guard absent');
const body=`{
let records=[];for(let map of [1,2])for(let seed of [100,333,777,1337,2027,3341,5581,9470]){
let n=seed;Math.random=()=>{n=(n*1664525+1013904223)>>>0;return n/4294967296};
newGame(0,1,0,map,true);while(openingLocked())dismissStory();S.calm=1;S.tut=null;S.dialogue=[];if(map===2)Object.assign(S.sc,{dahirMet:1,dahirSafe:1,met:1,safe:1,united:1,rally:1e9});S.u=S.u.filter(u=>!u.s);for(let b of S.b)if(b.s===1)b.cd=1e9;N(0).res.oil=9999;N(0).dry=0;
let P=S.u.filter(u=>!civ(u.k)&&!royalUnit(u)),ids=P.map(u=>u.i),targets=[],bad=[],wet=0,wall=0,terrain=0,saved=false;
const verify=()=>{for(let u of P)if(!flies(u.k)){let c=cell(u.x,u.y);if(at(u.x,u.y)===1||u.boat)wet++;if(wl[c]&&!step(domain(u),c))wall++;if(ground[c]>1&&!step(domain(u),c))terrain++}};
let choices=[];for(let y=map===1?670:340;y<(map===1?1160:1380);y+=40)for(let x=120;x<1050;x+=50)if(at(x,y)===0&&step(0,cell(x,y)))choices.push([x,y]);
for(let j=0;j<5;j++){let p=choices[D(Math.random()*choices.length)];targets.push(p);send(P,...p,'move');for(let i=0;i<20+j*7;i++){tick(.1);verify()}if(j===2){if(!unpack(pack()))throw Error('save invalid');P=ids.map(i=>byId.get(i));for(let b of S.b)if(b.s===1)b.cd=1e9;saved=true}}
let dest=choices[D(Math.random()*choices.length)];send(P,...dest,'move');targets.push(dest);let point=P.map(u=>[u.o.x,u.o.y]),done=[];
for(let t=0;t<1600;t++){tick(.1);verify();for(let i=0;i<P.length;i++)if(!P[i].o&&done[i]==null)done[i]=dist(P[i].x,P[i].y,...point[i]);if(P.every(u=>!u.o))break}
for(let i=0;i<P.length;i++)if(P[i].o||P[i].hp<=0||done[i]>16)bad.push({k:P[i].k,id:P[i].i,o:P[i].o,xy:[P[i].x,P[i].y],err:done[i],hp:P[i].hp});
records.push({map,seed,n:P.length,targets,bad,wet,wall,terrain,time:S.t,maxError:Math.max(...done.filter(Number.isFinite)),saved});
}return records}`;
let before=new Function(prior+body)(),after=new Function(e+body)(),reduce=a=>({orders:a.reduce((n,r)=>n+r.n,0),bad:a.flatMap(r=>r.bad),wet:a.reduce((n,r)=>n+r.wet,0),wall:a.reduce((n,r)=>n+r.wall,0),terrain:a.reduce((n,r)=>n+r.terrain,0),maxError:Math.max(...a.map(r=>r.maxError)),saves:a.filter(r=>r.saved).length});
let b=reduce(before),a=reduce(after);
if(b.bad.length!==1||b.bad[0].k!=='scout'||b.bad[0].err<100||a.bad.length||a.wet||a.wall||a.terrain||a.maxError>16||a.saves!==16)throw Error(JSON.stringify({b,a,after}));
console.log(JSON.stringify({before:b,after:a,knownRepro:after.find(r=>r.map===2&&r.seed===3341)}));
