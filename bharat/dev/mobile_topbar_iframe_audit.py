"""Create QA-only copies and an iframe report for real desktop Chrome CSS.
Run ONLY within an isolated untracked QA directory; do not publish or commit
generated qa-mobile-*.html pages. Force candidate touch CSS only, not JS
touch detection. Unique QA save namespaces avoid touching stable saves.
Usage: python mobile_topbar_iframe_audit.py <candidate index> <baseline index>
 <existing QA bharat dir containing asset files>
"""
from pathlib import Path
import sys
if len(sys.argv)!=4: raise SystemExit(__doc__)
candidate,baseline,output=map(Path,sys.argv[1:])
assert output.is_dir()
for file,name in [(candidate,'candidate'),(baseline,'baseline')]:
    s=file.read_text()
    start=s.find('/* BHARAT_MOBILE_TOPBAR_FIT_V1')
    if name=='candidate':
        assert start>=0
        end=s.index('/* END BHARAT_MOBILE_TOPBAR_FIT_V1 */',start)
        s=s[:start]+s[start:end].replace('(pointer:coarse)','(min-width:0px)')+s[end:]
    old="HOME_='akhandBharat711'"
    assert s.count(old)==1
    s=s.replace(old,"HOME_='QAOnlyMobileTopbar_"+name+"_'+new URLSearchParams(location.search).get('run')")
    # Don't install a service worker from the QA-only copies.
    s=s.replace("<link rel=\"manifest\" href=\"manifest.json\">",'')
    s=s.replace("if(location.protocol==='file:'||!('serviceWorker' in navigator))","if(true||location.protocol==='file:'||!('serviceWorker' in navigator))")
    (output/('qa-mobile-'+name+'.html')).write_text(s)
(out:=output/'qa-mobile-topbar.html').write_text('''<!doctype html><html><meta charset="utf-8"><title>QA only · Bharat mobile topbar</title>
<style>body{margin:8px;background:#152024;color:#eee;font:14px system-ui}pre{white-space:pre-wrap;margin:8px 0;max-width:1200px}iframe{display:block;border:0;background:#132023}button{padding:8px;margin-right:8px}#stage{overflow:auto;max-width:100%}</style>
<h1>QA only · portrait topbar geometry</h1><p>Real iframe browser CSS; candidate touch media forced on CSS only, not actual touch emulation. This is not a game release or physical phone test. QA save namespace is isolated.</p>
<div><button id="run">Run candidate</button><button id="base">Run baseline</button><button id="both">Run both</button><button id="phone">Show 390×844</button><button id="laptop">Show 1366×768</button></div>
<pre id="report" aria-live="polite">Ready.</pre><pre id="summary"></pre><div id="stage"><iframe id="frame" width="390" height="844"></iframe></div>
<script>
const $=x=>document.querySelector(x),f=$('#frame'),report=$('#report'),summary=$('#summary');
const wait=ms=>new Promise(r=>setTimeout(r,ms)),sizes=[[350,780],[375,812],[390,844],[1366,768]];
let running=false,last=null;
function log(s){report.textContent+='\\n'+s}
async function ready(version,map){
 f.width=390;f.height=844;f.src='qa-mobile-'+version+'.html?run='+Date.now();
 for(let i=0;i<300;i++){
  await wait(150);
  try{const w=f.contentWindow;if(w.eval('typeof pageReady!=="undefined" && pageReady')&&w.document.querySelector('#dlg')?.open){
   // Fresh QA-local state via unique generated save namespace.
   if(w.document.querySelector('#dlg [data-a=begin]'))return w;
  }}catch{}
 }
 throw Error('QA iframe did not reach live title: '+f.src)
}
async function frames(w){await new Promise(r=>w.requestAnimationFrame(()=>w.requestAnimationFrame(r)));await wait(60)}
async function click(w,selector){const b=w.document.querySelector(selector);if(!b)throw Error('Missing actual control '+selector);b.click();await frames(w)}
function measure(w){
 const d=w.document,rect=b=>{const r=b.getBoundingClientRect();return{top:r.top,bottom:r.bottom,left:r.left,right:r.right,width:r.width,height:r.height}};
 const top=rect(d.querySelector('#top')),mini=rect(d.querySelector('#mini')),msg=rect(d.querySelector('#msg'));
 const boxes=q=>[...d.querySelectorAll(q)].filter(b=>b.getBoundingClientRect().width>0).map(b=>{const r=rect(b),s=b.querySelector('span'),hit=d.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return{...r,action:b.dataset.a,text:b.textContent,overflow:s?Math.max(0,s.scrollWidth-s.clientWidth):0,hit:hit===b||b.contains(hit)}});
 return {width:w.innerWidth,height:w.innerHeight,coarse:w.matchMedia('(pointer:coarse)').matches,top,mini,msg,res:boxes('#res button'),cmd:boxes('#stat button')};
}
function inspect(w,map,version,phase,auto){
 const g=measure(w),opening=phase==='opening',portrait=g.width<g.height&&g.width<=600,all=g.res.concat(g.cmd),targetWidth=Math.min(...all.map(b=>b.width)),targetHeight=Math.min(...all.map(b=>b.height)),out=all.filter(b=>b.left<g.top.left-.5||b.right>g.top.right+.5||b.top<g.top.top-.5||b.bottom>g.top.bottom+.5),text=all.filter(b=>b.overflow>1),hit=opening?[]:all.filter(b=>!b.hit),hud=Math.min(g.msg.top,g.mini.top)-g.top.bottom,rows=g.cmd.length&&g.cmd[0].top>=g.res[0].bottom?'two':'one';
 const pass=g.res.length===5&&g.cmd.length===(opening?0:auto?3:2)&&!out.length&&!text.length&&!hit.length&&hud>=3&&(!portrait||targetWidth>=43.99&&targetHeight>=43.99)&&(!portrait||opening||!auto||g.width>410||rows==='two');
 const line=[version,'M'+map,phase,g.width+'×'+g.height,'coarse='+g.coarse,'first '+g.res.length+' stocks / '+g.cmd.length+' controls','min '+targetWidth.toFixed(1)+'×'+targetHeight.toFixed(1),'header '+g.top.width.toFixed(1)+'×'+g.top.height.toFixed(1),'rows '+rows,'HUD gap '+hud.toFixed(1),'outside '+out.map(b=>b.action).join(','),'text overflow '+text.map(b=>b.action+':'+b.overflow).join(','),'not hit '+hit.map(b=>b.action).join(','),pass?'PASS':'FAIL'].join(' | ');
 log(line);return{pass,line,g};
}
async function inspectSizes(w,map,version,phase,auto,records){
 for(const [a,b] of sizes){f.width=a;f.height=b;await frames(w);records.push(inspect(w,map,version,phase,auto))}
}
async function runOne(version){
 const records=[];
 for(const map of [1,2]){
  let w=await ready(version,map);
  await click(w,map===1?'#dlg [data-a=begin]':'#dlg [data-a=begin2]');
  if(map===1){await inspectSizes(w,map,version,'opening',false,records);f.width=390;f.height=844;await frames(w);for(let i=0;i<3;i++)await click(w,'#msg [data-a=storynext]')}
  await click(w,'#stat [data-a=pause]');
  if(w.eval('!paused'))throw Error('Actual pause did not stop');
  w.eval('Object.assign(N(0).res,{food:999,metal:9900,timber:12000,wealth:999000,oil:125000});ui(true)');
  await inspectSizes(w,map,version,'manual',false,records);
  f.width=375;f.height=812;await frames(w);
  await click(w,'#res [data-a="res:oil"]');
  if(!/^Oil(?: \\+|\\/30s now:)/.test(w.document.querySelector('#toast').textContent))throw Error('Resource action not reached');
  await click(w,'#stat [data-a=menu]');await click(w,'#dlg [data-a=autolv]');await click(w,'#dlg [data-a=resume]');await click(w,'#stat [data-a=pause]');
  if(w.eval('!paused||!N(0).autoLv'))throw Error('Actual Auto/Pause actions failed');
  await inspectSizes(w,map,version,'automation',true,records);
  // Keep final active Map2 view on 390px with Auto for inspection.
  last={w,version,map};f.width=390;f.height=844;await frames(w)
 }
 return records;
}
async function run(versions){if(running)return;running=true;report.textContent='Running '+versions.join(', ')+'…';summary.textContent='';try{let rows=[];for(const v of versions)rows.push(...await runOne(v));summary.textContent=versions.map(v=>{let a=rows.filter(r=>r.line.startsWith(v+' |'));return v+': '+a.filter(r=>r.pass).length+'/'+a.length+' geometry scenarios PASS'}).join(' | ')+' · Complete (desktop Chrome CSS, not actual touch).';window.qaRecords=rows}catch(e){log('ERROR '+e);summary.textContent='ERROR '+e}finally{running=false}}
$('#run').onclick=()=>run(['candidate']);$('#base').onclick=()=>run(['baseline']);$('#both').onclick=()=>run(['baseline','candidate']);
$('#phone').onclick=()=>{f.width=390;f.height=844};$('#laptop').onclick=()=>{f.width=1366;f.height=768};
if(new URLSearchParams(location.search).has('run'))run([new URLSearchParams(location.search).get('run')==='baseline'?'baseline':'candidate']);
</script></html>''')
print(out)
