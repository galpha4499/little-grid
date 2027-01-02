// Campaign worship dialog uses the same terms as the campaign help and menus.
const fs=require('node:fs'),assert=require('node:assert/strict');
const page=require('./page_stub.cjs'),root=require('node:path').resolve(__dirname,'../..');
(async()=>{
 for(const [w,h] of [[390,844],[844,390],[960,540]]){
  const p=page(root,{w,h,touch:w!==960});await p.settle();const E=p.E;
  for(const map of [1,2]){
   E('newGame(0,1,0,'+map+','+(map===2)+');started=true;while(openingLocked())dismissStory();sel=[];mode=null;');
   assert(E('campaignActive()'));
   const cityId=E("(()=>{const c=cities(0).find(b=>!expeditionHQ(b)&&!b.as&&b.done>=1)||cities(0)[0];return c.i})()");
   const open=()=>{E('var worshipTestCity=byId.get('+cityId+');choose([worshipTestCity.i]);districtPage(worshipTestCity)');return p.q('#dlg').innerHTML;};
   open();
   const verify=(label)=>{
    const html=p.q('#dlg').innerHTML;
    const active=E('prayersAt(worshipTestCity).filter(u=>u.at&&u.hp>0).length');
    assert(html.includes('<h2>Settlement districts</h2>'),label+' title');
    assert(html.includes('data-a=close>Back to settlement</button>'),label+' back');
    assert(html.includes('+'+(active*.5).toFixed(1)+' divine power per second. Assignments use idle villagers and engineers first, then nearby workers. Keep oil and metal crews working when possible.'),label+' worship');
    assert(html.includes('data-a=pray4>Pray +4</button>')&&html.includes('data-a=return4>Return 4</button>'));
    assert(!html.includes('idle citizens'),label);
   };
   verify('initial');
   const before=E('JSON.stringify(S)');
   E('districtPage(worshipTestCity)');
   assert.equal(E('JSON.stringify(S)'),before,'Rendering the dialog does not change the game');
   assert(E('unpack(pack())'));
   open();verify('after save/load');

   for(const flag of ['test','prac']){
    E('S.'+flag+'=1;districtPage(worshipTestCity)');
    assert(!E('campaignActive()'));
    const legacy=p.q('#dlg').innerHTML;
    assert(legacy.includes('<h2>City districts</h2>'));
    assert(legacy.includes('data-a=close>Back to city</button>'));
    assert(legacy.includes(' power per second. Assignments use idle citizens first, then nearby workers.</p>'));
    assert(!legacy.includes('divine power per second'));
    E('delete S.'+flag+';districtPage(worshipTestCity)');
    verify(flag+' restored');
   }

   if(map===2){
    const initial=E('prayersAt(worshipTestCity).length'),resources=E('JSON.stringify(N(0).res)');
    E("act('pray4')");
    const added=E('prayersAt(worshipTestCity).length');
    assert.equal(added-initial,4);
    verify('Pray +4');
    E("act('return4')");
    assert.equal(E('prayersAt(worshipTestCity).length'),initial);
    verify('Return 4');
    assert.equal(E('JSON.stringify(N(0).res)'),resources);
   }
   E("act('close')");
   assert(!p.q('#dlg').open,'Close still dismisses the dialog');
  }
  console.log(w+'x'+h+': both maps, worship wording, prayer actions, save/load and legacy modes PASS');
 }
 assert(fs.readFileSync(require('node:path').join(root,'bharat/dev/patch.py'),'utf8').includes("run_path('bharat/dev/campaign_worship_wording.py')['apply_campaign_worship_wording']"),'Regeneration includes campaign worship wording');
 process.exit(0);
})().catch(e=>{console.error(e);process.exit(1)});
