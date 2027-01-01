"""The land of a large map in pieces. apply(html, world) changes the page script only, never the rules.

With world=None (today's map) the page is returned as it is. Each change names the text it replaces and
stops if that text is missing or appears twice, so an edit by someone else is never lost silently.
"""
import re

FULL, MID, PIECE = 200, 400, 440   # map units per piece at each level, and pixels per piece side

CODE = r'''// ================================================================ THE LAND IN PIECES
// ART.land is one small picture of the whole map. Sharper pieces near the view are laid over it as they arrive.
const LANDS=[{n:'m',u:@MID@,d:@DM@},{n:'f',u:@FULL@,d:@DF@}],LANDMB=80,landGot=new Map(),landBad=new Map()
let landMB=0,landBusy=0,landTick=0,landCx=0,landCy=0,landDx=0,landDy=0
const landUrl=k=>'land/'+k+'.webp'
async function landFetch(k){
 landBusy++
 try{
  let p
  if(self.createImageBitmap&&location.protocol!=='file:'){let r=await fetch(landUrl(k));if(!r.ok)throw Error(r.status);p=await createImageBitmap(await r.blob())}
  else{p=new Image();p.src=landUrl(k);await p.decode()}
  let mb=p.width*p.height*4/1048576;landGot.set(k,{p,mb,at:landTick});landMB+=mb;landBad.delete(k)
 }catch{let n=(landBad.get(k)?.n||0)+1;landBad.set(k,{n,at:performance.now()+min(60,2.5*2**n)*1000})}
 landBusy--
}
// Pieces not used for the longest time go first. Whatever this frame needs always stays.
function landTrim(){
 if(landMB<=LANDMB)return
 for(let [k,q] of [...landGot].sort((a,b)=>a[1].at-b[1].at)){if(landMB<=LANDMB||q.at===landTick)break;landGot.delete(k);landMB-=q.mb;q.p.close?.()}
}
function drawLand(s){
 // Edges sit on whole screen pixels, and the map moves by whole pixels, so neighbours meet without a line.
 let m=x.getTransform(),ox=Math.round(m.e),oy=Math.round(m.f),e=v=>Math.round(v*s),x0=max(0,-ox/s),y0=max(0,-oy/s),x1=min(W,(cv.width-ox)/s),y1=min(H,(cv.height-oy)/s)
 if(x1<=x0||y1<=y0)return
 x.setTransform(1,0,0,1,0,0);landTick++
 let q0=ART.land.width/W,q1=ART.land.height/H,px=e(x0),py=e(y0);x.drawImage(ART.land,x0*q0,y0*q1,(x1-x0)*q0,(y1-y0)*q1,ox+px,oy+py,e(x1)-px,oy*0+e(y1)-py)
 let lv=s<=q0*1.25?-1:s<=LANDS[0].d*1.25?0:1
 if(lv>=0){
  let L=LANDS[lv],c0=D(x0/L.u),r0=D(y0/L.u),c1=D((x1-.01)/L.u),r1=D((y1-.01)/L.u),want=[]
  const lay=(l,i,j,a,b,c,d)=>{ // draw the part a,b to c,d of piece i,j; false when it is not here
   let G=LANDS[l],q=landGot.get(G.n+'_'+String(i).padStart(2,0)+'_'+String(j).padStart(2,0));if(!q)return false;q.at=landTick
   let w=min(G.u,W-i*G.u),h=min(G.u,H-j*G.u),u=q.p.width/w,v=q.p.height/h,l0=e(a),t0=e(b);x.drawImage(q.p,(a-i*G.u)*u,(b-j*G.u)*v,(c-a)*u,(d-b)*v,ox+l0,oy+t0,e(c)-l0,e(d)-t0);return true}
  for(let j=r0;j<=r1;j++)for(let i=c0;i<=c1;i++){
   let a=i*L.u,b=j*L.u,c=min(W,a+L.u),d=min(H,b+L.u);if(lay(lv,i,j,a,b,c,d))continue
   want.push([L.n,i,j,Math.hypot((a+c)/2-cx,(b+d)/2-cy)]);let K=LANDS[1-lv],r=K.u/L.u
   if(lv)lay(0,D(i/r),D(j/r),a,b,c,d)
   else for(let n=D(b/K.u);n*K.u<d;n++)for(let m_=D(a/K.u);m_*K.u<c;m_++)lay(1,m_,n,m_*K.u,n*K.u,min(W,(m_+1)*K.u),min(H,(n+1)*K.u))
  }
  // With the view complete, fetch one row or column ahead on the side the map is moving to.
  if(cx!==landCx||cy!==landCy){landDx=Math.sign(cx-landCx);landDy=Math.sign(cy-landCy);landCx=cx;landCy=cy}
  if(!want.length&&landMB<LANDMB*.8){
   let i=landDx>0?c1+1:c0-1,j=landDy>0?r1+1:r0-1,nx=Math.ceil(W/L.u),ny=Math.ceil(H/L.u)
   if(landDx&&i>=0&&i<nx)for(let n=r0;n<=r1;n++)want.push([L.n,i,n,n]);if(landDy&&j>=0&&j<ny)for(let n=c0;n<=c1;n++)want.push([L.n,n,j,n])}
  if(landBusy<4&&want.length){let now=performance.now();want.sort((a,b)=>a[3]-b[3])
   for(let [n,i,j] of want){if(landBusy>=4)break;let k=n+'_'+String(i).padStart(2,0)+'_'+String(j).padStart(2,0);if(landGot.has(k)||landNow.has(k)||landBad.get(k)?.at>now)continue;landNow.add(k);landFetch(k).finally(()=>landNow.delete(k))}}
 }
 landTrim()
 x.globalCompositeOperation='multiply';x.fillStyle='#c4b69c';x.fillRect(ox+px,oy+py,e(x1)-px,e(y1)-py);x.globalCompositeOperation='source-over'
 x.setTransform(m)
}
const landNow=new Set()
let miniLand=null
'''.replace('oy*0+', '')

WATER = r'''function waterLight(){
 // Glints tied to places on the map, wherever there is water in view.
 let g=z<.8?72:36,x0=D((cx-vw/2/z)/g),x1=D((cx+vw/2/z)/g),y0=D((cy-vh/2/z)/g),y1=D((cy+vh/2/z)/g)
 for(let r=max(0,y0);r<=y1;r++)for(let c=max(0,x0);c<=x1;c++){
  let n=(c*7349+r*9151+c*r*37)%997,u=c*g+n%g,v=r*g+(n*13)%g
  if(u>W-20||v>H-10||at(u,v)!==1||at(u+13,v)!==1)continue
  let p=(t*(.21+n%4*.064)+n*.373)%1,f=Math.sin(p*Math.PI),a=u+p*8
  disc(a,v,(.8+n%6*.72)*f,.32+n%3*.17,'#ccfcff',.36*f)
  if(n%3===0)disc(a+3,v+2.4,2*f,.48,'#fffde5',.64*f)
 }
}
'''


def once(s, a, b):
    n = s.count(a)
    assert n == 1, f'expected once, found {n} times: {a[:90]!r}'
    return s.replace(a, b)


def apply(html, world):
    if not world:
        return html
    W, H = world['W'], world['H']
    mw, mh = 224, round(224 * H / W)
    css = lambda sel, h, gap, left: f'{sel}#mini{{width:{round(h*W/H)}px;height:{h}px}}#msg{{left:{left.replace("#", str(round(h*W/H)+gap))}}}'
    L = 'calc(var(--l) + #px)'
    code = CODE
    for k, v in {'MID': MID, 'FULL': FULL, 'DM': PIECE / MID, 'DF': PIECE / FULL}.items():
        code = code.replace(f'@{k}@', f'{v:g}')
    s = html
    # The small map has the shape of the land, and the notices beside it move over.
    s = once(s, '</style></head>', css('', 80, 8, L)
             + '@media(min-width:760px) and (min-height:600px){' + css('', 119, 20, '#px') + '}'
             + '@media(max-height:520px){' + css('', 69, 8, L) + '}\n</style></head>')
    s = once(s, '<canvas id=mini width=192 height=220 ', f'<canvas id=mini width={mw} height={mh} ')
    s = once(s, "k+'.webp':'base/'+k+'.webp';await q.decode();ART[k]=q}", "k+'.webp':k==='land'?'land/whole.webp':'base/'+k+'.webp';await q.decode();ART[k]=q}")
    s = once(s, 'function draw(f=1){\n', code + 'function draw(f=1){\n')
    s = once(s, " x.drawImage(ART.land,0,0,W,H)\n x.save();x.globalCompositeOperation='multiply';x.fillStyle='#c4b69c';x.fillRect(0,0,W,H);x.restore()\n", ' drawLand(s)\n')
    # The mirrored haze past the north and south edge already reads ART.land by its own size, so the whole picture serves it.
    assert s.count('let q=ART.land.height/H,n=210;') == 1
    s = once(s, "f=192/W,h=220/H;g.drawImage(ART.land,0,0,192,220);g.save();g.globalCompositeOperation='multiply';g.fillStyle='#c4b69c';g.fillRect(0,0,192,220);g.restore()\n",
             f"f={mw}/W,h={mh}/H;if(!miniLand){{miniLand=document.createElement('canvas');miniLand.width={mw};miniLand.height={mh};let q=miniLand.getContext('2d');q.imageSmoothingQuality='high';q.drawImage(ART.land,0,0,{mw},{mh});q.globalCompositeOperation='multiply';q.fillStyle='#c4b69c';q.fillRect(0,0,{mw},{mh})}}g.drawImage(miniLand,0,0)\n")
    s = once(s, 'g.drawImage(fogC,0,0,192,220)', f'g.drawImage(fogC,0,0,{mw},{mh})')
    # The satellite badge keeps its place at the foot of the small map.
    s = once(s, "if(N(0).sat>0){let w=watch(0);g.fillStyle=w?'#0b3a4fe6'", f"if(N(0).sat>0){{g.save();g.translate(0,{mh-220});let w=watch(0);g.fillStyle=w?'#0b3a4fe6'")
    s = once(s, "working(0,'dish')?passLeft(0)+'s':'!',60,204)}", "working(0,'dish')?passLeft(0)+'s':'!',60,204);g.restore()}")
    # Today's glints and surf are written for today's sea. Glints follow the map; surf belongs in the painting.
    s, n = re.subn(r'function waterLight\(\)\{\n.*?\n\}\n', lambda _: WATER, s, flags=re.S)
    assert n == 1, 'waterLight'
    assert 'ART.land,0,0,W,H' not in s and '192,220' not in s
    return s


if __name__ == '__main__':
    import json, sys
    src, out = sys.argv[1], sys.argv[2]
    world = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else None
    open(out, 'w').write(apply(open(src).read(), world))
