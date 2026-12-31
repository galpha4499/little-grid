// Bake both sides from the same Blender poses. The runtime only needs WebP.
const {createCanvas,loadImage}=require('@napi-rs/canvas')
const {join}=require('node:path')
const {writeFileSync}=require('node:fs')
const {finishAtlas,recolour}=require('./pack_armour.cjs')
const sheets={
 // columns, rows, source width/height, output width/height per tile
 artisan:[16,40,72,64,72,64],
 motor:[16,12,128,128,128,128],
 aviation:[5,1,256,256,256,256],
 fleet:[8,10,216,216,180,180]
}
async function bake(name){
 const [cols,rows,sx,sy,w,h]=sheets[name]
 const image=await loadImage(join(process.argv[2],name+'.png'))
 if(image.width!==cols*sx||image.height!==rows*sy)throw Error(name+' sheet size')
 const source=finishAtlas(image,cols,rows),g=source.getContext('2d')
 const d=g.getImageData(0,0,source.width,source.height),t=d.data
 // Clear the shadow catcher's faint grain outside each model.
 for(let i=0;i<t.length;i+=4){
  if(t[i+3]<22)t[i+3]=0
 }
 g.putImageData(d,0,0)
 const vertical=name==='motor',cw=cols*w,ch=rows*h
 const atlas=createCanvas(vertical?cw:cw*2,vertical?ch*2:ch),a=atlas.getContext('2d')
 a.imageSmoothingQuality='high'
 a.drawImage(source,0,0,cw,ch)
 recolour(d)
 g.putImageData(d,0,0)
 a.drawImage(source,vertical?0:cw,vertical?ch:0,cw,ch)
 const buf=atlas.toBuffer('image/webp',94)
 writeFileSync(join(__dirname,name+'.webp'),buf)
 console.log(name,atlas.width,atlas.height,buf.length)
}
;(async()=>{for(const name of process.argv.slice(3).length?process.argv.slice(3):Object.keys(sheets))await bake(name)})().catch(e=>{console.error(e);process.exitCode=1})
