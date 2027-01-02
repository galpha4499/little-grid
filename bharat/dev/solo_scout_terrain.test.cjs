const fs=require('fs'),h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
const marker="||campaignActive()&&u.s===0&&u.k==='scout'&&u.o?.a==='go'&&!u.o.atk&&u.o.x===u.o.gx&&u.o.y===u.o.gy&&ground[cell(a,b)]>1",prior=e.replace(marker,'');
if(prior===e)throw Error('Solo scout terrain guard absent');
const body=`{
let all=[];for(let map of [1,2])for(let seed=1;seed<=20;seed++){
let n=seed;Math.random=()=>{n=(n*1664525+1013904223)>>>0;return n/4294967296};newGame(0,1,0,map,true);while(openingLocked())dismissStory();S.calm=1;S.tut=null;S.dialogue=[];if(map===2)Object.assign(S.sc,{dahirMet:1,dahirSafe:1,met:1,safe:1,united:1,rally:1e9});S.u=S.u.filter(u=>!u.s);for(let b of S.b)if(b.s===1)b.cd=1e9;N(0).res.oil=9999;N(0).dry=0;
let u=S.u.find(u=>u.k==='scout'),id=u.i,choices=[],targets=[],bad=0,wet=0;
for(let y=map===1?670:340;y<(map===1?1160:1380);y+=40)for(let x=120;x<1050;x+=50)if(at(x,y)===0&&step(0,cell(x,y)))choices.push([x,y]);
let check=()=>{if(!step(domain(u),cell(u.x,u.y))&&ground[cell(u.x,u.y)]>1)bad++;if(at(u.x,u.y)===1)wet++}
for(let j=0;j<5;j++){let p=choices[D(Math.random()*choices.length)];targets.push(p);send([u],...p,'move');for(let i=0;i<20+j*7;i++){tick(.1);check()}if(j===2){if(!unpack(pack()))throw Error('save invalid');u=byId.get(id);for(let b of S.b)if(b.s===1)b.cd=1e9}}
let dest=choices[D(Math.random()*choices.length)];send([u],...dest,'move');targets.push(dest);let point=[u.o.x,u.o.y],err=99,time=0;
for(let t=0;t<1600;t++){tick(.1);check();if(!u.o){err=dist(u.x,u.y,...point);time=t;break}}
all.push({map,seed,targets,bad,wet,err,time,stuck:!!u.o});
}
return all}`;
const before=new Function(prior+body)(),after=new Function(e+body)(),summary=a=>({orders:a.length,blocked:a.reduce((n,r)=>n+r.bad,0),wet:a.reduce((n,r)=>n+r.wet,0),affected:a.filter(r=>r.bad).length,maxError:Math.max(...a.map(r=>r.err)),stuck:a.filter(r=>r.stuck).length});let b=summary(before),a=summary(after);if(b.orders!==40||b.blocked<8||a.blocked||a.wet||a.stuck||a.maxError>16)throw Error(JSON.stringify({b,a,after:after.filter(r=>r.bad||r.wet||r.stuck||r.err>16)}));console.log(JSON.stringify({before:b,after:a}));
