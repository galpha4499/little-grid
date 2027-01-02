// A real Map 2 battle creates old autonomous posts; the actual legal rope deployment supersedes them.
const fs=require('fs'),h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
const before=e.replace('if(campaignActive())h.post=null;','').replace(';if(campaignActive())u.post=null','');if(before===e)throw Error('Rope ground return-post fix absent');
const body=`{
let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
newGame(0,1,0,2,true);while(S.dialogue?.length)dismissStory();S.calm=1;S.tut=null;N(0).res.oil=9999;N(0).dry=0;
// Isolate the participating actual original groups; retain real enemy and royal actors.
S.u=S.u.filter(v=>v.s===1||v.i===55||v.i===61||royalUnit(v)||civ(v.k));
let p=S.u.find(v=>v.i===55),h=S.u.find(v=>v.i===61);
send([p],650,1160,'move');send([h],650,1160,'move');
for(let i=0;i<200&&!p.post;i++)tick(.1);
if(!p.post||!h.post||!p.tg||!h.tg||!dropReady(p))throw Error('Autonomous return post not created by actual game battle');
let prev=[p.post.slice(),h.post.slice()],dest=[680,1320];
if(!dropGround(...dest)||dist(...dest,...prev[0])<120||dist(...dest,...prev[1])>=290)throw Error('Legal seen/dry fixture missing');
if(airdrop([p],...dest)!==1)throw Error('Actual rope deployment failed');
const origins={para:[p.fly.x1,p.fly.y1],heli:[h.rope.x1,h.rope.y1]},ids=[p.i,h.i],airbornePost=[!!p.post,!!h.post],T=p.fly.T;
let saved=false,ticks=0;
for(let j=0;j<120&&p.fly;j++){tick(.1);ticks++;if(j===10&&p.fly){if(!unpack(pack()))throw Error('Midflight save failed');[p,h]=ids.map(i=>byId.get(i));if(!p.fly||!h.rope)throw Error('Rope state lost');saved=true;}}
if(p.fly||h.rope||p.dropT<=S.t)throw Error('Actual deploy did not finish/cool down');
let landingPost=[!!p.post,!!h.post],max=[0,0],minOld=[1e9,1e9];
for(let j=0;j<100;j++){tick(.1);[p,h].forEach((u,i)=>{max[i]=Math.max(max[i],dist(u.x,u.y,...(i?origins.heli:origins.para)));minOld[i]=Math.min(minOld[i],dist(u.x,u.y,...prev[i]));});}
let follow=[740,1320];send([h],...follow,'move');let hTarget=[h.o.x,h.o.y];for(let j=0;j<160&&h.o;j++)tick(.1);
let explicitError=dist(h.x,h.y,...hTarget);
return {airbornePost,saved,landingPost,max,minOld,explicitError,explicitComplete:!h.o,T,ticks};
}`;
const b=new Function(before+body)(),a=new Function(e+body)();
if(!b.saved||!a.saved||!b.airbornePost.every(Boolean)||!b.landingPost.every(Boolean)||a.airbornePost.some(Boolean)||a.landingPost.some(Boolean)||b.max[1]<120||a.max[1]>1||b.T!==a.T||b.ticks!==a.ticks||!a.explicitComplete||a.explicitError>5)throw Error(JSON.stringify({before:b,after:a}));
console.log(JSON.stringify({before:b,after:a}));
