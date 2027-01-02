const fs=require('node:fs'),assert=require('node:assert/strict'),path=require('node:path'),{createCanvas,loadImage}=require('@napi-rs/canvas');
const src=fs.readFileSync(path.join(__dirname,'helicopter_visuals.js'),'utf8');
const base=path.resolve(__dirname,'..');
const h=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
assert(h.includes('if(campaignHeliArt())return drawCampaignRotor(a,b,yaw,id)'));
assert(h.includes("k==='heli'&&campaignHeliArt()&&drawCampaignHeliAirframe(u,a,b,lift,bearing)"));
assert(h.includes('if(layers)heliLayer(x,layers.shadow,a,b,v)'));
assert(h.includes('if(layers)heliLayer(x,layers.body,a,b-lift,v)'));
(async()=>{const image=await loadImage(path.join(base,'base/motor.webp'));new Function('image','createCanvas','assert',src+`
 const ART={motor:image},MOTOR=['atgm','scout','tank','heavy','gun','mlrs','sam','truck','general','van','merchant','heli'],VSIZE={heli:1.25};
 const document={createElement:()=>createCanvas(128,128)},S={sc:{},test:false};
 const calls=[];const x={drawImage:(...a)=>calls.push(a)};
 let exact=0;
 for(let side=0;side<2;side++)for(let j=0;j<16;j++){
  const original=createCanvas(128,128),og=original.getContext('2d');og.drawImage(image,j*128,(side*12+11)*128,128,128,0,0,128,128);
  const before=og.getImageData(0,0,128,128).data,p=helicopterPlanes(side,j),body=p.body.getContext('2d').getImageData(0,0,128,128).data,shadow=p.shadow.getContext('2d').getImageData(0,0,128,128).data;
  let count=0,airframe=0;
  for(let i=0;i<before.length;i+=4){
   assert.equal(body[i+3]+shadow[i+3],before[i+3],'Lost alpha');
   assert(!(body[i+3]&&shadow[i+3]),'Duplicate alpha');
   if(shadow[i+3]){assert(shadow[i+3]<250);count++}
   if(before[i+3]>=250){assert.equal(body[i+3],before[i+3],'Opaque model pixel removed');airframe++}
   exact++;
  }
  assert(count>400&&airframe>400,'Invalid shadow/body split')
 }
 const u={k:'heli',s:0,i:6},snapshot=JSON.stringify(u);
 calls.length=0;assert(drawCampaignHeliAirframe(u,100,150,39,4));
 assert.equal(calls.length,2);assert.equal(calls[0][2],150-36*1.25);assert.equal(calls[1][2],150-39-36*1.25);
 assert.equal(calls[0][3],64*1.25);assert.equal(calls[1][3],64*1.25);assert.equal(JSON.stringify(u),snapshot);
 calls.length=0;assert(drawCampaignHeliAirframe(u,100,150,-1,4));assert.equal(calls[0][2],150-36*1.25);assert.equal(calls[1][2],150+1-36*1.25);
 assert(heliRenderCache.size<=12);assert(campaignHeliArt());S.test=true;assert(!campaignHeliArt());S.test=false;S.sc=null;assert(!campaignHeliArt());
 ART.motor=null;assert(!drawCampaignHeliAirframe(u,0,0,0,4),'Missing asset fallback broken');
 console.log('Native 32-cell alpha partition ('+exact+' pixels), original opaque silhouette, bounded cache, grounded shadow/unchanged scale, draw hooks, fallback and no state mutation PASS');
 `)(image,createCanvas,assert)})().catch(e=>{console.error(e);process.exitCode=1});
