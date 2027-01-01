"""Name Meghnadh Squad and recolour only its point man's helmet band."""
from pathlib import Path
import re
root=Path('bharat');p=root/'index.html';s=p.read_text()
if 'BHARAT_LEADERS_V2' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)
    rep("let i=0;for(let k of ['para','para','para','para','scout','scout'])muster(0,k,230,1080,i++)","let i=0;for(let k of ['para','para','para','para','scout','scout']){muster(0,k,230,1080,i++)}nameMeghnadh()")
    rep("let [fx_,fy]=oldFort(),f=erect(0,'fort',fx_,fy,1)","nameMeghnadh()\n let [fx_,fy]=oldFort(),f=erect(0,'fort',fx_,fy,1)")
    rep('function setMapRegion(stage){',"""// BHARAT_LEADERS_V2: no heroic stats, scale or geometry change.
function nameMeghnadh(){if(!S.sc||S.sc.leaderNamed)return;let u=S.u.find(u=>u.s===0&&u.k==='para');if(u){u.leader='Meghnadh Squad';S.sc.leaderNamed=1}}
function setMapRegion(stage){""")
    rep('delete q.seen;S=q;setMapRegion(', 'delete q.seen;S=q;nameMeghnadh();setMapRegion(')
    rep('function infantryFrame(g,side,bearing,row,a,b,img=ART.armoured,k=1){',"""const meghnadhHelmets=new Map()
function meghnadhFrame(g,side,bearing,row,a,b,img=ART.armoured,k=1){
 infantryFrame(g,side,bearing,row,a,b,img,k);if(side||row>=48)return
 const key=bearing+':'+row;let mask=meghnadhHelmets.get(key)
 if(!mask){try{
  mask=document.createElement('canvas');mask.width=80;mask.height=70;const c=mask.getContext('2d',{willReadFrequently:true});c.drawImage(img,bearing*80,row*70,80,70,0,0,80,70)
  let d=c.getImageData(0,0,80,70),p=d.data,top=70;const blue=i=>p[i+3]>30&&p[i+2]-p[i]>28&&p[i+2]-p[i+1]>8
  for(let y=0;y<70&&top===70;y++)for(let a=0;a<80;a++)if(blue((y*80+a)*4)){top=y;break}
  let bottom=top;for(let y=top;y<Math.min(70,top+10);y++){let n=0;for(let a=0;a<80;a++)if(blue((y*80+a)*4))n++;if(!n&&y>top+1)break;bottom=y}
  for(let y=0;y<70;y++)for(let a=0;a<80;a++){let i=(y*80+a)*4;if(y>=top&&y<=bottom&&blue(i)){let l=.22*p[i]+.58*p[i+1]+.2*p[i+2];p[i]=Math.min(255,l*1.45+35);p[i+1]=Math.min(255,l*.95+15);p[i+2]=l*.32}else p[i+3]=0}
  c.putImageData(d,0,0);if(meghnadhHelmets.size>=48)meghnadhHelmets.delete(meghnadhHelmets.keys().next().value);meghnadhHelmets.set(key,mask)
 }catch{return}}
 g.drawImage(mask,a-16*k,b-20*k,32*k,28*k)
}
function infantryFrame(g,side,bearing,row,a,b,img=ART.armoured,k=1){""")
    rep('infantryFrame(x,u.s,pose.bearing,row,px,py,sheet,SOLDIER)',';(u.leader&&p.j===0?meghnadhFrame:infantryFrame)(x,u.s,pose.bearing,row,px,py,sheet,SOLDIER)')
    rep('infantryFrame(x,u.s,bearing,row,p.x,p.y,sheet,SOLDIER)',';(u.leader&&p.j===0?meghnadhFrame:infantryFrame)(x,u.s,bearing,row,p.x,p.y,sheet,SOLDIER)')
    rep("m.length>1?L.length+' units':(L.length>1?L.length+' × ':'')+U[k][0]","L.length===1&&L[0].leader?L[0].leader:m.length>1?L.length+' units':(L.length>1?L.length+' × ':'')+U[k][0]")
    p.write_text(s)
sw=root/'sw.js';t=sw.read_text();t=re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'24'",t,count=1);sw.write_text(t)
