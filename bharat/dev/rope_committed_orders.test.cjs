const assert=require('node:assert/strict'),fs=require('fs');
const e=fs.readFileSync('bharat/index.html','utf8').split('<script id=engine>')[1].split('</script>')[0];
new Function('assert',e+`
newGame(0,1,0,2,true);seen.fill(1);
let h=S.u.find(v=>!v.s&&v.k==='heli'),P=S.u.filter(v=>!v.s&&v.k==='para'),f=P[0],g=P[1],idle=P[2];
const ids=[h.i,f.i,g.i,idle.i],dest=[h.x+25,h.y-40],commandOrder={a:'go',x:h.x+90,y:h.y+40};
assert.equal(airdrop([f,g],...dest),2);
assert(committedRope(h)&&committedRope(f)&&!committedRope(idle));
assert(h.rope.pickup&&f.fly.t<0);
give(f,commandOrder);give(h,commandOrder);assert(!f.o&&!h.o);
send([f,idle,h],commandOrder.x,commandOrder.y,'move',true);
assert(!f.o&&!h.o&&idle.o?.a==='go');
const group=JSON.stringify(idle.o);
give(idle,null);send([idle],commandOrder.x,commandOrder.y,'move',true);
assert.equal(JSON.stringify(idle.o),group,'reserved unit must not consume formation slot');
// Stop/null remains legal; does not cancel a committed flight.
give(f,null);give(h,null);assert(!f.o&&!h.o&&f.fly&&h.rope);
for(let i=0;i<7;i++){ropeThink(h,.1);ropePassenger(f,.1);ropePassenger(g,.1)}
assert(unpack(pack()));[h,f,g,idle]=ids.map(i=>byId.get(i));assert(h.rope.t<0&&f.fly.t<0);
send([f,g,idle,h],commandOrder.x,commandOrder.y,'move',true);assert(!f.o&&!g.o&&!h.o&&idle.o);
for(let i=0;i<120;i++){if(h.rope)ropeThink(h,.1);for(const p of [f,g])if(p.fly)ropePassenger(p,.1)}
assert(!h.rope&&!f.fly&&!g.fly&&!f.o&&!g.o&&!h.o);
assert(f.dropT>S.t&&g.dropT>S.t);
give(f,commandOrder);give(h,commandOrder);assert.equal(f.o,commandOrder);assert.equal(h.o,commandOrder);
// Noncampaign scope: fake old noncampaign flight descriptor is not excluded.
S.sc=null;f.fly={rope:h.i};h.rope={T:4,t:1};assert(!committedRope(h)&&!committedRope(f));
give(f,commandOrder);give(h,commandOrder);assert.equal(f.o,commandOrder);assert.equal(h.o,commandOrder);
console.log('Committed pickup/drop: direct and mixed orders, formation slots, null/Stop, save/reload, landing and noncampaign scope pass')
`)(assert);
