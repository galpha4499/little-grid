const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
const {createCanvas,Image}=require('@napi-rs/canvas');
;(async()=>{
 const root=process.argv[2]||'.',h=fs.readFileSync(root+'/bharat/index.html','utf8');
 const mark='// BHARAT_SINDH_GATEWAY_RELIEF_V1';
 assert(h.includes(mark),'Gateway relief layer missing');
 const snippet=h.slice(h.indexOf(mark),h.indexOf('function grandGatePiece(',h.indexOf(mark)));
 const fn=new Function('document',snippet+'\nreturn sindhGatewayRelief;');
 const f=fn({createElement:()=>createCanvas(1,1)});
 const im=new Image();im.src=fs.readFileSync(root+'/bharat/grandGateway.webp');await im.decode();
 const original=createCanvas(414,261),g=original.getContext('2d');g.drawImage(im,0,0);
 const a=g.getImageData(0,0,414,261).data,relief=f(im),b=relief.getContext('2d').getImageData(0,0,414,261).data;
 assert(relief.width===414&&relief.height===261&&f(im)===relief,'Same exact source dimensions and stable one-surface cache');
 let n=0,delta=0;
 for(let j=0;j<a.length;j+=4){
  assert.equal(a[j+3],b[j+3],'Inherited silhouette/alpha differs '+j/4);
  let D=Math.abs(a[j]-b[j])+Math.abs(a[j+1]-b[j+1])+Math.abs(a[j+2]-b[j+2]);
  if(!D)continue;
  assert(a[j+3]>=250,'Changed antialiased edge or shadow');
  const u=(j/4)%414,v=Math.floor(j/4/414);
  assert(!(u>=112&&u<=143&&v<32)&&!(u>=301&&u<=330&&v>=40&&v<74),'Original blue rooftop flags remain identical');
  n++;delta+=D;
 }
 assert(n>7500&&delta/n/3>8,'Meaningful texture detail '+n+' '+delta/n/3);
 // Warm identity never repaints. New original asset gets a different canvas;
 // malformed dimensions use the existing drawing fallback rather than cropping.
 for(let i=0;i<100;i++)assert.equal(f(im),relief);
 const malformed={width:413,height:261};assert.equal(f(malformed),malformed);
 const replacement=new Image();replacement.src=fs.readFileSync(root+'/bharat/grandGateway.webp');await replacement.decode();
 assert.notEqual(f(replacement),relief);assert.equal(f(replacement),f(replacement));
 // A blocked canvas path falls back once, not once per frame.
 let attempts=0;const broken=fn({createElement:()=>{attempts++;throw Error('test canvas failure')}});
 for(let i=0;i<100;i++)assert.equal(broken(im),im);
 assert.equal(attempts,1);
 for(const [w,h] of [[390,844],[844,390],[1366,768]]){
  const p=page(root,{w,h,touch:w!==1366});await p.settle();const E=p.E;
  assert(E(`sindhGatewayReliefCache?.art===ART.grandGateway&&sindhGatewayReliefCache.canvas.width===414&&sindhGatewayReliefCache.canvas.height===261`),'Prepared before first game draw');
  E('newGame(0,1,0,1);while(openingLocked())dismissStory();started=true;S.reveal=1;layout()');
  assert(E(`(()=>{const [,east]=arrivalVillages(),before=pack(),terrain=Array.from(ground),count=S.b.length,cache=sindhGatewayReliefCache.canvas;
    let calls=[],old=x.drawImage;
    x.drawImage=function(src,...args){if(src===cache||src===ART.grandGateway)calls.push([src,args]);return old.call(x,src,...args)};
    try{
      drawPastCity(east);drawPastCity(east);
      const f=.95+.08*level(east),m=.74*f/3,expect=[0,0,414,261,east.x-225*m,east.y+19*f-162*m,414*m,261*m];
      if(calls.length!==2||calls.some(([source,args])=>source!==cache||args.some((v,i)=>Math.abs(v-expect[i])>1e-9)))return false;
      if(pack()!==before||S.b.length!==count||!terrain.every((v,i)=>v===ground[i])||hitTest(east.x+9,east.y-45)!==east)return false;
      calls=[];S.prac=true;drawPastCity(east);S.prac=false;
      S.test=true;drawPastCity(east);S.test=false;
      return calls.length===2&&calls.every(([src,args])=>src===ART.grandGateway&&args.every((v,i)=>Math.abs(v-expect[i])<1e-9))&&sindhGatewayReliefCache.canvas===cache;
    }finally{x.drawImage=old}
   })()`),'Map1 draw uses one cached exact source-rect/anchor stamp, pack/terrain/hit unchanged; practice/test remains original '+w+'x'+h);
  E("newGame(0,1,0,2,true);started=true;S.reveal=1;layout()");
  assert(E(`(()=>{const cache=sindhGatewayReliefCache.canvas,b=pack();drawPastFort(byId.get(S.sc.fort));return cache===sindhGatewayReliefCache.canvas&&b===pack()})()`),'Map2 sanctuary independent');
  assert.equal(p.st.bad.length,0,'No invalid draw calls '+w+'x'+h);
 }
 console.log('Gateway relief:',n,'RGB source pixels, mean channel delta',+(delta/n/3).toFixed(2),'; exact alpha/flags, one 432216-byte cache, no repeated fallback; Map1 actual draw/save/terrain/hit and Map2 + practice/legacy across three viewports PASS');
})().catch(e=>{console.error(e);process.exit(1)});
