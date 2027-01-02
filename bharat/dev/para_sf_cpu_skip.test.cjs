const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createCanvas,Image}=require('@napi-rs/canvas');
const root=path.join(__dirname,'..'),html=fs.readFileSync(path.join(root,'index.html'),'utf8');
assert(html.includes('BHARAT_PARA_SF_CPU_SKIP_V1'));assert(html.includes("const g=paraDressScratch.getContext('2d',{willReadFrequently:true});g.clearRect(0,0,80,70)"));assert(html.includes("page.getContext('2d').putImageData(d,bearing*80,0);cell=page"));
const originalGenerator=fs.readFileSync(path.join(__dirname,'para_sf_materials.py'),'utf8');
// The original v62 implementation remains in its independent generator,
// enabling exact paired testing of the conservative CPU-only layer.
const old=originalGenerator.split('src=r"""')[1].split('"""\n    rep(')[0];
const cut=(s,a,b)=>{const i=s.indexOf(a),j=s.indexOf(b,i+1);assert(i>=0&&j>i,a);return s.slice(i,j)};
const fall=cut(html,'function meghnadhFallBand(','// BHARAT_PARA_SF_MATERIALS_V1');
const updated=cut(html,'// BHARAT_PARA_SF_MATERIALS_V1','const meghnadhHelmets=new Map()');
const source=new Image();source.src=fs.readFileSync(path.join(root,'base/armoured.webp'));
function make(program){
 const counts={surfaces:0,sourceTransfers:0,sourcePixels:0,reads:0,puts:0},ctxSeen=new WeakSet();
 const document={createElement(){
  counts.surfaces++;const c=createCanvas(1,1),get=c.getContext.bind(c);
  c.getContext=(...args)=>{
   const g=get(...args);
   if(!ctxSeen.has(g)){
    ctxSeen.add(g);
    const draw=g.drawImage.bind(g),read=g.getImageData.bind(g),put=g.putImageData.bind(g);
    g.drawImage=(image,...a)=>{if(image===source){counts.sourceTransfers++;counts.sourcePixels+=a[2]*a[3]}return draw(image,...a)};
    g.getImageData=(...args)=>{counts.reads++;return read(...args)};
    g.putImageData=(...args)=>{counts.puts++;return put(...args)};
   }
   return g
  };return c
 }};
 const a=new Function('ART','document',fall+program+'\nreturn {paraDressSheet,paraDressCell,paraDressPages,paraDressCells}')({armoured:source},document);
 a.paraDressSheet();return {a,counts}
}
;(async()=>{
 await source.decode();assert.equal(source.width,2560);assert.equal(source.height,3640);
 const prev=make(old),next=make(updated);
 // All 16 bearings of all 52 idle/walk/run/action/recovery rows. Exact
 // native RGBA output, not only source alpha and material pixel counts.
 for(let r=0;r<52;r++)for(let b=0;b<16;b++){
  const p=prev.a.paraDressCell(source,r,b),q=next.a.paraDressCell(source,r,b);
  assert(p&&q&&p.width===1280&&q.width===1280&&q.height===70);
  assert.deepEqual(q.getContext('2d').getImageData(b*80,0,80,70).data,p.getContext('2d').getImageData(b*80,0,80,70).data,'native source cell '+r+':'+b);
 }
 assert.equal(prev.counts.sourceTransfers,832);assert.equal(next.counts.sourceTransfers,832);
 assert.equal(prev.counts.sourcePixels,next.counts.sourcePixels);
 assert.equal(prev.counts.surfaces,53);assert.equal(next.counts.surfaces,53);
 assert.equal(next.a.paraDressPages.size,52);assert.equal(next.a.paraDressCells.size,832);
 const before=JSON.stringify(next.counts);
 for(let k=0;k<4;k++)for(let r=0;r<52;r++)for(let b=0;b<16;b++)assert.equal(next.a.paraDressCell(source,r,b),next.a.paraDressPages.get(r));
 assert.equal(JSON.stringify(next.counts),before,'warm group draw must not read or repaint');
 console.log('Para native CPU preparation: all 832 source cells byte-equivalent v62; identical 832 atlas transfers and 53 canvas contexts, same source pixels, 3328 warm requests zero transfers/reads/paints, no changed context/asset/cache PASS');
})().catch(e=>{console.error(e);process.exit(1)});
