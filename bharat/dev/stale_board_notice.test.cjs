const page=require('./page_stub.cjs'),assert=require('node:assert/strict');
(async()=>{
 for(const [w,h,touch] of [[390,844,true],[1366,768,false]]){
  const p=page(process.argv[2]||'.',{w,h,touch});await p.settle();const E=p.E;
  const r=E(`(()=>{
   let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
   newGame(0,1,0,2,true);while(S.dialogue?.length)dismissStory();started=true;paused=false;sel=[];mode=null;boxMode=false;menuPage='';dlg.open=false;layout();z=1.35;S.calm=1;
   const c=byId.get(56),a=byId.get(55);
   choose([c.i]);
   const near=scoutBoardIntent(units());
   if(!near?.ready||near.para.i!==a.i)throw Error('fixture must offer the nearby Para');
   // Move the intended Para out of range after the button was formed.
   a.x=a.px=c.x+SCOUT_BOARD_NEAR+20;a.y=a.py=c.y;rehash();
   const before=document.querySelector('#toast')?.textContent||'';
   scoutTransportAction('board-scout',a.i,c.i);
   const after=document.querySelector('#toast')?.textContent||'';
   return {after,still:gap(a,c)>SCOUT_BOARD_NEAR,aboard:!!carriedPara(a)};
  })()`);
  assert.equal(r.still,true,'intended group remains out of range');
  assert.equal(r.aboard,false,'intended group did not board');
  assert.match(r.after,/no longer nearby/i,'stale press names distance, not a different passenger');
  assert.doesNotMatch(r.after,/already aboard/i,'does not claim another group is aboard');
 }
 console.log('stale board notice: specific distance wording on both viewports PASS');
})().catch(e=>{console.error(e);process.exit(1)});
