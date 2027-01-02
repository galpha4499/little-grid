"""Local real Chromium DOM geometry check; no server or network required."""
import json, os, subprocess, tempfile
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright
root=Path('bharat').resolve()
with tempfile.TemporaryDirectory() as d:
    save=Path(d)/'checkpoint.json'
    subprocess.run(['node','bharat/dev/multan_camera_checkpoint.cjs',str(save)],check=True)
    raw=save.read_text()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=os.getenv('CHROME_BIN') or which('chromium'),args=['--no-sandbox'])
        for w,h in [(320,568),(390,844),(844,390),(1366,768)]:
            page=browser.new_page(viewport=dict(width=w,height=h),has_touch=w<1000,reduced_motion='reduce',service_workers='block')
            def serve(route,req):
                path=(root/req.url.split('/',3)[3].split('?')[0]).resolve()
                if path.is_relative_to(root) and path.is_file():route.fulfill(path=path)
                else:route.abort()
            page.route('http://localhost/**',serve)
            page.add_init_script('const raf0=requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>f.name==="frame"?0:raf0(f)')
            page.goto('http://localhost/index.html',timeout=120000)
            page.locator('#dlg[data-k=start]').wait_for(timeout=120000)
            for mature in (False,True):
                page.evaluate('''([raw,mature])=>{
                  if(!unpack(raw))throw Error('checkpoint reload');
                  dlg.close();started=true;paused=true;sel=[];mode=null;boxMode=false;
                  sindhMatureEnabled=mature;layout();fog();paintFog();delete view.ord;
                  cineWorld=null;cineCard=null;ui(true)
                }''',[raw,mature])
                page.locator('#msg>.story').wait_for()
                shot=page.evaluate('''()=>{
                 const f=byId.get(S.sc.fort),p=multanFraming(f);
                 if(!p)throw Error('no unoccluded fit');
                 const state=pack();cineFrame(performance.now());if(state!==pack())throw Error('camera mutated game');
                 const b=MULTAN_FRAME_BOUNDS;
                 const box={l:vw/2+(f.x+b.l-cx)*z,r:vw/2+(f.x+b.r-cx)*z,t:vh/2+(f.y+b.t-cy)*z,b:vh/2+(f.y+b.b-cy)*z};
                 const blockers=[];
                 for(const q of document.querySelectorAll('#top,#mini,#msg > *,#side,#panel,#divine,#confirm,#toast')){
                  const r=q.getBoundingClientRect(),s=getComputedStyle(q);
                  if(q.hidden||!q.getClientRects().length||r.width<1||r.height<1||s.visibility==='hidden'||s.display==='none'||Number(s.opacity)===0)continue;
                  if(r.left<box.r&&r.right>box.l&&r.top<box.b&&r.bottom>box.t)blockers.push(q.id||q.className);
                 }
                 return {z,expected:p.z,box,blockers,text:document.querySelector('#msg>.story>p').innerText.length,continueHeight:document.querySelector('#msg .story-actions button').getBoundingClientRect().height}
                }''')
                assert not shot['blockers'] and abs(shot['expected']-shot['z'])<.01,(w,h,mature,shot)
                box=shot['box'];assert box['l']>=0 and box['r']<=w and box['t']>=0 and box['b']<=h and shot['continueHeight']>=43.9,(w,h,mature,shot)
                page.locator('#msg [data-a=tips]').first.click()
                assert page.evaluate('''()=>{let f=byId.get(S.sc.fort),p=multanFraming(f);return !!p&&Math.abs(p.x-cx)<.1&&Math.abs(p.y-cy)<.1&&Math.abs(p.z-z)<.01}'''),(w,h,'locate')
                print(w,h,mature,json.dumps(shot),flush=True)
            page.close()
        browser.close()
