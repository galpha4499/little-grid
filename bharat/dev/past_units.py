"""Draw the war elephant and the Sindhi spearmen from the sheets in bharat/past. Run from the repository root.
Safe to run again. Art: based on 0 A.D. by Wildfire Games, CC BY-SA 3.0, see bharat/past/CREDITS.md."""
from pathlib import Path
import json, re, sys
html=Path('bharat/index.html');s=html.read_text()
VERSION=sys.argv[1] if len(sys.argv)>1 and sys.argv[1].isdigit() else '11'
if 'PAST_UNITS_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(s.count(a),a[:120])
        s=s.replace(a,b)
    T={}
    for k,n in (('eleph','eleph'),('sspear','spear'),('village1','village1'),('village2','village2'),('sbow','sarcher'),('dahir','dahir'),('surya','surya'),('parimal','parimal')):
        j=json.loads(Path(f'bharat/past/{n}.json').read_text());T[k]=dict(f=n,px=j['px'],r=j['rows'],c=[v for c in j['cells'] for v in c])
    table=re.sub(r'(\d)\.0(?=[,\]])',r'\1',json.dumps(T,separators=(',',':')))
    rep('function drawAncient(u,a,b,f){\n','''// PAST_UNITS_V1. Moving sheets for the units of 711, in bharat/past with their credits. A unit keeps its plain
// figure until its sheet has loaded, or for good if it can't load. Cells: x, y, width, height, foot x, foot y.
const PAST='''+table+'''
for(const k in PAST)artReady.then(async()=>{const q=new Image();q.src='past/'+PAST[k].f+'.webp';try{await q.decode()}catch{if(!q.naturalWidth)return}PAST[k].i=[q,0]},()=>{})
// Side 1 gets the same sheet with its blue ties turned red, made only if it ever fields one.
function pastSheet(k,s){
 const i=PAST[k].i;if(!s)return i[0];if(i[1])return i[1]
 try{const c=document.createElement('canvas');c.width=i[0].width;c.height=i[0].height;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(i[0],0,0);const d=g.getImageData(0,0,c.width,c.height),p=d.data
  for(let j=0;j<p.length;j+=4)if(p[j+3]&&p[j+2]-p[j]>34&&p[j+2]-p[j+1]>12){const r=p[j];p[j]=p[j+2];p[j+1]=p[j+1]*.5;p[j+2]=r*.8}
  g.putImageData(d,0,0);i[1]=c}catch{i[1]=i[0]}
 return i[1]
}
function pastFrame(g,k,s,act,i,bearing,a,b,size=SOLDIER){
 const q=PAST[k],[n0,n]=q.r[act],o=((n0+clamp(i,0,n-1))*16+(bearing&15))*6,c=q.c,m=size/q.px
 g.drawImage(pastSheet(k,s),c[o],c[o+1],c[o+2],c[o+3],a-c[o+4]*m,b-c[o+5]*m,c[o+2]*m,c[o+3]*m)
}
// Ground covered since the unit first came into view, so that feet keep step with speed. Never stored on the unit.
const pastSteps=new WeakMap()
function pastStep(u,a,b){let p=pastSteps.get(u);if(!p)pastSteps.set(u,p={a,b,d:u.i*7});const d=Math.hypot(a-p.a,(b-p.b)*YK);if(d<40)p.d+=d;p.a=a;p.b=b;return p.d}
function drawPast(u,a,b,f){
 const k=u.k,q=PAST[k],yaw=vehicleAngle(u,f),bearing=Math.round(yaw*16/TAU)&15,now=S.t+(paused?0:f*.1),d=pastStep(u,a,b),since=u.show>0?3-u.show+.1*f:9
 const pick=(j,stride,hit)=>{const n=act=>q.r[act][1],w=D((d/stride+j*.382)*n('walk'))%n('walk')
  if(u.panic>0)return ['panic',D(now*9+u.i)%n('panic')]
  const e=since-j*.07;if(e>=0&&e<hit)return ['attack',D(e/hit*n('attack'))]
  return u.mv?['walk',w]:['idle',D(now*.7+j*.6+u.i*.3)%n('idle')]}
 if(VIPS.includes(k)){let act=u.mv?'walk':'idle',n=q.r[act][1],i=u.mv?D(d/10*n)%n:D(now*.9+u.i)%n;pastFrame(x,k,0,act,i,bearing,a,b)}
 else if(k==='eleph'||k==='dahir')pastFrame(x,k,u.s,...pick(0,26,.8),bearing,a,b)
 else for(const p of squadPositions(u,a,b,yaw))pastFrame(x,k,u.s,...pick(p.j,11,.6),bearing,p.x,p.y)
}
function drawFallenPast(g){
 if(!PAST[g.k].r.fall)return;const e=S.t-g.t,bearing=Math.round((g.a||0)*16/TAU)&15,n=PAST[g.k].r.fall[1];x.globalAlpha=min(1,(46-e)/8)
 if(g.k==='eleph'||g.k==='dahir')pastFrame(x,g.k,g.s,'fall',D(e*4),bearing,g.x,g.y)
 else for(const p of squadPositions(g,g.x,g.y,g.a||0))pastFrame(x,g.k,g.s,'fall',D((e-p.j*.06)*8),bearing,p.x,p.y)
 x.globalAlpha=1
}
function drawAncient(u,a,b,f){
 if(PAST[u.k]?.i){drawPast(u,a,b,f);if(u.panic>0){x.fillStyle='#ffd27a';x.font='700 11px sans-serif';x.fillText('!',a-2,b-42)}return}
''')
    rep('function drawFallenAncient(g){','function drawFallenAncient(g){if(PAST[g.k]?.i)return drawFallenPast(g);')
    rep(" if(ANCIENT.has(k)){let big="," if(PAST[k]?.i){if(k==='eleph'||k==='dahir')pastFrame(g,k,s,'idle',0,5,a-3,b+16,.64);else if(VIPS.includes(k))pastFrame(g,k,0,'idle',0,5,a,b+12,1);else for(const [i,[c,d]] of [[-8,4],[7,6],[-1,14]].entries())pastFrame(g,k,s,'idle',i%2,6,a+c,b+d,1);return}\n if(ANCIENT.has(k)){let big=")
    rep('Historical figures are stand-ins until the final sheets arrive.','Sindhi units use finished historical sheets; the Umayyad units are being refined.')
    m=re.search(r"<p class=ver>[^<]*<span id=offline>'\+offline\+'</span></p>",s);assert m
    s=s.replace(m[0],m[0]+'<p class=ver>War elephant and Sindhi spearmen based on art from <a href="http://www.wildfiregames.com/" target=_blank rel=noopener>0 A.D. by Wildfire Games</a>, <a href="http://creativecommons.org/licenses/by-sa/3.0/" target=_blank rel=noopener>CC BY-SA 3.0</a>. <a href="https://github.com/galpha4499/little-grid/blob/main/bharat/past/CREDITS.md" target=_blank rel=noopener>Files and changes</a></p>')
    html.write_text(s)
sw=Path('bharat/sw.js');t=sw.read_text()
if 'past/eleph' not in t:t=t.replace("const files=[","const files=['./past/eleph.webp','./past/spear.webp',",1)
if 'past/village1' not in t:t=t.replace("const files=[","const files=['./past/village1.webp','./past/village2.webp',",1)
if 'past/sarcher' not in t:t=t.replace("const files=[","const files=['./past/sarcher.webp','./past/dahir.webp','./past/surya.webp','./past/parimal.webp',",1)
t=re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'"+VERSION+"'",t,count=1);sw.write_text(t)
