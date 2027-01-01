const fs=require('fs'),h=fs.readFileSync('bharat/index.html','utf8'),engine=h.split('<script id=engine>')[1].split('</script>')[0];
new Function(engine+`
{
const ck=(v,m)=>{if(!v)throw Error(m)};
for(const diff of [0,1,2]){
 newGame(0,diff,0,1);while(openingLocked())dismissStory();S.tut=null;
 let X=S.sc,v=arrivalVillages()[0],p=S.u.find(u=>u.k==='para');
 p.x=v.x;p.y=v.y;arrivalStory();ck(X.found[0]&&S.t<X.next,'First discovery fixture wrong');host();ck(X.wave===1,'First contact no longer triggers early wave');
 S.u=S.u.filter(u=>u.s!==1);rehash();arrivalStory();ck(X.secured[0],'First village not secured');while(arrivalWorksPending())dismissStory();
 S.calm=1;for(let i=0;i<1500&&!arrivalResourcesReady();i++)tick(.1);ck(arrivalResourcesReady(),'Resource work did not complete');S.calm=0;
 let v2=arrivalVillages()[1];p=S.u.find(u=>u.k==='para');p.x=v2.x;p.y=v2.y+40;arrivalStory();ck(X.found[1],'Second village discovery fixture wrong');
 host();let start=S.t,next=X.next;ck(X.wave===1&&X.resourceTime&&Math.abs(next-start-35)<.000001,'Oil briefing did not set full delay');
 const units=S.u.length,briefings=S.dialogue.filter(d=>d.text.startsWith('The oil well is operational')).length;ck(briefings===1,'Oil briefing missing');
 S.t=next-20;host();ck(X.wave===1,'Early discovery bypassed timer');
 ck(unpack(pack()),'Timer save reload failed');X=S.sc;ck(X.resourceTime&&Math.abs(X.next-next)<.011&&X.found[1],'Saved timer lost');
 S.t=X.next-.01;host();ck(X.wave===1&&S.u.length===units,'Wave launched before 35 seconds or duplicated oil reward');
 S.t=X.next;host();ck(X.wave===2&&S.u.filter(u=>u.s===1).length===[24,30,36][diff],'Second wave failed to start at 35 seconds');
 host();ck(S.u.filter(u=>u.s===1).length===[24,30,36][diff],'Second wave spawned twice');
 console.log('Difficulty '+diff+': first discovery unchanged; oil briefing; 34.99s no attack; saved timer; 35s second wave');
}
}
`)();
