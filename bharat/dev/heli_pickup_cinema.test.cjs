const assert=require('node:assert/strict'),fs=require('fs');
const e=fs.readFileSync('bharat/index.html','utf8').split('<script id=engine>')[1].split('</script>')[0];
new Function('assert',e+`
function setup(){
 newGame(0,1,0,2,true);seen.fill(1);
 const h=S.u.find(v=>v.k==='heli'&&v.s===0),P=S.u.filter(v=>v.k==='para'&&v.s===0).slice(0,2);
 assert(pickupDuration(h,P)===PICKUP_TIME);assert(dropGround(h.x+25,h.y-40));
 const orig=P.map(p=>[p.x,p.y]),ids=P.map(p=>p.i),hid=h.i,roster=S.u.length,dest=[h.x+25,h.y-40];
 assert.equal(airdrop(P,...dest),2);
 assert.equal(h.rope.t,-PICKUP_TIME);assert.equal(h.rope.pickup,PICKUP_TIME);
 return {hid,ids,orig,roster,dest}
}
let q=setup(),h=byId.get(q.hid),P=q.ids.map(i=>byId.get(i)),anchor=[h.x,h.y];
for(let i=0;i<8;i++){ropeThink(h,.1);for(const p of P)ropePassenger(p,.1)}
assert.deepEqual([h.x,h.y],anchor);assert(P.every((p,i)=>p.fly?.rope===h.i&&rideDry(p.x,p.y)&&gap(p,h)<dist(...q.orig[i],...anchor)));
assert(unpack(pack()));h=byId.get(q.hid);P=q.ids.map(i=>byId.get(i));assert(h.rope.t<0&&P.every(p=>p.fly?.pickup===PICKUP_TIME));
for(let i=0;i<120;i++){if(h.rope)ropeThink(h,.1);for(const p of P)if(p.fly)ropePassenger(p,.1)}
assert(!h.rope&&P.every(p=>!p.fly&&p.dropT>S.t&&rideDry(p.x,p.y)));assert.equal(S.u.length,q.roster);
q=setup();h=byId.get(q.hid);P=q.ids.map(i=>byId.get(i));h.hp=0;for(const p of P)ropePassenger(p,.1);
assert(P.every((p,i)=>!p.fly&&p.x===q.orig[i][0]&&p.y===q.orig[i][1]&&p.dropT>S.t));
q=setup();h=byId.get(q.hid);P=q.ids.map(i=>byId.get(i));for(const f of [h.rope,...P.map(p=>p.fly)]){delete f.pickup;f.t=.4}
assert(unpack(pack()));h=byId.get(q.hid);P=q.ids.map(i=>byId.get(i));assert(!h.rope.pickup);for(let i=0;i<120;i++){if(h.rope)ropeThink(h,.1);for(const p of P)if(p.fly)ropePassenger(p,.1)}assert(P.every(p=>!p.fly));

newGame(0,1,0,2,true);seen.fill(1);
h=S.u.find(v=>!v.s&&v.k==='heli');
P=S.u.filter(v=>!v.s&&v.k==='para');
const extra=spawn(0,'para',P[0].x,P[0].y);P.push(extra);
assert.equal(P.length,5);assert.equal(ropePlan(P).P.length,4);assert.equal(ropePlan(P).extra,1);
const extraPos=[extra.x,extra.y],n=S.u.length;assert.equal(airdrop(P,h.x+25,h.y-40),4);assert(!extra.fly);assert.deepEqual([extra.x,extra.y],extraPos);assert.equal(S.u.length,n);
// Older saved five-passenger flight is not truncated by the new reservation rule.
extra.fly={...P[0].fly,safeX:extra.x,safeY:extra.y};assert(unpack(pack()));assert(byId.get(extra.i).fly?.rope===h.i);
console.log('Actual campaign rope action: landing wait, grounded approach, save/reload, clean flight, destroyed carrier, older flight descriptor pass')
`)(assert);
