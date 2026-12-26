// Offline only. Render the blue side with render_armour.py, then run
// node pack_armour.cjs /tmp/armour.png with @napi-rs/canvas installed.
const {createCanvas,loadImage}=require('@napi-rs/canvas')
const {writeFileSync}=require('node:fs')
const {join}=require('node:path')
const bearings=16,rows=40
// Suppress low-alpha noise from the shadow catcher. Keep the contact
// shadows within their own cell, including the outermost headings.
function finishAtlas(im,bearings=16,rows=40){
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
 const im=await loadImage(process.argv[2])
 if(im.width!==96*bearings||im.height!==84*rows)throw Error('Expected 16 columns of 40 poses at 3x')
 const blue=finishAtlas(im),g=blue.getContext('2d'),data=g.getImageData(0,0,im.width,im.height)
 const atlas=createCanvas(80*bearings*2,70*rows),a=atlas.getContext('2d')
 a.imageSmoothingQuality='high'
 a.drawImage(blue,0,0,atlas.width/2,atlas.height)
 recolour(data)
 g.putImageData(data,0,0)
 a.drawImage(blue,atlas.width/2,0,atlas.width/2,atlas.height)
 writeFileSync(join(__dirname,'armoured.webp'),atlas.toBuffer('image/webp',94))
}
function recolour(data){
 // Only tinted fabric has this much blue chroma. Preserve lighting,
 // graphite plates and amber visors, even in the recoil frames.
 const t=data.data
 for(let i=0;i<t.length;i+=4){
  const r=t[i],green=t[i+1],b=t[i+2]
  if(!t[i+3]||b-green<20||green-r<12||b-r<48)continue
  const weight=Math.min(1,(b-r-48)/38,(b-green-20)/20)
  t[i]=r+(b-r)*weight
  t[i+1]=green+(r+.23*(b-r)-green)*weight
  t[i+2]=b+(r+.10*(b-r)-b)*weight
 }
}
module.exports={finishAtlas,recolour}
if(require.main===module)bake().catch(e=>{console.error(e);process.exitCode=1})
