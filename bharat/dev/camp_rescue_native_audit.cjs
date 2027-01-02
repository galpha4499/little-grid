const fs=require('fs'),path=require('path'),assert=require('node:assert/strict'),crypto=require('crypto');
const {createCanvas,Image:NativeImage,Path2D,DOMMatrix}=require('@napi-rs/canvas');
// Actual portable HTML + native Canvas and stand-in DOM, not a browser or device test.
const file=process.argv[2],out=process.argv[3];if(!file||!out)throw Error('Usage: node bharat/dev/continuous_offline_render_check.cjs <portable.html> <output-dir>');fs.mkdirSync(out,{recursive:true});
const h=fs.readFileSync(file,'utf8'),scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]),[assets,e,u]=scripts;assert(scripts.length===3);
const width=390,height=844;
function dom(id=''){return {id,style:{setProperty(){}},dataset:{},classList:{toggle(){},contains(){return false}},querySelectorAll(){return []},querySelector(){return null},addEventListener(){},offsetHeight:132,clientWidth:104,scrollLeft:0,open:false,hidden:false,innerHTML:'',textContent:''}}
const cv=Object.assign(createCanvas(width,height),dom('cv'));
const mini=Object.assign(createCanvas(192,220),dom('mini'));
const map=new Map([['#cv',cv],['#mini',mini]]);
const document={querySelector(q){if(!map.has(q))map.set(q,dom(q.slice(1)));return map.get(q)},createElement(k){return k==='canvas'?createCanvas(1,1):dom(k)},body:dom('body'),hidden:false,title:'',addEventListener(){}};
const missing=[]; class Image extends NativeImage{set src(s){if(typeof s!=='string'||!s.startsWith('data:')){missing.push(String(s));throw Error('non-embedded image '+s)} super.src=Buffer.from(s.slice(s.indexOf(',')+1),'base64')}get src(){return super.src}get naturalWidth(){return this.width}}
const localStorage={data:new Map(),getItem(k){return this.data.get(k)??null},setItem(k,v){this.data.set(k,v)},removeItem(k){this.data.delete(k)}};
const args={missing,fetch:(url,...args)=>{if(typeof url!=='string'||!url.startsWith('data:')){missing.push(String(url));return Promise.reject(Error('non-embedded fetch'))}return global.fetch(url,...args)},window:{},document,Image,Path2D,DOMMatrix,CanvasRenderingContext2D:Object.getPrototypeOf(cv.getContext('2d')).constructor,localStorage,
 matchMedia:()=>({matches:true}),addEventListener(){},requestAnimationFrame(){},assert,write:(n,buf)=>fs.writeFileSync(path.join(out,n),buf),
 innerWidth:width,innerHeight:height,devicePixelRatio:1};

const code=assets+'\n'+e+'\n'+u.slice(0,u.indexOf('let resumed=false'))+`
return (async()=>{
 await artReady;for(let i=0;i<100&&(!Object.values(PAST).every(q=>q.i)||PEOPLE.slice(1,6).filter(Boolean).length<5);i++)await new Promise(r=>setTimeout(r,125));
 assert(Object.values(PAST).every(q=>q.i),'Historical art decode');

 let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};newGame(0,1,0,2,true);started=true;paused=false;sel=[];mode=null;boxMode=false;layout();delete view.ord;
let h=royalHome(),K=king(),f=byId.get(S.sc.fort),camp=cities(1)[0],ids=S.u.filter(v=>!v.s&&v.k==='para').map(v=>v.i),P=()=>S.u.filter(u=>ids.includes(u.i)),A=()=>S.u.filter(u=>!u.s&&!civ(u.k)&&!VIPS.includes(u.k)&&u.k!=='dahir'&&armed(u.k)&&u.hp>0),bar=built(0,'barracks')[0],phase=0,nextAction=0;
 for(let i=0;i<4;i++)order(bar,'u','para');
 let sampled=false;for(let i=0;i<9000&&S.won==null;i++){
 tick(.1);if(!sampled&&S.dialogue.filter(d=>d.rescueCamp!=null).length===2){sampled=true;const cards=S.dialogue.filter(d=>d.rescueCamp!=null);while(S.dialogue[0]!==cards[0])dismissStory();for(let n=0;n<2;n++){const d=S.dialogue[0],q=campRescueScene(d);assert(q);cineFrame(10000+n*1000);paintFog();draw(1);write("camp-live-"+n+".png",cv.toBuffer("image/png"));dismissStory();}S.dialogue.unshift(...cards)}let X=S.sc;if(S.t<nextAction)continue;nextAction=S.t+1;
 if(phase===0){if(!X.dahirMet){send(A(),K.x+20,K.y+40,'attack');continue}phase=1;send(P(),h.x,h.y+65,'move')}
 if(phase===1&&X.dahirSafe){phase=2;send(P(),f.x+10,f.y+55,'move')}
 if(phase===2&&X.met){phase=3;send(P(),h.x,h.y+65,'move')}
 if(phase===3&&X.safe){phase=4;send(A(),camp.x,camp.y+55,'attack')}
 if(phase===4){
 if(camp.s===0&&cities(1).length){camp=cities(1)[0];send(A(),camp.x,camp.y+55,'attack')}
 let reserve=S.u.filter(u=>!u.s&&u.k==='para'&&!ids.includes(u.i)&&gap(h,u)<200&&!u.o);
 if(reserve.length>=4)send(reserve,camp.x,camp.y+55,'attack');
 if(reserve.length<4&&(bar.q?.length||0)<3)order(bar,'u','para');
 if(camp.hp<=0){let near=A().filter(u=>['inf','at','foot','horse'].includes(cls(u.k))&&gap(camp,u)<180&&!u.o);if(near.length)send(near,camp.x,camp.y+10,'move')}
 }}

 assert.equal(S.won,0);assert.equal(S.how,'sindh');paintFog();const cards=S.dialogue.filter(d=>d.rescueCamp!=null);assert.equal(cards.length,4);assert(ROYAL_WAGON.i&&ART.land&&ART.build);
 for(let n=0;n<cards.length;n++){let p=cards[n],cv=Object.assign(document.createElement('canvas'),{dataset:{rescueShot:p.rescueCamp+':'+p.rescueLeg}});cv.width=360;cv.height=240;let g=cv.getContext('2d'),orig=g.drawImage.bind(g),count=0;g.drawImage=(...a)=>{if(a[0]===ROYAL_WAGON.i)count++;return orig(...a)};paintCampRescues({querySelectorAll(){return [cv]}});assert.equal(count,2);assert.equal(cv.dataset.rescuePainted,'1');write('camp-postcard-'+n+'.png',cv.toBuffer('image/png'))}
 assert(!missing.length);console.log('actual native camp scenes and four fog-masked postcards; exact two original carriage draws in each');
})()`;
new Function(...Object.keys(args),code)(...Object.values(args)).catch(e=>{console.error(e);process.exit(1)});
