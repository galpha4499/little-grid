// Existing real escort contact/select/save/replacement/delivery, and the real
// marker paint function with recorded coordinates. No browser-layout claim.
const fs=require('fs'),path=require('path'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'../..');
(async()=>{
 for(const [w,h,touch] of [[390,844,true],[844,390,true],[1366,768,false]]){
  const p=require('./page_stub.cjs')(root,{w,h,touch});await p.settle();
  const E=p.E;
  E("dlg.open&&dlg.close();newGame(0,1,0,1);started=true;paused=false;while(openingLocked())dismissStory();");
  const emit=`(()=>{let calls=[],g={};for(const k of ['save','restore','translate','scale','beginPath','roundRect','fill','stroke','moveTo','lineTo','closePath','fillText'])g[k]=(...a)=>calls.push([k,...a]);g.measureText=()=>({width:65});const shown=drawRoyalEscortMark(1,g);return {shown,calls}})()`;
  assert.equal(E(emit).shown,false,'Map1 never marks a royal escort');
  E("newGame(0,1,0,2,true);started=true;paused=false;sel=[];mode=null;S.dialogue=[];look(king().x,king().y);fog();paintFog()");
  assert.equal(E(emit).shown,false,'King contact is not princess escort');
  E(`(()=>{
   const X=S.sc,L=S.u.filter(u=>VIPS.includes(u.k)),P=S.u.filter(u=>u.k==='para'&&u.s===0);
   X.dahirMet=X.dahirSafe=1;
   // Controlled phase/location: the original contact function chooses the
   // actual nearest valid Para ID, no fixture assignment injected.
   const a=P[0];a.x=a.px=L[0].x-15;a.y=a.py=L[0].y+10;rehash();followRoyalPair(X,L);
   if(X.escortPara!==a.i)throw Error('Contact did not assign nearby Para');
   look(a.x,a.y);fog();paintFog();draw(1);
  })()`);
  const id=E('S.sc.escortPara'),pre=E('pack()');
  let r=E(emit);assert(r.shown);assert.equal(r.calls.filter(c=>c[0]==='fillText'&&c[1]==='Royal escort').length,1);
  const anchor=r.calls.find(c=>c[0]==='translate').slice(1),expected=E(`(()=>{const p=byId.get(${id}),q=eased.get(p);return [q.x,q.y+17*clamp(1/z,.55,2)]})()`);
  assert.equal(JSON.stringify(anchor),JSON.stringify(expected),'Exactly the painted Para group anchor');
  assert.equal(E('pack()'),pre,'Marker has no save/simulation effect');
  E(`choose([${id}]);ui(true)`);assert(E(emit).shown,'Selected assigned group still marked');
  E("choose([S.u.find(u=>u.k==='para'&&u.s===0&&u.i!==S.sc.escortPara).i])");assert(E(emit).shown,'Different selection leaves assigned group marker');
  E(`(()=>{const p=byId.get(${id});S.reveal=0;vis[tcell(p.x,p.y)]=0})()`);assert.equal(E(emit).shown,false,'No reveal through fog');
  E('fog();paintFog()');assert(E(emit).shown);
  const raw=E('pack()');E('save()');assert(E('unpack(pack())'));assert.equal(E('S.sc.escortPara'),id);E(`(()=>{const p=byId.get(${id});look(p.x,p.y);fog();paintFog();draw(1)})()`);assert(E(emit).shown,'Existing saved ID restores marker');
  // The draw guard hides the stale lost squad immediately; real follow then
  // reassigns to another grounded Para actually in contact with the sisters.
  E(`(()=>{const a=byId.get(${id});a.hp=0})()`);assert.equal(E(emit).shown,false);
  E(`(()=>{const L=S.u.filter(u=>VIPS.includes(u.k)),b=S.u.find(u=>u.k==='para'&&u.s===0&&u.hp>0);
   b.x=b.px=L[0].x-15;b.y=b.py=L[0].y+10;rehash();followRoyalPair(S.sc,L);look(b.x,b.y);fog();paintFog();draw(1)
  })()`);
  assert.notEqual(E('S.sc.escortPara'),id);assert(E(emit).shown,'Actual nearby replacement marked');
  E('byId.get(S.sc.escortPara).fly={}');assert.equal(E(emit).shown,false,'Airborne assignment excluded');E('delete byId.get(S.sc.escortPara).fly');
  // Actual board/disembark (the original assignment stays until the next
  // follow tick; no false marker while it is carried).
  E(`(()=>{const a=byId.get(S.sc.escortPara),s=S.u.find(u=>u.s===0&&u.k==='scout');
   s.x=s.px=a.x+8;s.y=s.py=a.y;rehash();
   if(boardScout(a,s))throw Error('Cannot board fixture scout');
  })()`);assert.equal(E(emit).shown,false,'Carried assignment invisible');
  E(`(()=>{const a=byId.get(S.sc.escortPara),s=byId.get(a.ride);
   if(disembarkScout(s,a))throw Error('Cannot disembark fixture scout');look(a.x,a.y);fog();paintFog();draw(1);
  })()`);assert(E(emit).shown,'Disembarked existing living assignment marked');
  // Old save with no assignment must not invent one in the renderer.
  E('delete S.sc.escortPara;save();unpack(pack())');assert.equal(E(emit).shown,false);
  E(`(()=>{const L=S.u.filter(u=>VIPS.includes(u.k));followRoyalPair(S.sc,L);const a=byId.get(S.sc.escortPara);look(a.x,a.y);fog();paintFog();draw(1)})()`);
  assert(E(emit).shown,'Actual reacquisition restores marker');
  E('S.u.find(u=>VIPS.includes(u.k)).hp=0');assert.equal(E(emit).shown,false,'Lost daughter clears label');
  E('S.u.find(u=>VIPS.includes(u.k)).hp=120;S.sc.safe=1');assert.equal(E(emit).shown,false,'Delivered pair clears label');
  E('S.sc.safe=0;S.test=1');assert.equal(E(emit).shown,false,'Legacy practice excluded');
  console.log(w+'x'+h+': real contact, same rendered anchor, selected/unselected, no-fog, save, loss/replacement, actual board/disembark and delivery PASS');
 }
 const patch=fs.readFileSync(path.join(root,'bharat/dev/patch.py'),'utf8');assert(patch.includes("run_path('bharat/dev/royal_escort_marker.py')['apply_royal_escort_marker']"));
 process.exit(0);
})().catch(e=>{console.error(e);process.exit(1)});
