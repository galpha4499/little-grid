// Runs the whole page, drawing included, against stand-in DOM and canvas objects: node tests only, no pixels.
// require('./page_stub.cjs')(root,{store:Map of saved keys,fail:/pictures that fail/,quota:bytes,decodeGate:imgPath=>Promise|null,w,h,dpr})
const fs=require('fs'),vm=require('vm');
const SZ=(f)=>{const b=fs.readFileSync(f),c=b.toString('latin1',12,16);if(c==='VP8X')return[1+b.readUIntLE(24,3),1+b.readUIntLE(27,3)];if(c==='VP8L'){const v=b.readUInt32LE(21);return[(v&16383)+1,((v>>>14)&16383)+1]}if(b[0]===0x89)return[b.readUInt32BE(16),b.readUInt32BE(20)];return[b.readUInt16LE(26)&16383,b.readUInt16LE(28)&16383]};
module.exports=(dir,o={})=>{
const st={loaded:new Map(),used:new Map(),canv:new Set(),draws:0,bad:[],store:o.store||new Map(),raf:null,booted:false,intervals:[],timeouts:[],now:1000,cloud:0,listeners:{}};
const el=(tag='div')=>{const ls={};const t={tagName:tag.toUpperCase(),style:{setProperty(){}},dataset:{},children:[],classList:{s:new Set(),add(a){this.s.add(a)},remove(a){this.s.delete(a)},toggle(a,v){v??=!this.s.has(a);v?this.s.add(a):this.s.delete(a);return v},contains(a){return this.s.has(a)}},hidden:false,innerHTML:'',textContent:'',value:'',scrollTop:0,scrollLeft:0,clientWidth:300,clientHeight:150,scrollWidth:300,scrollHeight:150,offsetWidth:300,offsetHeight:50,open:false,
 addEventListener(k,f){(ls[k]??=[]).push(f)},removeEventListener(){},dispatchEvent(){return true},fire(k,e={}){for(const f of ls[k]||[])f(e)},setPointerCapture(){},releasePointerCapture(){},hasPointerCapture(){return false},querySelector(){return null},querySelectorAll(){return[]},closest(){return null},matches(){return false},contains(){return false},appendChild(c){return c},append(){},prepend(){},insertAdjacentHTML(){},insertAdjacentElement(){},remove(){},replaceChildren(){},setAttribute(){},getAttribute(){return null},removeAttribute(){},hasAttribute(){return false},focus(){},blur(){},select(){},click(){},animate(){return{cancel(){},finished:Promise.resolve()}},
 getBoundingClientRect(){return{left:0,top:0,right:300,bottom:50,width:300,height:50,x:0,y:0}},showModal(){this.open=true},show(){this.open=true},close(){if(this.open){this.open=false;this.fire('close')}}};
 if(tag==='canvas'){t.width=300;t.height=150;let c=null;t.getContext=()=>{st.canv.add(t);return c??=ctx2d(t)}}return t};
function ctx2d(cv){const grad={addColorStop(){}};const c={canvas:cv,
 drawImage(i,...a){st.draws++;if(!i)st.bad.push('drawImage of nothing');else{if(a.some(v=>typeof v!=='number'||v!==v))st.bad.push('drawImage NaN '+(i.name||i.tagName));
  const k=i.name||'canvas';st.used.set(k,(st.used.get(k)||0)+1);if(a.length===8&&i.name&&(a[0]<-.6||a[1]<-.6||a[0]+a[2]>i.width+1||a[1]+a[3]>i.height+1))st.bad.push('cell outside '+k+' '+a.slice(0,4).join())}},
 getImageData(a,b,w,h){return{data:new Uint8ClampedArray(w*h*4),width:w,height:h}},createImageData(w,h){return{data:new Uint8ClampedArray((w.width||w)*(h||w.height)*4),width:w.width||w,height:h||w.height}},putImageData(){},
 createLinearGradient:()=>grad,createRadialGradient:(...a)=>{if(a.some(v=>v!==v)||a[2]<0||a[5]<0)st.bad.push('gradient '+a);return grad},createPattern:()=>({setTransform(){}}),measureText:s=>({width:String(s).length*7}),isPointInPath:()=>false,getTransform:()=>({a:1,b:0,c:0,d:1,e:0,f:0})};
 c.ellipse=(...a)=>{if(a[2]<0||a[3]<0)st.bad.push('ellipse<0')};c.arc=(...a)=>{if(a[2]<0)st.bad.push('arc<0')};
 return new Proxy(c,{get:(t,k)=>k in t?t[k]:(t[k]=()=>{}),set:(t,k,v)=>{t[k]=v;return true}})}
class Image_{constructor(){this.width=0;this.height=0;this.naturalWidth=0}set src(v){this._s=v;this.name=String(v).startsWith('data:')?'(inline)':v;this.p=(async()=>{const gate=o.decodeGate?.(v);if(gate)await gate;if(this.name==='(inline)'){this.width=359;this.height=293}else{if(o.fail?.test(v))throw Error('load failed '+v);[this.width,this.height]=SZ(dir+'/bharat/'+v)}this.naturalWidth=this.width;this.naturalHeight=this.height;this.complete=true;st.loaded.set(this.name,[this.width,this.height])})();this.p.catch(()=>{});this.p.then(()=>this.onload?.(),()=>this.onerror?.())}get src(){return this._s}decode(){return this.p}addEventListener(){}}
const els=new Map(),q=s=>{if(!els.has(s))els.set(s,el(['#cv','#mini'].includes(s)?'canvas':s==='#dlg'?'dialog':'div'));return els.get(s)};
const doc=Object.assign(el('document'),{body:el('body'),documentElement:el('html'),head:el('head'),hidden:false,title:'x',querySelector:q,getElementById:i=>q('#'+i),createElement:el,createElementNS:(a,b)=>el(b),createDocumentFragment:()=>el(),fonts:{ready:Promise.resolve(),load:()=>Promise.resolve([])},activeElement:null,visibilityState:'visible'});
const DOMM=class{constructor(){}scale(){return this}translate(){return this}rotate(){return this}multiply(){return this}scaleSelf(){return this}translateSelf(){return this}rotateSelf(){return this}};
const g={DOMMatrix:DOMM,console:{log(){},warn(...a){st.bad.push('warn '+a)},error(...a){st.bad.push('error '+a)}},document:doc,Image:Image_,CanvasRenderingContext2D:class{roundRect(){}},performance:{now:()=>st.now},requestAnimationFrame:f=>{st.raf=f;if(f?.name==='frame')st.booted=true;return 1},cancelAnimationFrame(){},setInterval:(f,t)=>{st.intervals.push([f,t]);return st.intervals.length},clearInterval(){},setTimeout:(f,t)=>{st.timeouts.push([f,st.now+(t||0)]);return st.timeouts.length},clearTimeout(){},matchMedia:()=>({matches:!!o.touch,addEventListener(){}}),innerWidth:o.w||1440,innerHeight:o.h||813,devicePixelRatio:o.dpr||2,location:{protocol:'https:',search:'',hash:'',pathname:'/little-grid/bharat/',href:'https://x/little-grid/bharat/',reload(){st.reload=1}},navigator:{userAgent:'x'},
 localStorage:{getItem:k=>st.store.has(k)?st.store.get(k):null,setItem:(k,v)=>{if(o.quota&&String(v).length>o.quota)throw Error('QuotaExceeded');st.store.set(k,String(v))},removeItem:k=>st.store.delete(k)},addEventListener(k,f){(st.listeners[k]??=[]).push(f)},removeEventListener(){},URL:{createObjectURL:()=>'x',revokeObjectURL(){}},fetch:async()=>{throw Error('no net')},structuredClone,queueMicrotask,Path2D:class{constructor(){return new Proxy({},{get:()=>()=>{}})}},OffscreenCanvas:undefined,getComputedStyle:()=>new Proxy({},{get:()=>''}),MessageChannel,ResizeObserver:class{observe(){}},IntersectionObserver:class{observe(){}},AudioContext:undefined,history:{replaceState(){},pushState(){}},alert(){},confirm:()=>true};
g.window=g;g.self=g;g.globalThis=g;vm.createContext(g);
const h=fs.readFileSync(dir+'/bharat/index.html','utf8');for(const m of h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))vm.runInContext(m[1],g);
const E=s=>vm.runInContext(s,g);
return{st,E,q,g,frame(ms=100){st.now+=ms;const d=st.timeouts.filter(t=>t[1]<=st.now);st.timeouts=st.timeouts.filter(t=>t[1]>st.now);for(const[f]of d)typeof f==='function'&&f();const f=st.raf;st.raf=null;f?.(st.now)},async settle(){
 const end=Date.now()+10000;
 while(!st.booted){
  if(q('#msg').innerHTML.includes('Map art did not load'))throw Error('Page initialization failed: '+q('#msg').innerHTML);
  if(Date.now()>=end)throw Error('Page initialization timed out before the first game frame; '+q('#msg').innerHTML);
  await new Promise(r=>setTimeout(r,5))
 }
 // Drain immediately resolved optional atlas/image callbacks as the browser does.
 await new Promise(r=>setImmediate(r))
 }}}

