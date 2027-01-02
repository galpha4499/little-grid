const fs=require('fs'),h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
const baseline=e.replace("u.o?.a==='go'&&wl[cell(a,b)]||u.k==='citizen'","u.k==='citizen'");
if(e===baseline)throw Error('Gate corner patch absent');
const fixture=`{
let result=[];
for(let [x,y] of [[250,220],[700,220],[550,670],[550,970],[850,220],[1000,220]]){
 newGame(0,1,0,2,true);S.calm=1;S.tut=null;S.dialogue=[];Object.assign(S.sc,{dahirMet:1,dahirSafe:1,met:1,safe:1,united:1,rally:1e9});
 S.u=S.u.filter(u=>!u.s);for(let b of S.b)if(b.s===1)b.cd=1e9;N(0).res.oil=9999;N(0).dry=0;
 let P=S.u.filter(u=>['para','scout','truck','tank','heli'].includes(u.k)),ids=P.map(u=>u.i);send(P,x,y,'move');
 let target=P.map(u=>[u.o.x,u.o.y]),done=[],badWall=0,wet=0,saved=false;
 for(let t=0;t<1500;t++){
  tick(.1);
  for(let i=0;i<P.length;i++){let u=P[i];if(!u.o&&done[i]==null)done[i]=dist(u.x,u.y,...target[i]);if(!flies(u.k)&&wl[cell(u.x,u.y)]&&!step(domain(u),cell(u.x,u.y)))badWall++;if(!flies(u.k)&&(at(u.x,u.y)===1||u.boat))wet++}
  if(P.some(u=>u.dryCorner!=null&&u.y>1140&&u.y<1200)&&!saved){if(!unpack(pack()))throw Error('Corner save invalid');P=ids.map(i=>byId.get(i));for(let b of S.b)if(b.s===1)b.cd=1e9;saved=true}
  if(P.every(u=>!u.o))break
 }
 result.push({x,y,time:S.t,stuck:P.filter(u=>u.o).length,max:Math.max(...done.filter(Number.isFinite)),badWall,wet,saved,dead:P.filter(u=>u.hp<=0).length});
}
return result
}`;
let old=new Function(baseline+fixture)(),now=new Function(e+fixture)();
if(old.filter(r=>r.badWall&&r.max>50).length<4)throw Error('Known gate-wall repro absent '+JSON.stringify(old));
if(now.some(r=>r.badWall||r.wet||r.dead||r.stuck||r.max>15)||!now.some(r=>r.saved))throw Error('Gate-wall recovery failed '+JSON.stringify(now));
console.log('Baseline',JSON.stringify(old));console.log('Patched',JSON.stringify(now));
