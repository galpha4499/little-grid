const fs=require('fs'),h=fs.readFileSync('bharat/index.html','utf8');
const engine=h.split('<script id=engine>')[1].split('</script>')[0];
for(const m of h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))new Function(m[1]);
new Function(engine+`
const ck=(v,m)=>{if(!v)throw Error(m)};
newGame(0,1,0,1);for(let i=0;i<3;i++)dismissStory();
let para=S.u.find(u=>u.k==='para'),heli=muster(0,'heli',para.x,para.y,0),p=[para.x,para.y];seen.fill(1);
ck(!dropReady(para)&&airdrop([para],...p)===0,'Map 1 helicopter lock');
S.sc.secured[0]=1;ck(dropReady(para),'Context action unavailable');
let distant=muster(0,'para',p[0]+400,p[1],0);ck(!dropReady(distant)&&!ropePlan([distant]),'Faraway para allowed to deploy');
let closer=spawn(0,'heli',para.x+2,para.y);ck(ropePlan([para]).h===closer,'Nearest eligible aircraft not chosen');
closer.hp=0;let groups=dropUnits([para,distant]);ck(groups.length===1&&groups[0]===para,'Faraway group included in contextual deployment');
ck(airdrop([para,distant],...p)===1&&para.fly.rope===heli.i&&heli.rope&&!distant.fly,'Deployment not attached to live helicopter');
give(heli,{a:'go',x:p[0]+10,y:p[1]+10});ck(heli.rope,'New order cancelled active rope deployment');
let count=S.u.length;ck(!dropReady(para)&&!ropeHeli(),'Busy vehicle can be reused');ck(unpack(pack()),'Save failed');
para=byId.get(para.i);heli=byId.get(heli.i);ck(para.fly.rope===heli.i&&heli.rope,'Save lost deployment');
for(let i=0;i<100;i++){if(heli.rope)ropeThink(heli,.1);if(para.fly)ropePassenger(para,.1)}
ck(!para.fly&&!heli.rope&&para.dropT>S.t&&S.u.length===count,'Deployment did not land/cool down or duplicated unit');
para.dropT=0;ck(airdrop([para],...p)===1,'Second deploy failed');heli.hp=0;ropePassenger(para,.1);ck(!para.fly&&at(para.x,para.y)!==1,'Destroyed helicopter left passenger airborne or wet');
let sf=muster(0,'sf',...p);ck(airdrop([sf],...p)===1&&sf.fly&&!sf.fly.rope,'Legacy plane drop changed');
console.log('Campaign rope deployment, locked first village, no duplicate helicopter, save/reload, cooldown, aircraft loss and legacy SF all pass.');
`)();
