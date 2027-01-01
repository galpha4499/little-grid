const fs=require('fs'),h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
for(const m of h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))new Function(m[1]);
const old=e.replace('let side=idleLaneYield(u,v,p,d);if(side)[a,b]=side;','');if(old===e)throw Error('Yield hook absent');
const sim=`
{
const ck=(v,m)=>{if(!v)throw Error(m)};
newGame(0,1,0,2,true);S.sc.dahirMet=S.sc.dahirSafe=S.sc.met=S.sc.safe=S.sc.united=1;S.sc.rally=1e9;S.calm=1;N(0).res.oil=999;N(0).dry=0;S.u=S.u.filter(u=>u.k==='dahir'||VIPS.includes(u.k));rehash();
let P=[];for(let i=0;i<6;i++){let k=['para','scout','sspear','eleph','truck','heli'][i],p=snap(0,858+(i-2.5)*16,940);P.push(spawn(0,k,...p))}
send(P,858,650,'move');let tr=P.find(u=>u.k==='truck'),dest=[tr.o.x,tr.o.y],arrival,peak=0;
for(let j=0;j<400;j++){tick(.1);if(!tr.o&&!arrival)arrival=[tr.x,tr.y];if(arrival)peak=Math.max(peak,dist(tr.x,tr.y,...arrival));for(let u of P)if(!flies(u.k))ck(at(u.x,u.y)!==1&&!u.boat,'Invalid dry bridge motion')}
ck(P.every(u=>!u.o)&&arrival&&dist(...arrival,...dest)<4,'Mixed formation failed to arrive');
return {arrivalError:dist(...arrival,...dest),peak,end:dist(tr.x,tr.y,...dest),positions:P.map(u=>[u.k,u.x,u.y])}
}
`;
const before=new Function(old+sim)(),after=new Function(e+sim)();console.log('Actual mixed bridge convoy stopped truck',JSON.stringify({before,after}));
if(before.peak<40||after.peak>before.peak*.7||after.end>40)throw Error('Idle lane yield did not sufficiently reduce drift');

const paraSim=`
{
newGame(0,1,0,2,true);S.sc.dahirMet=S.sc.dahirSafe=S.sc.met=S.sc.safe=S.sc.united=1;S.sc.rally=1e9;S.calm=1;S.u=S.u.filter(u=>u.k==='dahir'||VIPS.includes(u.k));rehash();
const p=spawn(0,'para',200,650),v=spawn(0,'eleph',200,710);give(v,{a:'go',x:200,y:590,atk:false});let peak=0;
for(let i=0;i<130;i++){tick(.1);peak=Math.max(peak,dist(200,650,p.x,p.y));if(at(p.x,p.y)===1||p.boat)throw Error('Wet Para sidestep')}
if(v.o||p.o||dist(v.x,v.y,200,590)>4)throw Error('Pass-by order changed');
return peak
}
`;
const paraBefore=new Function(old+paraSim)(),paraAfter=new Function(e+paraSim)();
if(paraAfter>paraBefore*.85)throw Error('Idle Para did not benefit from lane yielding');
console.log('Stopped Para displacement '+paraBefore.toFixed(2)+' -> '+paraAfter.toFixed(2)+'; moving elephant arrives, Para order unchanged');
