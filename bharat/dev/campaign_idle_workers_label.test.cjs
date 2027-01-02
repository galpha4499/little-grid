// Campaign menu names the workers controlled by the existing automatic assignment setting.
const fs=require('node:fs'),assert=require('node:assert/strict');
const p=require('./page_stub.cjs')(require('node:path').resolve(__dirname,'../..'),{w:390,h:844,touch:true});
(async()=>{
 await p.settle();
 const E=p.E;
 const setting=()=>{
  const html=p.q('#dlg').innerHTML;
  const rows=[...html.matchAll(/<button class=set data-a="autoset"><span>([^<]*)<\/span><b>([^<]*)<\/b><\/button>/g)];
  assert.equal(rows.length,1,'Exactly one automatic worker setting');
  return [rows[0][1],rows[0][2]];
 };
 const label='Idle villagers and engineers find work';
 for(const map of [1,2]){
  E('newGame(0,1,0,'+map+','+(map===2)+');started=true;while(openingLocked())dismissStory();sel=[];mode=null;');
  assert(E('campaignActive()'));
  assert.equal(E('S.sc.map===1'),map===1);
  assert.equal(E('N(0).auto'),true,'Automatic assignment starts enabled');

  E('act("menu:train")');
  const train=p.q('#acts').innerHTML;
  assert(train.includes('Engineers')&&train.includes('Sindhi villagers'),'Train menu uses campaign worker names');

  const before=E('JSON.stringify(S)');
  E('act("menu")');
  assert.deepEqual(setting(),[label,'On'],'Map '+map+' campaign menu');
  assert.equal(E('JSON.stringify(S)'),before,'Opening the menu does not change the game');

  const resources=E('JSON.stringify(N(0).res)');
  E('act("autoset")');
  assert.equal(E('N(0).auto'),false);
  assert.deepEqual(setting(),[label,'Off']);
  assert.equal(E('JSON.stringify(N(0).res)'),resources);

  assert(E('unpack(pack())'));
  E('act("menu")');
  assert.equal(E('N(0).auto'),false);
  assert.deepEqual(setting(),[label,'Off'],'Label after save/load');
  E('act("autoset")');
  assert.equal(E('N(0).auto'),true);
  assert.deepEqual(setting(),[label,'On']);

  for(const flag of ['test','prac']){
   E('S.'+flag+'=1;act("menu")');
   assert(!E('campaignActive()'));
   assert.deepEqual(setting(),['Idle citizens find work','On'],flag+' retains generic label');
   E('delete S.'+flag);
   E('act("menu")');
   assert.deepEqual(setting(),[label,'On']);
  }
  console.log('Map '+map+': campaign idle-worker setting label, toggle, save/load and legacy labels verified');
 }
 assert(fs.readFileSync('bharat/dev/patch.py','utf8').includes("run_path('bharat/dev/campaign_idle_workers_label.py')['apply_campaign_idle_workers_label']"),'Regeneration includes campaign idle-worker label');
 process.exit(0);
})().catch(e=>{console.error(e);process.exit(1)});
