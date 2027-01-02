const fs=require('fs'),assert=require('node:assert/strict'),{createCanvas,Image}=require('@napi-rs/canvas');
const html=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8');
const im=new Image();im.src=fs.readFileSync('bharat/base/armoured.webp');
function layer(html,img,createCanvas){
 const start=html.indexOf('// BHARAT_MEGHNADH_FALL_IDENTITY_V1');
 const s=html.slice(start<0?html.indexOf('const meghnadhHelmets=new Map()'):start,html.indexOf('// One scale for everything'));
 return new Function('ART','document',s+';return {meghnadhFrame,infantryFrame,meghnadhHelmets,band:typeof meghnadhFallBand==="function"?meghnadhFallBand:null}')({armoured:img},{createElement:()=>createCanvas(80,70)});
}
async function main(){
 await im.decode();assert.equal(im.width,2560);assert.equal(im.height,3640);
 const L=layer(html,im,createCanvas);assert(L.band);const c=createCanvas(80,70),g=c.getContext('2d');
 // Compare source and overlay at exactly the atlas's native 80x70 cells.
 // k=2.5 preserves source dimensions, b=50 anchors source top at zero.
 let total=0,nonempty=0,min=999,max=0;
 for(let row=44;row<52;row++)for(let b=0;b<16;b++){
  g.clearRect(0,0,80,70);L.infantryFrame(g,0,b,row,40,50,im,2.5);const a=g.getImageData(0,0,80,70).data.slice();
  g.clearRect(0,0,80,70);L.meghnadhFrame(g,0,b,row,40,50,im,2.5);const d=g.getImageData(0,0,80,70).data,band=L.band(row,b);
  let changed=0;
  for(let i=0;i<a.length;i+=4)if(a[i]!==d[i]||a[i+1]!==d[i+1]||a[i+2]!==d[i+2]||a[i+3]!==d[i+3]){
   const q=i/4,x=q%80,y=Math.floor(q/80);
   assert(a[i+3]>=236&&a[i+2]-a[i]>28&&a[i+2]-a[i+1]>8&&band(x,y),'changed out-of-band or non-blue pixel');
   assert(d[i]>d[i+2],'gold trim');changed++;
  }
  if(changed)nonempty++;min=Math.min(min,changed);max=Math.max(max,changed);total+=changed;
  assert(L.meghnadhHelmets.size<=48,'cache cap');
 }
 assert.equal(nonempty,128,'every fall/bearing cell has visible gold helmet');
 // The opposite side and all nonhero members retain original source.
 g.clearRect(0,0,80,70);L.infantryFrame(g,1,3,51,40,50,im,2.5);let a=g.getImageData(0,0,80,70).data.slice();
 g.clearRect(0,0,80,70);L.meghnadhFrame(g,1,3,51,40,50,im,2.5);assert.deepEqual(a,g.getImageData(0,0,80,70).data);
 console.log('Meghnadh exact native fall helmet trim',total,'blue-to-gold pixels across',nonempty,'cells, per cell',min,max,'all outside projected band and opposite side exact, bounded cache PASS');
}
if(require.main===module)main().catch(e=>{console.error(e);process.exit(1)});
module.exports={layer,im};
