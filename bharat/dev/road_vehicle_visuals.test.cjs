const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const src=fs.readFileSync(path.join(__dirname,'road_vehicle_visuals.js'),'utf8');
const file=fs.existsSync(path.join(__dirname,'../index.html'))?path.join(__dirname,'../index.html'):'/tmp/road-motion-v49/after.html',h=fs.readFileSync(file,'utf8');
assert(h.includes('const roadArt=campaignRoadVisual(u,k)?roadVehiclePose(u,a,b,yaw,t):null;'));
assert(h.includes('if(roadArt)drawRoadTrail(roadArt,t);')&&h.includes("else if(u.mv&&u.k!=='heli')"));
new Function('assert',`
 const TAU=Math.PI*2,VSIZE={scout:.85,general:.85};
 const S={sc:{},test:false,reveal:false};let water=false;
 const at=()=>water?1:0,tcell=()=>0,vis=[1],calls=[],puff=(...v)=>calls.push(v);
 `+src+`
 const u={i:4,k:'scout',s:0,mv:1},snapshot=JSON.stringify(u);
 assert(campaignRoadVisual(u,'scout'));assert(!campaignRoadVisual({...u,boat:true},'scout'));
 assert(!campaignRoadVisual({...u,s:1},'scout'));assert(!campaignRoadVisual(u,'heli'));S.test=true;assert(!campaignRoadVisual(u,'scout'));S.test=false;
 let p=roadVehiclePose(u,0,0,Math.PI/2,0);
 for(let i=1;i<=15;i++)p=roadVehiclePose(u,i*.7,0,Math.PI/2,i/60);
 assert(p.points.length>0);const first={...p.points[0]},before=p.points.length;
 // Stationary yaw correction must neither spawn nor move the old dust.
 p=roadVehiclePose(u,10.5,0,Math.PI/2+.8,.28);
 assert.equal(p.points.length,before);assert.deepEqual(p.points[0],first);
 const serialized=JSON.stringify(p);roadVehiclePose(u,10.5,0,0,.28);assert.equal(JSON.stringify(p),serialized,'Repeated-time render changed animation');
 for(let i=18;i<=42;i++)p=roadVehiclePose(u,10.5,-(i-17)*.7*.574,0,i/60);
 assert(p.points.some(q=>Math.abs(q.x-first.x)<1e-8&&Math.abs(q.y-first.y)<1e-8),'Old world-ground dust followed steering');
 assert(p.points.length<=ROAD_DUST_CAP);
 calls.length=0;drawRoadTrail(p,p.time);assert(calls.length>0&&calls.length<=ROAD_DUST_CAP);
 vis[0]=0;calls.length=0;drawRoadTrail(p,p.time);assert.equal(calls.length,0,'Fogged dust leaked');
 vis[0]=1;water=true;calls.length=0;drawRoadTrail(p,p.time);assert.equal(calls.length,0,'Dust on water');
 water=false;
 for(let i=43;i<90;i++)p=roadVehiclePose(u,p.x,p.y,0,i/60);
 assert.equal(p.points.length,0,'Stopped trail failed to settle');
 p=roadVehiclePose(u,p.x+200,p.y,0,1.5);assert.equal(p.points.length,0,'Teleport emitted trail');
 const v={bearing:0};assert.equal(roadBearing(v,.55*TAU/16),0);assert.equal(roadBearing(v,.65*TAU/16),1);assert.equal(roadBearing(v,.45*TAU/16),1);
 assert.equal(JSON.stringify(u),snapshot);
 console.log('Road visual hooks, scope, independent actual-travel dust, stop/turn stability, pause, fog/water, capped cache, re-entry, bearing hysteresis, no unit mutation PASS');
`)(assert);
