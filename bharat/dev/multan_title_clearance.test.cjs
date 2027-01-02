const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
;(async()=>{
 const root=process.argv[2]||'.',h=fs.readFileSync(root+'/bharat/index.html','utf8');
 assert(h.includes('BHARAT_MULTAN_TITLE_CLEARANCE_V1'));
 const p=page(root,{w:390,h:844,touch:true});await p.settle();const E=p.E;
 E(`let seedTitle=1337;Math.random=()=>{seedTitle=(seedTitle*1664525+1013904223)>>>0;return seedTitle/4294967296};
 newGame(0,1,0,2,true);started=true;paused=false;sel=[];mode=null;layout();
 let homeTitle=royalHome(),kingTitle=king(),fortTitle=byId.get(S.sc.fort),idsTitle=S.u.filter(v=>!v.s&&v.k==='para').map(v=>v.i),
 paraTitle=()=>S.u.filter(u=>idsTitle.includes(u.i)&&u.hp>0),armyTitle=()=>S.u.filter(u=>!u.s&&!civ(u.k)&&!VIPS.includes(u.k)&&u.k!=='dahir'&&armed(u.k)&&u.hp>0),phaseTitle=0,actTitle=0,contactTitle=0;
 for(let i=0;i<1100&&S.won==null&&!S.sc.safe;i++){
   tick(.1);if(S.sc.met&&!contactTitle)contactTitle=S.t;if(contactTitle&&S.t-contactTitle>.6)break;
   if(S.t<actTitle)continue;actTitle=S.t+1;
   if(phaseTitle===0){if(!S.sc.dahirMet){send(armyTitle(),kingTitle.x+20,kingTitle.y+40,'attack');continue}phaseTitle=1;send(paraTitle(),homeTitle.x,homeTitle.y+65,'move')}
   if(phaseTitle===1&&S.sc.dahirSafe){phaseTitle=2;send(paraTitle(),fortTitle.x+10,fortTitle.y+55,'move')}
   if(phaseTitle===2&&S.sc.met){phaseTitle=3;send(paraTitle(),homeTitle.x,homeTitle.y+65,'move')}
 }
 z=2.45;look(fortTitle.x,fortTitle.y+10);fog();paintFog();ui(true)`);
 assert(E('S.sc.met&&currentRoyalEscort()&&royalCarriagePair(1)'),'Actual escort contact and visual carriage');
 const state=JSON.parse(E(`(()=>{const before=pack(),f=byId.get(S.sc.fort),oldT=x.translate,oldF=x.fillText,ev=[],pair=royalCarriagePair(1),p=currentRoyalEscort();let off=[];
  x.translate=function(a,b){off=[a,b];return oldT.call(x,a,b)};
  x.fillText=function(t,...a){if(t==='Multan Sun Temple'||t==='Royal escort')ev.push([t,off.slice()]);return oldF.call(x,t,...a)};
  try{draw(1)}finally{x.translate=oldT;x.fillText=oldF}
  return JSON.stringify({ev,fort:[f.x,f.y],cart:[pair.x,pair.y],escort:[p.x,p.y],pack:pack()===before,court:[paintCache.get('north-multan-sun-court-v1').width,paintCache.get('north-multan-sun-court-v1').height],spire:[sunTempleCache.canvas.width,sunTempleCache.canvas.height]})
 })()`));
 const title=state.ev.find(v=>v[0]==='Multan Sun Temple'),badge=state.ev.find(v=>v[0]==='Royal escort');
 assert(title&&badge&&state.pack);assert.deepEqual(title[1],[state.fort[0],state.fort[1]-69]);
 assert(state.cart[1]>state.fort[1]+30&&state.cart[1]-title[1][1]>90,'Actual royal carriage now far from title');
 assert(Math.abs(title[1][1]-badge[1][1])>80,'Independent badge clear of temple title');
 assert.deepEqual(state.court,[444,384]);assert.deepEqual(state.spire,[132,180]);
 E('newGame(0,1,0,2,false);started=true;S.reveal=1;layout()');
 assert(E(`(()=>{const f=byId.get(S.sc.fort),before=pack(),old=x.translate,p=[];x.translate=function(a,b){p.push([a,b]);return old.call(x,a,b)};try{plate(f)}finally{x.translate=old};return p.some(([a,b])=>a===f.x&&b===f.y+48)&&pack()===before})()`),'Legacy southern court original title');
 const r=page(root,{w:390,h:844,touch:true,fail:/grandTemple|deviTemple/});await r.settle();
 r.E('newGame(0,1,0,2,true);started=true;S.reveal=1;layout()');
 assert(r.E(`(()=>{const f=byId.get(S.sc.fort),before=pack(),old=x.translate,p=[];drawPastFort(f);x.translate=function(a,b){p.push([a,b]);return old.call(x,a,b)};try{plate(f)}finally{x.translate=old};return !sunTempleCache.monumental&&p.some(([a,b])=>a===f.x&&b===f.y+48)&&pack()===before})()`),'Old small optional-art fallback original title');
 console.log('Multan title clearance: actual royal contact/carriage and escort badge on 390×844, title above tower, exact old cache/state; legacy/fallback original lower title PASS',JSON.stringify(state));
})().catch(e=>{console.error(e);process.exit(1)});
