// The real page in jsdom with a real canvas. No CSS layout: pictures are the game canvas only.
const fs=require('fs'),path=require('path');const M='/tmp/npc/node_modules/';const {JSDOM,VirtualConsole}=require(M+'jsdom'),N=require(M+'@napi-rs/canvas')
const DIR='/home/claude/little-grid/bharat/',VW=+process.argv[2],VH=+process.argv[3],out=process.argv[4],touch=VW<600,errs=[]
const vc=new VirtualConsole();vc.on('jsdomError',e=>errs.push('ERR '+(e.detail?.stack||e.message).split('\n').slice(0,3).join(' | ')));for(const k of ['error','warn'])vc.on(k,(...a)=>errs.push(k+' '+a.join(' ')))
const store=JSON.parse(process.env.STORE||'{}');let raf=[]
const P=Object.getPrototypeOf(N.createCanvas(1,1).getContext('2d')),d0=P.drawImage,un=i=>i?._n||(i?.getContext&&i.getContext('2d').canvas)||i;P.drawImage=function(i,...a){return d0.call(this,un(i),...a)};const p0=P.createPattern;P.createPattern=function(i,r){return p0.call(this,un(i),r)}
const dom=new JSDOM(fs.readFileSync(DIR+'index.html','utf8'),{runScripts:'dangerously',url:'https://demo.test/bharat/',pretendToBeVisual:false,virtualConsole:vc,beforeParse(w){
 Object.defineProperty(w,'innerWidth',{value:VW});Object.defineProperty(w,'innerHeight',{value:VH});w.devicePixelRatio=+process.env.DPR||2;w.matchMedia=q=>({matches:/coarse/.test(q)?touch:false,addEventListener(){},addListener(){}})
 w.CanvasRenderingContext2D=function(){};w.CanvasRenderingContext2D.prototype=P;w.requestAnimationFrame=f=>raf.push(f);w.Path2D=N.Path2D;w.DOMMatrix=N.DOMMatrix;w.navigator.vibrate=()=>{}
 for(const k in store)w.localStorage.setItem(k,store[k])
 const H=w.HTMLCanvasElement.prototype;const cv_=e=>e._c??=N.createCanvas(+e.getAttribute?.('width')||300,+e.getAttribute?.('height')||150)
 for(const k of ['width','height'])Object.defineProperty(H,k,{get(){return cv_(this)[k]},set(v){cv_(this)[k]=Math.max(0,v|0)},configurable:true})
 H.getContext=function(){return this._g??=cv_(this).getContext('2d')}
 Object.defineProperty(w.Document.prototype,'hidden',{get:()=>false});Object.defineProperty(w.Document.prototype,'visibilityState',{get:()=>'visible'})
 H.setPointerCapture=()=>{};H.hasPointerCapture=()=>true;w.HTMLDialogElement.prototype.showModal=function(){this.open=true};w.HTMLDialogElement.prototype.close=function(){if(this.open){this.open=false;this.dispatchEvent(new w.Event('close'))}}
 const D=w.HTMLImageElement.prototype;Object.defineProperty(D,'src',{get(){return this._s},set(v){this._s=v}});D.decode=async function(){const f=this._s.startsWith('data:')?Buffer.from(this._s.split(',')[1],'base64'):fs.readFileSync(DIR+this._s.replace(/\?.*/,''));this._n=await N.loadImage(f);Object.defineProperty(this,'width',{value:this._n.width,configurable:true});Object.defineProperty(this,'height',{value:this._n.height,configurable:true});Object.defineProperty(this,'naturalWidth',{value:this._n.width,configurable:true})}
 const gr=w.Element.prototype.getBoundingClientRect;w.Element.prototype.getBoundingClientRect=function(){if(this.id==='mini')return {x:VW-104,y:62,width:96,height:110,right:VW-8,bottom:172,left:VW-104,top:62};if(this.id==='cv')return {x:0,y:0,width:VW,height:VH,left:0,top:0,right:VW,bottom:VH};return gr.call(this)}
}})
const w=dom.window,E=s=>w.eval(s),$=s=>w.document.querySelector(s),sleep=m=>new Promise(r=>setTimeout(r,m));let clock=w.performance.now()
const frames=(n,step=33)=>{for(let i=0;i<n;i++){let L=raf;raf=[];clock+=step;for(const f of L)try{f(clock)}catch(e){errs.push('FRAME '+e.stack.split('\n').slice(0,3).join(' | '))}}}
const ev=(t,type,x,y,id=1)=>t.dispatchEvent(new w.PointerEvent(type,{bubbles:true,cancelable:true,clientX:x,clientY:y,pointerId:id,pointerType:touch?'touch':'mouse',button:0}))
const press=a=>{let b=w.document.querySelector('[data-a="'+a+'"]');if(!b){errs.push('MISSING BUTTON '+a);return false}ev(b,'pointerdown',5,5);ev(b,'pointerup',5,5);b.dispatchEvent(new w.MouseEvent('click',{bubbles:true,cancelable:true}));return true}
const tapXY=(x,y)=>{let c=$('#cv');ev(c,'pointerdown',x,y);ev(c,'pointerup',x,y)},at=(x,y)=>E(`[(${x}-cx)*z+vw/2,(${y}-cy)*z+vh/2]`)
const shot=n=>{E('draw(1)');fs.writeFileSync(out+n+'.png',$('#cv')._c.toBuffer('image/png'))},txt=s=>($(s)?.textContent||'').replace(/\s+/g,' ').trim()
const log=(...a)=>console.log(...a)
;(async()=>{
 await sleep(2500);for(let i=0;i<40&&!E('dlg.open');i++)await sleep(250)
 frames(3);log('TITLE',w.document.title,'|',txt('#dlg').slice(0,260));log('buttons',[...w.document.querySelectorAll('#dlg [data-a]')].map(b=>b.dataset.a).join(' '))
 if(process.env.STORE){log('after reload: started',E('resumed'),'time',E('S.t.toFixed(1)'),'units',E('S.u.length'));press('resume');frames(30);E('let h_=cities(0)[0];look(h_.x,h_.y)');shot('reload');log('resumed paused=',E('paused'),'t',E('S.t.toFixed(1)'));log('ERRORS',errs.length,errs.slice(0,8));process.exit(0)}

 press('begin');frames(20);E('S.reveal=1;S.u.length=0;byId.clear?.()')

 const A={};for(const u of ['spear','eleph'])A[u]={...JSON.parse(fs.readFileSync('/tmp/sheets/'+u+'.json')),i:await N.loadImage('/tmp/sheets/'+u+'.webp')}
 const g=$('#cv').getContext('2d'),K=.65
 const put=(u,row,i,c,x,y)=>{const a=A[u],[n0,n]=a.rows[row],[X,Y,w_,h_,fx,fy]=a.cells[(n0+i%n)*16+c],k=K/a.px;d0.call(g,a.i,X,Y,w_,h_,x-fx*k,y-fy*k,w_*k,h_*k)}
 const SP=[[-9,-5],[0,-8],[10,-4],[-4,3],[7,5]],X=+process.env.X||700,Y=+process.env.Y||1040
 const old=()=>E('S.u.length=0;S.b.length=0;S.graves&&(S.graves.length=0)')
 const sp=(k,x,y,a,s=0)=>E(`(()=>{let u=spawn(${s},'${k}',${x},${y});u=u||S.u[S.u.length-1];u.x=u.px=${x};u.y=u.py=${y};u.a=${a};return S.u.length})()`)

 const scene=(t,far)=>{let r=[];
  for(const [i,[a,b]] of SP.entries()){r.push(['spear',far?'walk':'idle',far?t+i*3:i,5,X+(far?10:-2)+a*1.15,Y+(far?14:16)+b*1.15]);if(far)r.push(['spear','attack',t+i*2,4,X+46+a*1.3,Y+14+b*1.3])}
  r.push(['eleph','walk',t,5,X+(far?-4:36),Y+(far?-18:8)]);if(far){r.push(['eleph','panic',t,4,X+38,Y-18])}
  r.sort((p,q)=>p[5]-q[5]);for(const q of r)put(...q)}
 const bg=(z_,far)=>{old();if(far){sp('troops',X-52,Y+14,1.9);sp('tank',X-46,Y-14,1.9)}else{sp('troops',X-36,Y+16,1.9);sp('tank',X-14,Y-12,1.9)}
  E(`paused=true;cx=${X};cy=${Y};z=${z_}`);E('draw(1)')}
 const cv=()=>$('#cv')._c
 if(process.env.MODE!=='clip'){bg(1.6,1);scene(1,1);fs.writeFileSync(out+'far.png',cv().toBuffer('image/png'));bg(2.6,0);scene(1,0);fs.writeFileSync(out+'near.png',cv().toBuffer('image/png'))}
 else{bg(2.6,0);const base=N.createCanvas(cv().width,cv().height);base.getContext('2d').drawImage(cv(),0,0);
  const S_=2.6*2/1,R=[[ 'spear','walk'],['spear','attack'],['eleph','walk'],['eleph','panic'],['eleph','fall']]
  for(let f=0;f<48;f++){g.save();g.setTransform(1,0,0,1,0,0);d0.call(g,base,0,0);g.restore();
   const q=[];const turnE=[5,5,5,4][0];
   for(const [i,[a,b]] of SP.entries())q.push(['spear',f<24?'walk':'attack',(f>>(f<24?0:0))+(f<24?i*3:i),5,X-2+a*1.15+(f<24?(f-12)*.5:6),Y+16+b*1.15]);
   q.push(['eleph',f<24?'walk':f<36?'panic':'fall',f<24?f>>1:f<36?f:Math.min(2,(f-36)>>1),5,X+36+(f<24?(f-12)*.35:f<36?4+(f-24)*1.1:17),Y+8]);
   q.sort((p,r)=>p[5]-r[5]);for(const z of q)put(...z);fs.writeFileSync(out+'f'+String(f).padStart(2,'0')+'.png',cv().toBuffer('image/png'))}}
 log('ERR',errs.slice(0,4));process.exit(0)
})().catch(e=>{console.log('HARNESS',e.stack,errs.slice(0,5));process.exit(1)})
