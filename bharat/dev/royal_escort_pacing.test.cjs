// Actual complete royal rescue journey on both difficulties, both modes, saved midway.
// A/B is only the two new local escort movement hooks; same seeded world/commands.
const fs=require('fs'),assert=require('node:assert/strict');
const h=fs.readFileSync('bharat/index.html','utf8'),engine=h.split('<script id=engine>')[1].split('</script>')[0];
const old=engine.replace("if(u.k==='para'){s=escortMoveStep(u,vx/m,vy/m,s);if(!s)return false}",'').replace("if(u.k==='para'){ss=escortMoveStep(u,dx/m,dy/m,ss);if(!ss)return false}",'');
assert.notEqual(old,engine,'Pacing hooks missing');
global.toast=()=>{};
global.reseed=s=>{let seed=s;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296}};
const journey=`
return function run(d,seed,auto){
 reseed(seed);newGame(0,d,0,2,true);if(auto)N(0).autoLv=3;
 let h=royalHome(),K=king(),f=byId.get(S.sc.fort),ids=S.u.filter(v=>!v.s&&v.k==='para').map(v=>v.i),
 P=()=>S.u.filter(u=>ids.includes(u.i)&&u.hp>0),
 A=()=>S.u.filter(u=>!u.s&&!civ(u.k)&&!VIPS.includes(u.k)&&u.k!=='dahir'&&armed(u.k)&&u.hp>0),
 phase=0,kingHome=0,actAt=0,contact=0,maxGap=0,lateGap=0,apart=0,wet=0,unassigned=0,saved=false;
 for(let i=0;i<1500&&S.won==null&&!S.sc.safe;i++){
  tick(.1);let X=S.sc;
  if(X.met&&!X.safe){if(!contact)contact=S.t;const p=byId.get(X.escortPara);
   if(p){const L=S.u.filter(u=>VIPS.includes(u.k)&&u.hp>0);let g=max(...L.map(u=>gap(p,u)));
    maxGap=max(maxGap,g);if(S.t-contact>3)lateGap=max(lateGap,g);if(g>100)apart++;
    if(at(p.x,p.y)===1||p.boat||L.some(u=>at(u.x,u.y)===1||u.boat))wet++;
    if(!saved&&S.t-contact>=5){const id=p.i,raw=pack();if(!unpack(raw)||S.sc.escortPara!==id)throw Error('Saved assignment lost');
      X=S.sc;h=royalHome();K=king();f=byId.get(X.fort);saved=true;}
   }else unassigned++;
  }
  if(S.t<actAt)continue;actAt=S.t+(auto?5:1);
  if(phase===0){if(!X.dahirMet){send(A(),K.x+20,K.y+40,'attack');continue}phase=1;send(P(),h.x,h.y+65,'move')}
  if(phase===1&&X.dahirSafe){phase=2;kingHome=S.t;send(P(),f.x+10,f.y+55,'move')}
  if(phase===2&&X.met){phase=3;send(P(),h.x,h.y+65,'move')}
 }
 return {d,seed,auto,kingHome:+kingHome.toFixed(1),safe:!!S.sc.safe,t:+S.t.toFixed(1),contact:+contact.toFixed(1),saved,maxGap:+maxGap.toFixed(1),lateGap:+lateGap.toFixed(1),apart,wet,unassigned,royals:S.u.filter(u=>VIPS.includes(u.k)||u.k==='dahir').map(u=>u.hp)};
}`;
const prior=new Function(old+journey)(),candidate=new Function(engine+journey)();
for(const d of [1,2])for(const [seed,auto] of [[1337,false],[2027,true]]){
 const a=prior(d,seed,auto),b=candidate(d,seed,auto);
 assert(a.safe&&a.saved&&b.safe&&b.saved,JSON.stringify({a,b}));
 assert.deepEqual(b.royals,[840,120,120],'All royal HP preserved');
 assert.equal(b.wet,0);assert.equal(b.unassigned,0);
 assert(b.maxGap<=125&&b.lateGap<=90&&b.apart<=12,JSON.stringify(b));
 assert(b.maxGap<a.maxGap*.5&&b.apart<a.apart*.1,JSON.stringify({a,b}));
 assert(b.t<=a.t+5,JSON.stringify({a,b}));
 console.log('Actual escorted journey',JSON.stringify({before:a,after:b}));
}
// Controlled direct step check, isolated from combat: movement toward either
// lagging sister remains possible; no stale cap for wrong or missing groups.
new Function(engine+`
newGame(0,1,0,2,true);let X=S.sc,p=S.u.find(u=>u.k==='para'&&u.s===0),others=S.u.filter(u=>u.k==='para'&&u!==p&&u.s===0),L=S.u.filter(u=>VIPS.includes(u.k));
Object.assign(X,{dahirMet:1,dahirSafe:1,met:1,escortPara:p.i});
p.x=100;p.y=950;L[0].x=30;L[0].y=950;L[1].x=20;L[1].y=950;
const ck=(v,m)=>{if(!v)throw Error(m)};
ck(escortMoveStep(p,1,0,3)===0,'Away from lagging pair waits');
ck(escortMoveStep(p,-1,0,3)===3,'Redirect back to pair is unimpeded');
ck(escortMoveStep(others[0],1,0,3)===3,'Other Para unchanged');
ck(speedOf(p)===speedOf(others[0]),'No global speed change');
p.fly={};ck(escortMoveStep(p,1,0,3)===3,'Airborne not escort');delete p.fly;
L[1].hp=0;ck(escortMoveStep(p,1,0,3)===3,'Lost pair clears pace');L[1].hp=120;
X.safe=1;ck(escortMoveStep(p,1,0,3)===3,'Delivered pair releases pace');
console.log('Eligible/other/lost/delivered/redirect pace gates PASS');
`)();
