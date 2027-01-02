"""QA-only real browser iframe for the existing long optional story card.
Usage: python story_autoscroll_iframe_audit.py <candidate index.html> <QA bharat folder>
Do not publish or commit generated QA HTML. No touching a real save namespace.
"""
from pathlib import Path
import sys
if len(sys.argv)!=3:raise SystemExit(__doc__)
src,out=map(Path,sys.argv[1:])
s=src.read_text();old="HOME_='akhandBharat711'"
assert s.count(old)==1 and 'BHARAT_STORY_AUTO_SCROLL_V1' in s and out.is_dir()
s=s.replace(old,"HOME_='QAOnlyStoryScroll_'+new URLSearchParams(location.search).get('run')")
s=s.replace("if(location.protocol==='file:'||!('serviceWorker' in navigator))","if(true||location.protocol==='file:'||!('serviceWorker' in navigator))")
s=s.replace('<link rel="manifest" href="manifest.json">','')
(out/'qa-story-scroll-game.html').write_text(s)
(out/'qa-story-scroll.html').write_text('''<!doctype html><html><meta charset="utf-8"><title>QA only · story auto scroll</title>
<style>body{margin:8px;background:#152024;color:#eee;font:14px system-ui}pre{white-space:pre-wrap;max-width:1200px}iframe{border:0;display:block}button{padding:8px;margin:0 6px 8px 0}</style>
<h2>QA only · existing cinematic prose auto scroll</h2><p>Real desktop Chrome iframe dimensions, not physical touch. Actual optional narrative card is selected using existing title and campaign controls. Save namespace isolated.</p>
<button id="run">Run 390×844</button><button id="land">Run 844×390</button><button id="demo">Replay visible long card</button>
<pre id="report">Ready.</pre><iframe id="f" width="390" height="844"></iframe>
<script>
const $=q=>document.querySelector(q),f=$('#f'),report=$('#report'),wait=t=>new Promise(r=>setTimeout(r,t));
const log=s=>report.textContent+='\\n'+s;let running=false,lastSize=[390,844];
async function frames(w){await new Promise(r=>w.requestAnimationFrame(()=>w.requestAnimationFrame(r)))}
async function ready(a,b){
 f.width=a;f.height=b;f.src='qa-story-scroll-game.html?run='+Date.now();
 for(let i=0;i<400;i++){
  await wait(150);try{const w=f.contentWindow;if(w.eval('typeof pageReady!=="undefined"&&pageReady')&&w.document.querySelector('#dlg [data-a=begin2]'))return w}catch{}
 }throw Error('QA game not ready')
}
async function click(w,q){const b=w.document.querySelector(q);if(!b)throw Error('Missing actual '+q);b.click();await frames(w)}
async function start(w){
 await click(w,'#dlg [data-a=sindhmature]');if(!w.eval('sindhMatureEnabled'))throw Error('Existing optional narrative setting not enabled');
 // Use the existing Begin and Pause controls before the next rendered frame.
 w.document.querySelector('#dlg [data-a=begin2]').click();
 const pause=w.document.querySelector('#stat [data-a=pause]');if(!pause)throw Error('Pause not present');pause.click();
 await frames(w);
 if(!w.eval('paused'))throw Error('Actual Pause did not stop the simulation');
 const p=w.document.querySelector('#msg .story>p');if(!p)throw Error('Actual story pane missing');return p
}
async function run(a,b,visualOnly=false){
 if(running)return;running=true;lastSize=[a,b];report.textContent='Loading real game…';
 try{
  const w=await ready(a,b),p=await start(w),initial=p.scrollTop,overflow=p.scrollHeight-p.clientHeight,state=()=>w.eval('({active:storyAuto?.active,blocked:storyAuto?.blocked,last:storyAuto?.last,ease,motion:cineMotion(),clock:performance.now(),card:S.dialogue?.[0]?.speaker})');
  const before=state();log('Actual '+w.innerWidth+'×'+w.innerHeight+' '+before.card+' · prose '+p.clientHeight+'/'+p.scrollHeight+' CSS px · overflow '+overflow+' · reduced motion '+(!before.motion)+' · lighter effects '+before.ease+' · auto active '+before.active);
  if(overflow<=1)throw Error('Expected actual long card to overflow at this size');
  if(!before.motion||before.blocked){log('Motion is suppressed by actual reduced-motion preference or prior manual opt-out; manual scroll remains available.');return}
  if(!before.active)throw Error('Mounted overflowing paragraph did not arm');
  if(visualOnly){log('Visible playback: starts after 2.5s, 12 CSS px/s. Touch/wheel/keyboard stops, Continue remains available.');return}
  const remaining=before.last-before.clock;if(remaining>300)await wait(Math.min(1000,remaining-150));
  if(p.scrollTop!==initial)throw Error('Motion began before initial delay');log('PASS: initial reading pause, current scrollTop '+p.scrollTop);
  const afterPause=state();await wait(Math.max(0,before.last-afterPause.clock)+2100);
  const moved=p.scrollTop-initial;
  if(moved<8||moved>36)throw Error('Expected approximately 24px movement in 2.1s, got '+moved+' · '+JSON.stringify(state()));
  log('PASS: gentle visible movement '+moved.toFixed(1)+' CSS px');
  // Synthetic input goes through the real mounted listener; no physical touch claim.
  p.dispatchEvent(new w.WheelEvent('wheel',{deltaY:8,bubbles:true}));
  const y=p.scrollTop;if(state().active)throw Error('Manual wheel did not stop');await wait(1100);if(p.scrollTop!==y)throw Error('Automatic motion resumed after wheel');
  log('PASS: actual wheel listener relinquished scrolling at '+y);
  const next=w.document.querySelector('#msg .story-actions [data-a=storynext]');if(!next||next.getBoundingClientRect().height<43.99)throw Error('Continue button not reachable');
  await click(w,'#msg .story-actions [data-a=storynext]');if(p.isConnected)throw Error('Continue failed to replace existing card');
  log('PASS: actual Continue remains ≥44px and retires old prose');
  log('All real DOM checks complete. Browser desktop iframe only; not actual touch.');
 }catch(e){log('ERROR '+e)}finally{running=false}
}
$('#run').onclick=()=>run(390,844);$('#land').onclick=()=>run(844,390);$('#demo').onclick=()=>run(...lastSize,true);
if(new URLSearchParams(location.search).has('run'))run(390,844);
</script></html>''')
print(out/'qa-story-scroll.html')
