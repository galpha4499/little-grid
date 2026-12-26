// Offline only. Run with Node and @napi-rs/canvas installed. All coordinates
// are in miniature model space (+Y forward, +Z up), as in render_open.py.
const {createCanvas,ImageData}=require('@napi-rs/canvas')
const {writeFileSync}=require('node:fs')
const {sin,cos,PI,hypot,min,max,round,ceil,floor}=Math
const TAU=2*PI, add=(a,b)=>a.map((v,i)=>v+b[i]), sub=(a,b)=>a.map((v,i)=>v-b[i])
const mul=(a,k)=>a.map(v=>v*k), unit=a=>mul(a,1/hypot(...a))
const cross=([x,y,z],[a,b,c])=>[y*c-z*b,z*a-x*c,x*b-y*a]
const cloth=0xede6cf, boot=0x38251c, steel=0x546979, leather=0x84452a, gun=0x26313b
const vertical=[0,0,1], right=[1,0,0]
const aa=3, scale=2*aa*1.3
function model(w,h,base,angle){
 const W=w*aa,H=h*aa,C=cos(angle),S=sin(angle)
 const depth=new Float32Array(W*H).fill(-1000),rgba=new Uint8ClampedArray(W*H*4)
 function project([x,y,z],shadow=false){
  let a=C*x+S*y,b=S*x-C*y
  if(shadow){a-=z*.74;b+=z*.36;z=0}
  return [W/2+a*scale,base*aa+(.574*b-.819*z)*scale,.819*b+.574*z,z]
 }
 function triangle(a,b,c,color){
  const dx=b[0]-a[0],dy=b[1]-a[1],ex=c[0]-a[0],ey=c[1]-a[1],det=dx*ey-ex*dy
  if(Math.abs(det)<.0001)return
  let r=color>>16,g=color>>8&255,l=color&255
  if(color){
   const [nx,ny,nz]=unit(cross(sub(b,a).slice(0,3),sub(c,a).slice(0,3)))
   const sign=nz<0?-1:1
   const sun=sign*(nx*.66-ny*.67+nz*.31),sky=sign*(-ny*.819+nz*.574)
   const light=.61+.52*max(0,sun)+.24*max(0,sky)+.12*Math.pow(max(0,sun),10)
   r=r*light;g=g*light;l=l*(.95*light+.055)
  }
  const lo=max(0,ceil(min(a[0],b[0],c[0]))),hi=min(W-1,floor(max(a[0],b[0],c[0])))
  const end=min(H-1,floor(max(a[1],b[1],c[1])))
  for(let y=max(0,ceil(min(a[1],b[1],c[1])));y<=end;y++)for(let x=lo;x<=hi;x++){
   const u=((x-a[0])*ey-(y-a[1])*ex)/det,v=((y-a[1])*dx-(x-a[0])*dy)/det
   if(u<0||v<0||u+v>1)continue
   const i=y*W+x,j=i*4
   if(!color){if(depth[i]===-1000){rgba[j]=20;rgba[j+1]=20;rgba[j+2]=14;rgba[j+3]=164*min(1,max(0,(min(x,y,W-x,H-y)-aa)/(3*aa)))}continue}
   const z=a[2]+u*(b[2]-a[2])+v*(c[2]-a[2])
   if(z<=depth[i])continue
   depth[i]=z
   const ao=.68+.32*min(1,(a[3]+u*(b[3]-a[3])+v*(c[3]-a[3]))/5)
   rgba[j]=r*ao;rgba[j+1]=g*ao;rgba[j+2]=l*ao;rgba[j+3]=255
  }
 }
 // Tapered solid between joints. Chamfered edges catch the key light.
 function rod(a,b,r,color,d=r,tip=1,n=8){
  const axis=unit(sub(b,a)),i=unit(cross(axis,Math.abs(axis[0])>.98?vertical:right)),j=cross(axis,i)
  const ring=Array.from({length:n},(_,k)=>{
   const t=(k+.5)*TAU/n
   return add(mul(i,d*cos(t)/cos(PI/n)),mul(j,r*sin(t)/cos(PI/n)))
  })
  for(let shadow of [false,true]){
   const A=ring.map(p=>project(add(p,a),shadow)),B=ring.map(p=>project(add(mul(p,tip),b),shadow))
   const col=shadow?0:color
   for(let k=0;k<n;k++){
    const m=(k+1)%n
    triangle(A[k],A[m],B[k],col);triangle(B[k],B[m],A[m],col)
    if(k>0&&m){triangle(A[0],A[k],A[m],col);triangle(B[0],B[k],B[m],col)}
   }
  }
 }
 function layer(p,r,d,h,c,t=1,n=8){rod(p,add(p,[0,0,h]),r,c,d,t,n)}
 function finish(){
  const out=new Uint8ClampedArray(w*h*4)
  for(let y=0;y<H;y++)for(let x=0;x<W;x++){
   const i=y*W+x
   if(depth[i]<-999)continue
   let edge=0
   for(let k of [-W*2,2*W,-2,2])if(depth[i+k]>depth[i]+.55||depth[i+k]<-999)edge++
   for(let k=0;k<3;k++)rgba[i*4+k]*=1-edge*.115
   if(x<aa||x>=W-aa||y<aa||y>=H-aa)throw Error('clipped figure '+[x,y,W,H])
  }
  for(let y=0;y<h;y++)for(let x=0;x<w;x++){
   let j=4*(y*w+x),r=0,g=0,b=0,a=0
   for(let v=0;v<aa;v++)for(let u=0;u<aa;u++){
    const i=((y*aa+v)*W+x*aa+u)*4,m=rgba[i+3]
    r+=rgba[i]*m;g+=rgba[i+1]*m;b+=rgba[i+2]*m;a+=m
   }
   if(a){out[j]=r/a;out[j+1]=g/a;out[j+2]=b/a;out[j+3]=a/(aa*aa)}
  }
  return new ImageData(out,w,h)
 }
 return {rod,layer,finish}
}
function pose(citizen,team,heading,action,p){
 const {rod,layer,finish}=citizen?model(88,80,56,heading):model(64,56,40,heading)
 const blue=team?0xf5422b:0x1384ff,dark=team?0xac3023:0x1755af
 const skin=citizen?0xe3a374:0xc1855f
 const run=action==='run',move=run||action==='walk',aim=action==='fire'
 const work=['mine','camp','farm','build'].includes(action)
 const stride=move?cos(TAU*p):0,lift=move?-sin(TAU*p):0
 const breath=action==='idle'?sin(TAU*p):0
 const strike=work?[0,.06,.20,.55,.94,1,.95,.8,.54,.24][p]:0
 const recoil=aim?[0,1,.6,.22][p]:0
 const bob=move?(Math.abs(lift)*(run?.85:.54)-.29):breath*.16
 const bend=aim?.93:work?strike*(action==='farm'?1.4:1):run?.52:0
 const waist=(citizen?6.35:4.82)+bob-bend, chest=waist+(citizen?6.4:4.75)
 const lean=(run?1.38:move?.54:aim?.9:0)+strike*2-recoil*.68
 const side=stride*.21+breath*.09, top=[side,lean,chest], hip=[0,0,waist]
 for(let s of [-1,1]){
  const step=move?(lift*s>0?stride:Math.asin(stride)*2/PI)*s*(run?3.35:citizen?3.1:2.42):s*(aim?1.65:work?1.32:.53)
  const rise=max(0,lift*s)*(run?2.16:1.31)
  const foot=[s*(citizen?1.42:1.11),step,.8+rise]
  const knee=[foot[0],step*.48+rise*.87+bend+.32,(waist+rise)*.5]
  const leg=citizen?0x514838:0x645b3e,size=citizen?1.09:.89
  rod(foot,knee,size*.86,leg,size,1.08)
  rod(knee,[s*size,0,waist+.28],size,leg,size*1.07,1.09)
  layer(add(foot,[0,.37,-.8]),size*1.1,size*1.52,1.49,boot,.88)
  layer(add(foot,[0,.37,-.8]),size*1.12,size*1.53,.42,0x211e1d)
 }
 const width=citizen?2.79:2.17
 rod(hip,top,width,citizen?blue:dark,width*.76,1.04)
 layer(add(hip,[0,.03,.45]),width*1.07,width*.85,.79,boot)
 layer(add(hip,[0,width*.83,.46]),.51,.14,.72,0xc99d53)
 layer(add(top,[0,-width*.91,-4.68]),width*.86,1.04,3.93,citizen?dark:0x626341)
 layer(add(top,[0,-width*.91,-1.67]),width*.88,1.13,.67,citizen?cloth:blue)
 for(let s of [-1,1])rod(add(top,[s*width*.66,-1,-1]),add(top,[s*width*.66,1.45,-.32]),.33,leather)
 // Face, hair and a broad brim or rolled-edge combat helmet.
 const head=add(top,[0,.18,-.1]),r=citizen?2.19:1.83
 layer(head,r,r,3.21,skin,1.02,12)
 layer(add(head,[0,-.83,.88]),r*.96,r*.62,2.1,boot)
 const hat=add(head,[0,0,2.65])
 if(citizen){
  layer(hat,3.98,3.98,.5,0xffcc65,1,16)
  layer(add(hat,[0,0,.48]),2.8,2.8,.72,leather,1,16)
  layer(add(hat,[0,0,1.18]),2.71,2.71,1.02,0xf7b543,.81,16)
  layer(add(hat,[0,0,2.17]),2.17,2.17,.5,0xffd776,.59,16)
  for(let s of [-1,1])layer(add(head,[s*.87,2,1.17]),.19,.16,.45,boot)
 }else{
  layer(add(head,[0,1.64,1.11]),1.62,.54,1.03,0x18212a)
  layer(add(head,[0,2.16,1.75]),1.2,.1,.25,0x8ac6cd)
  layer(add(hat,[0,0,-.48]),2.58,2.58,.61,dark,1,12)
  layer(hat,2.5,2.5,1.24,blue,.87,12)
  layer(add(hat,[0,0,1.23]),2.18,2.18,.75,blue,.5,12)
 }
 function arm(s,hand){
  const shoulder=add(top,[s*width,0,-.86])
  const elbow=add(mul(add(shoulder,hand),.5),[s*.56,-.77,-.87])
  rod(shoulder,elbow,citizen?1.15:.97,citizen?cloth:blue,1.11)
  rod(elbow,hand,.83,citizen?skin:dark,.87,.94)
  layer(add(hand,[0,0,-.72]),.82,.83,1.48,citizen?skin:boot)
 }
 if(citizen){
  const farm=action==='farm',chop=action==='camp',build=action==='build'
  const hand=work?[1.8,2.8+strike*1.6,chest+.21-5.74*strike-(farm?.55:0)]:[3.62,.94-stride*1.6,waist+1.75+lift*.42]
  const tilt=work?(farm?1.68+strike*.45:-.33+2.35*strike):.09+stride*.13
  const dir=[0,sin(tilt),cos(tilt)],end=add(hand,mul(dir,build?4.8:6.36))
  rod(add(hand,mul(dir,work?-3.5:-6.66)),end,.49,leather)
  const blade=[0,cos(tilt),-sin(tilt)]
  rod(add(end,mul(blade,build?-1.42:farm?0:-2.61)),add(end,mul(blade,build?1.65:2.63)),build?1:.73,steel,.77,chop?1.85:1)
  if(farm)rod(add(end,[-2,0,0]),add(end,[2,0,0]),.6,steel,.7)
  arm(1,hand);arm(-1,work?add(hand,mul(dir,1.85)):[-3.42,1.13+stride*2.57,waist+1.74+.75*Math.abs(stride)])
 }else{
  const grip=add(top,[1.96,1.52-recoil*.45,(aim?-.19:-1.82)+.27*lift])
  const barrel=unit([aim?-.085:-.27,1,(aim?.02+.14*recoil:run?.26:-.14)+stride*.09])
  const at=t=>add(grip,mul(barrel,t))
  rod(at(-3.63),at(3.61),.62,gun,.79)
  rod(at(3.5),at(7.73),.32,0x171e25)
  rod(at(6.99),at(7.86),.41,steel)
  rod(at(.89),add(at(.65),[0,0,-1.86]),.45,gun)
  rod(add(at(.2),[0,0,.89]),add(at(1.8),[0,0,.89]),.36,steel)
  arm(1,grip);arm(-1,at(2.86))
 }
 return finish()
}
// 16 bearings per side. Pair rows of 8 stationary job bearings to save space.
for(const citizen of [true,false]){
 const w=citizen?88:64,h=citizen?80:56,atlas=createCanvas(32*w,(citizen?34:28)*h),ctx=atlas.getContext('2d')
 function strip(action,start,count,bearings=16){
  for(let team=0;team<2;team++)for(let i=0;i<count;i++)for(let j=0;j<bearings;j++){
   let phase=['idle','walk','run'].includes(action)?i/count:i
   const cell=(i*2+team)*bearings+j
   ctx.putImageData(pose(citizen,team,j*TAU/bearings,action,phase),cell%32*w,(start+floor(cell/32))*h)
  }
 }
 strip('idle',0,4);strip('walk',4,10)
 if(citizen)['mine','camp','farm','build'].forEach((kind,i)=>strip(kind,14+5*i,10,8))
 else{strip('run',14,10);strip('fire',24,4)}
 const name=citizen?'workers':'infantry'
 writeFileSync(__dirname+'/'+name+'.webp',atlas.toBuffer('image/webp',94))
}
