const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
;(async()=>{
 const root=process.argv[2]||'.',p=page(root,{w:390,h:844,touch:true});await p.settle();const E=p.E;
 assert(E('ART.deviTemple.width===132&&ART.deviTemple.height===180'));
 E("newGame(0,1,0,1);started=true;S.reveal=1;layout()");
 assert(E(`(()=>{let [v,w]=arrivalVillages(),before=pack(),n=S.b.length;drawPastCity(v);drawPastCity(w);return before===pack()&&n===S.b.length})()`),'Art cannot mutate simulation');
 assert(E(`(()=>{let [v,w]=arrivalVillages();return hitTest(v.x+16,v.y-32)===v&&hitTest(w.x+9,w.y-45)===w})()`),'Existing temple objective hits remain same city');
 const q=page(root,{fail:/deviTemple\.webp/});await q.settle();assert(q.E('ART.deviTemple===0&&!!ART.grandTemple'));
 q.E("newGame(0,1,0,1);started=true;S.reveal=1;layout();const [v]=arrivalVillages();let before=pack();drawPastCity(v);if(before!==pack())throw Error('Fallback changed save')");
 assert(q.st.used.has('grandTemple.webp')||[...q.st.used.keys()].some(k=>k.includes('grandTemple')),'Old grand temple actually drawn');
 const h=fs.readFileSync(root+'/bharat/index.html','utf8');
 assert(h.includes('g.drawImage(art,0,0,132,180,a-22*k,b-38*k,44*k,60*k)'));
 console.log('Devi temple: exact old cell/anchor, unchanged temple objective hits, render-save purity, decoded optional asset and old grand-temple fallback PASS');
})().catch(e=>{console.error(e);process.exit(1)});
