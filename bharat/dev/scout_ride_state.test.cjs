// Engine-only state/route regression for the fictional scout/Para transport; UI Board eligibility is tested separately.
const fs=require('fs'),assert=require('assert/strict'),h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
for(const m of h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))new Function(m[1]);
assert(e.includes('BHARAT_SCOUT_RIDE_STATE_V1'));
const scenario=`
function setup(map){newGame(0,1,0,map,true);while(S.dialogue?.length)dismissStory();S.calm=1;S.tut=null;S.sc.next=1e9;N(0).res.oil=9999;N(0).dry=0}
function pair(){let p=S.u.filter(u=>u.s===0&&u.k==='para'),c=S.u.filter(u=>u.s===0&&u.k==='scout');let pairs=c.flatMap(scout=>p.map(para=>({scout,para,d:gap(scout,para)}))).filter(z=>rideDry(z.scout.x,z.scout.y)&&rideDry(z.para.x,z.para.y)).sort((a,b)=>a.d-b.d);assert(pairs.length&&pairs[0].d<=45);return pairs[0]}
function mount(para,scout){give(para,null);para.ride=scout.i;syncScoutRides();rehash();assert(carriedPara(para)&&scoutPassenger(scout)===para);assert.equal(para.x,scout.x);assert.equal(para.y,scout.y)}
function dry(u){assert(rideDry(u.x,u.y)&&!u.boat,'Ground transport must retain legal land cells')}
for(const map of [1,2]){
 setup(map);let {para,scout}=pair();para.hp-=20;let ids=[para.i,scout.i],hp=para.hp,pop=popOf(0),count=S.u.length;
 // Explicit state mirrors Board API: retain identities and population while suppressing independent command and scene participation.
 const [firstX,firstY]=[para.x,para.y];give(para,{a:'go',x:para.x+60,y:para.y,atk:false});para.post=[firstX,firstY];para.explore=1;mount(para,scout);
 assert.equal(para.hp,hp);assert.equal(S.u.length,count);assert.equal(popOf(0),pop);assert(!para.o&&!para.post&&!para.explore);
 assert(!force(0).includes(para)&&force(0).includes(scout)&&!dropBase(para));
 let nearby=[];around(scout.x,scout.y,100,u=>nearby.push(u.i));assert(nearby.includes(scout.i)&&!nearby.includes(para.i));
 give(para,{a:'go',x:300,y:1000});send([para],300,1000,'move');assert(!para.o);
 hurt(para,10,null,1);assert.equal(para.hp,hp,'Carried group not an independent game target');
 fog();let vision=Array.from(vis);let prior=S.u;S.u=S.u.filter(u=>u!==para);fog();S.u=prior;assert.deepEqual(Array.from(vis),vision,'No independent visibility while aboard');rehash();
 // Drive actual existing scout route across the river. Real ticks, no interpolated passenger travel.
 let [x,y]=map===1?[188,735]:[528,650];assert(rideDry(x,y));send([scout],x,y,'move');let target=[scout.o.x,scout.o.y],saved=false,n=0,wet=0,maxError=0;
 for(;n<1000&&scout.o;n++){
  tick(.1);assert(scout.hp>0&&para.hp===hp);assert.equal(para.ride,scout.i);assert.equal(para.x,scout.x);assert.equal(para.y,scout.y);assert.equal(para.mv,0);assert(!para.o);
  if(at(scout.x,scout.y)===1||at(para.x,para.y)===1||scout.boat||para.boat)wet++;
  if(!saved&&scout.y<940&&scout.y>650){assert(unpack(pack()));[para,scout]=ids.map(i=>byId.get(i));assert(carriedPara(para)&&scoutPassenger(scout)===para);saved=true}
 }
 assert(saved&&!wet&&scout.hp>0&&!scout.o);assert(dist(scout.x,scout.y,...target)<8);assert.equal(para.i,ids[0]);assert.equal(para.hp,hp);
 let spot=scoutReleaseSpot(scout);assert(spot&&rideDry(...spot));assert(releaseScoutRide(para,scout));rehash();assert(!carriedPara(para)&&!scoutPassenger(scout));assert.equal(para.i,ids[0]);assert.equal(para.hp,hp);assert(!para.o);dry(para);assert(force(0).includes(para));assert(gap(para,scout)<48);
 console.log('Map'+map+': real occupied scout bridge route and mid-route save '+(n/10).toFixed(1)+'s, dry shared position, original group/HP, legal disembark');
 // Fresh state carrier disappears during a full simulation update; same Para survives and gains ordinary control.
 setup(map);({para,scout}=pair());ids=[para.i,scout.i];hp=para.hp;mount(para,scout);let atCar=[scout.x,scout.y];scout.hp=0;tick(.1);
 para=byId.get(ids[0]);assert(para&&para.hp===hp&&!carriedPara(para)&&!byId.has(ids[1]));dry(para);assert(dist(para.x,para.y,...atCar)<48);assert.equal(S.u.filter(u=>u.i===ids[0]).length,1);
 assert(unpack(pack()));assert(byId.get(ids[0])&&!carriedPara(byId.get(ids[0])));
 // Two groups are legal; a corrupt third reference must eject without duplicate or lost groups.
 setup(map);({para,scout}=pair());mount(para,scout);const [other,third]=S.u.filter(u=>u.s===0&&u.k==='para'&&u!==para);assert(other&&third);let raw=JSON.parse(pack());raw.u.find(u=>u.i===other.i).ride=scout.i;
 assert(unpack(JSON.stringify(raw)));scout=byId.get(scout.i);assert.equal(groundPassengers(scout).length,2);assert(groundPassengers(scout).every(u=>[para.i,other.i].includes(u.i)));
 raw=JSON.parse(pack());raw.u.find(u=>u.i===third.i).ride=scout.i;assert(unpack(JSON.stringify(raw)));scout=byId.get(scout.i);
 const keep=S.u.filter(u=>carriedPara(u)&&u.ride===scout.i);assert.equal(keep.length,2);assert(scoutPassenger(scout)===keep[0]);
 const candidates=[para.i,other.i,third.i],ejected=candidates.map(id=>byId.get(id)).find(u=>!carriedPara(u));assert(ejected&&ejected.hp>0);dry(ejected);assert(candidates.every(id=>S.u.filter(u=>u.i===id).length===1));
 raw=JSON.parse(pack());const q=raw.u.find(u=>u.i===keep[0].i);q.ride=9999999;assert(unpack(JSON.stringify(raw)));let orphan=byId.get(q.i);assert(!carriedPara(orphan));dry(orphan);assert.equal(orphan.hp,q.hp);
 raw=JSON.parse(pack());raw.u.find(u=>u.i===orphan.i).ride='invalid';assert(unpack(JSON.stringify(raw)));assert(!carriedPara(byId.get(orphan.i)));
 // Load of a valid relationship with stale impossible ground/airborne display fields cleans these, not HP or ID.
 setup(map);({para,scout}=pair());mount(para,scout);raw=JSON.parse(pack());let stale=raw.u.find(u=>u.i===para.i);Object.assign(stale,{att:1,boat:1,rope:{invalid:true},o:{a:'go',x:600,y:805}});assert(unpack(JSON.stringify(raw)));para=byId.get(para.i);assert(carriedPara(para)&&!para.att&&!para.boat&&!para.rope&&!para.o&&para.hp===stale.hp);
 raw=JSON.parse(pack());for(let u of raw.u)delete u.ride;assert(unpack(JSON.stringify(raw)));assert(S.u.every(u=>!carriedPara(u)));
 console.log('Map'+map+': carrier removal, two retained, third rejected, orphan/malformed relationship, and legacy no-field save restore without clone');
}
// Isolate existing royal contact gates after cleared guards: a carrier alone cannot satisfy Para contact or escort.
setup(2);let {para,scout}=pair(),k=king();S.sc.royalGuard=[];
const royalPos=(v,target)=>{const pos=snap(0,target.x+25,target.y+30);v.x=v.px=pos[0];v.y=v.py=pos[1]};royalPos(scout,k);royalPos(para,k);mount(para,scout);royalStory();assert(!S.sc.dahirMet);assert(releaseScoutRide(para,scout));rehash();royalStory();assert(S.sc.dahirMet);
let ladies=S.u.filter(v=>VIPS.includes(v.k));royalPos(scout,ladies[0]);royalPos(para,ladies[0]);mount(para,scout);S.sc.met=0;delete S.sc.escortPara;followRoyalPair(S.sc,ladies);assert(!S.sc.met&&!S.sc.escortPara);assert(releaseScoutRide(para,scout));rehash();followRoyalPair(S.sc,ladies);assert(S.sc.met&&S.sc.escortPara===para.i);
console.log('Existing royal contact and escort ignore carried group, resume for same group after dry release');
`;
let seed=1337,prev=Math.random;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};try{new Function('assert',e+scenario)(assert)}finally{Math.random=prev}
