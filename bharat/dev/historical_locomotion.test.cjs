const fs=require('node:fs'),assert=require('node:assert/strict'),path=require('node:path');
const src=fs.readFileSync(path.join(__dirname,'historical_locomotion.js'),'utf8');
new Function('assert',`
 const TAU=Math.PI*2,YK=1.3,SOLDIER=.65,D=Math.floor,clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
 const faceStep=(from,to,limit)=>from+clamp(Math.atan2(Math.sin(to-from),Math.cos(to-from)),-limit,limit);
 const S={t:0};let paused=false;const VIPS=['surya','parimal'],x={};
 const PAST=Object.fromEntries(['uhorse','qasim','ucamel','eleph','dahir','surya','parimal'].map(k=>[k,{r:{idle:[0,2],walk:[2,8],attack:[10,3],...(['eleph','dahir'].includes(k)?{panic:[13,4]}:{})}}]));
 const ROYAL_WAGON={r:{idle:[0,1],walk:[1,4]}};
 const mountedPositions=(a,b,line)=>[[0,0],[-19,-10],[19,-10]].map(([dx,dy],j)=>({j,x:a+Math.cos(line)*dx+Math.sin(line)*dy,y:b+(Math.sin(line)*dx-Math.cos(line)*dy)/YK}));
 const calls=[],banners=[],pastFrame=(...a)=>calls.push(a),qasimBanner=(p)=>banners.push(p);
 `+src+`
 let u={k:'qasim',i:9,s:1,panic:0}; const original=JSON.stringify(u);
 const cache=new WeakMap();let p=historicalPose(cache,u,0,0,0,0),m=historicalMember(p,0,0,0,'qasim',0,0);
 p=historicalPose(cache,u,0,-.574*14/8,0,.1);m=historicalMember(p,0,0,-.574*14/8,'qasim',0,0);
 assert(Math.abs(m.phase-.125)<1e-8,'Projected source stride incorrect');
 const phase=m.phase;
 p=historicalPose(cache,u,0,-.574*14/8,1.5,.2);m=historicalMember(p,0,0,-.574*14/8,'qasim',1.5,0);
 assert(!p.moving&&!m.moving&&p.line===0,'Stopped formation orbits');
 assert.equal(m.phase,phase);
 p=historicalPose(cache,u,0,-.574*14/8,1.5,.2);m=historicalMember(p,0,0,-.574*14/8,'qasim',1.5,0);
 assert.equal(m.phase,phase,'Repeated-time step drift');
 p=historicalPose(cache,u,200,200,0,.3);m=historicalMember(p,0,200,200,'qasim',0,0);
 assert(!m.moving&&p.reset,'Teleport is not animation distance');
 for(let i=0;i<10;i++)drawHistoricalMotion(u,i,0,Math.PI/2,i/60,9);
 assert.equal(calls.length,30);assert.equal(banners.length,10);
 assert.equal(calls.filter(a=>a[1]==='qasim').length,10);assert.equal(calls.filter(a=>a[1]==='uhorse').length,20);
 assert(calls.some(a=>a[3]==='walk'),'No actual cavalry locomotion');
 assert.equal(JSON.stringify(u),original,'Unit state changed by rendering');
 const elephant={i:27,k:'eleph',s:0,panic:1};calls.length=0;drawHistoricalMotion(elephant,0,0,0,0,9);drawHistoricalMotion(elephant,0,0,0,.1,9);
 assert.equal(calls[0][4],calls[1][4],'Stationary elephant marches under panic');
 drawHistoricalMotion(elephant,0,-.574*8,0,.2,9);assert(calls[2][4]!==calls[1][4],'Moving panic not distance-driven');
 const lady={k:'surya',i:15,s:0};calls.length=0;drawHistoricalMotion(lady,0,0,0,0,9);drawHistoricalMotion(lady,1,0,Math.PI/2,.1,9);assert.equal(calls[1][3],'walk');
 S.t=0;let w={a:lady,x:0,y:0,yaw:Math.PI/2};let row=historicalWagonMotion(w,0);assert.equal(row.act,'idle');
 S.t=.1;w.x=5;row=historicalWagonMotion(w,0);assert.equal(row.act,'walk');
 S.t=.2;w.yaw=0;row=historicalWagonMotion(w,0);assert.equal(row.act,'idle');let b=row.bearing;
 S.t=.3;row=historicalWagonMotion(w,0);assert.equal(row.bearing,b,'Carriage pivots while stopped');
 const h={bearing:0};assert.equal(historicalBearing(h,.55*TAU/16),0);assert.equal(historicalBearing(h,.65*TAU/16),1);assert.equal(historicalBearing(h,.45*TAU/16),1);
 console.log('Historical visual-only projected footfall, stop/turn, teleport, Qasim escort/banner, panic, royals, isolated carriage and hysteresis PASS');
 `)(assert)
