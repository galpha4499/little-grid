const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
const {createCanvas,Image}=require('@napi-rs/canvas');
;(async()=>{
 const root=process.argv[2]||'.',h=fs.readFileSync(root+'/bharat/index.html','utf8');
 const mark='// BHARAT_SINDH_ARCHITECTURAL_CRAFT_V1';
 assert(h.includes(mark),'Architectural craft layer missing');
 const snippet=h.slice(h.indexOf(mark),h.indexOf('function pastPiece(i,a,b,k=1,g=x,shade=true){',h.indexOf(mark)));
 const art={};
 for(const name of ['pastTown','pastTownLife']){const image=new Image();image.src=fs.readFileSync(root+'/bharat/'+name+'.webp');await image.decode();art[name]=image}
 const f=new Function('ART','document',snippet+'\nreturn {cell:sindhCraftCell,cache:sindhCraftCache};')(art,{createElement:()=>createCanvas(1,1)});
 const changes=[];
 for(let i=0;i<4;i++)for(let v=0;v<4;v++){
  const src=createCanvas(132,180),g=src.getContext('2d');g.drawImage(v?art.pastTownLife:art.pastTown,i*132,v?(v-1)*180:0,132,180,0,0,132,180);
  const a=g.getImageData(0,0,132,180).data,c=f.cell(i,v),b=c.getContext('2d').getImageData(0,0,132,180).data;
  assert(c.width===132&&c.height===180&&c===f.cell(i,v),'Same inherited dimensions and cached cell');
  let n=0,delta=0;
  for(let k=0;k<a.length;k+=4){
   assert.equal(a[k+3],b[k+3],'Inherited alpha differs at cell '+i+':'+v+' pixel '+k/4);
   const d=Math.abs(a[k]-b[k])+Math.abs(a[k+1]-b[k+1])+Math.abs(a[k+2]-b[k+2]);
   if(d){assert(a[k+3]>=250,'Modified clear/antialiased margin');n++;delta+=d}
  }
  assert(n>175&&delta/n>10,'Meaningful visible cell craft required '+i+':'+v+' '+n+' '+(delta/n));
  changes.push([i,v,n,+(delta/n/3).toFixed(1)])
 }
 assert(f.cache.size===16,'Bounded original four sprites × four variants');
 // Invalid optional atlas shape takes old draw fallback without producing invalid rectangles.
 const variant=art.pastTownLife;art.pastTownLife={width:1,height:1};assert.equal(f.cell(1,1),null);
 art.pastTownLife=variant;
 const p=page(root,{w:390,h:844,touch:true});await p.settle();const E=p.E;
 E("newGame(0,1,0,1);started=true;S.reveal=1;layout();");
 assert(E(`(()=>{const [river,east]=arrivalVillages(),p=pack(),n=S.b.length,terrain=Array.from(ground);
 drawPastCity(river);drawPastCity(east);grandSindhCore(x,river.x,river.y,.95,0,'major');
 const key='grand-sindh-civic-street-v1-',a=paintCache.get(key+'river-craft'),b=paintCache.get(key+'east-craft'),c=paintCache.get(key+'major-craft');
 return a.width===432&&a.height===282&&b.width===a.width&&c.height===a.height&&
   sindhCraftCache.size>0&&sindhCraftCache.size<=16&&beforeEqual(p,n,terrain)&&
   hitTest(river.x+16,river.y-32)===river&&hitTest(east.x+9,east.y-45)===east;
 function beforeEqual(p,n,terrain){return p===pack()&&n===S.b.length&&terrain.every((a,i)=>a===ground[i])}
 })()`),'Actual Map1 courtyard art same pack, terrain, footprint and objective hit');
 E("newGame(0,1,0,2,true);started=true;S.reveal=1;layout()");
 assert(E(`(()=>{const b=pack(),fort=byId.get(S.sc.fort),n=sindhCraftCache.size;drawPastFort(fort);drawPastFort(fort);return b===pack()&&n===sindhCraftCache.size})()`),'Map2 static north and legacy fort art unaffected');
 // Guard actual render mode and distinguish old ground cache from campaign layer.
 assert(E(`(()=>{const key='grand-sindh-civic-street-v1-',n=sindhCraftCache.size;
 S.prac=true;const p=pack();pastPiece(1,100,100,1,x,false);const original=grandSindhGround('river');
 const same=n===sindhCraftCache.size&&p===pack()&&paintCache.get(key+'river')===original;
 S.prac=false;const styled=grandSindhGround('river');
 return same&&styled===paintCache.get(key+'river-craft')&&styled!==original&&original.width===styled.width&&original.height===styled.height
 })()`),'No practice craft variant or stale inlay bleed into practice ground cache');
 assert.equal(p.st.bad.length,0,'no invalid draw calls');
 console.log('Architectural craft: 16 real sprite cells exact alpha; RGB pixels and mean channel deltas',JSON.stringify(changes));
 console.log('Map1 real draw/terrain/pack/hit/cache; Map2 static fort; practice separation PASS');
})().catch(e=>{console.error(e);process.exit(1)});
