const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
;(async()=>{
 const root=process.argv[2]||'.',p=page(root,{w:390,h:844,touch:true});await p.settle();const E=p.E;
 E("newGame(0,1,0,2,true);started=true;S.reveal=1;layout()");
 assert(E(`(()=>{let b=byId.get(S.sc.fort),before=pack(),n=S.b.length,terrain=Array.from(ground);drawPastFort(b);let g=paintCache.get('old-sindhi-fort-royal-court-v1');return before===pack()&&n===S.b.length&&terrain.every((v,i)=>v===ground[i])&&g.width===336&&g.height===384})()`),'Same court footprint and no world/terrain/save changes');
 assert(E("(()=>{let f=byId.get(S.sc.fort);return hitTest(f.x+1,f.y-14)===f})()"),'Original royal shrine hit unchanged');
 const h=fs.readFileSync(root+'/bharat/index.html','utf8');
 assert(h.includes('BHARAT_ROYAL_GATE_CRAFT_V1')&&h.includes("lowWall(0,1,-22,22);lowWall(0,1,22,22)")&&h.includes("for(let a of [-32,32])for(let v of [-9,0,10])")&&h.includes("[7,22,-15,.91],[2,1,-6,.80]")&&h.includes("x.drawImage(picture,b.x-56,b.y-64,112,128)"));
 const q=page(root,{fail:/royalResidence\.webp/});await q.settle();assert(q.E('ART.royalResidence===0'));
 q.E("newGame(0,1,0,2,true);started=true;S.reveal=1;layout();let b=byId.get(S.sc.fort),before=pack();drawPastFort(b);if(before!==pack())throw Error('Original no-residence fallback altered state')");
 console.log('Royal gate craft: exact wall/gate/building anchors, footprint, shrine hit and optional old residence fallback; draw-only state PASS');
})().catch(e=>{console.error(e);process.exit(1)});
