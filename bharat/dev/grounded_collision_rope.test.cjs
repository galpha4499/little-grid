// Full engine movement on Map 2, with enemy activity isolated, actual player scout move and legal helicopter deployment.
const fs=require('fs'),h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
const marker='||campaignActive()&&v.s===0&&v.fly?.rope',prior=e.replace(marker,'');if(prior===e)throw Error('Grounded rope collision marker absent');
const body=`{
let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
newGame(0,1,0,2,true);while(S.dialogue?.length)dismissStory();
S.calm=1;S.tut=null;S.u=S.u.filter(u=>!u.s);for(let b of S.b)if(b.s===1)b.cd=1e9;N(0).res.oil=9999;N(0).dry=0;
let U0=S.u.find(u=>u.i===56),p=S.u.find(u=>u.i===55),h=S.u.find(u=>u.i===61);
if(!U0||U0.k!=='scout'||!p||p.k!=='para'||!h||h.k!=='heli'||step(0,cell(680,1320))!==1)throw Error('Initial legal fixture changed');
send([U0],680,1320,'move');for(let i=0;i<600&&U0.o;i++)tick(.1);
if(U0.o||dist(U0.x,U0.y,680,1320)>5)throw Error('Actual scout order failed');
if(!dropReady(p)){send([h],p.x,p.y,'move');for(let i=0;i<600&&gap(h,p)>25;i++)tick(.1)}
for(let i=0;i<50;i++)tick(.1);
let dest=[U0.x+16,U0.y],start=[U0.x,U0.y];
if(!dropReady(p)||!dropGround(...dest)||airdrop([p],...dest)!==1)throw Error('Expected actual legal rope deployment');
let airborneMax=0,groundMax=0,roundtrip=false,airborneTicks=0,wet=0;const ids=[U0.i,p.i,h.i];
for(let i=0;i<100;i++){
 tick(.1);
 if(i===6&&p.fly){if(!unpack(pack()))throw Error('Midflight save failed');[U0,p,h]=ids.map(i=>byId.get(i));if(!p.fly||!h.rope)throw Error('Flight state lost');roundtrip=true}
 let d=dist(U0.x,U0.y,...start);if(p.fly){airborneTicks++;airborneMax=Math.max(airborneMax,d)}else groundMax=Math.max(groundMax,d);
 if(at(U0.x,U0.y)===1||U0.boat)wet++;
}
return {landed:!p.fly,roundtrip,airborneTicks,airborneMax,groundMax,wet};
}`;
const b=new Function(prior+body)(),a=new Function(e+body)();
if(!b.roundtrip||!a.roundtrip||!b.landed||!a.landed||b.airborneTicks!==a.airborneTicks||b.airborneMax<20||a.airborneMax>.1||a.groundMax<10||a.wet)throw Error(JSON.stringify({before:b,after:a}));
console.log(JSON.stringify({before:b,after:a}));
