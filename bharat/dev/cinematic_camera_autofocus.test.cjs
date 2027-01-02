const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
scripts.forEach(s=>new Function(s));
const [engine,ui]=scripts,get=(a,b)=>ui.slice(ui.indexOf(a),ui.indexOf(b,ui.indexOf(a)));
assert(h.includes('// BHARAT_STORY_AUTOFOCUS_V1'));
assert(!get('function storyHtml(){','function tipButton(').includes('data-a=storyfocus'),'No required Focus scene button');
assert(h.includes("if(v==='storynext'){cancelCine();if(dismissStory()){openingReturn()"));
assert(h.includes("if(openingLocked())return;manualStoryCamera();cv.setPointerCapture"));
assert(h.includes("if(openingLocked())return;manualStoryCamera();let r=mini.getBoundingClientRect()"));
// Only extract look() itself to remain resilient to adjacent helper changes.
const look='function look(a,b){cancelCine();cx=a;cy=b+30/z;clampCam()}';
const cams=get('function clampCam(){','function draw(f=1){')+look+get('// BHARAT_STORY_AUTOFOCUS_V1','function cineMatte(')+get('// BHARAT_SINDH_RALLY_CINEMA_V1','function storyEyebrow(');
new Function('assert',engine+`
 let vw=390,vh=844,z=1,cx=230,cy=1000,sel=[],started=true,drag=null,pts=new Map(),mode=null,boxMode=false,powerGod=-1,handGod=null;
 let doc={hidden:false},document=doc,dlg={open:false},reduced=false;
 const matchMedia=()=>({matches:reduced}),choose=ids=>{sel=ids};
 ${cams}
 const cam=()=>[cx,cy,z],worldState=()=>JSON.stringify([S.t,S.sc,S.n.map(n=>n.res),S.u.map(u=>[u.i,u.x,u.y,u.o])]),finish=t=>cineFrame(t+600);
 // First three cards still freeze and route through existing phone handoff.
 newGame(0,1,0,1);reduced=true;const pre=worldState();cineFrame(1000);assert.equal(S.sc.opening,3);tick(.1);assert.equal(worldState(),pre);
 assert.equal(dismissStory(),false);cineFrame(1100);assert.equal(dismissStory(),false);cineFrame(1200);
 assert.equal(dismissStory(),true);openingReturn();assert.equal(sel.length,4);assert.equal(S.sc.wave,0);
 let v=arrivalVillages()[0];S.sc.found[0]=1;seen[tcell(v.x,v.y)]=1;
 let kids=[...sel];firstVillageContact(true);let first=S.dialogue[0];cineFrame(1300);
 assert.equal(cineCard,first);assert(Math.abs(cx-(v.x+30))<1,'Village dialogue automatically focuses the actual village');
 assert.deepEqual(sel,kids);
 // Manual move suppresses repeated framing for the same card.
 manualStoryCamera();cx+=80;const manual=cam();cineFrame(1500);cineFrame(1800);assert.deepEqual(cam(),manual);
 doc.hidden=true;cineFrame(1900);doc.hidden=false;cineFrame(2000);assert.deepEqual(cam(),manual,'No refocus on tab restore');
 // Continue can focus the next card, even same speaker; no repeat when already framed.
 dismissStory();cineFrame(2100);assert.equal(S.dialogue[0].speaker,'Major Meghnadh');assert(Math.abs(cx-(v.x+30))<1);
 dismissStory();reduced=false;cineFrame(2200);assert.equal(cineMove,null,'Nearby same scene does not tween');
 // Unseen enemy scene is consumed and invitation to refocus omitted.
 newGame(0,1,0,2,true);sel=[];reduced=false;look(470,1325);const kingUnit=king();
 const world=worldState();cineFrame(3000);assert(cineMove,'Map2 opening card queues an automatic shot');finish(3000);
 assert(Math.abs(cx-(kingUnit.x+35))<2,'Map2 first card frames actual Dahir and eastern battle');
 assert.equal(worldState(),world,'Autofocus did not change simulation state or stats');assert.deepEqual(sel,[]);
 // An in-progress cinematic pan yields instantly to explicit manual input.
 narrative('Raja Dahir','I beg you to save my daughters.');dismissStory();dismissStory();
 cx=470;cy=1325;cineFrame(4000);assert(cineMove);manualStoryCamera();cx+=20;
 let m=cam();finish(4000);assert.equal(cineMove,null);assert.deepEqual(cam(),m);
 // End of dialogue leaves camera where user placed it, not HQ.
 dismissStory();cineFrame(5000);assert.deepEqual(cam(),m);
 let q=S.u.find(u=>u.s===1&&u.k==='qasim'&&u.hp>0);assert(q);
 seen[tcell(q.x,q.y)]=0;vis[tcell(q.x,q.y)]=0;
 narrative('Muhammad ibn al-Qasim · Umayyad camp','Bring my captives.');cineFrame(6000);assert(!cineMove);assert.deepEqual(cam(),m);
 seen[tcell(q.x,q.y)]=1;vis[tcell(q.x,q.y)]=1;cineFrame(7000);assert(!cineMove);assert.deepEqual(cam(),m,'Card with unknown target is not retried');
 dismissStory();narrative('Raja Dahir','We shall stand together.');mode={m:'build'};cineFrame(8000);mode=null;finish(8000);assert.deepEqual(cam(),m,'Do not interrupt an active player action');
 // Saved pending dialogue can autofocus once on restored world.
 assert(unpack(pack()));mode=null;reduced=true;cineFrame(9000);assert(Math.abs(cx-king().x)<2,'Newly restored world focuses queued card once');
 manualStoryCamera();cx+=10;m=cam();cineFrame(10000);assert.deepEqual(cam(),m);
 // Desktop and dialog handoff: queued first card waits until the start
 // dialog closes, and then focuses exactly once; the camera does not
 // consume it while the game is still behind that dialog.
 vw=960;vh=540;z=.95;newGame(0,1,0,2,true);dlg.open=true;look(470,1325);
 const desktopBefore=cam();cineFrame(11000);assert.equal(cineCard,null);assert.deepEqual(cam(),desktopBefore);
 dlg.open=false;cineFrame(12000);assert.equal(cineCard,S.dialogue[0]);assert(Math.abs(cx-(king().x+35))<2);
 let desktop=cam();cineFrame(13000);assert.deepEqual(cam(),desktop);
 console.log('Opening gate, Map1 village, Map2 Dahir, desktop modal handoff, camera agency, unknown target, hidden-tab and save/resume pass.');
`)(assert);
