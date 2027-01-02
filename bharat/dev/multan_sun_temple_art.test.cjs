const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
;(async()=>{
 const root=process.argv[2]||'.',p=page(root,{w:390,h:844,touch:true});await p.settle();const E=p.E;
 E("newGame(0,1,0,1);started=true;S.reveal=1;layout();for(const b of arrivalVillages())drawPastCity(b)");
 assert(E('sunTempleCache===null'),'Map1 local temples untouched');
 E("newGame(0,1,0,2,false);started=true;S.reveal=1;layout();drawPastFort(byId.get(S.sc.fort))");
 assert(E("sunTempleCache===null&&paintCache.has('old-sindhi-fort-royal-court-v1')&&!paintCache.has('north-multan-sun-court-v1')"),'Legacy southern court unchanged');
 E("newGame(0,1,0,2,true);started=true;S.reveal=1;layout()");
 assert(E(`(()=>{const f=byId.get(S.sc.fort),before=pack(),count=S.b.length;drawPastFort(f);
  const c=paintCache.get('north-multan-sun-court-v1'),q=multanSunTempleArt(ART.temple),n=paintCache.size;
  drawPastFort(f);return c.width===336&&c.height===384&&q.width===132&&q.height===180&&q===multanSunTempleArt(ART.temple)&&n===paintCache.size&&count===S.b.length&&pack()===before&&hitTest(f.x+1,f.y-14)===f
 })()`),'Same court and shrine dimensions, stable cache, same hit testing and pack');
 E("newGame(0,1,0,2,false);started=true;S.reveal=1;layout()");
 assert(E(`(()=>{const f=byId.get(S.sc.fort),generic=paintCache.get('old-sindhi-fort-royal-court-v1'),north=paintCache.get('north-multan-sun-court-v1'),before=pack();drawPastFort(f);return generic!==north&&generic===paintCache.get('old-sindhi-fort-royal-court-v1')&&north===paintCache.get('north-multan-sun-court-v1')&&before===pack()})()`),'Return to generic court reuses separate original cache');
 // Temple is a required startup asset; exercise its existing draw fallback after a normal boot.
 const r=page(root);await r.settle();r.E("newGame(0,1,0,2,true);started=true;S.reveal=1;layout();ART.temple=0");
 assert(r.E(`(()=>{const f=byId.get(S.sc.fort),before=pack();drawPastFort(f);return !ART.temple&&sunTempleCache===null&&pack()===before})()`),'Original missing-temple fallback draws without new cache or state changes');
 const h=fs.readFileSync(root+'/bharat/index.html','utf8');
 assert(h.includes("if(kind===2&&typeof templePiece==='function')templePiece(a,b,k,g,sun);"));
 assert(h.includes("if(i===2&&typeof templePiece==='function')templePiece(u,v,w,g);"));
 console.log('Multan solar relief: Map1 unchanged, existing northern shrine exact anchors/cache, render-save purity, old temple fallback PASS')
})().catch(e=>{console.error(e);process.exit(1)});
