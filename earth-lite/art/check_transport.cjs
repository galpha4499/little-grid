const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const current=process.argv[2],older=process.argv[3];if(!current||!older)throw Error('Usage: check_transport.cjs candidate.html old-v20.html');
const source=p=>fs.readFileSync(p,'utf8').split('<script id=engine>')[1].split('</script>')[0],
sha=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const oldRaw=new Function(source(older)+`
 let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
 newGame(0,1);return pack();
`)();
console.log('INPUT',sha(current),'OLD',sha(older));
new Function('assert','oldRaw',source(current)+`
const ids=L=>L.map(u=>u.i),dry=u=>roadDry(u.x,u.y)&&!u.boat,alive=u=>u&&u.hp>0&&byId.get(u.i)===u;
const restore=()=>{const raw=pack();assert(unpack(raw));return raw};
let seed=1337;
function reset(){seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};newGame(0,1);S.calm=1;N(0).autoLv=0;seen.fill(1)}
function integrity(){assert.equal(new Set(S.u.map(u=>u.i)).size,S.u.length,'duplicate unit ids');for(const u of S.u)if(isRiding(u))assert(u.ride&&riders(byId.get(u.ride)).includes(u),'orphan relationship')}
function ticks(n){for(let i=0;i<n;i++)tick(.1)}
function fixture(){
 for(let y=1060;y<=1440;y+=20)for(let x=260;x<=940;x+=20){
  if(!roadDry(x,y))continue;
  for(let j=0;j<16;j++){let a=j*TAU/16,p={x,y},q={x:x+Math.cos(a)*280,y:y+Math.sin(a)*280/YK};
   if(q.y<1000||!roadLink(p,q))continue;
   let valid=[];for(let d of [8,12,16,20])for(let k=0;k<16;k++){let a=k*TAU/16,b={x:x+Math.sin(a)*d,y:y+Math.cos(a)*d/YK};if(roadLink(p,b)&&valid.every(v=>gap(v,b)>=7))valid.push(b)}
   if(valid.length>=5)return {p,q,valid};
  }
 }throw Error('no connected dry fixture');
}
function unitsAt(type,n){
 const f=fixture(),carrier=spawn(0,type,f.p.x,f.p.y),P=f.valid.slice(0,n).map(q=>spawn(0,'sf',q.x,q.y));
 rehash();return {f,carrier,P};
}
const signature=u=>[u.i,u.k,u.s,u.hp,u.x,u.y];
assert(unpack(oldRaw),'legacy v20 unmoved save loads');const old=JSON.parse(oldRaw),current=JSON.parse(pack());
assert.deepEqual(current.u.map(signature),old.u.map(signature));assert.equal(current.t,old.t);assert.equal(current.seq,old.seq);assert(!S.u.some(isRiding));integrity();
console.log('Legacy v20 unmoved save: identical unit IDs/kinds/team/HP/coords/time/seq, no invented ride PASS');
for(const type of ['scout','atgm']){
 reset();let {f,carrier:c,P}=unitsAt(type,3),cid=c.i,pid=ids(P),health=P.map(u=>u.hp);
 // Explicit player movement may opportunistically substitute one nearby carrier for up to two SF groups.
 send(P,f.q.x,f.q.y,'move',true);let first=riders(c);assert.equal(first.length,2,type+' two automatic seats');assert(first.every(u=>u.rideRoad));assert.equal(P.filter(isRiding).length,2);assert.equal(P.filter(u=>!isRiding(u)).length,1);
 let boarded=ids(first);
 assert(!stow(P.find(u=>!isRiding(u)),c),'third seat rejected');assert(!stow(first[0],c),'duplicate rejected');
 ticks(5);assert(riders(c).length===2);assert(gap(c,f.p)>0,'carrier travels normally before save');integrity();
 restore();c=byId.get(cid);P=pid.map(i=>byId.get(i));assert.deepEqual(ids(riders(c)),boarded);assert(P.every((u,i)=>u.hp===health[i]));integrity();
 let n=0;for(;n<500&&riders(c).length;n++)tick(.1);assert.equal(riders(c).length,0,'automatic dry arrival unload '+type);assert(gap(c,f.q)<38,'must reach destination after reload: '+gap(c,f.q));assert(P.every((u,i)=>alive(u)&&u.hp===health[i]&&dry(u)));integrity();
 console.log(type+' explicit move, 2 seats, third/duplicate rejected, real midroad save, dry unload after '+n/10+'s PASS');
 reset();({f,carrier:c,P}=unitsAt(type,3));for(const u of P.slice(0,2))assert(stow(u,c));const rr=ids(P.slice(0,2));c.hp=0;ticks(1);for(const id of rr){const u=byId.get(id);assert(u&&alive(u)&&dry(u)&&!isRiding(u),'destroyed carrier releases existing on dry land')};integrity();
 restore();assert(rr.every(id=>alive(byId.get(id))&&!isRiding(byId.get(id))));console.log(type+' deleted carrier save/reload, surviving original groups and dry exits PASS');
}
// Isolate transport lifecycle. The progression test is separate; fixture groups here are actual engine units.
reset();let {f,carrier:h,P}=unitsAt('heli',5),hid=h.i,pids=ids(P),hp=P.map(u=>u.hp);
let booked=ropeStart(P,f.q.x,f.q.y,hid);assert.equal(booked,4,'air capacity');assert.equal(riders(h).length,0,'no teleport aboard at command');assert.equal(P.filter(u=>u.ropePickup===hid).length,4);
restore();h=byId.get(hid);P=pids.map(i=>byId.get(i));assert.equal(P.filter(u=>u.ropePickup===hid).length,4,'pending pickup survives save');
let n=0;for(;n<150&&h.rope?.phase!=='flight';n++)tick(.1);assert.equal(h.rope?.phase,'flight');assert.equal(riders(h).length,4,'four boarded before flight');
ticks(2);assert.equal(h.rope?.phase,'flight');let airborne=ids(riders(h));const phase=pack();assert(unpack(phase));h=byId.get(hid);P=pids.map(i=>byId.get(i));assert.deepEqual(ids(riders(h)),airborne);assert.equal(h.rope.phase,'flight');integrity();
for(let i=0;i<180&&h.rope;i++)tick(.1);assert(!h.rope&&riders(h).length===0);assert(P.every((u,i)=>alive(u)&&u.hp===hp[i]&&dry(u)));assert(P.filter(u=>u.dropT>S.t).length===4);assert(P.every(u=>!u.ropePickup));integrity();restore();assert(pids.every(i=>alive(byId.get(i))&&!isRiding(byId.get(i))));console.log('Helicopter 4-seat, fifth excluded, pickup/midflight reload, same identity/HP, dry independent release, cooldown PASS');
// Carrier removed before boarded; pending groups must not stay permanently locked.
reset();({f,carrier:h,P}=unitsAt('heli',4));hid=h.i;assert.equal(ropeStart(P,f.q.x,f.q.y,hid),4);h.hp=0;ticks(2);assert(P.every(u=>alive(u)&&!isRiding(u)&&!u.ropePickup&&dry(u)));restore();console.log('Helicopter removed at pickup clears all pending reservations PASS');
// Commands are bound to one craft, no remote drops or use of the old teleport action.
reset();({f,carrier:h,P}=unitsAt('heli',2));
const other=spawn(0,'heli',P[0].x,P[0].y);
assert.equal(ropePlan(P,h.i).craft,h);assert.equal(airdrop(P,f.q.x,f.q.y),0);
const loc=tcell(f.q.x,f.q.y);seen[loc]=0;assert.equal(ropeStart(P,f.q.x,f.q.y,h.i),0);seen[loc]=1;
let wet=snap(2,1100,1100);assert.equal(ropeStart(P,...wet,h.i),0);
give(h,{a:'go',x:100,y:100});assert(!ropePlan(P,h.i));assert.equal(ropeStart(P,f.q.x,f.q.y,h.i),0);assert(!other.rope);
give(h,null);assert.equal(ropeStart(P,f.q.x,f.q.y,h.i),2);abortRope(h);
assert(P.every(u=>!u.ride&&!u.ropePickup&&!u.dropT));assert(!h.rope);
assert.equal(ropeStart(P,f.q.x,f.q.y,h.i),2);
for(let i=0;i<80&&h.rope?.phase!=='flight';i++)tick(.1);
assert.equal(h.rope.phase,'flight');ticks(2);abortRope(h);assert.equal(h.rope.phase,'return');
ticks(45);assert(!h.rope&&P.every(u=>alive(u)&&!u.ride&&dry(u)));integrity();
console.log('Chosen aircraft, unseen/water target, cancellation before boarding, return and cooldown PASS');
reset();({f,carrier:h,P}=unitsAt('heli',2));assert.equal(ropeStart(P,f.q.x,f.q.y,h.i),2);
for(let i=0;i<80&&h.rope?.phase!=='flight';i++)tick(.1);
assert.equal(riders(h).length,2);h.hp=0;tick(.1);assert(P.every(u=>alive(u)&&!u.ride&&dry(u)));integrity();
console.log('Air transport loss at a dry landing site releases both original squads PASS');
reset();({f,carrier:h,P}=unitsAt('atgm',2));const census=popOf(0);
send(P,f.q.x,f.q.y,'move',true);assert.equal(riders(h).length,2);
assert.equal(popOf(0),census);let foe=spawn(1,'troops',h.x+54,h.y);vis[tcell(foe.x,foe.y)]=1;tick(.1);
assert(P.every(u=>!u.ride&&dry(u)));assert.equal(popOf(0),census);
reset();({f,carrier:h,P}=unitsAt('atgm',2));give(h,{a:'go',x:f.q.x,y:f.q.y});
send(P,f.q.x,f.q.y,'move',true);assert(!riders(h).length&&P.every(p=>p.o?.a==='go'));
console.log('On-contact release, unchanged population and respect for prior vehicle orders PASS');

// Mixed move lists retain each unit identity and a destination on its own domain.
reset();const p=fixture(),sf=spawn(0,'sf',p.p.x,p.p.y),hel=spawn(0,'heli',p.p.x+3,p.p.y),sea=snap(2,1200,1100),boat=spawn(0,'boat',...sea);rehash();assert(at(boat.x,boat.y)===1);
send([sf,boat,hel],p.q.x,p.q.y,'move',true);
assert(sf.o?.a==='go'&&boat.o?.a==='go'&&hel.o?.a==='go','mixed list all ordinary move');
assert(at(sf.o.x,sf.o.y)!==1,'land order stays dry');assert(at(boat.o.x,boat.o.y)===1,'naval order stays sea');
assert(Number.isFinite(hel.o.x)&&Number.isFinite(hel.o.y));integrity();restore();assert([sf.i,boat.i,hel.i].every(i=>alive(byId.get(i))&&byId.get(i).o?.a==='go'));console.log('Mixed land/sea/air ordinary command + save same IDs, distinct valid domain destinations PASS');
`)(assert,oldRaw);
