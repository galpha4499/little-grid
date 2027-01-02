const fs=require('fs'),h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
const old=e.replace('eligible(u)&&L.some(v=>gap(v,u)<ROYAL_CONTACT)','eligible(u)&&(X.met||L.some(v=>gap(v,u)<ROYAL_CONTACT))');
if(old===e)throw Error('Local replacement patch absent');
const run=`{
let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};newGame(0,1,0,2,true);S.calm=1;S.tut=null;S.dialogue=[];let X=S.sc,h=royalHome(),K=king();Object.assign(X,{dahirMet:1,dahirSafe:1});K.x=h.x;K.y=h.y;S.u=S.u.filter(u=>!u.s);for(let b of S.b)if(b.s===1)b.cd=1e9;N(0).res.oil=9999;N(0).dry=0;
let L=S.u.filter(u=>VIPS.includes(u.k)),P=S.u.filter(u=>u.k==='para'),a=P[0],b=P[1],ids=L.map(u=>u.i),bid=b.i;a.x=L[0].x-20;a.y=L[0].y+10;story();if(X.escortPara!==a.i||!X.met)throw Error('Contact not acquired');const pursuit=X.pursuit,raid=X.pursuitIds?.slice();a.hp=0;let start=L.map(u=>[u.x,u.y]);for(let i=0;i<100;i++)tick(.1);
let drift=L.map((u,i)=>dist(u.x,u.y,...start[i])),assigned=X.escortPara,orders=L.map(u=>u.o?.escort||0),distance=b&&gap(b,L[0]),safe=X.safe;
if(!assigned){
 if(!X.met||X.pursuit!==pursuit||JSON.stringify(X.pursuitIds)!==JSON.stringify(raid))throw Error('Rescue progress altered');
 if(!unpack(pack()))throw Error('Waiting rescue save failed');X=S.sc;L=ids.map(i=>byId.get(i));b=byId.get(bid);for(let c of S.b)if(c.s===1)c.cd=1e9;
 // Reissue order from the actual saved position. No teleport of the replacement squad.
 send([b],L[0].x-12,L[0].y+16,'move');let reached=false,waiting=true,maxGap=gap(...L),approach=0,home=royalHome();
 for(let j=0;j<1200;j++){tick(.1);if(!X.escortPara){if(L.some(u=>u.o?.escort))throw Error('Escort order while waiting');}else{if(X.escortPara!==b.i||!L.some(u=>gap(b,u)<ROYAL_CONTACT))throw Error('Remote or wrong replacement');if(!reached){reached=true;approach=S.t}if(L.every(u=>gap(b,u)<30))break}}
 if(!reached)throw Error('Replacement never reached carriage');
 send([b],home.x,home.y+40,'move');
 for(let j=0;j<1500&&!X.safe;j++){tick(.1);maxGap=Math.max(maxGap,gap(...L));if(L.some(u=>at(u.x,u.y)===1||u.boat))throw Error('Wet royal escort')}
 if(!X.safe||!X.united)throw Error('Replacement return failed '+JSON.stringify({safe:X.safe,maxGap}));
 return {drift,assigned,orders,distance,safe,approach,returned:S.t,maxGap};
}
return {drift,assigned,orders,distance,safe}
}`;
const before=new Function(old+run)(),after=new Function(e+run)();if(!before.assigned||Math.min(...before.drift)<100||after.assigned||Math.max(...after.drift)>Math.min(...before.drift)/3||after.orders.some(Boolean)||!after.returned)throw Error(JSON.stringify({before,after}));console.log(JSON.stringify({before,after}));
