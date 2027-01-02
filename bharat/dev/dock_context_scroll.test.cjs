// Real controller selection/actions in both maps; DOM stand-in, not a CSS layout test.
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'../..');
(async()=>{
 for(const [w,h,touch] of [[390,844,true],[844,390,true],[1366,768,false]]){
  const p=require('./page_stub.cjs')(root,{w,h,touch});await p.settle();
  const E=p.E,ac=p.q('#acts');ac.id='acts'; // actual element id omitted by the general stand-in
  for(const map of [1,2]){
   E('dlg.open&&dlg.close();newGame(0,1,0,'+map+','+(map===2)+');started=true;paused=true;while(openingLocked())dismissStory();S.dialogue=[];choose([]);ui(true)');
   E('act("army")');assert(ac.innerHTML.includes('Fall back'),'Army dock has trailing controls');
   ac.scrollLeft=160;
   assert.equal(E('sel.length>1'),true);
   const before=E('pack()');
   const target=map===1?37:52;
   const hit=E(`(()=>{const u=byId.get(${target});look(u.x,u.y);const x=(u.x-cx)*z+vw/2,y=(u.y-4-cy)*z+vh/2;const hit=hitTest(u.x,u.y-4);tap(x,y,false,false);return hit?.i})()`);
   assert.equal(hit,target,'Real tap hits original Para group');
   assert.equal(E('JSON.stringify(sel)'),JSON.stringify([target]));
   assert.equal(E('scoutTransportDock(units())?.label'),'Board scout','Actual contextual first action');
   assert(ac.innerHTML.match(/data-a="([^"]+)"/)[1].startsWith('board-scout:'),'First action is Board scout');
   assert.equal(ac.scrollLeft,0,'Fresh Para context must not inherit the old Army dock offset');
   assert.equal(E('pack()'),before,'Selection only, no simulation change');
   // Refresh an unchanged context, and update its markup via the existing real Fortify control.
   ac.scrollLeft=135;E('ui(true)');assert.equal(ac.scrollLeft,135,'Ordinary HUD refresh preserves reading position');
   const old=ac.innerHTML;E('act("fortify")');assert.notEqual(ac.innerHTML,old,'Real Fortify changes button markup');
   assert.equal(ac.scrollLeft,135,'Same-selection live status redraw preserves scroll');
   // A different Para with identical command types still has a new contextual dock.
   const other=E('S.u.find(u=>u.s===0&&u.k==="para"&&!sel.includes(u.i)).i');
   E('choose(['+other+'])');assert.equal(ac.scrollLeft,0,'Different selected group starts at first action');
   // Switch commands, preserving the same unit selection; the distinct Build menu starts at its own beginning.
   const worker=E('S.u.find(u=>u.s===0&&u.k==="citizen").i');
   E('choose(['+worker+'])');ac.scrollLeft=100;E('choose([]);act("menu:build")');
   assert.equal(ac.scrollLeft,0,'New build context starts at first action');
   if(E('buildTabs().length>1')){
    const tab=E('buildTabs().find(([i])=>i!==buildTab)[0]');
    ac.scrollLeft=120;E('act("btab:'+tab+'")');
    assert.equal(ac.scrollLeft,0,'Different build category starts at first action');
    ac.scrollLeft=80;E('ui(true)');assert.equal(ac.scrollLeft,80,'Same category keeps its position');
   }
   // Legacy/test presentation keeps existing prior behavior.
   E('S.test=1;choose([]);act("army")');ac.scrollLeft=91;E('choose([S.u.find(u=>u.s===0&&u.k==="para").i])');assert.equal(ac.scrollLeft,91,'Legacy presentation untouched');
   console.log(w+'x'+h+' map'+map+': actual Army→Para tap, first Board, same-selection Fortify redraw, different selection / Build category, legacy PASS');
  }
 }
 const patch=fs.readFileSync(path.join(root,'bharat/dev/patch.py'),'utf8');assert(patch.includes("run_path('bharat/dev/dock_context_scroll.py')['apply_dock_context_scroll']"));
 process.exit(0);
})().catch(e=>{console.error(e);process.exit(1)});
