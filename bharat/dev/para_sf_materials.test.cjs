const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createCanvas,Image}=require('@napi-rs/canvas');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
const im=new Image();im.src=fs.readFileSync(path.join(__dirname,'../base/armoured.webp'));
function extract(a,b){const i=html.indexOf(a),j=html.indexOf(b,i+1);assert(i>=0&&j>i,a);return html.slice(i,j)}
(async()=>{
 await im.decode();assert.equal(im.width,2560);assert.equal(im.height,3640);
 const src=extract('function meghnadhFallBand(','// One scale for everything')+
 extract('function squadSheet(','function squadPositions(');
 const layer=new Function('ART','document','S','blackOps',src+'\nreturn {paraDressSheet,paraDressCell,shadeParaDress,paraDressCells,paraDressPages,infantryFrame,meghnadhFrame,meghnadhFallBand,squadSheet}')({armoured:im},{createElement:()=>createCanvas(80,70)},{sc:{},test:false},()=>false);
 const S={sc:1,test:false};
 const legacy=new Function('ART','document','S','blackOps',src+'\nreturn {squadSheet}')({armoured:im},{createElement:()=>createCanvas(80,70)},S,()=>false);
 const sheet=layer.paraDressSheet();
 assert.equal(sheet.width,im.width);assert.equal(sheet.height,im.height);assert.equal(sheet.source,im);
 assert.equal(layer.paraDressSheet(),sheet);
 assert.equal(layer.squadSheet({k:'para',s:0}),sheet);
 assert.equal(layer.squadSheet({k:'para',s:1}),im);
 assert.equal(layer.squadSheet({k:'troops',s:0}),im);
 S.test=true;assert.equal(legacy.squadSheet({k:'para',s:0}),im);
 S.test=false;S.prac=true;assert.equal(legacy.squadSheet({k:'para',s:0}),im);S.prac=false;S.sc=null;assert.equal(legacy.squadSheet({k:'para',s:0}),im);
 const a=createCanvas(80,70),g=a.getContext('2d'),b=createCanvas(80,70),h=b.getContext('2d');
 let changed=0,min=99999,max=0,gold=0,actual=0,alphaEdges=0;
 for(let r=0;r<52;r++)for(let d=0;d<16;d++){
  g.clearRect(0,0,80,70);g.drawImage(im,d*80,r*70,80,70,0,0,80,70);
  const original=g.getImageData(0,0,80,70),src=original.data.slice(),copy=src.slice(),stats=layer.shadeParaDress(copy,r,d);
  assert(stats.opaque>100&&stats.changed>50,'material colour must be visible '+r+','+d);
  changed+=stats.changed;min=Math.min(min,stats.changed);max=Math.max(max,stats.changed);
  for(let i=0;i<copy.length;i+=4){
   assert.equal(copy[i+3],src[i+3],'source opacity changed');
   if(src[i+3]<145){assert.deepEqual(copy.subarray(i,i+4),src.subarray(i,i+4),'edge/shadow recoloured');alphaEdges++}
  }
  const cell=layer.paraDressCell(im,r,d);
  assert(cell&&cell.width===1280&&cell.height===70);
  assert.equal(layer.paraDressCell(im,r,d),cell,'native cached cell reused');
  assert.equal(cell.paraAtlasRow,r);
  assert.equal(layer.paraDressPages.get(r),cell,'shared native row page');
  assert(layer.paraDressCells.size<=832&&layer.paraDressPages.size<=52,'bounded material cache');
  h.clearRect(0,0,80,70);layer.infantryFrame(h,0,d,r,40,50,sheet,2.5);
  const rendered=h.getImageData(0,0,80,70).data.slice();
  for(let i=0;i<src.length;i+=4){
   assert.equal(rendered[i+3],src[i+3],'native opacity changed');
   if(rendered[i]!==src[i]||rendered[i+1]!==src[i+1]||rendered[i+2]!==src[i+2])actual++;
  }
  // Exact existing gold identity: for every fully opaque changed hero
  // mask pixel, both base paint and resulting gold match the original.
  g.clearRect(0,0,80,70);layer.meghnadhFrame(g,0,d,r,40,50,im,2.5);
  const oldHero=g.getImageData(0,0,80,70).data.slice();
  h.clearRect(0,0,80,70);layer.meghnadhFrame(h,0,d,r,40,50,sheet,2.5);
  const newHero=h.getImageData(0,0,80,70).data;
  let yellow=0;
  for(let i=0;i<src.length;i+=4)if(src[i+3]===255&&src[i+2]-src[i]>28&&oldHero[i]>oldHero[i+2]){
   assert.deepEqual(newHero.subarray(i,i+4),oldHero.subarray(i,i+4),'opaque hero gold altered');
   yellow++
  }
  if(r>=44)assert(yellow>0,'existing fall gold band lost '+r+','+d);
  gold+=yellow;
 }
 assert(changed>150000&&actual>=changed*.995&&gold>4000);
 assert.equal(layer.paraDressCells.size,832);assert.equal(layer.paraDressPages.size,52);
 const first=layer.paraDressPages.get(0);assert.equal(layer.paraDressCell(im,0,0),first,'no old-cell eviction');
 const page=require('./page_stub.cjs')(path.resolve(__dirname,'../..'),{w:390,h:844,touch:true});await page.settle();
 assert(page.E("(()=>{newGame(0,1,0,2,true);started=true;paused=false;const u=S.u.find(q=>q.k==='para'&&!q.s);const p=pack();drawPeople(u,u.x,u.y,1,false);return !!squadSheet(u)?.paraDress&&pack()===p})()"));
 assert(!page.st.bad.length,JSON.stringify(page.st.bad));
 assert(html.includes("u.s===0&&!!S?.sc&&!S.test&&!S.prac?paraDressSheet():ART.armoured,SOLDIER"));
 console.log('Native Para (SF) original material pass: 832 cells/'+changed+' changed authored pixels ('+min+'–'+max+' per cell), '+actual+' actual rendered RGB differences, '+gold+' exact gold pixels, '+alphaEdges+' original low-opacity/edge pixels preserved in pure pass, all 832 native alpha footprints and original animation anchors, 52 shared row pages / all 832 source cells retained, actual page draw/save and practice scope PASS')
})().catch(e=>{console.error(e);process.exit(1)});
