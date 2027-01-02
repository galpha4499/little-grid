// Simulate deliberately slow core decode and dispatch actual page input before boot.
const page=require('./page_stub.cjs'),assert=require('node:assert/strict');
const root=process.argv[2]||'.',KEY='akhandBharat711.world.v1';
const opts={w:390,h:844,touch:true};
function heldPage(store){
 let release;const held=new Promise(r=>{release=r});
 const p=page(root,{...opts,store,decodeGate:v=>/base\/land\.webp/.test(v)?held:null});
 return {p,release}
}
const key=(p,k)=>p.st.listeners.keydown[0]({key:k,target:{closest(){return null}},preventDefault(){}});
const resize=p=>p.st.listeners.resize[0]();
;(async()=>{
 const {p:fresh,release:releaseFresh}=heldPage(),f=fresh.E;
 assert(!fresh.st.booted);assert(!f('pageReady||started||dlg.open'));
 resize(fresh);assert(!fresh.q('#stat').innerHTML.includes('data-a=pause'));
 f("act('pause');act('storynext');act('begin')"); // Defensive stale controls cannot start a campaign.
 assert(!f('started'));assert(f('paused&&S.sc.opening===3'));assert(!fresh.st.store.has(KEY));
 // Prove a fixed 60ms delay cannot represent actual readiness: keep a
 // required decode blocked until the test explicitly releases it.
 let settled=false;const waiting=fresh.settle().then(()=>settled=true);
 await new Promise(r=>setTimeout(r,80));
 assert(!settled&&!fresh.st.booted);
 releaseFresh();await waiting;assert(fresh.st.booted&&fresh.st.raf);assert(f('pageReady&&dlg.open&&!started'));
 assert(fresh.q('#dlg').innerHTML.includes('Play Map 1'));
 f("act('begin2');save()");const old=fresh.st.store.get(KEY);
 assert(JSON.parse(old).sc.royalIntro);
 const {p:resumed,release:releaseResume}=heldPage(new Map(fresh.st.store)),E=resumed.E;
 assert(E('started&&paused&&!pageReady&&!dlg.open'));const state=E('pack()');
 key(resumed,'a');key(resumed,' ');resize(resumed);
 assert(E('paused&&sel.length===0'));assert.equal(E('pack()'),state);
 assert(!resumed.q('#stat').innerHTML.includes('data-a=pause'));
 const event={pointerId:1,clientX:195,clientY:422,button:0,pointerType:'touch',type:'pointerdown'};
 resumed.q('#cv').onpointerdown(event);resumed.q('#cv').onpointerup({...event,type:'pointerup'});assert.equal(E('sel.length'),0);assert.equal(E('pts.size'),0);
 resumed.g.document.hidden=true;resumed.g.document.fire('visibilitychange');
 assert.equal(resumed.st.store.get(KEY),old);
 resumed.g.document.hidden=false;
 releaseResume();await resumed.settle();assert(resumed.st.booted&&resumed.st.raf);assert(E('pageReady&&paused&&dlg.open'));
 assert(resumed.q('#dlg').innerHTML.includes('Continue ·'));
 E("act('resume')");key(resumed,'a');assert(E('sel.length>0&&!paused'));
 // The fixture must not return a usable page if a required image actually fails.
 const failed=page(root,{w:390,h:844,touch:true,fail:/base\/land\.webp/});
 await assert.rejects(failed.settle(),/Page initialization failed/);
 assert(!failed.st.booted);assert(!failed.E('pageReady'));
 console.log('Startup input: slow decode, fresh title, restored campaign, resize/key/map/visibility guard, normal post-ready controls and explicit fixture failure PASS');
})().catch(e=>{console.error(e);process.exit(1)});
