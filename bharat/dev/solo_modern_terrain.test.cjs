// Explicit solo non-attacking moves: modern expedition units avoid impassable forest and mountains.
const fs=require('fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
const body=`{
const result={};
for(const k of ['para','citizen','truck','atgm']){
 const sum=result[k]={orders:0,blocked:0,wet:0,unfinished:0,far:[],maxError:0,saved:0,time:0};
 for(let map of [1,2])for(let seed=1;seed<=12;seed++){
  let n=seed;Math.random=()=>{n=(n*1664525+1013904223)>>>0;return n/4294967296};
  newGame(0,1,0,map,true);while(openingLocked())dismissStory();
  S.calm=1;S.tut=null;S.dialogue=[];
  // Map 2 engineers are available without changing the opening Map 1 restrictions.
  if(map===2)Object.assign(S.sc,{dahirMet:1,dahirSafe:1,met:1,safe:1,united:1,rally:1e9});
  else if(k==='citizen'){S.sc.secured[0]=1;S.sc.worksPending=0;}
  S.u=S.u.filter(u=>!u.s);for(let b of S.b)if(b.s===1)b.cd=1e9;
  N(0).res.oil=9999;N(0).dry=0;
  let u=S.u.find(u=>u.k==='scout');if(!u)throw Error('Missing starting scout');
  u.k=k;u.hp=maxHp(0,k);const id=u.i,choices=[];
  for(let y=map===1?670:340;y<(map===1?1160:1380);y+=40)for(let x=120;x<1050;x+=50)if(at(x,y)===0&&step(0,cell(x,y)))choices.push([x,y]);
  let saved=false;
  const check=()=>{
   tick(.1);u=byId.get(id);if(!u)throw Error(k+' disappeared on map '+map);
   if(!step(domain(u),cell(u.x,u.y))&&ground[cell(u.x,u.y)]>1)sum.blocked++;
   if(at(u.x,u.y)===1||u.boat)sum.wet++;
   if(!saved&&u.dryCorner!=null&&u.o?.a==='go'){
    const dest=[u.o.x,u.o.y,u.dryCorner];
    if(!unpack(pack()))throw Error('Corner recovery save invalid');
    u=byId.get(id);if(!u||!u.o)throw Error('Order lost on save');
    if(u.o.x!==dest[0]||u.o.y!==dest[1]||u.dryCorner!==dest[2])throw Error('Corner recovery changed on save');
    for(let b of S.b)if(b.s===1)b.cd=1e9;
    saved=true;sum.saved++;
   }
  };
  for(let j=0;j<5;j++){
   const p=choices[D(Math.random()*choices.length)];send([u],...p,'move');
   if(!u.o||u.o.a!=='go')throw Error('Move order rejected for '+k);
   for(let i=0;i<20+j*7;i++)check();
  }
  const dest=choices[D(Math.random()*choices.length)];send([u],...dest,'move');
  const point=[u.o.x,u.o.y];let finished=false;
  for(let t=0;t<1600;t++){
   check();
   if(!u.o){finished=true;sum.time+=t;const err=dist(u.x,u.y,...point);sum.maxError=Math.max(sum.maxError,err);if(err>16)sum.far.push({map,seed,err});break;}
  }
  sum.orders++;if(!finished)sum.unfinished++;
 }
 sum.maxError=+sum.maxError.toFixed(2);
}
return result}`;
const result=new Function(e+body)();
console.log(JSON.stringify(result));
let saved=0;
for(const [k,r] of Object.entries(result)){
 assert.equal(r.orders,24,k+' orders');
 assert.equal(r.blocked,0,k+' entered impassable forest/mountain');
 assert.equal(r.wet,0,k+' entered water');
 assert.equal(r.unfinished,0,k+' unfinished moves');
 assert.deepEqual(r.far,[],k+' abandoned destination');
 assert(r.maxError<=16,k+' arrival error');
 saved+=r.saved;
}
assert(saved>0,'corner recovery survives save/load');
