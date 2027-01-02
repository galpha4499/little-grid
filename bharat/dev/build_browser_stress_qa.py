"""Build an isolated, temporary real-browser benchmark from the exact game HTML.

Output QA files must be served beside the matching game's *exact* assets; do
not publish the QA files or replace an approved build. The QA page uses a
memory-only Storage, disables SW setup/autosave RAF loop, and runs the real
engine, native browser Canvas renderer, DOM and actual requestAnimationFrame.
"""
from pathlib import Path
import argparse, hashlib, json, re, html

HARNESS=r"""
// BHARAT_QA_ONLY — never put this generated page in a released build.
const qaPanel=document.createElement('section');
qaPanel.id='bhqa-panel';
qaPanel.style.cssText='position:fixed;inset:4px;z-index:2147483647;background:#111d23;color:#eaf1ec;padding:10px;border:1px solid #aec5bc;border-radius:8px;font:12px/1.35 monospace;overflow:auto;max-height:calc(100vh - 8px);box-sizing:border-box';
qaPanel.innerHTML='<h2 style="font:600 17px system-ui;margin:0 0 8px">Bharat QA — browser stress (isolated)</h2><button id="bhqa-run" style="padding:12px;background:#315e64;color:white;border:1px solid #9db4b0">Run stress benchmark</button><p id="bhqa-status">Waiting for exact art assets</p><pre id="bhqa-report" style="white-space:pre-wrap;overflow-wrap:anywhere"></pre>';
document.body.append(qaPanel);
const qaStatus=qaPanel.querySelector('#bhqa-status'),qaPre=qaPanel.querySelector('#bhqa-report'),qaRun=qaPanel.querySelector('#bhqa-run');
const qaAssert=(ok,msg)=>{if(!ok)throw Error(msg)};
const qaRAF=()=>new Promise(resolve=>requestAnimationFrame(resolve));
const qaSummary=a=>{const b=[...a].sort((x,y)=>x-y);return {n:a.length,mean:+(a.reduce((n,x)=>n+x,0)/a.length).toFixed(2),p50:+b[Math.floor(.5*b.length)].toFixed(2),p95:+b[Math.floor(.95*b.length)].toFixed(2),max:+b.at(-1).toFixed(2)}};
const qaCache=()=>({dressedCells:typeof paraDressCells==='undefined'?0:paraDressCells.size,dressedRows:typeof paraDressPages==='undefined'?0:paraDressPages.size,helmets:meghnadhHelmets.size,heli:heliRenderCache.size,paint:paintCache.size,houseShadows:homeShadowCache.size,houseCraft:sindhCraftCache.size,campCloth:campClothCache.size,campCourt:campCourtCache.size,fields:fields.size,scars:scars.length,motes:motes.length,treads:treads.length,trips:trips.size});
function qaBounds(){const c=qaCache();qaAssert(c.dressedCells<=832&&c.dressedRows<=52&&c.helmets<=48&&c.heli<=13&&c.campCloth<=2&&c.campCourt<=2&&c.fields<=111&&c.scars<=110&&c.motes<=460&&c.treads<=460,'Known cache limit exceeded: '+JSON.stringify(c));return c}
function qaGeometry(){
 const box=q=>{const r=q.getBoundingClientRect();return {x:+r.x.toFixed(1),width:+r.width.toFixed(1),height:+r.height.toFixed(1),right:+r.right.toFixed(1)}};
 const top=document.querySelector('#top'),buttons=[...top.querySelectorAll('button')].filter(q=>q.getClientRects().length).map(q=>({label:q.getAttribute('aria-label')||q.title||q.innerText||q.dataset.a,...box(q)}));
 return {top:box(top),clientWidth:top.clientWidth,scrollWidth:top.scrollWidth,overflow:Math.max(0,top.scrollWidth-top.clientWidth),buttons,clipped:buttons.filter(q=>q.x<0||q.right>innerWidth+.5),under44:buttons.filter(q=>q.width<43.9||q.height<43.9).map(q=>({label:q.label,w:q.width,h:q.height}))};
}
let qaBusy=false;
async function qaBenchmark(){
 if(qaBusy)return;qaBusy=true;qaRun.disabled=true;qaStatus.textContent='Loading exact scene…';qaPre.textContent='';
 const result={sha:__SHA__,browser:navigator.userAgent,view:{width:innerWidth,height:innerHeight,deviceDpr:devicePixelRatio,touch:matchMedia('(pointer:coarse)').matches},timings:{},worlds:[],scope:'Real browser Canvas/DOM and RAF. Synthetic crowd render-only, never ticked or saved. RAF intervals include QA checksum/validation overhead. Not physical-phone or GPU-memory measurement.'};
 const notices=[];window.addEventListener('error',e=>notices.push(String(e.message||e.error)),{once:false});window.addEventListener('unhandledrejection',e=>notices.push(String(e.reason)),{once:false});
 const update=v=>{qaStatus.textContent=v;try{window.parent!==window&&window.parent.postMessage({type:'bharat-browser-qa-progress',sha:result.sha,text:v},location.origin)}catch{}};
 try{
  await artReady;for(let i=0;i<100&&(!Object.values(PAST).every(q=>q.i)||PEOPLE.slice(1,6).filter(Boolean).length<5);i++)await new Promise(r=>setTimeout(r,125));
  qaAssert(Object.values(PAST).every(q=>q.i)&&PEOPLE.slice(1,6).filter(Boolean).length===5,'Historical art/people decode incomplete');
  // Close title, isolate actual game logic from user's real persistent slot.
  qaPanel.style.inset='auto 4px 4px auto';qaPanel.style.maxHeight='160px';qaPanel.style.maxWidth='240px';
  const seedGame=(map,diff)=>{let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};newGame(0,diff,0,map,map===2);started=true;paused=false;mode=null;sel=[];if(dlg.open)dlg.close();while(openingLocked())dismissStory();layout();slotSeen=window.__BHQAStore.getItem(slotKey());save()};
  let lastRAF=null;
  async function qaFrame(f=.65,tickStep=false){
   const stamp=await qaRAF(),cadence=lastRAF===null?null:stamp-lastRAF;lastRAF=stamp;
   const work0=performance.now();let step=0;
   if(tickStep){const x=performance.now();tick(.1);step=performance.now()-x;fog();paintFog()}
   const before=pack(),durable=window.__BHQAStore.getItem(slotKey());const t0=performance.now();draw(f);const ms=performance.now()-t0;
   qaAssert(pack()===before&&window.__BHQAStore.getItem(slotKey())===durable,'Frame mutated packed world or durable slot');qaBounds();
   return {draw:ms,cadence,step,work:performance.now()-work0};
  }
  const fold=a=>({draw:qaSummary(a.map(v=>v.draw)),raf:qaSummary(a.filter(v=>v.cadence!==null).map(v=>v.cadence)),tick:qaSummary(a.map(v=>v.step)),work:qaSummary(a.map(v=>v.work))});
  for(const map of [1,2]){
   update('Map '+map+' actual initial routes');seedGame(map,map===1?1:2);
   const P=S.u.filter(u=>u.s===0&&u.k==='para'),target=map===1?arrivalVillages()[0]:king();
   z=1.35;look(P[0].x,P[0].y);fog();paintFog();ui(true);
   for(let i=0;i<3;i++)await qaFrame();lastRAF=null;
   send(P,target.x+20,target.y+40,'move');const samples=[];
   for(let i=0;i<18;i++){look(P[0].x,P[0].y);samples.push(await qaFrame(.65,true))}
   result.timings['map'+map]=fold(samples);save();
   const raw=window.__BHQAStore.getItem(slotKey()),q=JSON.parse(raw);
   qaAssert(unpack(raw)&&JSON.stringify(S.u.map(u=>[u.i,u.hp]))===JSON.stringify(q.u.map(u=>[u.i,u.hp])),'Durable reload lost actors');
   qaAssert(JSON.stringify(S.dialogue||[])===JSON.stringify(q.dialogue||[]),'Durable reload lost authored cards');await qaFrame();
   const prev=N(0).autoLv;N(0).autoLv=3;ui(true);result.worlds.push({map,units:S.u.length,buildings:S.b.length,saveChars:raw.length,geometry:qaGeometry()});N(0).autoLv=prev;
   const wasReveal=S.reveal;S.reveal=1;const stops=map===1?arrivalVillages():[byId.get(S.sc.fort),...S.sc.finalBases.map(id=>byId.get(id))],pan=[];
   update('Map '+map+' actual village/temple/camp pan');
   for(const b of stops)for(const zoom of [1.5,2.25]){z=zoom;look(b.x,b.y+20);fog();paintFog();await qaFrame();lastRAF=null;for(let j=0;j<4;j++)pan.push(await qaFrame())}
   result.timings[map===1?'villagePan':'royalPan']=fold(pan);
   if(wasReveal===undefined)delete S.reveal;else S.reveal=wasReveal;
   qaAssert(window.__BHQAStore.getItem(slotKey())===raw&&unpack(raw),'Visual pan touched durable slot');qaBounds()
  }
  result.raster={width:cv.width,height:cv.height,pixels:cv.width*cv.height,dpr};
  qaAssert(result.raster.pixels<=4206000&&dpr<=2.5,'Raster cap exceeded');
  update('Synthetic 48-group visual crowd: never ticks or saves');
  seedGame(2,2);const original=S.u,t0=S.t,actual=pack(),actualSlot=window.__BHQAStore.getItem(slotKey()),P=original.filter(u=>u.s===0&&u.k==='para'),E=original.filter(u=>u.s===1&&['uspear','ubow','uhorse','ucamel'].includes(u.k));
  const groups=Array.from({length:48},(_,i)=>{const p=i<32?P[i%P.length]:E[(i-32)%E.length],x=390+(i%8)*22,y=1230+Math.floor(i/8)*22;return {...p,i:100000+i,leader:null,o:null,post:null,ride:undefined,fly:undefined,rope:undefined,boat:0,x,y,px:x,py:y,a:(i%16)*Math.PI/8,mv:0,show:0}});
  S.u=original.concat(groups);S.reveal=1;z=1.35;look(467,1290);fog();paintFog();lastRAF=null;
  const cold=[];for(let i=0;i<8;i++)cold.push(await qaFrame(1));result.timings.stressCold=fold(cold);const coldCache=qaBounds();
  const warm=[];lastRAF=null;for(let i=0;i<16;i++)warm.push(await qaFrame(1));result.timings.stressWarm=fold(warm);const warmCache=qaBounds();
  for(let i=0;i<5;i++)await qaFrame(1);const repeatCache=qaBounds();qaAssert(repeatCache.dressedCells===warmCache.dressedCells&&repeatCache.dressedRows===warmCache.dressedRows&&repeatCache.paint===warmCache.paint,'Steady scene keeps repainting');
  const rotate=[],miss=[];lastRAF=null;
  for(let j=0;j<20;j++){S.t=t0+j*.067;for(let i=0;i<groups.length;i++){const p=groups[i];p.a=(i%16)*Math.PI/8+Math.sin(j*.32+i*.41)*.34;p.px=p.x;p.py=p.y;p.x+=Math.sin(p.a)*.6;p.y-=Math.cos(p.a)*.6*.62;p.mv=1}const prev=qaBounds().dressedCells;rotate.push(await qaFrame(.75));miss.push(qaBounds().dressedCells-prev)}
  result.timings.stressRotate=fold(rotate);const rotated=qaBounds();
  S.u=original;qaAssert(window.__BHQAStore.getItem(slotKey())===actualSlot&&unpack(actual),'Synthetic fixture reached durable or original world');qaAssert(!S.u.some(q=>q.i>=100000),'Synthetic actors survived restoration');await qaFrame();
  result.stress={groups:48,para:32,historical:16,coldCache,warmCache,repeatCache,rotated,rotatingNewCells:miss,final:qaBounds()};
  result.pass=true;result.errors=notices;
 }catch(e){result.pass=false;result.error=String(e&&e.stack||e);result.errors=notices}
 qaPanel.style.inset='4px';qaPanel.style.maxWidth='none';qaPanel.style.maxHeight='calc(100vh - 8px)';qaStatus.textContent=result.pass?'PASS — complete report':'FAIL — inspect report';qaPre.textContent=JSON.stringify(result,null,2);qaRun.textContent='Finished';window.__BHQAReport=result;
 try{if(window.parent!==window)window.parent.postMessage({type:'bharat-browser-qa-result',result},location.origin)}catch{}
}
qaRun.addEventListener('click',qaBenchmark);
if(new URLSearchParams(location.search).get('autorun')==='1')qaBenchmark();
"""
WRAPPER=r"""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Bharat QA compare</title>
<style>body{font:15px system-ui;background:#18272a;color:#eef4ed;margin:0;padding:12px}button,select{padding:10px;font:inherit}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#0e1a20;padding:10px}#framebox{overflow:auto;max-width:100%;max-height:88vh}iframe{border:1px solid #a2b5b6;display:block}</style>
<h1>Akhand Bharat — isolated Chrome stress QA</h1><label>Viewport <select id=size><option value="350,812">350 × 812</option><option value="375,812">375 × 812</option><option value="390,844" selected>390 × 844</option><option value="1366,768">1366 × 768</option></select></label>
<button id=run>Run baseline then candidate</button><p id=status>Ready</p><div id=framebox></div><pre id=report></pre>
<script>
const urls=__URLS__,size=document.querySelector('#size'),run=document.querySelector('#run'),status=document.querySelector('#status'),report=document.querySelector('#report'),box=document.querySelector('#framebox');let frame=null,results=[],busy=false,active=0;
function launch(k){active=k;const [w,h]=size.value.split(',').map(Number);frame=document.createElement('iframe');frame.width=w;frame.height=h;const u=new URL(urls[k],location.href);u.searchParams.set('autorun','1');u.searchParams.set('qaNonce',String(Date.now()));frame.src=u.href;box.replaceChildren(frame);status.innerText=(k?'Candidate':'Baseline')+' running at '+w+' × '+h;}
run.onclick=()=>{if(busy)return;busy=true;run.disabled=true;size.disabled=true;results=[];report.textContent='';launch(0)};
addEventListener('message',e=>{if(!busy||e.source!==frame?.contentWindow||e.origin!==location.origin||!e.data)return;
 if(e.data.type==='bharat-browser-qa-progress'){status.innerText=(active?'Candidate':'Baseline')+': '+e.data.text;return}
 if(e.data.type!=='bharat-browser-qa-result')return;results.push(e.data.result);if(active===0){report.textContent=JSON.stringify({baseline:results[0]},null,2);setTimeout(()=>launch(1),100);return}
 busy=false;run.disabled=false;size.disabled=false;const [a,b]=results,paired={};for(const [k,v] of Object.entries(b.timings||{})){const old=a.timings?.[k];if(old)paired[k]={drawP50:[old.draw.p50,v.draw.p50],rafP50:[old.raf.p50,v.raf.p50],rafP95:[old.raf.p95,v.raf.p95]}}
 report.textContent=JSON.stringify({baseline:a,candidate:b,paired},null,2);status.innerText='Done · baseline '+(a.pass?'PASS':'FAIL')+' · candidate '+(b.pass?'PASS':'FAIL');
});
</script>"""
def build(src,out):
    original=src.read_text();sha=hashlib.sha256(src.read_bytes()).hexdigest();s=original
    # Storage is scoped even if the QA file shares the play site's origin.
    # Replace references, do not modify real browser localStorage.
    s=re.sub(r'\blocalStorage\b','window.__BHQAStore',s)
    pre="""<script>window.__BHQA_RUNNING=true;window.__BHQAStore=(()=>{const a=new Map();return{getItem:k=>a.has(k)?a.get(k):null,setItem:(k,v)=>a.set(k,String(v)),removeItem:k=>a.delete(k)}})();</script>"""
    assert '<head>' in s;s=s.replace('<head>','<head>'+pre,1)
    assert s.count('requestAnimationFrame(frame)')==2
    s=s.replace('requestAnimationFrame(frame)','if(!window.__BHQA_RUNNING)requestAnimationFrame(frame)')
    # Avoid a native modal covering the QA panel. Tests explicitly start
    # each chapter on the original engine/controller. Background autosaving
    # and page-hide must not save a synthetic crowd even into virtual storage.
    title='drawMini();startPage();pageReady=true;'
    autosave="setInterval(()=>{if(started&&!paused)save()},5000);addEventListener('pagehide',()=>started&&save());document.addEventListener('visibilitychange',()=>{if(pageReady&&document.hidden&&started){save();paused=true;ui()}})"
    assert s.count(title)==1 and s.count(autosave)==1
    s=s.replace(title,'drawMini();pageReady=true;',1).replace(autosave,'/* QA page uses explicit saves only. */',1)
    # Only the original final controller closing tag; no SW update/registration.
    needle='\nprepare()\n</script>'
    assert s.count(needle)==1
    s=s.replace(needle,'\n'+HARNESS.replace('__SHA__',json.dumps(sha))+'\n</script>')
    assert 'window.__BHQAStore' in s and not re.search(r'\blocalStorage\b',s)
    out.parent.mkdir(parents=True,exist_ok=True);out.write_text(s);print(sha,out)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('src',type=Path,nargs='?');p.add_argument('out',type=Path,nargs='?');p.add_argument('--wrapper',type=Path);p.add_argument('--baseline-url');p.add_argument('--candidate-url');a=p.parse_args()
    if a.wrapper:
        assert a.baseline_url and a.candidate_url;a.wrapper.parent.mkdir(parents=True,exist_ok=True)
        a.wrapper.write_text(WRAPPER.replace('__URLS__',json.dumps([a.baseline_url,a.candidate_url])));print(a.wrapper)
    if a.src or a.out:assert a.src and a.out and a.src.resolve()!=a.out.resolve();build(a.src,a.out)
if __name__=='__main__':main()
