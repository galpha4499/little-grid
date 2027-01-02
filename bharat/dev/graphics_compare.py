"""Compare two local bharat trees in Chromium. Run from project root with baseline bharat path."""
import os, statistics, sys
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright

setup = """stage=>{
 let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
 if(dlg.open)dlg.close();
 newGame(0,1,0,stage,true);started=true;paused=true;layout();while(openingLocked())dismissStory();
 S.reveal=1;paused=false;sel=[];N(0).auto=0;
 const P=S.u.filter(q=>q.k==='para'&&!q.s),u=stage===2?P[0]:S.u.find(q=>!q.s&&q.k==='citizen'&&!q.villager);
 const a=u.x,b=u.y;
 window.measure=async ()=>{
  const durations=[],intervals=[];let prev;
  for(let i=0;i<48;i++){
   await new Promise(resolve=>requestAnimationFrame(resolve));
   let now=performance.now();if(prev)intervals.push(now-prev);prev=now;
   if(stage===2&&i%12===0)send(P,a+(i%24?130:-60),b+(i%24?20:80),'move');
   tick(.1);while(openingLocked())dismissStory();
   const focus=stage===2&&i>=36?byId.get(S.sc.fort):u;
   z=1.25;look(focus.x,focus.y);fog();paintFog();
   const before=pack(),t=performance.now();draw(1);durations.push(performance.now()-t);
   if(pack()!==before)throw Error('draw mutated state')
  }
  return {durations,intervals,position:[u.x,u.y],court:paintCache.has('north-multan-sun-court-v1')}
 }
}"""
motor = """()=>{
 const g=document.createElement('canvas').getContext('2d'),times=[];
 for(let i=0;i<64;i++){
  let t=performance.now();sprite(i<16||i>=32&&i<48?'scout':'truck',0,0,40,40,g,i%16);times.push(performance.now()-t)
 }
 return {cold:times.slice(0,32),warm:times.slice(32),cells:typeof expeditionPaint==='undefined'?0:expeditionPaint.naturalWidth*expeditionPaint.naturalHeight/16384}
}"""
def report(values):
    return [round(statistics.median(values),2),round(sorted(values)[int(.95*len(values))],2),round(max(values),2)]

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROME_BIN') or which('chromium'))
    pages=[]
    errors=[]
    print(browser.version,flush=True)
    for root in (Path(sys.argv[1]).resolve(),Path('bharat').resolve()):
        page=browser.new_page(viewport=dict(width=390,height=844),is_mobile=True,has_touch=True,device_scale_factor=2,service_workers='block')
        def serve(route,request,base=root):
            p=(base / route.request.url.split('/',3)[3].split('?')[0]).resolve()
            if p.is_relative_to(base) and p.is_file():
                route.fulfill(path=p)
            else:
                route.abort()
        page.route('http://localhost/**',serve)
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.add_init_script('const raf0=requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>f.name==="frame"?0:raf0(f)')
        page.goto('http://localhost/index.html',timeout=120000)
        page.locator('#dlg[data-k=start]').wait_for(timeout=120000)
        pages.append(page)
        if len(pages)==2: page.wait_for_function('!!expeditionPaint',timeout=30000)
        page.evaluate(setup,2)
        m=page.evaluate(motor)
        print(root,'vehicle ms median/p95/max',report(m['cold']),report(m['warm']),m['cells'],flush=True)
        assert m['cells']==(32 if len(pages)==2 else 0)
    for stage in (2,1):
        results=[[],[]]
        for idx in (0,1,1,0):
            page=pages[idx]
            page.bring_to_front()
            page.evaluate(setup,stage)
            r=page.evaluate('measure()')
            results[idx].append(r)
            print(stage,idx,'draw, interval ms median/p95/max',report(r['durations']),report(r['intervals']),r['position'],r['court'],flush=True)
            assert not errors,errors
        assert results[0][0]['position']==results[1][0]['position']
        for idx,rows in enumerate(results):
            print('pooled',stage,idx,*(report(rows[0][k]+rows[1][k]) for k in ('durations','intervals')),flush=True)
    browser.close()
