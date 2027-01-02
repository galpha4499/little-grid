const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
function run(file,d,use){
 const e=fs.readFileSync(file,'utf8').split('<script id=engine>')[1].split('</script>')[0];
 return new Function('assert','d','use','digestPack',e+`
 let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
 newGame(0,d,0,2,true);while(S.dialogue?.length)dismissStory();N(0).autoLv=3;
 let h=royalHome(),K=king(),f=byId.get(S.sc.fort),camp=cities(1)[0],ids=S.u.filter(v=>!v.s&&v.k==='para').map(v=>v.i),P=()=>S.u.filter(u=>ids.includes(u.i)&&u.hp>0),A=()=>S.u.filter(u=>!u.s&&!civ(u.k)&&!VIPS.includes(u.k)&&u.k!=='dahir'&&armed(u.k)&&u.hp>0),phase=0,actAt=0,secured=false,cap=0,maxHeli=0,safe=0,contact=0;
 for(let i=0;i<9000&&S.won==null;i++){
  tick(.1);while(S.dialogue?.length)dismissStory();maxHeli=max(maxHeli,helicopterCount(0));
  if(use&&!secured&&S.sc.dahirSafe&&typeof riversideIntent==='function'&&riversideIntent(P())){let old=popCap(N(0));assert(secureRiverside(P()));secured=true;cap=popCap(N(0))-old;contact=S.t;}
  if(S.t<actAt)continue;actAt=S.t+5;let X=S.sc;
  if(phase===0){if(!X.dahirMet){send(A(),K.x+20,K.y+40,'attack');continue}phase=1;send(P(),h.x,h.y+65,'move')}
  if(phase===1&&X.dahirSafe){phase=2;if(use&&!secured){send(P(),590,875,'move');phase=15}else send(P(),f.x+10,f.y+55,'move')}
  if(phase===15){if(secured){phase=2;send(P(),f.x+10,f.y+55,'move')}else send(P(),590,875,'move')}
  if(phase===2&&X.met){phase=3;send(P(),h.x,h.y+65,'move')}
  if(phase===3&&X.safe){phase=4;safe=S.t;send(A(),camp.x,camp.y+55,'attack')}
  if(phase===4){if(camp.s===0&&cities(1).length){camp=cities(1)[0];send(A(),camp.x,camp.y+55,'attack')}let reserve=A().filter(u=>gap(u,h)<250&&(!u.o||u.o.a!=='hit')&&u.k!=='heli');if(reserve.length>=3)send(reserve,camp.x,camp.y+55,'attack');if(camp.hp<=0){let near=A().filter(u=>['inf','at','foot','horse'].includes(cls(u.k))&&gap(camp,u)<180&&!u.o);if(near.length)send(near,camp.x,camp.y+10,'move')}}
 }
 assert(S.won===0,'Campaign must win '+d+' '+use+' phase='+phase+' t='+S.t);assert(S.sc.safe&&S.sc.dahirSafe);assert.equal(cities(1).length,0);assert(maxHeli<=3);if(use)assert(secured&&cap>0);
 return {d,use,t:S.t,safe,contact,cap,maxHeli,hash:digestPack(pack()),royals:[king().hp,...S.u.filter(u=>VIPS.includes(u.k)).map(u=>u.hp)]};
 `)(assert,d,use,s=>crypto.createHash('sha256').update(s).digest('hex'));
}
const [candidate,baseline]=process.argv.slice(2);for(const d of [1,2]){const a=run(candidate,d,false),b=run(baseline,d,false);assert.equal(a.hash,b.hash);console.log('Unused exact:',JSON.stringify(a));console.log('Used:',JSON.stringify(run(candidate,d,true)))}
