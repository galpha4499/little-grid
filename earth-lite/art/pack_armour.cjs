// Offline only. See render_armour.py for the two Blender passes.
const {createCanvas,loadImage}=require('@napi-rs/canvas')
const {writeFileSync}=require('node:fs')
const {join}=require('node:path')
const bearings=16,mainRows=52,extraRows=15,rows=mainRows+extraRows
// Suppress low-alpha noise from the shadow catcher. Keep the contact
// shadows within their own cell, including the outermost headings.
function finishAtlas(im){
 const {width:w,height:h}=im, c=createCanvas(w,h),g=c.getContext('2d')
 g.drawImage(im,0,0)
 const data=g.getImageData(0,0,w,h),src=data.data.slice(),t=data.data,side=w/bearings,ht=h/rows
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){
  const idx=(y*w+x)*4,v=src[idx+3],dark=Math.max(src[idx],src[idx+1],src[idx+2])<21
  if(v<72&&dark){t[idx+3]=0;continue}
  if(dark&&v<246){
   let sum=0,count=0
   for(let j=-1;j<=1;j++)for(let i=-1;i<=1;i++){
    const b=idx+(j*w+i)*4
    if(src[b+3]>226)continue
    sum+=src[b+3]||0;count++
   }
   let r=Math.max(0,Math.min(1,(sum/count-49)/105))
   const fade=Math.min(1,Math.max(0,Math.min((x%side)/side,1-(x%side)/side,(y%ht)/ht,1-(y%ht)/ht)*9))
   t[idx+3]=r*134*fade;t[idx]=24;t[idx+1]=28;t[idx+2]=26
  }else if(v>231){
   for(let k=0;k<3;k++){
    let sum=src[idx+k]*5,count=5
    for(let off of [-4,4,-w*4,w*4]){
     let val=src[idx+k+off]
     if(src[idx+3+off]>228&&Math.abs(val-src[idx+k])<36){sum+=val;count++}
    }
    t[idx+k]=sum/count
   }
  }
 }
 g.putImageData(data,0,0);return c
}

async function bake(){
 const atlas=createCanvas(80*bearings*2,70*rows),a=atlas.getContext('2d')
 a.imageSmoothingQuality='high'
 for(const [side,name] of ['us','cn'].entries()){
  const im=await loadImage(join(process.argv[2],name+'.png'))
  if(im.width!==96*bearings||im.height!==84*rows)throw Error('Wrong infantry render dimensions')
  a.drawImage(finishAtlas(im),side*atlas.width/2,0,atlas.width/2,atlas.height)
 }
 // Keep the main file within its pre-pass transfer budget. Both sheets
 // retain 80 x 70 cells, US on the left and China on the right.
 function save(name,first,count,quality,budget=Infinity){
  const sheet=createCanvas(atlas.width,70*count)
  sheet.getContext('2d').drawImage(atlas,0,-70*first)
  for(let q=quality;q>=75;q--){
   const bytes=sheet.toBuffer('image/webp',q)
   if(bytes.length>budget)continue
   writeFileSync(join(__dirname,'../base/'+name+'.webp'),bytes)
   console.log(name,bytes.length,'bytes, quality',q)
   return
  }
  throw Error('Infantry sheet exceeds budget')
 }
 save('armoured',0,mainRows,94,2438992)
 // Scenario only. Cover 0–1, lean 2–4, vault 5–10, slide 11–14.
 save('armoured-sf',mainRows,extraRows,86)
}
bake().catch(e=>{console.error(e);process.exitCode=1})
