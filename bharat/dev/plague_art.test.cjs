const page=require('./page_stub.cjs'),assert=require('node:assert/strict')
;(async()=>{
 // A campaign opens without the plague sheets, even if they cannot be fetched.
 let p=page('.',{fail:/^dead_/});await p.settle();assert(p.st.raf,'start page did not open');p.E("act('begin');act('historycontinue')");for(let i=0;i<5;i++)p.frame()
 assert(![...p.st.loaded.keys()].some(k=>k.startsWith('dead_')))
 // The testing ground still draws them once the plague is on screen.
 p=page('.');await p.settle();p.E("testGame(1);started=true;paused=false;dlg.close();for(const k of ['walker','runner','brute']){const u=spawn(2,k,470,1200);u.px=u.x;u.py=u.y}S.reveal=1;z=1.5;look(470,1200)")
 p.frame();await p.settle();for(let i=0;i<5;i++)p.frame();assert([...p.st.used.keys()].some(k=>k.startsWith('dead_')),'plague not drawn');assert.deepEqual(p.st.bad,[])
 console.log('Plague sheets load only when drawn')
})().catch(e=>{console.error(e);process.exit(1)})

