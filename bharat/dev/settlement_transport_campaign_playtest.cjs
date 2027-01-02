const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
function run(file,d,use,both=false,abandon=false){
 const e=fs.readFileSync(file,'utf8').split('<script id=engine>')[1].split('</script>')[0];
 return new Function('assert','d','use','digestPack','checkpoint','both','abandon',e+`
 let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
 newGame(0,d,0,2,true);while(S.dialogue?.length)dismissStory();N(0).autoLv=3;
 let h=royalHome(),K=king(),f=byId.get(S.sc.fort),camp=cities(1)[0],ids=S.u.filter(v=>!v.s&&v.k==='para').map(v=>v.i),P=()=>S.u.filter(u=>ids.includes(u.i)&&u.hp>0),A=()=>S.u.filter(u=>!u.s&&!civ(u.k)&&!VIPS.includes(u.k)&&u.k!=='dahir'&&armed(u.k)&&u.hp>0),phase=0,actAt=0,secured=false,river=false,detourEnded=false,cap=0,maxHeli=0,safe=0,contact=0,autoRiderPeak=0;
 for(let i=0;i<9000&&S.won==null;i++){
  tick(.1);autoRiderPeak=max(autoRiderPeak,S.u.filter(v=>v.autoRide).length);while(S.dialogue?.length)dismissStory();maxHeli=max(maxHeli,helicopterCount(0));
  if(both&&!river&&S.sc.dahirSafe&&riversideIntent(P())){assert(secureRiverside(P()));river=true}
  if(use&&!secured&&!detourEnded&&S.sc.safe&&typeof eastIntent==='function'){
   let intent=eastIntent(P());
   if(intent==='investigate'){checkpoint('pre-'+d,pack());let n=S.b.length;assert(investigateEast(P()));assert.equal(S.b.length,n);assert.equal(eastGuardAlive(),6);assert(!secureEast(P()));assert(!investigateEast(P()));checkpoint('occupied-'+d,pack());if(abandon){detourEnded=true;phase=4;send(A(),camp.x,camp.y+55,'attack')}}
   else if(intent==='secure'){let old=popCap(N(0));assert(secureEast(P()));secured=true;checkpoint('secured-'+d,pack());cap=popCap(N(0))-old;contact=S.t;assert.equal(S.b.filter(b=>b.riversideCivic===S.sc.eastLiberated&&b.k==='farm').length,2);assert(!secureEast(P()));phase=4;send(A(),camp.x,camp.y+55,'attack')}
  }
  if(S.t<actAt)continue;actAt=S.t+5;let X=S.sc;
  if(phase===0){if(!X.dahirMet){send(A(),K.x+20,K.y+40,'attack');continue}phase=1;send(P(),h.x,h.y+65,'move',true)}
  if(phase===1&&X.dahirSafe){if(both&&!river){phase=25;send(P(),590,875,'move',true)}else{phase=2;send(P(),f.x+10,f.y+55,'move',true)}}
  if(phase===25){if(river){phase=2;send(P(),f.x+10,f.y+55,'move',true)}else send(P(),590,875,'move',true)}
  if(phase===2&&X.met){phase=3;send(P(),h.x,h.y+65,'move',true)}
  if(phase===3&&X.safe){safe=S.t;if(use){phase=15;send(A(),850,920,'attack')}else{phase=4;send(A(),camp.x,camp.y+55,'attack')}}
  if(phase===15&&!secured)send(A(),850,920,'attack')
  if(phase===4){if(camp.s===0&&cities(1).length){camp=cities(1)[0];send(A(),camp.x,camp.y+55,'attack')}let reserve=A().filter(u=>gap(u,h)<250&&(!u.o||u.o.a!=='hit')&&u.k!=='heli');if(reserve.length>=3)send(reserve,camp.x,camp.y+55,'attack');if(camp.hp<=0){let near=A().filter(u=>['inf','at','foot','horse'].includes(cls(u.k))&&gap(camp,u)<180&&!u.o);if(near.length)send(near,camp.x,camp.y+10,'move')}}
 }
 assert(S.won===0,'Campaign must win '+d+' '+use+' phase='+phase+' t='+S.t);assert(S.sc.safe&&S.sc.dahirSafe);assert.equal(cities(1).length,0);assert(maxHeli<=3);if(use&&!abandon)assert(secured&&cap>0);if(abandon)assert(detourEnded&&S.sc.eastOccupation.length===6&&!S.sc.eastLiberated);if(both)assert(river&&S.sc.riversideLiberated&&S.sc.eastLiberated&&S.sc.riversideLiberated!==S.sc.eastLiberated);
 return {d,use,t:S.t,safe,contact,cap,maxHeli,hash:digestPack(pack()),both,abandon,autoRiderPeak,royals:[king().hp,...S.u.filter(u=>VIPS.includes(u.k)).map(u=>u.hp)]};
 `)(assert,d,use,s=>crypto.createHash('sha256').update(s).digest('hex'),(name,raw)=>{if(process.env.EAST_CHECKPOINT_DIR)fs.writeFileSync(process.env.EAST_CHECKPOINT_DIR+'/'+name+'.json',raw)},both,abandon);
}
const [candidate,baseline]=process.argv.slice(2);if(process.env.EAST_ABANDON){for(const d of [1,2])console.log('Abandoned optional encounter:',JSON.stringify(run(candidate,d,true,false,true)));}else if(process.env.EAST_BOTH){for(const d of [1,2])console.log('Both villages:',JSON.stringify(run(candidate,d,true,true)));}else for(const d of [1,2]){const a=run(candidate,d,false),b=run(baseline,d,false);assert.equal(a.hash,b.hash);console.log('Unused exact:',JSON.stringify(a));console.log('Used:',JSON.stringify(run(candidate,d,true)))}
