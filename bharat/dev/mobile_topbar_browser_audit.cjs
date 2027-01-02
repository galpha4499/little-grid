// Real Chromium (Playwright) portrait HUD geometry; optional browser gate.
// Usage: node bharat/dev/mobile_topbar_browser_audit.cjs [repo root] [screenshots dir] [--observe]
// Install Playwright/Chromium in the test environment, or set CHROMIUM_EXECUTABLE.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {chromium}=require('playwright');
const root=path.resolve(process.argv[2]||'.'),out=process.argv[3]?path.resolve(process.argv[3]):null,observe=process.argv.includes('--observe');
if(out)fs.mkdirSync(out,{recursive:true});
const type={'.html':'text/html','.webp':'image/webp','.png':'image/png','.js':'text/javascript','.json':'application/json'};
const origin='https://bharat.test';
const phones=[[320,700],[350,780],[375,812],[390,844],[410,890],[411,890],[450,900],[600,950]];
function validate(g,opening,auto,portraitTouch){
 const {w,h,top,mini,msg,resources,commands,coarse,portrait}=g;
 assert.equal(resources.length,5,JSON.stringify(g));
 assert.equal(commands.length,opening?0:auto?3:2,JSON.stringify(g));
 assert(top.left>=0&&top.right<=w+.5&&top.bottom<h,JSON.stringify(g));
 if(portraitTouch){assert(coarse&&portrait,'portrait touch media must actually match')}
 for(const b of resources.concat(commands)){
  assert(b.left>=top.left-.5&&b.right<=top.right+.5&&b.top>=top.top-.5&&b.bottom<=top.bottom+.5,JSON.stringify({g,b}));
  if(portraitTouch){assert(b.width>=43.99&&b.height>=43.99,JSON.stringify({g,b}))}
  assert(b.spanOverflow<=1,JSON.stringify({g,b}));
  if(!opening)assert(b.hit,JSON.stringify({g,b}));
 }
 for(const arr of [resources,commands])for(let i=1;i<arr.length;i++)assert(arr[i].left>=arr[i-1].right-.5,JSON.stringify(g));
 assert(mini.top>=top.bottom+3&&msg.top>=top.bottom+3,JSON.stringify(g));
 if(portraitTouch&&!opening){
  if(w<=340||auto&&w<=410)assert(commands[0].top>=resources[0].bottom,JSON.stringify(g));
  else assert(commands[0].top<resources[0].bottom&&commands[0].left>=resources.at(-1).right-.5,JSON.stringify(g));
 }
 // Desktop/mouse/landscape retain the inherited one-row 36px stock styling.
 if(!portraitTouch){assert(Math.abs(resources[0].height-36)<1,JSON.stringify(g))}
}
(async()=>{
 const launch={headless:true,args:['--no-sandbox']};if(process.env.CHROMIUM_EXECUTABLE)launch.executablePath=process.env.CHROMIUM_EXECUTABLE;
 const browser=await chromium.launch(launch);
 try{
  for(const map of [1,2])for(const mobile of [true,false]){
   const ctx=await browser.newContext({viewport:mobile?{width:390,height:844}:{width:1366,height:768},deviceScaleFactor:1,isMobile:mobile,hasTouch:mobile,reducedMotion:'reduce',serviceWorkers:'block'});
   await ctx.route('**/*',async r=>{const u=new URL(r.request().url());if(u.origin!==origin)return r.abort();const f=path.resolve(root,'.'+decodeURIComponent(u.pathname));if(!f.startsWith(root+path.sep)||!fs.existsSync(f)||!fs.statSync(f).isFile())return r.abort();await r.fulfill({status:200,path:f,contentType:type[path.extname(f)]||'application/octet-stream'})});
   const page=await ctx.newPage(),errors=[];page.on('pageerror',e=>errors.push(String(e)));
   await page.goto(origin+'/bharat/index.html',{waitUntil:'load'});await page.waitForFunction(()=>typeof pageReady!=='undefined'&&pageReady&&document.querySelector('#dlg').open,null,{timeout:90000});
   const click=selector=>mobile?page.locator(selector).tap():page.locator(selector).click();
   async function geo(w,h){
    await page.setViewportSize({width:w,height:h});
    await page.evaluate(()=>new Promise(res=>requestAnimationFrame(()=>requestAnimationFrame(res))));
    return page.evaluate(()=>{
     const rect=b=>{const r=b.getBoundingClientRect();return{x:r.x,y:r.y,top:r.top,bottom:r.bottom,left:r.left,right:r.right,width:r.width,height:r.height}};
     const boxes=q=>[...document.querySelectorAll(q)].filter(b=>b.getBoundingClientRect().width>0).map(b=>{let r=rect(b),s=b.querySelector('span'),hit=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);return{...r,action:b.dataset.a,text:b.textContent,spanOverflow:s?Math.max(0,s.scrollWidth-s.clientWidth):0,hit:hit===b||b.contains(hit)}});
     return{w:innerWidth,h:innerHeight,coarse:matchMedia('(pointer:coarse)').matches,portrait:matchMedia('(orientation:portrait)').matches,top:rect(document.querySelector('#top')),mini:rect(document.querySelector('#mini')),msg:rect(document.querySelector('#msg')),resources:boxes('#res button'),commands:boxes('#stat button')};
    });
   }
   async function inspect(tag,opening,auto){
    const sizes=mobile?[...phones,[844,390]]:[[1366,768]];
    for(const [w,h] of sizes){
     const g=await geo(w,h); if(!observe)validate(g,opening,auto,mobile&&w<h);
     console.log(JSON.stringify({map,tag,...g}));
     if(out&&((mobile&&[350,375,390].includes(w))||!mobile))await page.screenshot({path:path.join(out,'map'+map+'-'+tag+'-'+w+'x'+h+'.png')});
    }
   }
   await click(map===1?'#dlg [data-a=begin]':'#dlg [data-a=begin2]');
   if(map===1){
    await inspect('opening',true,false);await page.setViewportSize(mobile?{width:390,height:844}:{width:1366,height:768});
    for(let i=0;i<3;i++)await click('#msg [data-a=storynext]');
   }
   // Actual Pause button, then explicit stable display-only high values.
   await click('#stat [data-a=pause]');assert.equal(await page.locator('#stat [data-a=pause]').getAttribute('aria-label'),'Resume');
   await page.evaluate(()=>{Object.assign(N(0).res,{food:999,metal:9900,timber:12000,wealth:999000,oil:125000});ui(true)});
   await inspect('manual',false,false);
   await page.setViewportSize(mobile?{width:375,height:812}:{width:1366,height:768});
   await click('#res [data-a="res:oil"]');assert(/^Oil(?: \+|\/30s now:)/.test(await page.locator('#toast').textContent()));
   await click('#stat [data-a=menu]');await click('#dlg [data-a=autolv]');await click('#dlg [data-a=resume]');await click('#stat [data-a=pause]');
   assert.equal(await page.locator('#stat [data-a=pause]').getAttribute('aria-label'),'Resume');
   await inspect('automation',false,true);
   await page.setViewportSize(mobile?{width:375,height:812}:{width:1366,height:768});
   for(let i=0;i<10&&await page.locator('#stat [data-a=autolv]').count();i++)await click('#stat [data-a=autolv]');
   assert.equal(await page.locator('#stat [data-a=autolv]').count(),0);await inspect('manual-restored',false,false);
   await click('#stat [data-a=menu]');assert(await page.locator('#dlg').evaluate(d=>d.open));assert.deepEqual(errors,[]);
   await ctx.close();
  }
  console.log(observe?'Browser observations complete':'Both maps, portrait touch and desktop top bar geometry/actions PASS');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)});
