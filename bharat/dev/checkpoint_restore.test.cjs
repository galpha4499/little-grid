/* Exact engine and patched action/restore helpers against a small deterministic page/storage stub. */
const fs=require('fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8');
const e=h.split('<script id=engine>')[1].split('</script>')[0];
const text=(a,b)=>h.slice(h.indexOf(a),h.indexOf(b,h.indexOf(a)));
const actions=text('function showSindhHistory(){','\nlet toastIn=');
const helpers=text('let checkpointReview=false','\nfunction unitGallery(){');
const saves=text('const slotKey=()=>KEY','\nlet last=performance.now()');
new Function('assert',e+`
const HOME_='akhandBharat711',KEY=HOME_+'.world.v1';
const mem=new Map();let writes=0,fail=false,reloads=0;
const localStorage={getItem(k){return mem.has(k)?mem.get(k):null},setItem(k,v){if(fail)throw Error('full');writes++;mem.set(k,v)}};
const location={reload(){reloads++}},dlg={dataset:{k:''},scrollTop:0,open:true,close(){this.open=false}},one=()=>null;
let pageReady=true,started=true,paused=false,storageOK=true,sel=[],mode=null,menuPage='',z=1,vw=390,flashGod=null,learnt=true,setup={diff:1,name:'Test'},NOTE_='';
let notices=[],lastPage='';
function page(title,body,k){lastPage=body;dlg.dataset.k=k;dlg.open=true}
function toast(s){notices.push(s)}function ui(){}function look(){}function godSelect(){}function paintFog(){}function cancelCine(){}function teach(){}function arrivalCompletePage(){lastPage='complete'}function nameBox(){return ''}
`+saves+"\n"+text('// BHARAT_SINDH711_MATURE_NARRATIVE_V1','function storyLine(d,safe,tag){')+"\n"+helpers+"\n"+actions+`
newGame(0,1,0,1);S.sc.complete=1;S.sc.opening=0;S.sc.secured=[1,1];const cp=pack();localStorage.setItem(HOME_+'.arrival.complete',cp);
newGame(0,1,0,2,true);S.t=42;save();let active=localStorage.getItem(KEY);
assert.equal(JSON.parse(active).sc.map??2,2);assert(campaignSaveExists());assert.equal(arrivalCheckpoint(),cp);
startPage();assert(lastPage.includes('Review completed Map 1'));
spare='damaged example';startPage();assert(lastPage.includes('could not be opened')&&lastPage.includes('Review completed Map 1'));spare=null;
act('begin');assert.equal(dlg.dataset.k,'replace-campaign');assert.equal(S.t,42);assert.equal(localStorage.getItem(KEY),active);
act('confirmcancel');assert.equal(dlg.dataset.k,'start');assert.equal(S.t,42);
act('begin2');assert.equal(dlg.dataset.k,'replace-campaign');assert.equal(S.t,42);
act('close');assert.equal(dlg.dataset.k,'start');assert.equal(S.t,42);

fail=true;act('checkpoint');assert.equal(storageOK,false);assert(!checkpointReview);assert.equal(S.t,42);assert.equal(localStorage.getItem(KEY),active);
fail=false;act('checkpoint');assert(checkpointReview);assert(S.prac);assert(S.sc.complete);assert.equal(S.sc.map,1);assert(paused);
save();assert.equal(localStorage.getItem(KEY),active);act('begin');assert.equal(S.sc.map,1);act('menu');assert.equal(dlg.dataset.k,'checkpoint-review');assert(lastPage.includes('current campaign'));
act('checkpointbrowse');assert(paused);act('checkpointreturn');assert.equal(reloads,1);assert.equal(localStorage.getItem(KEY),active);
checkpointReview=false;assert(unpack(active));started=true;save();active=localStorage.getItem(KEY);
localStorage.setItem(HOME_+'.arrival.complete',JSON.stringify({v:1,sc:{map:1,complete:1},u:[],b:[]}));
act('checkpoint');assert(!checkpointReview);assert.equal(S.t,42);assert.equal(localStorage.getItem(KEY),active);
localStorage.setItem(HOME_+'.arrival.complete',cp);
act('begin2');assert.equal(dlg.dataset.k,'replace-campaign');act('confirmbegin:begin2');assert.equal(S.t,0);assert.equal(S.sc.royalIntro,1);assert.equal(localStorage.getItem(HOME_+'.arrival.complete'),cp);
newGame(0,1,0,1);started=false;mem.delete(KEY);slotSeen=null;slotConflict=false;dlg.dataset.k='start';assert(!campaignSaveExists());act('begin');assert(dlg.open&&dlg.dataset.k==='history-opening'&&paused);assert(started);assert.equal(S.sc.map,1);assert.equal(JSON.parse(localStorage.getItem(KEY)).sc.map,1);
console.log('Checkpoint review, save failure and rollback, return, campaign reset confirm/cancel, fresh start PASS');
`)(assert);
