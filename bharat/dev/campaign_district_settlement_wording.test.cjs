// Campaign Districts/Pray dialog uses consistent settlement wording.
const fs=require('node:fs'),assert=require('node:assert/strict'),path=require('node:path');
const page=require('./page_stub.cjs'),root=path.resolve(__dirname,'../..');
(async()=>{
 for(const [w,h] of [[390,844],[1366,768]]){
  const p=page(root,{w,h,touch:w===390});await p.settle();const E=p.E;
  for(const map of [1,2])for(const diff of [1,2]){
   E('newGame(0,'+diff+',0,'+map+','+(map===2)+');started=true;while(openingLocked())dismissStory();sel=[];mode=null;');
   assert(E('campaignActive()'));
   const id=E("(()=>{const c=cities(0).find(b=>!expeditionHQ(b)&&!b.as&&b.done>=1)||cities(0)[0];return c.i})()");
   const open=()=>{E('var settlementTestCity=byId.get('+id+');choose([settlementTestCity.i]);districtPage(settlementTestCity)');return p.q('#dlg').innerHTML;};
   const verify=()=>{
    const html=p.q('#dlg').innerHTML,lv=E('level(settlementTestCity)'),count=E("S.b.filter(b=>b.city===settlementTestCity.i&&b!==settlementTestCity&&b.done>=1&&b.k!=='farm'&&!WALLS.includes(b.k)).length");
    assert(html.includes('<h2>Settlement districts</h2>'));
    assert(html.includes('<p>'+['Small settlement','Large settlement','Major settlement'][lv]+' · '+count+' completed buildings. '+(lv<2?'Reach '+(lv?6:3)+' to grow. Farms and walls do not count.':'Highest settlement level.')+'</p>'),'Settlement level '+lv);
    assert(html.includes('Keep land around the settlement clear for homes. Shop income counts toward the commerce limit.'));
    assert(html.includes('The clock tower speeds up training and research in this settlement and its buildings.'));
    if(E('!!settlementTestCity.full'))assert(html.includes('This settlement is full. Found another'));
    assert(!/\bcit(?:y|ies)\b/i.test(html.replace(/<[^>]*>/g,' ')),'No leftover city wording in campaign dialog');
    assert(html.includes('data-a=pray4>Pray +4</button>')&&html.includes('data-a=return4>Return 4</button>'));
    assert(html.includes('data-a=close>Back to settlement</button>'));
   };
   open();verify();
   // Use reversible display fixtures to check every existing growth level.
   E('var settlementOriginalBuildings=S.b,settlementOriginalFull=settlementTestCity.full;');
   for(const target of [0,3,6]){
    E(`(()=>{const c=settlementTestCity;S.b=settlementOriginalBuildings.filter(b=>!(b.city===c.i&&b.i!==c.i&&b.done>=1&&b.k!=="farm"&&b.k!=="pylon"&&!WALLS.includes(b.k)));for(let n=0;n<${target};n++)S.b.push({...c,i:100000+n,k:"house",city:c.i,done:1});})()`);
    E('(()=>{const c=settlementTestCity;let n=S.b.filter(b=>b.city===c.i&&b.i!==c.i&&b.done>=1&&b.k!==\'farm\'&&b.k!==\'pylon\'&&!WALLS.includes(b.k)).length;while(n<'+target+'){S.b.push({...c,i:100000+S.b.length,k:\'house\',city:c.i,done:1,settlementTestFixture:1});n++}})()');
    assert.equal(E('level(settlementTestCity)'),target===0?0:target===3?1:2);
    for(const full of [false,true]){
     E('settlementTestCity.full='+full);
     const before=E('JSON.stringify(S)');
     E('districtPage(settlementTestCity)');verify();
     assert.equal(E('JSON.stringify(S)'),before,'Rendering only changes displayed text');
     for(const flag of ['test','prac']){
      E('S.'+flag+'=1;districtPage(settlementTestCity)');
      const legacy=p.q('#dlg').innerHTML;
      assert(legacy.includes('<h2>City districts</h2>'));
      assert(legacy.includes(['Small city','Large city','Major city'][target===0?0:target===3?1:2]+' · '));
      assert(legacy.includes('Keep land around the city clear for homes.'));
      assert(legacy.includes('in this city and its buildings.'));
      if(target===6)assert(legacy.includes('Highest city level.'));
      if(full)assert(legacy.includes('This city is full. Found another'));
      assert(!legacy.includes('Keep land around the settlement clear'));
      E('delete S.'+flag+';districtPage(settlementTestCity)');verify();
     }
    }
   }
   E('S.b=settlementOriginalBuildings;if(settlementOriginalFull===undefined)delete settlementTestCity.full;else settlementTestCity.full=settlementOriginalFull;');
   const saved=E('pack()');assert(E('unpack('+JSON.stringify(saved)+')'));
   open();verify();
   const initial=E('prayersAt(settlementTestCity).length');
   E("act('pray4')");verify();
   assert(E('prayersAt(settlementTestCity).length')>=initial);
   E("act('return4')");verify();
   E("act('close')");assert(!p.q('#dlg').open);
  }
  console.log(w+'x'+h+': both maps, Normal/Hard, all settlement levels, save/load, prayers and legacy modes PASS');
 }
 assert(fs.readFileSync(path.join(root,'bharat/dev/patch.py'),'utf8').includes("run_path('bharat/dev/campaign_district_settlement_wording.py')['apply_campaign_district_settlement_wording']"),'Regeneration includes district settlement wording');
 process.exit(0);
})().catch(e=>{console.error(e);process.exit(1)});
