// Actual original Map2 approach/escort engine orders. Measures whether either
// princess could be drawn behind the newly taller central shrine in the
// standard Normal/Hard route; no position, health, resource or roster fixtures.
const fs=require('fs');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
global.toast=()=>{};
global.reseed=s=>{let seed=s;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296}};
new Function(e+`function run(d,seed){
 reseed(seed);newGame(0,d,0,2,true);N(0).autoLv=3;
 let h=royalHome(),K=king(),f=byId.get(S.sc.fort),ids=S.u.filter(v=>!v.s&&v.k==='para').map(v=>v.i),
 P=()=>S.u.filter(u=>ids.includes(u.i)&&u.hp>0),A=()=>S.u.filter(u=>!u.s&&!civ(u.k)&&!VIPS.includes(u.k)&&u.k!=='dahir'&&armed(u.k)&&u.hp>0),
 phase=0,actAt=0,near=0,hide=0,minY=Infinity;
 for(let i=0;i<9000&&!S.sc.safe&&S.won==null;i++){
  tick(.1);
  for(let u of S.u.filter(u=>['surya','parimal'].includes(u.k))){
   if(Math.abs(u.x-f.x)<31&&Math.abs(u.y-f.y)<80){near++;minY=Math.min(minY,u.y-f.y);if(u.y<=f.y+4)hide++}
  }
  if(S.t<actAt)continue;actAt=S.t+5;let X=S.sc;
  if(phase===0){if(!X.dahirMet){send(A(),K.x+20,K.y+40,'attack');continue}phase=1;send(P(),h.x,h.y+65,'move')}
  if(phase===1&&X.dahirSafe){phase=2;send(P(),f.x+10,f.y+55,'move')}
  if(phase===2&&X.met){phase=3;send(P(),h.x,h.y+65,'move')}
 }
 console.log(JSON.stringify({d,seed,safe:S.sc.safe,near,hide,minY,royals:S.u.filter(u=>['surya','parimal'].includes(u.k)).map(u=>u.hp)}));
 if(!S.sc.safe||hide||S.u.filter(u=>['surya','parimal'].includes(u.k)).some(u=>u.hp!==120))throw Error('rescue route visual overlap or health regression')
};for(let d of [1,2])for(let seed of [1337,2027])run(d,seed)`)()
