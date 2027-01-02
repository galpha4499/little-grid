// Build-time only: node art/pack_shadows.cjs from earth-lite (uses @napi-rs/canvas).
// Adapted from Bharat's home cast shadows. Project once, not on a player's first tap.
// No source image is edited. Each tile is 2x, with its building anchor at 176,56.
const fs=require('node:fs'),{createCanvas,loadImage}=require('@napi-rs/canvas');
const keys=['camp','mine','well','univ','library','market','barracks','airbase','fort','power','chip','server','store','atom','data'];
const mainCells=[1,2,3,5,6,7,8,12,14],workCells=[0,3,4,5,6,8];
const W=288,H=144,cols=5,atlas=createCanvas(W*cols,H*6),g=atlas.getContext('2d');
function project(img,sx,sy,w,h,ax,ay,i){
 const src=createCanvas(w,h).getContext('2d');src.drawImage(img,sx,sy,w,h,0,0,w,h);
 const p=src.getImageData(0,0,w,h).data,low=new Int16Array(w).fill(-1);
 for(let a=0;a<w;a++)for(let b=h-1;b>=0;b--)if(p[4*(b*w+a)+3]>145){low[a]=b;break}
 const tile=createCanvas(W,H),ctx=tile.getContext('2d'),mask=ctx.createImageData(W,H);
 let filled=0;
 for(let a=0;a<w;a++){
  if(low[a]<0)continue;
  let sum=0,count=0;
  for(let c=Math.max(0,a-2);c<=Math.min(a+2,w-1);c++)if(low[c]>=0){sum+=low[c];count++}
  const floor=Math.max(low[a],sum/count);
  for(let b=0;b<=low[a];b++){
   const alpha=p[(b*w+a)*4+3];if(alpha<110)continue;
   const height=floor-b;
   const x=Math.round(176+(a-ax-.86*height)*2/3),y=Math.round(56+(floor-ay+.18*height)*2/3);
   if(x<3||x>=W-3||y<3||y>=H-3)throw Error('mask out of bounds: '+[i,a,b,x,y]);
   const strength=Math.round((110-38*Math.min(1,height/(i<15?60:136)))*Math.min(1,alpha/210));
   for(let dx=-1;dx<=1;dx++){
    const j=((y*W+x+dx)*4);mask.data.set([25,29,22],j);
    mask.data[j+3]=Math.max(mask.data[j+3],strength*(dx?.72:1));filled++
   }
  }
 }
 if(!filled)throw Error('empty tile '+i);
 ctx.putImageData(mask,0,0);
 g.filter='blur(1.15px)';g.drawImage(tile,W*(i%cols),H*Math.floor(i/cols));
}
(async()=>{
 const [town,build,works,works2]=await Promise.all(['town.webp','base/build.webp','works.webp','works2.webp'].map(f=>loadImage(fs.readFileSync(f))));
 for(let i=0;i<15;i++)project(town,i*132,0,132,180,66,114,i);
 // Both factions share identical building geometry. No farm, dock, rig or sea tiles.
 mainCells.forEach((cell,i)=>project(build,cell%12*336,Math.floor(cell/12)*672,336,336,168,222,15+i));
 workCells.forEach((cell,i)=>project(cell<6?works:works2,cell%6*336,0,336,336,168,222,24+i));
 fs.writeFileSync('district-shade.webp',atlas.toBuffer('image/webp',72));
 console.log('Generated 15 district tiles and '+keys.length+' structure shadows: '+keys.join(','));
})().catch(e=>{console.error(e);process.exitCode=1});
