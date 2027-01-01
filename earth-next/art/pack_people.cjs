// Pack both sides from the blue models. Zero is the full-rate fallback.
// node art/pack_people.cjs .bake [variant numbers]
const {createCanvas,loadImage}=require('@napi-rs/canvas')
const {join}=require('node:path')
const {writeFileSync}=require('node:fs')
const {finishAtlas,recolour}=require('../../little-front-v7/art/pack_armour.cjs')
async function pack(n){
 const p=join(process.argv[2],'people'+n+'.png')
 const im=await loadImage(p),rows=n?25:45,w=16*144,h=rows*128
 if(im.width!==w||im.height!==h)throw Error(p+' '+im.width+' x '+im.height)
 const s=finishAtlas(im,16,rows),g=s.getContext('2d'),d=g.getImageData(0,0,w,h),t=d.data
 for(let i=0;i<t.length;i+=4)if(t[i+3]<22)t[i+3]=0
 // The compact sheets use only the first eight bearings of the last row.
 if(n)for(let y=h-128;y<h;y++)t.fill(0,(y*w+w/2)*4,(y+1)*w*4)
 const a=createCanvas(w*2,h),x=a.getContext('2d')
 x.putImageData(d,0,0)
 recolour(d)
 x.putImageData(d,w,0)
 const b=a.toBuffer('image/webp',81)
 const file=n?'people'+n+'.webp':'base/artisan.webp'
 writeFileSync(join(__dirname,'..',file),b)
 console.log(file,b.length)
}
;(async()=>{
 const ids=process.argv.slice(3).map(Number)
 for(const n of ids.length?ids:[1,2,3,4,5,0])await pack(n)
})().catch(e=>{console.error(e);process.exitCode=1})
