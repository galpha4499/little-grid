const fs=require('fs'),h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
const old=e.replace("let crew=campaignActive()&&b.s===0?S.u.filter(u=>u.s===b.s&&u.hp>0&&u.o?.a==='build'&&u.o.id===b.i&&workerCan(u,b)).sort((a,c)=>gap(a,b)-gap(c,b)||a.i-c.i):S.u;","let crew=S.u;");if(old===e)throw Error('Completion staffing hook missing');
const test=`
{
newGame(0,1,0,1);while(openingLocked())dismissStory();S.sc.secured[0]=1;
let b=erect(0,'well',560,1075,0),far=spawn(0,'citizen',560,1170),near=spawn(0,'citizen',550,1090),vill=spawn(0,'citizen',560,1077);vill.villager=1;
give(far,{a:'build',id:b.i});give(near,{a:'build',id:b.i});give(vill,{a:'build',id:b.i});finished(b);
let result={far:far.o?.a,near:near.o?.a,vill:vill.o?.a??null,workers:workers(b),rate:yieldOf(0,'well',b)};return result
}
`;
const a=new Function(old+test)(),b=new Function(e+test)();if(a.far!=='work'||b.near!=='work'||b.far==='work'||b.vill||b.workers!==1||a.rate!==b.rate)throw Error('Nearest assigned engineer/role/rate changed '+JSON.stringify({a,b}));
console.log('Previously remote earlier-ID engineer took well job; local assigned engineer now takes it, exactly one job, no village role/rate changes.');
new Function(e+`
{
 newGame(0,1,0,1);while(openingLocked())dismissStory();S.sc.secured[0]=1;let b=erect(0,'mine',425,890,0),P=[];for(let i=0;i<6;i++){let u=spawn(0,'citizen',b.x+80-i*10,b.y);P.push(u);give(u,{a:'build',id:b.i})}
 finished(b);if(workers(b)!==slots(b)||P.slice(-slots(b)).some(u=>u.o?.a!=='work'))throw Error('Nearest limited mine slots failed');console.log('Multi-slot mine also retains exact capacity and nearest assigned crew.')
}
`)();
