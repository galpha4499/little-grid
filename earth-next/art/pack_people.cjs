// Both nations from the same poses, as pack_corps.cjs does for the first citizen.
// node pack_people.cjs /tmp   (needs @napi-rs/canvas)
const {createCanvas,loadImage}=require('@napi-rs/canvas'),{join}=require('node:path'),{writeFileSync,existsSync}=require('node:fs')
const {finishAtlas,recolour}=require('../../little-front-v7/art/pack_armour.cjs')
;(async()=>{for(let n=1;n<6;n++){
 const p=join(process.argv[2],'people'+n+'.png');if(!existsSync(p))continue
 const im=await loadImage(p);if(im.width!==1152||im.height!==1408)throw Error(p+' '+im.width+' x '+im.height)
 const s=finishAtlas(im,16,22),g=s.getContext('2d'),d=g.getImageData(0,0,1152,1408),t=d.data
 for(let i=0;i<t.length;i+=4)if(t[i+3]<22)t[i+3]=0
 g.putImageData(d,0,0);const a=createCanvas(2304,1408),x=a.getContext('2d');x.drawImage(s,0,0);recolour(d);g.putImageData(d,0,0);x.drawImage(s,1152,0)
 const b=a.toBuffer('image/webp',88);writeFileSync(join(__dirname,'..','people'+n+'.webp'),b);console.log('people'+n,b.length)
}})().catch(e=>{console.error(e);process.exitCode=1})
