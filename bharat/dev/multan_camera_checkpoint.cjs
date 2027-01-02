// Real played checkpoint: no synthetic unit, sight or completed mission state.
const fs=require('node:fs'),assert=require('node:assert/strict');
const e=fs.readFileSync('bharat/index.html','utf8').split('<script id=engine>')[1].split('</script>')[0];
new Function('assert','save',e+`
let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
newGame(0,1,0,2,true);while(S.dialogue?.length)dismissStory();N(0).autoLv=3;
const h=royalHome(),K=king(),ids=S.u.filter(v=>!v.s&&v.k==='para').map(v=>v.i),P=()=>S.u.filter(u=>ids.includes(u.i)&&u.hp>0),A=()=>S.u.filter(u=>!u.s&&!civ(u.k)&&!VIPS.includes(u.k)&&u.k!=='dahir'&&armed(u.k)&&u.hp>0);
let next=0;
for(let i=0;i<4500&&!S.sc.dahirSafe&&S.won==null;i++){
 tick(.1);
 if(S.sc.dahirSafe)break;
 while(S.dialogue?.length)dismissStory();
 if(S.t<next)continue;next=S.t+5;
 if(!S.sc.dahirMet)send(A(),K.x+20,K.y+40,'attack');else send(P(),h.x,h.y+65,'move');
}
assert(S.sc.dahirSafe&&!S.sc.met&&S.dialogue?.some(d=>d.text===MULTAN_RESCUE));
while(S.dialogue[0]?.text!==MULTAN_RESCUE)dismissStory();
assert(seen[tcell(byId.get(S.sc.fort).x,byId.get(S.sc.fort).y)]);save(pack())
`)(assert,s=>fs.writeFileSync(process.argv[2],s));
