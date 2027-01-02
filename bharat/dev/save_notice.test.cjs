const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),KEY='akhandBharat711.world.v1',BACK='akhandBharat711.world.backup'
;(async()=>{
 const open=async o=>{const p=page('.',o);await p.settle();return p},start=p=>{p.E("act('begin');act('historycontinue')");for(let i=0;i<5;i++)p.frame()}
 // A damaged save: the player is told, and the copy survives the new game.
 let store=new Map([[KEY,'{"v":1']]),p=await open({store})
 assert(p.q('#dlg').innerHTML.includes('could not be opened'));start(p);p.E('save()');assert.equal(store.get(BACK),'{"v":1')
 // A good save opens with no notice.
 p=await open({store});assert(p.E('resumed'));assert(!p.q('#dlg').innerHTML.includes('could not be opened'))
 // No room in the browser: told once, and again in the menu until it works.
 p=await open({quota:2000});start(p);p.E('save()');assert(p.q('#toast').textContent.includes('could not be saved'));p.E('menu()');assert(p.q('#dlg').innerHTML.includes('Not saving'))
 console.log('Save notices: damaged save, good save and full storage pass')
})().catch(e=>{console.error(e);process.exit(1)})

