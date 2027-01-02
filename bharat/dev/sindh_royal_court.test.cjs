const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
;(async()=>{
 const root=process.argv[2]||'.',p=page(root,{w:390,h:844,touch:true});await p.settle();const E=p.E;
 assert(E('ART.royalResidence.width===132&&ART.royalResidence.height===180'));
 E("newGame(0,1,0,2,true);started=true;S.reveal=1;layout()");
 assert(E("(()=>{let f=byId.get(S.sc.fort);return hitTest(f.x+1,f.y-14)===f})()"),'Existing royal shrine still hits same fort');
 assert(E("(()=>{const f=byId.get(S.sc.fort),before=pack(),n=S.b.length;drawPastFort(f);return before===pack()&&n===S.b.length})()"),'Royal rendering is not simulation');
 const q=page(root,{fail:/royalResidence\.webp/});await q.settle();assert(q.q('#dlg').innerHTML.includes('Play Map 1'));assert(q.E('ART.royalResidence===0'));
 q.E("newGame(0,1,0,2,true);started=true;S.reveal=1;layout();const f=byId.get(S.sc.fort);let before=pack();drawPastFort(f);if(pack()!==before)throw Error('Fallback changed save')");
 const h=fs.readFileSync(root+'/bharat/index.html','utf8');assert(h.includes('BHARAT_SINDH_ROYAL_COURT_V1'));
 assert(h.includes('[7,22,-15,.91],[2,1,-6,.80]')&&h.includes("decal(sun?'north-multan-sun-court-v1':'old-sindhi-fort-royal-court-v1',sun?148:112,128"));
 assert(h.includes("lowWall(0,1,-22,22);lowWall(0,1,22,22)")&&h.includes("for(let a of [-32,32])for(let v of [-9,0,10])"));
 console.log('Royal court: residence dimensions, unchanged shrine hit/anchors/walls, render-save purity and optional old-house fallback PASS');
})().catch(e=>{console.error(e);process.exit(1)});
