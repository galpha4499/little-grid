// Campaign help explains the existing v60 scout transport controls.
const fs=require('node:fs'),assert=require('node:assert/strict');
const path=require('node:path'),root=path.resolve(__dirname,'../..');
const page=require('./page_stub.cjs');
(async()=>{
 for(const [w,hh] of [[390,844],[844,390],[960,540]]){
  const p=page(root,{w,h:hh,touch:w!==960});await p.settle();const E=p.E;
  for(const map of [1,2]){
   E('newGame(0,1,0,'+map+','+(map===2)+');started=true;while(openingLocked())dismissStory();sel=[];mode=null;dlg.open&&dlg.close();');
   const verify=()=>{
    E('help()');const html=p.q('#dlg').innerHTML;
    assert(p.q('#dlg').open);
    assert.equal(html.split('<h3>Scout transport</h3>').length-1,1,'Help explains scout transport once');
    for(const label of ['Board scout','Board nearby Paras','Disembark'])assert(html.includes(label),label);
    assert(html.includes('Up to two Para groups per ground transport.'));
    assert(html.includes('when the ride saves time and the route is clear'));
    assert(html.includes('near visible enemy troops'));
    assert(html.includes('Paras must disembark before meeting the king or the princesses.'));
    assert(html.includes('Select Fortify when defending a position; moving releases it. Scout cars help reveal terrain.'));
    assert(html.includes('Back to the campaign'));
    assert(E('paused'));
    const a=JSON.parse(E("(()=>{for(const p of S.u.filter(u=>u.s===0&&u.k==='para'&&!carriedPara(u))){const d=scoutBoardIntent([p]);if(d?.ready)return JSON.stringify([d.para.i,d.scout.i,scoutTransportDock([p]).label,scoutTransportDock([d.scout]).label])}return 'null'})()"));
    if(a){assert(['Board scout','Board missile vehicle'].includes(a[2]));assert.equal(a[3],'Board nearby Paras');}
    return a;
   };
   const before=E('JSON.stringify(S)');
   const pair=verify();
   assert(pair,'Starting campaign has an eligible transport pair');
   assert.equal(E('JSON.stringify(S)'),before,'Help does not change game state');
   E("act('close')");assert(!p.q('#dlg').open);

   E('boardScout(byId.get('+pair[0]+'),byId.get('+pair[1]+'))');
   assert.equal(E('scoutTransportDock([byId.get('+pair[1]+')]).label'),'Disembark');
   assert(E('unpack(pack())'));
   verify();E("act('close')");
   E('disembarkScout(byId.get('+pair[1]+'),byId.get('+pair[0]+'))');

   for(const flag of ['test','prac']){
    E('S.'+flag+'=1;help()');
    assert(!p.q('#dlg').innerHTML.includes('Scout transport'),flag+' retains previous help');
    E("act('close');delete S."+flag);
    verify();E("act('close')");
   }
  }
  console.log(w+'x'+hh+': both maps, scout transport help matches controls, save/load and legacy modes PASS');
 }
 assert(fs.readFileSync(path.join(root,'bharat/dev/patch.py'),'utf8').includes("run_path('bharat/dev/scout_transport_help.py')['apply_scout_transport_help']"),'Regeneration includes scout transport help');
 process.exit(0);
})().catch(e=>{console.error(e);process.exit(1)});
