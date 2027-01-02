const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
const {createCanvas,Image}=require('@napi-rs/canvas');
;(async()=>{
 const root=process.argv[2]||'.',h=fs.readFileSync(root+'/bharat/index.html','utf8');
 const anchor='let sunTempleCache=null;',mark='// BHARAT_MULTAN_MONUMENTAL_PRECINCT_V1';
 assert(h.includes(mark));
 const snippet=h.slice(h.indexOf(anchor),h.indexOf('function templePiece(a,b,k=1,g=x,sun=false){',h.indexOf(mark)));
 const art={};
 for(const n of ['temple','grandTemple','deviTemple']){
  const image=new Image();image.src=fs.readFileSync(root+'/bharat/'+n+'.webp');await image.decode();art[n]=image
 }
 const f=new Function('ART','document','TAU',snippet+'\nreturn {paint:multanSunTempleArt,cache:()=>sunTempleCache};')(art,{createElement:()=>createCanvas(1,1)},2*Math.PI);
 const p=f.paint(art.temple);assert(p.width===132&&p.height===180&&p===f.paint(art.temple)&&f.cache().monumental,'Single original same-size derived monument cache');
 const orig=createCanvas(132,180),g=orig.getContext('2d');g.drawImage(art.grandTemple,0,0);
 let a=g.getImageData(0,0,132,180).data,b=p.getContext('2d').getImageData(0,0,132,180).data;
 // Preserve the original plinth and shadow alpha exactly, only the upper
 // original tower is extended. The enlarged cell still clears the cache top.
 let top=180,bottom=-1,left=132,right=-1,n=0;
 for(let j=0;j<b.length;j+=4){
  const x=(j/4)%132,y=Math.floor(j/4/132);
  if(y>=110)assert.equal(a[j+3],b[j+3],'Original plinth/shadow alpha '+x+':'+y);
  if(b[j+3]>=16){top=Math.min(top,y);bottom=Math.max(bottom,y);left=Math.min(left,x);right=Math.max(right,x)}
  if(a[j]!==b[j]||a[j+1]!==b[j+1]||a[j+2]!==b[j+2]||a[j+3]!==b[j+3])n++;
 }
 assert(top<=12&&bottom>=150&&n>1800,'Substantially taller original spire and original ground base');
 const xk=.8*1.58,yk=.8*1.80;
 assert(1+(left-66)*xk/3>=-28&&1+(right-66)*xk/3<=28,'Actual temple/shadow width stays between original courtyard walls');
 assert(-6+(top-114)*yk/3>=-64&&-6+(bottom-114)*yk/3<=22,'Entire actual tall shrine remains within original 112×128 court');
 // Optional original grand source missing => original small solar identifier,
 // not attempt any replacement asset or hold a stale monumental canvas.
 const originalGrand=art.grandTemple,originalDevi=art.deviTemple;art.grandTemple=0;art.deviTemple=0;
 const small=f.paint(art.temple);assert(small!==p&&!f.cache().monumental&&small.width===132&&small.height===180&&small===f.paint(art.temple));
 art.grandTemple=originalGrand;art.deviTemple=originalDevi;
 assert(f.paint(art.temple)!==small&&f.cache().monumental);
 for(const [w,h] of [[390,844],[844,390],[1366,768]]){
  const page_=page(root,{w,h,touch:w!==1366});await page_.settle();const E=page_.E;
  E('newGame(0,1,0,1);while(openingLocked())dismissStory();started=true;S.reveal=1;layout()');
  assert(E(`(()=>{let [river,east]=arrivalVillages(),before=pack(),terrain=Array.from(ground),count=S.b.length,calls=[],old=x.drawImage,art=ART.deviTemple||ART.grandTemple;
    x.drawImage=function(source,...args){if(source===art)calls.push(args);return old.call(x,source,...args)};
    try{
     drawPastCity(river);drawPastCity(east);
     const f=.95+.08*level(river),k=1.55*f*.67,a=river.x+16*f,b=river.y-9*f;
     const f2=.95+.08*level(east),k2=1.55*f2,a2=east.x+9*f2,b2=east.y-25*f2;
     const expected=[[0,0,132,180,a-22*k,b-38*k,44*k,60*k],[0,0,132,180,a2-22*k2,b2-38*k2,44*k2,60*k2]];
     return calls.length===2&&calls.every((v,i)=>v.every((q,j)=>Math.abs(q-expected[i][j])<1e-9))&&pack()===before&&count===S.b.length&&terrain.every((v,i)=>v===ground[i])&&sunTempleCache===null&&hitTest(river.x+16,river.y-32)===river;
    }finally{x.drawImage=old}
   })()`),'Actual first shrine smaller, East exact; original anchor/hit/terrain/pack '+w+'x'+h);
  E('newGame(0,1,0,2,true);started=true;paused=true;S.reveal=1;layout()');
  assert(E(`(()=>{const fort=byId.get(S.sc.fort),before=pack(),terrain=Array.from(ground),count=S.b.length;
    drawPastFort(fort);const court=paintCache.get('north-multan-sun-court-v1'),cache=sunTempleCache.canvas,n=paintCache.size;
    drawPastFort(fort);
    const exact=court.width===336&&court.height===384&&sunTempleCache.monumental&&cache===sunTempleCache.canvas&&n===paintCache.size&&hitTest(fort.x+1,fort.y-14)===fort;
    let calls=[],old=x.drawImage;x.drawImage=function(src,...a){if(src===cache)calls.push(a);return old.call(x,src,...a)};
    try{templePiece(1,-6,.8,x,true)}finally{x.drawImage=old}
    const u=.8*1.58,v=.8*1.80,w=[0,0,132,180,1-22*u,-6-38*v,44*u,60*v];
    return exact&&calls.length===1&&calls[0].every((a,i)=>Math.abs(a-w[i])<1e-9)&&before===pack()&&count===S.b.length&&terrain.every((a,i)=>a===ground[i]);
   })()`),'Same north court stamp, one taller sprite within original cache, no state/hit change '+w+'x'+h);
  assert(E(`(()=>{const f=byId.get(S.sc.fort),vip=S.u.filter(u=>['surya','parimal'].includes(u.k));
    z=1.7;look(f.x,f.y);fog();paintFog();const before=pack(),events=[],oldFort=drawPastFort,oldUnit=drawUnit;
    drawPastFort=function(o){if(o===f)events.push('fort');return oldFort(o)};
    drawUnit=function(u,...a){if(vip.includes(u))events.push(u.k);return oldUnit(u,...a)};
    try{draw(1)}finally{drawPastFort=oldFort;drawUnit=oldUnit}
    return vip.length===2&&vip.every(u=>u.y>f.y+4)&&events.includes('fort')&&events.indexOf('fort')<events.indexOf('surya')&&events.indexOf('fort')<events.indexOf('parimal')&&pack()===before;
   })()`),'Actual starting royal rescue sprites remain above monumental court and unchanged '+w+'x'+h);
  E('newGame(0,1,0,2,false);started=true;S.reveal=1;layout()');
  assert(E(`(()=>{const fort=byId.get(S.sc.fort),before=pack();drawPastFort(fort);return before===pack()&&paintCache.get('old-sindhi-fort-royal-court-v1')!==paintCache.get('north-multan-sun-court-v1')})()`),'Legacy generic unaffected '+w+'x'+h);
  assert(!page_.st.bad.length,'No invalid canvas calls');
 }
 console.log('Monumental Multan shrine:',{top,bottom,left,right,changed:n,cacheBytes:132*180*4},'; original court/first Devi/East and current rescue draw ordering exact across three viewports PASS');
})().catch(e=>{console.error(e);process.exit(1)});
