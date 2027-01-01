"""Use licensed generic Umayyad atlases without duplicate commander decode."""
from pathlib import Path
import json,re
root=Path('bharat');p=root/'index.html';s=p.read_text()
if 'BHARAT_UMAYYAD_RENDER_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a[:120],s.count(a))
        s=s.replace(a,b,1)
    m=re.search(r'^const PAST=(\{[^\n]+\})$',s,re.M)
    assert m
    T=json.loads(m[1])
    for k,n in (('uspear','uspear'),('ubow','uarcher'),('uhorse','uhorse'),('ucamel','ucamel'),('usiege','usiege')):
        j=json.loads((root/'past'/f'{n}.json').read_text());T[k]=dict(f=n,px=j['px'],side=1,r=j['rows'],c=[v for c in j['cells'] for v in c])
    table=re.sub(r'(\d)\.0(?=[,\]])',r'\1',json.dumps(T,separators=(',',':')))
    rep(m[0],'// BHARAT_UMAYYAD_RENDER_V1\nconst PAST='+table+'\nPAST.qasim=PAST.uhorse')
    rep('for(const k in PAST)artReady.then','for(const k in PAST)if(k!==\'qasim\')artReady.then')
    rep('const i=PAST[k].i;if(!s)return i[0];if(i[1])return i[1]','const q=PAST[k],i=q.i;if(s===(q.side||0)||q.side===1)return i[0];if(i[1])return i[1]')
    rep("const q=PAST[k],[n0,n]=q.r[act],o=", "const q=PAST[k],[n0,n]=q.r[act]||q.r.idle,o=")
    rep("if(u.panic>0)return ['panic',D(now*9+u.i)%n('panic')]","if(u.panic>0&&q.r.panic)return ['panic',D(now*9+u.i)%n('panic')]")
    rep("if(e>=0&&e<hit)return ['attack',D(e/hit*n('attack'))]","if(e>=0&&e<hit&&q.r.attack)return ['attack',D(e/hit*n('attack'))]")
    rep('function drawPast(u,a,b,f){','''function mountedPositions(a,b,line){
 let c=Math.cos(line),s=Math.sin(line);return [[0,0],[-19,-10],[19,-10]].map(([dx,dy],j)=>({j,x:a+c*dx+s*dy,y:b+(s*dx-c*dy)/YK})).sort((p,q)=>p.y-q.y)
}
function qasimBanner(p){
 x.save();x.strokeStyle='#775337';x.lineWidth=1.25;x.beginPath();x.moveTo(p.x+1,p.y-12);x.lineTo(p.x+1,p.y-40);x.stroke()
 x.fillStyle='#a83c2d';x.beginPath();x.moveTo(p.x+1,p.y-40);x.lineTo(p.x+13,p.y-37);x.lineTo(p.x+1,p.y-31);x.fill();x.restore()
}
function drawPast(u,a,b,f){''')
    rep("else if(k==='eleph'||k==='dahir')pastFrame(x,k,u.s,...pick(0,26,.8),bearing,a,b)\n else for", """else if(k==='eleph'||k==='dahir'||k==='usiege')pastFrame(x,k,u.s,...pick(0,26,.8),bearing,a,b)
 else if(['uhorse','ucamel','qasim'].includes(k)){for(const p of mountedPositions(a,b,yaw)){pastFrame(x,k,u.s,...pick(p.j,24,.75),bearing,p.x,p.y);if(k==='qasim'&&p.j===1)qasimBanner(p)}}
 else for""")
    rep("if(g.k==='eleph'||g.k==='dahir')pastFrame(x,g.k,g.s,'fall',D(e*4),bearing,g.x,g.y)\n else for", """if(g.k==='eleph'||g.k==='dahir'||g.k==='usiege')pastFrame(x,g.k,g.s,'fall',D(e*4),bearing,g.x,g.y)
 else if(['uhorse','ucamel','qasim'].includes(g.k))for(const p of mountedPositions(g.x,g.y,g.a||0))pastFrame(x,g.k,g.s,'fall',D((e-p.j*.06)*5),bearing,p.x,p.y)
 else for""")
    rep("if(k==='eleph'||k==='dahir')pastFrame(g,k,s,'idle',0,5,a-3,b+16,.64);else if(VIPS.includes(k))", "if(k==='eleph'||k==='dahir'||k==='usiege'||k==='uhorse'||k==='ucamel'||k==='qasim')pastFrame(g,k,s,'idle',0,5,a-3,b+16,.64);else if(VIPS.includes(k))")
    rep('Sindhi units use finished historical sheets; the Umayyad units are being refined.','Finished animated historical sheets for both armies and the royal family.')
    rep('Sindhi army, royal family and villagers based on art from','Historical armies, royal family and villagers based on art from')
    rep('>0 A.D. by Wildfire Games</a>, <a href="http://creativecommons.org/licenses/by-sa/3.0/"','>0 A.D. by Wildfire Games</a> and <a href="https://github.com/0ADMods/millenniumad" target=_blank rel=noopener>Millennium A.D.</a>, <a href="http://creativecommons.org/licenses/by-sa/3.0/"')
    p.write_text(s)
sw=root/'sw.js';t=sw.read_text()
if 'past/uspear.webp' not in t:t=t.replace("const files=[","const files=['./past/uspear.webp','./past/uarcher.webp','./past/uhorse.webp','./past/ucamel.webp','./past/usiege.webp',",1)
t=re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'23'",t,count=1);sw.write_text(t)
