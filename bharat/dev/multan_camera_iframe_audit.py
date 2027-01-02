"""QA-only actual browser panel; create alongside assets, never publish."""
from pathlib import Path
import json, subprocess,sys,tempfile
src,out=map(Path,sys.argv[1:]);s=src.read_text()
with tempfile.TemporaryDirectory() as d:
    save=Path(d)/'actual.json'
    subprocess.run(['node','bharat/dev/multan_camera_checkpoint.cjs',str(save)],check=True)
    checkpoint=save.read_text()
s=s.replace("HOME_='akhandBharat711'","HOME_='QAOnlyMultanCamera'").replace("if(location.protocol==='file:'||!('serviceWorker' in navigator))","if(true||location.protocol==='file:'||!('serviceWorker' in navigator))").replace("requestAnimationFrame(frame)","void 0")
(out/'qa-multan-camera-game.html').write_text(s)
html=r'''<!doctype html><meta charset="utf-8"><title>QA-only Multan camera fit</title>
<style>body{background:#152024;color:white;font:15px sans-serif}iframe{display:block;border:0}pre{white-space:pre-wrap}</style><button id=run>Run actual cards</button><pre id=report>Ready.</pre><iframe id=f></iframe><script>
const checkpoint=__CHECKPOINT__,f=document.querySelector('#f'),report=document.querySelector('#report'),wait=t=>new Promise(r=>setTimeout(r,t)),log=v=>report.textContent+='\n'+v;
async function ready(a,b){
 f.width=a;f.height=b;await new Promise((resolve,reject)=>{f.onload=resolve;f.onerror=reject;f.src='qa-multan-camera-game.html?run='+Date.now();});
 for(let i=0;i<400;i++){await wait(100);try{const w=f.contentWindow;if(w.eval('typeof pageReady!=="undefined"&&pageReady')&&w.document.querySelector('#dlg [data-a=begin2]'))return w}catch{}}
 throw Error('QA game not ready')
}
async function run(){
 report.textContent='Running local browser geometry checks...';
 try{
 for(const [a,b] of [[320,568],[390,844],[844,390],[1366,768]]){
  const w=await ready(a,b);
  for(const mature of [false,true]){
   w.eval(`if(!unpack(${JSON.stringify(checkpoint)}))throw Error('checkpoint reload');dlg.close();started=true;paused=true;sel=[];mode=null;boxMode=false;sindhMatureEnabled=${mature};layout();fog();paintFog();delete view.ord;cineWorld=null;cineCard=null;ui(true)`);
   await wait(60);
   const r=w.eval(`(()=>{
    const f=byId.get(S.sc.fort),p=multanFraming(f);if(!p)throw Error('no unoccluded fit');
    const state=pack(),n=performance.now();cineFrame(n);cineFrame(n+700);
    if(state!==pack())throw Error('camera mutated game');
    const b=MULTAN_FRAME_BOUNDS,box={l:vw/2+(f.x+b.l-cx)*z,r:vw/2+(f.x+b.r-cx)*z,t:vh/2+(f.y+b.t-cy)*z,b:vh/2+(f.y+b.b-cy)*z};let blockers=[];
    for(const q of document.querySelectorAll('#top,#mini,#msg > *,#side,#panel,#divine,#confirm,#toast')){
     const r=q.getBoundingClientRect(),s=getComputedStyle(q);
     if(q.hidden||!q.getClientRects().length||r.width<1||r.height<1||s.visibility==='hidden'||s.display==='none'||Number(s.opacity)===0)continue;
     if(r.left<box.r&&r.right>box.l&&r.top<box.b&&r.bottom>box.t)blockers.push(q.id||q.className)
    }
    if(blockers.length||box.l<0||box.r>vw||box.t<0||box.b>vh||Math.abs(z-p.z)>.01)throw Error('camera fit '+JSON.stringify({box,blockers,z,p}));
    const h=document.querySelector('#msg .story-actions button').getBoundingClientRect().height;if(h<43.9)throw Error('Continue height '+h);
    document.querySelector('#msg [data-a=tips]').click();
    if(Math.abs(p.x-cx)>.1||Math.abs(p.y-cy)>.1||Math.abs(z-p.z)>.01)throw Error('Locate did not use same fit');
    draw(1);return {z,box,continueHeight:h,text:document.querySelector('#msg>.story>p').innerText.length}
   })()`);
   log(a+'×'+b+' '+(mature?'long':'short')+' '+JSON.stringify(r));
  }
 }
 log('PASS: all 8 actual mounted cards and Locate. Not physical phone.');
 }catch(e){log('ERROR: '+e.stack)}
}
document.querySelector('#run').onclick=run;if(location.search.includes('run'))run()
</script>'''
(out/'qa-multan-camera.html').write_text(html.replace('__CHECKPOINT__',json.dumps(checkpoint)))
