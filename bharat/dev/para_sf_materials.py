"""Campaign Para (SF) material art only, original source geometry and animation.

A Civilization V/VI visual study suggests a compact readable khaki vest/pack over
muted olive cloth. Reuse our own inherited authored atlas; no foreign game
pixels, gear geometry, equipment mechanics, changed footprints or new assets.
"""
MARK='BHARAT_PARA_SF_MATERIALS_V1'

def apply_para_sf_materials(html):
    if MARK in html:return html
    def rep(a,b):
        nonlocal html
        assert html.count(a)==1,(a[:120],html.count(a))
        html=html.replace(a,b,1)
    src=r"""// BHARAT_PARA_SF_MATERIALS_V1 — a campaign-only material pass over
// the original 80×70 pose cell. No new silhouette, projectile, pose or asset.
// Project the existing vest/pack's rough material region through the same
// authored camera and pose (see render_armour.py). Only already opaque-ish
// warm cloth pixels in that area take the warmer webbing colour.
function paraDressVest(row,bearing){
 const moving=row>=4&&row<36,running=row>=20&&row<36,aiming=row>=36&&row<44,kneel=aiming&&row>=40;
 const fall=Math.max(0,row-43)/8,drop=fall*fall*(3-2*fall),kick=aiming?[0,1,.55,.16][row%4]:0;
 const breath=row<4?Math.sin(row*Math.PI/2):0,p=(row-4)*Math.PI/8,stride=moving?Math.cos(p):0,rise=moving?-Math.sin(p):0;
 let hip=kneel?5.04:8.15+(running?.69:.38)*rise*rise+.115*breath-(aiming?1.23:running?.48:0);
 hip+=(2.06-hip)*drop;
 const RX=(q,a)=>[q[0],q[1]*Math.cos(a)-q[2]*Math.sin(a),q[1]*Math.sin(a)+q[2]*Math.cos(a)];
 const RY=(q,a)=>[q[0]*Math.cos(a)+q[2]*Math.sin(a),q[1],-q[0]*Math.sin(a)+q[2]*Math.cos(a)];
 const RZ=(q,a)=>[q[0]*Math.cos(a)-q[1]*Math.sin(a),q[0]*Math.sin(a)+q[1]*Math.cos(a),q[2]];
 function project(q){
  const t=RY(RX(RZ(q,.18*stride-.14),-(running?.245:aiming?.18+.05*kick:.154)),1.54*drop+.035*stride);
  const h=RZ([t[0]+.27*stride,t[1],t[2]+hip],-bearing*Math.PI/8);
  return [40+2.75*h[0],50-2.75*(.574*h[1]+.819*h[2])]
 }
 const cross=(a,b,c)=>(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);
 function region(w,y0,y1,z0,z1){
  const pts=[];
  for(const a of [-w,w])for(const b of [y0,y1])for(const c of [z0,z1])pts.push(project([a,b,c]));
  pts.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
  const half=L=>{const H=[];for(const p of L){while(H.length>1&&cross(H[H.length-2],H[H.length-1],p)<=0)H.pop();H.push(p)}return H.slice(0,-1)};
  const hull=half(pts).concat(half(pts.slice().reverse()));
  const edges=hull.map((a,i)=>{const b=hull[(i+1)%hull.length],dx=b[0]-a[0],dy=b[1]-a[1];return [a[0],a[1],dx,dy,.45*Math.hypot(dx,dy)]});
  return (x,y)=>edges.every(([a,b,dx,dy,t])=>dx*(y+.5-b)-dy*(x+.5-a)>=-t)
 }
 const vest=region(2.08,-1.53,1.95,1.20,5.25),pack=region(1.80,-3.40,-1.30,1.50,5.25);
 return (x,y)=>vest(x,y)||pack(x,y)
}
function shadeParaDress(p,row,bearing){
 const region=paraDressVest(row,bearing);
 const blue=i=>p[i+3]>30&&p[i+2]-p[i]>28&&p[i+2]-p[i+1]>8;
 let top=70;
 for(let y=0;y<70&&top===70;y++)for(let a=0;a<80;a++)if(blue((y*80+a)*4)){top=y;break}
 let bottom=top;
 for(let y=top;y<Math.min(70,top+10);y++){let n=0;for(let a=0;a<80;a++)if(blue((y*80+a)*4))n++;if(!n&&y>top+1)break;bottom=y}
 const fallen=row>=44?meghnadhFallBand(row,bearing):null;
 let opaque=0,changed=0;
 for(let y=0;y<70;y++)for(let a=0;a<80;a++){
  const i=(y*80+a)*4,r=p[i],g=p[i+1],b=p[i+2],alpha=p[i+3],l=.24*r+.65*g+.11*b;
  if(alpha<145)continue;
  opaque++;
  // Existing shadow, translucent silhouette edges, exposed warm skin,
  // neutral equipment and the exact blue→gold helmet mask remain intact.
  let nr,ng,nb,w;
  if(blue(i)){
   if(fallen?fallen(a,y):y>=top&&y<=bottom)continue;
   nr=l*.88-2;ng=l*.97+3;nb=l*1.06+10;w=.88
  }else if(r>g+22&&g>b+8&&r>90)continue;
  else if(r>b+10&&g>b+6&&r>=g-10&&l>48){
   if(region(a,y)){nr=l*.99+12;ng=l*.93+11;nb=l*.72+8;w=.82}
   else{const warm=Math.max(0,Math.min(1,(l-155)/62));nr=l*.88+7+warm*12;ng=l*.99+5-warm*2;nb=l*.72+4+warm*14;w=.92}
  }else continue;
  p[i]=r+(nr-r)*w;p[i+1]=g+(ng-g)*w;p[i+2]=b+(nb-b)*w;
  if(p[i]!==r||p[i+1]!==g||p[i+2]!==b)changed++
 }
 return {opaque,changed}
}
// Paint each original column/row exactly once per loaded atlas. Lazy
// 1280×70 row pages keep one shared 80×70 scratch canvas and no per-cell
// contexts. The max footprint is 52 row pages (~17.8 MiB), not an LRU:
// a large multi-heading army must never repeatedly repaint evicted cells.
const paraDressCells=new Map(),paraDressPages=new Map();
let paraDressView=null,paraDressScratch=null;
function paraDressSheet(){
 const source=ART.armoured;
 if(!source||source.width!==2560||source.height!==3640)return source;
 if(!paraDressView||paraDressView.source!==source){paraDressCells.clear();paraDressPages.clear();paraDressScratch=null;paraDressView={paraDress:true,source,width:source.width,height:source.height}}
 return paraDressView
}
function paraDressCell(source,row,bearing){
 if(row<0||row>=52||bearing<0||bearing>=16||!Number.isInteger(row)||!Number.isInteger(bearing))return null;
 const key=row*16+bearing;
 if(paraDressCells.has(key))return paraDressCells.get(key);
 let cell=null;
 try{
  if(!paraDressScratch){const c=document.createElement('canvas');c.width=80;c.height=70;paraDressScratch=c}
  const g=paraDressScratch.getContext('2d',{willReadFrequently:true});g.clearRect(0,0,80,70);
  g.drawImage(source,bearing*80,row*70,80,70,0,0,80,70);
  const d=g.getImageData(0,0,80,70),stats=shadeParaDress(d.data,row,bearing);
  if(stats.opaque){
   let page=paraDressPages.get(row);
   if(!page){page=document.createElement('canvas');page.width=1280;page.height=70;page.paraAtlasRow=row;paraDressPages.set(row,page)}
   page.getContext('2d').putImageData(d,bearing*80,0);cell=page
  }
 }catch{}
 paraDressCells.set(key,cell);return cell
}
function isCampaignPara(u){return u.k==='para'&&u.s===0&&!!S?.sc&&!S.test&&!S.prac}
"""
    rep('const meghnadhHelmets=new Map()',src+'\nconst meghnadhHelmets=new Map()')
    # Gold mask uses the exact unchanged source, even when the paint pass
    # is active (including all fall positions).
    rep('c.drawImage(img,bearing*80,row*70,80,70,0,0,80,70)','c.drawImage(img?.paraDress?img.source:img,bearing*80,row*70,80,70,0,0,80,70)')
    rep("""function infantryFrame(g,side,bearing,row,a,b,img=ART.armoured,k=1){
 g.drawImage(img,(side*16+bearing)*80,row*70,80,70,a-16*k,b-20*k,32*k,28*k)
}""","""function infantryFrame(g,side,bearing,row,a,b,img=ART.armoured,k=1){
 if(img?.paraDress){const cell=side===0?paraDressCell(img.source,row,bearing):null;
  if(cell){g.drawImage(cell,bearing*80,0,80,70,a-16*k,b-20*k,32*k,28*k);return}
  img=img.source
 }
 g.drawImage(img,(side*16+bearing)*80,row*70,80,70,a-16*k,b-20*k,32*k,28*k)
}""")
    rep("function squadSheet(u){return u.k==='sf'&&u.s===0&&blackOps()||ART.armoured}","function squadSheet(u){return isCampaignPara(u)?paraDressSheet():u.k==='sf'&&u.s===0&&blackOps()||ART.armoured}")
    rep("function sprite(k,s,h,a,b,g=x,bearing=h*2,v=1){\n if(k==='sf'||k==='para')k='troops'","function sprite(k,s,h,a,b,g=x,bearing=h*2,v=1){\n const paraPortrait=k==='para'&&s===0&&!!S?.sc&&!S.test&&!S.prac;\n if(k==='sf'||k==='para')k='troops'")
    rep("""  infantryFrame(g,s,h*2,5,a-8,b+1)
  infantryFrame(g,s,h*2,14,a+6,b+3)
  infantryFrame(g,s,h*2,1,a-1,b+10)""","""  const sheet=paraPortrait?paraDressSheet():ART.armoured;
  infantryFrame(g,s,h*2,5,a-8,b+1,sheet)
  infantryFrame(g,s,h*2,14,a+6,b+3,sheet)
  infantryFrame(g,s,h*2,1,a-1,b+10,sheet)""")
    rep('infantryFrame(x,u.s,bearing,v.row,0,0,ART.armoured,SOLDIER);','infantryFrame(x,u.s,bearing,v.row,0,0,u.s===0&&!!S?.sc&&!S.test&&!S.prac?paraDressSheet():ART.armoured,SOLDIER);')
    rep('infantryFrame(x,u.s,(Math.round(rot*16/TAU)&15),0,a,b-lift-2,u.s===0&&blackOps()||ART.armoured)','infantryFrame(x,u.s,(Math.round(rot*16/TAU)&15),0,a,b-lift-2,isCampaignPara(u)?paraDressSheet():u.s===0&&blackOps()||ART.armoured)')
    return html
