"""Scenario UI refinements from the independent and Claude reviews."""
from pathlib import Path
import re
root=Path('bharat');html=root/'index.html';s=html.read_text()
if 'BHARAT_HANDOVER_POLISH_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)
    rep('The Singularity: Earth · ','Akhand Bharat · ')
    rep('</style></head>', '\n/* BHARAT_HANDOVER_POLISH_V1 */\ndialog.wood{background:var(--glass);border-color:var(--glassline);box-shadow:inset 0 1px #ebd5b222,0 6px 20px #100f0b91}dialog[data-k=start] .row:first-child button{background:#2c2b20db;border-color:var(--glassline)}\n</style></head>')
    rep(" try{let reg=await navigator.serviceWorker.register('./sw.js',{scope:'./',updateViaCache:'none'});await navigator.serviceWorker.ready\n  let ch=new MessageChannel();ch.port1.onmessage=e=>set(e.data==='earth-ready'?'Ready offline':'Reload online to finish saving');(reg.active||(await navigator.serviceWorker.ready).active).postMessage('check',[ch.port2])\n }catch{set('Offline setup failed. Reload while online')}"," let timer=setTimeout(()=>set('Offline cache not ready. Keep this page open or reload online.'),90000)\n try{let reg=await navigator.serviceWorker.register('./sw.js',{scope:'./',updateViaCache:'none'}),ready=await navigator.serviceWorker.ready\n  let ch=new MessageChannel();ch.port1.onmessage=e=>{clearTimeout(timer);ch.port1.close();set(e.data==='earth-ready'?'Ready offline':'Reload online to finish saving')};(reg.active||ready.active).postMessage('check',[ch.port2])\n }catch{clearTimeout(timer);set('Offline setup failed. Reload while online')}")
    rep("function paint(el){\n for(let c of el.querySelectorAll('canvas[data-p]')){let g=c.getContext('2d'),[k,s='0']=c.dataset.p.split(','),n=c.width;s=+s;g.clearRect(0,0,n,n);if(!ART.motor)continue;g.save();g.scale(n/36,n/36)","""function fitGalleryPortrait(out,g,n){
 const w=g.canvas.width,h=g.canvas.height,p=g.getImageData(0,0,w,h).data;let x0=w,y0=h,x1=-1,y1=-1;
 for(let y=0;y<h;y++)for(let a=0;a<w;a++)if(p[(y*w+a)*4+3]>12){if(a<x0)x0=a;if(a>x1)x1=a;if(y<y0)y0=y;if(y>y1)y1=y}
 if(x1<x0)return;const sw=x1-x0+1,sh=y1-y0+1,m=min((n-8)/sw,(n-8)/sh,1.5),dw=sw*m,dh=sh*m;
 out.drawImage(g.canvas,x0,y0,sw,sh,(n-dw)/2,(n-dh)/2,dw,dh)
}
function paint(el){
 let gallery=el===dlg&&dlg.dataset.k==='gallery',scratch=gallery?document.createElement('canvas'):null;
 for(let c of el.querySelectorAll('canvas[data-p]')){let out=c.getContext('2d'),[k,s='0']=c.dataset.p.split(','),n=c.width;s=+s;out.clearRect(0,0,n,n);if(!ART.motor)continue;let g=out;
 if(scratch){scratch.width=scratch.height=n*3;g=scratch.getContext('2d',{willReadFrequently:true})}g.save();if(scratch)g.translate(n,n);g.scale(n/36,n/36)""")
    rep('  g.restore()}\n}\nconst more=', '  g.restore();if(scratch){try{fitGalleryPortrait(out,g,n)}catch{out.drawImage(scratch,n,n,n,n,0,0,n,n)}}}\n}\nconst more=')
    html.write_text(s)
sw=root/'sw.js';s=sw.read_text();s=re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'12'",s,count=1);sw.write_text(s)
