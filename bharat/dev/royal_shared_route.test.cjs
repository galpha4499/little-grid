const fs=require('fs'),path=require('path'),h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
// Isolate the original shared-route regression: the newer escort pacing
// independently masks the old divergence. Keep the historical A/B assertion
// and run all actual bridge paths on the full current engine below.
const isolated=e.replace("if(u.k==='para'){s=escortMoveStep(u,vx/m,vy/m,s);if(!s)return false}",'').replace("if(u.k==='para'){ss=escortMoveStep(u,dx/m,dy/m,ss);if(!ss)return false}",'');
if(e.includes('BHARAT_ROYAL_ESCORT_PACING_V1')&&isolated===e)throw Error('Escort pace isolation failed');
const prior=isolated.replace("y:p.y+8,gx:p.x,gy:p.y+8,atk:false,escort:1","y:p.y+8,atk:false,escort:1");if(prior===isolated)throw Error('Shared route patch absent');
// Reuse the deterministic real replacement fixture, with actual save/reload and dry homebound return.
const r=fs.readFileSync(path.join(__dirname,'local_royal_replacement.test.cjs'),'utf8').split('const run=`')[1].split('`;')[0];
let old=new Function(prior+r)(),now=new Function(isolated+r)();
if(old.maxGap<70||now.maxGap>=40||!now.returned||now.returned>old.returned+5)throw Error(JSON.stringify({old,now}));
console.log('Full replacement route',JSON.stringify({old,now}));
const bridge=`{
let result=[];for(const bx of [188,528,858])for(let dir of [1,-1]){
newGame(0,1,0,2,true);S.calm=1;S.tut=null;S.dialogue=[];let X=S.sc,h=royalHome(),K=king(),L=S.u.filter(u=>VIPS.includes(u.k)),p=S.u.find(u=>u.k==='para');Object.assign(X,{dahirMet:1,dahirSafe:1,met:1,pursuit:1,escortPara:p.i});K.x=h.x;K.y=h.y;S.u=[K,p,...L];for(let b of S.b)if(b.s===1)b.cd=1e9;N(0).res.oil=9999;N(0).dry=0;
let from=dir===1?940:650,to=dir===1?650:940;[p.x,p.y]=snap(0,bx,from);L.forEach((u,i)=>{[u.x,u.y]=snap(0,bx+(i?9:-9),from+8)});send([p],bx,to,'move');let maxGap=gap(...L),wet=0,wall=0,finished=false,saved=false,ids=[p.i,...L.map(u=>u.i)];for(let t=0;t<1500;t++){tick(.1);maxGap=Math.max(maxGap,gap(...L));for(let u of [p,...L]){if(at(u.x,u.y)===1||u.boat)wet++;if(wl[cell(u.x,u.y)]&&!step(domain(u),cell(u.x,u.y)))wall++}if(t===40){if(!unpack(pack()))throw Error('save');[p,...L]=ids.map(i=>byId.get(i));X=S.sc;saved=true;for(let b of S.b)if(b.s===1)b.cd=1e9}if(!p.o&&L.every(u=>gap(p,u)<32)){finished=true;break}}
result.push({bx,dir,finished,time:S.t,maxGap,wet,wall,saved});
}return result}`;
let before=new Function(prior+bridge)(),after=new Function(e+bridge)();
if(after.some((r,i)=>!r.finished||!r.saved||r.wet||r.wall||r.maxGap>=40||r.time>before[i].time+2))throw Error(JSON.stringify({before,after}));
console.log('Actual six directional royal crossings (with save)',JSON.stringify({before,after}));
