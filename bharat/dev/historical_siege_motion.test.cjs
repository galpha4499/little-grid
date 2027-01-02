const fs=require('node:fs'),assert=require('node:assert/strict');
const html=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8');
const h=html.slice(html.indexOf('// BHARAT_HISTORICAL_LOCOMOTION_V1'),html.indexOf('function drawFallenPast('));
assert(h.includes('BHARAT_HISTORICAL_SIEGE_MOTION_V1'));
const pre=html.slice(html.indexOf('function pastFrame('),html.indexOf('function mountedPositions('));
const {createCanvas,Image}=require('@napi-rs/canvas');
const m=JSON.parse(fs.readFileSync('bharat/past/usiege.json')), im=new Image();im.src=fs.readFileSync('bharat/past/usiege.webp');
async function main(){
await im.decode(); assert.equal(im.width,1632); assert.equal(im.height,715);
const cv=createCanvas(390,844),x=cv.getContext('2d'),calls=[];
const init={
 assert,x,m,im,calls,
};
new Function('assert','x','m','im','calls',`
 const TAU=Math.PI*2,YK=1.3,SOLDIER=.65,D=Math.floor,clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
 const faceStep=(from,to,limit)=>from+clamp(Math.atan2(Math.sin(to-from),Math.cos(to-from)),-limit,limit);
 const S={t:0},VIPs=['surya','parimal'];const VIPS=VIPs;let paused=false;const min=Math.min;
 const PAST={usiege:{r:m.rows,c:m.cells.flat(),px:m.px}},pastSheet=()=>im;
 const eased=new WeakMap(),vehicleAngle=u=>u.a,ROyAL={};
 let qasimBanner=()=>{},mountedPositions=()=>{throw Error('not a siege member')},squadPositions=()=>{throw Error('not a siege member')};
 const render=x.drawImage.bind(x); x.drawImage=(...args)=>{calls.push(args);return render(...args)};
 `+pre+h+`
 const u={k:'usiege',i:5,s:1,a:0,mv:1,show:0},snap=JSON.stringify(u),step=TAU/16;
 const draw=(t,a,b,yaw,show=0,mv=u.mv)=>{
    S.t=t;eased.set(u,{yaw});u.show=show;u.mv=mv;
    const before=calls.length;drawPast(u,a,b,0);assert.equal(calls.length,before+1,'one sprite call');
    const c=calls.at(-1);let cell=m.cells.findIndex(q=>q.slice(0,4).every((z,j)=>c[j+1]===z));
    assert(cell>=0,'existing atlas cell');return {row:Math.floor(cell/16),bearing:cell&15,c};
 };
 let p=draw(0,200,400,.49*step),q=draw(.1,200,400,.53*step);assert.equal(p.row,0,'initial still');assert.equal(q.row,0,'stale movement flag is not a walk');assert.equal(q.bearing,p.bearing,'no heading flicker');
 q=draw(.2,200,400,.47*step);assert.equal(q.bearing,p.bearing);
 q=draw(.3,202,400,step);assert([1,2].includes(q.row),'actual displacement plays original walk');assert.equal(q.bearing,1);
 q=draw(.4,205,400,step,0,0);assert([1,2].includes(q.row),'movement even if transient flag cleared');
 q=draw(.5,205,400,step,0,1);assert.equal(q.row,0,'actual stop');
 q=draw(1.2,355,420,step,0,1);assert.equal(q.row,0,'long gap/teleport no phantom movement');
 q=draw(1.3,355,420,step,2.6,0);assert.equal(q.row,4,'existing attack row from .4s phase');assert.equal(q.bearing,1);
 q=draw(1.4,355,420,step,2.3,0);assert.equal(q.row,6,'existing attack strip preserved');
 q=draw(1.5,355,420,0,2.0,0);assert.equal(q.row,0,'attack ends at .8s');
 assert.equal(u.k,'usiege');assert.equal(u.i,5);assert.equal(u.s,1);assert.equal(Object.keys(u).sort().join(),Object.keys(JSON.parse(snap)).sort().join(),'no saved fields');
 console.log('Historical siege real native atlas, planted stop, actual ground motion, no threshold flicker, original attack frames, one draw and no state writes PASS');
`)(assert,x,m,im,calls);

 assert(x.getImageData(0,0,390,844).data.some((v,i)=>i%4===3&&v>0),'native atlas actually painted');
}
main().catch(e=>{console.error(e);process.exit(1)})
