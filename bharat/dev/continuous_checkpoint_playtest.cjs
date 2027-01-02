const fs=require('fs'),vm=require('vm');
let h=fs.readFileSync('bharat/index.html','utf8'),engine=h.split('<script id=engine>')[1].split('</script>')[0];
let seed=+process.argv[2]||1337,s0=seed;const M=Object.create(Math);for(const k of Object.getOwnPropertyNames(Math))M[k]=Math[k];M.random=()=>{s0=(s0+0x6D2B79F5)|0;let t=Math.imul(s0^s0>>>15,1|s0);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}
const ctx={Math:M,console,toast(){}};vm.createContext(ctx);
new vm.Script(engine+`
const ts=()=>S.t.toFixed(1), alive=()=>S.u.filter(u=>u.s===0&&u.hp>0),foes=()=>S.u.filter(u=>u.s===1&&u.hp>0),army=()=>alive().filter(u=>armed(u.k)&&!royalUnit(u)&&u.k!=='citizen'),paras=()=>army().filter(u=>u.k==='para'),count=(L)=>L.reduce((o,u)=>(o[u.k]=(o[u.k]||0)+1,o),{}),nowPhase=()=>goal()?.t||'none';
function ck(v,m){if(!v)throw Error(m)}
function resume(){ck(unpack(pack()),'save/reload failure at '+ts())}
function read(){let n=S.dialogue?.length||0;while(S.dialogue?.length)dismissStory();return n}
function log(kind){console.log(kind,ts(),nowPhase(),JSON.stringify(count(army())),foes().length,N(0).res.oil.toFixed(1))}
function point(L,p,mode='attack'){if(L.length&&p)send(L,p.x,p.y+38,mode)}
function reinforcement(){
 const b=built(0,'barracks').find(b=>!b.as);
 if(b&&b.q.length<3&&paras().length<10&&!why(0,'u','para',b))order(b,'u','para');
}
function m1(diff){
 newGame(0,diff,0,1); read();let phase=-1,last=-100,resaved=false,pledgeSave=false,readyAt=0,seenStatus='',lastReport=-999;
 for(let i=0;i<10000&&S.won==null&&!S.sc.complete;i++){
   let X=S.sc,V=arrivalVillages(),p=X.secured[0]?X.resourceTime?2:1:0;
   if(p!==phase){phase=p;log('m1 stage '+phase);point(army(),V[p===2?1:0]);last=S.t;}
   if(arrivalWorksPending()&&!pledgeSave){pledgeSave=true;resume();X=S.sc;ck(arrivalWorksPending(),'pledge lost');}
   read();
   if(p===2&&!readyAt){readyAt=S.t;ck(N(0).rate.oil>0&&N(0).rate.metal>0,'reward before live supply');resume();}
   if(S.t-last>=9){let v=V[p===2?1:0];let enemies=foes(),nearestF=enemies.slice().sort((a,b)=>gap(a,v)-gap(b,v))[0];if(nearestF&&gap(nearestF,v)<220)point(army(),nearestF);else point(army(),v);last=S.t;}
   if(p!==0&&i%100===0)reinforcement();
   tick(.1);if(S.t-lastReport>=60){log('m1');lastReport=S.t}
 }
 log('m1 end');const summary={diff,time:S.t,complete:!!S.sc.complete,won:S.won,how:S.how,villages:arrivalVillages().map(v=>[Math.round(v.hp),Math.round(v.mx)]),oilRate:N(0).rate.oil,metalRate:N(0).rate.metal};
 if(S.sc.complete){resume();ck(S.sc.complete,'Map1 complete save lost');}
 return summary;
}
function m2(diff){
 newGame(0,diff,0,2,true);read();let phase=-1,last=-100,escortSave=false,royalSave=false,stageSave=false,lastReport=-999,pursuitSeen=false,lastCap=0;
 for(let i=0;i<18000&&S.won==null;i++){
   let X=S.sc,h=royalHome(),K=king(),L=S.u.filter(u=>VIPS.includes(u.k)),p=!X.dahirMet?0:!X.dahirSafe?1:!X.met?2:!X.safe?3:4;
   let target=p===0?K:p===1?h:p===2?L[0]:p===3?h:cities(1)[0];
   if(p!==phase){phase=p;log('m2 stage '+phase);last=-100;}
   if(X.dahirSafe&&!royalSave){royalSave=true;resume();X=S.sc}
   if(X.pursuit&&!escortSave){escortSave=true;let ids=X.pursuitIds.join();resume();ck(S.sc.pursuitIds.join()===ids,'pursuit save changed');}
   read();
   if(i%80===0)reinforcement();
   if(phase===4&&cities(1).length!==lastCap){lastCap=cities(1).length;last=-100;if(lastCap===1){resume();stageSave=true;}}
   if(S.t-last>=8){let A=army();if(target){
      if(p===3){let E=byId.get(S.sc.escortPara);let P=E&&E.hp>0&&E.s===0?[E]:paras();point(P,h,'move');point(A.filter(u=>!P.includes(u)),h,'attack')}
      else if(p===4){let guard=foes().filter(u=>gap(u,target)<190),focus=guard.sort((a,b)=>gap(a,target)-gap(b,target))[0];if(focus)point(A,focus);else if(target.hp>0){point(A,target,'attack');for(let u of A.filter(u=>gap(u,target)<U[u.k][7]+70))give(u,{a:'hit',id:target.i})}else point(A,target,'attack')}
      else point(A,target,p===1?'move':'attack');
   }last=S.t}
   tick(.1);
   if(S.t-lastReport>=60){log('m2');lastReport=S.t}
 }
 log('m2 end');let summary={diff,time:S.t,won:S.won,how:S.how,stage:phase,bases:cities(1).length,aliveRoyals:alive().filter(u=>royalUnit(u)).map(u=>[u.k,Math.round(u.hp)]),pursuitSave:escortSave,firstCaptureSave:stageSave};if(S.won===0){resume();ck(S.won===0,'winning world save lost')}return summary;
}
globalThis.run=(d)=>[m1(d),m2(d)];
`).runInContext(ctx);
let r=ctx.run(+process.argv[3]||1);console.log('RESULT '+JSON.stringify(r));
