const fs=require('fs'),assert=require('node:assert/strict'),h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];new Function(e+`
const check=(v,m)=>{if(!v)throw Error(m)};
for(let d=0;d<3;d++){
newGame(0,d,0,2,true);let X=S.sc,fort=byId.get(X.fort),ladies=S.u.filter(u=>VIPS.includes(u.k)),h=royalHome();
check(X.rescueStakes&&fort.y<710&&ladies.every(u=>at(u.x,u.y)!==1),'Northern royal fort/VIP position');
check(ladies.every(u=>field(4,h.x,h.y)?.[cell(u.x,u.y)]<OUT),'No land route from fort to home');
rescuePursuit(X,ladies);check(!X.pursuit,'Early pursuit');X.met=1;X.dahirSafe=1;
rescuePursuit(X,ladies);let ids=X.pursuitIds.slice(),n=S.u.length;check(ids.length===[24,30,36][d]&&X.col&&ids.every(i=>{let u=byId.get(i);return u.s===1&&ANCIENT.has(u.k)&&at(u.x,u.y)!==1&&at(u.o.x,u.o.y)!==1}),'Pursuit count or wet spawn/destination');
check(campaignAdviceForTest().includes('Umayyad pursuit!'),'Live pursuit warning missing');
check(unpack(pack()),'Pursuit unpack failed');X=S.sc;ladies=S.u.filter(u=>VIPS.includes(u.k));rescuePursuit(X,ladies);
check(S.u.length===n&&JSON.stringify(X.pursuitIds)===JSON.stringify(ids),'Duplicate pursuit on reload');
X.safe=1;check(!campaignAdviceForTest().includes('Umayyad pursuit!'),'Pursuit warning retained after reunion');
}
newGame(0,1,0,2,true);delete S.sc.rescueStakes;S.sc.met=1;rescuePursuit(S.sc,S.u.filter(u=>VIPS.includes(u.k)));check(!S.sc.pursuit,'Legacy save retroactively spawned a pursuit');
newGame(0,1,0,2,true);S.sc.met=S.sc.safe=1;rescuePursuit(S.sc,S.u.filter(u=>VIPS.includes(u.k)));check(!S.sc.pursuit,'Pursuit appeared after safe');
console.log('North-bank rescue and 24/30/36 pursuers: dry, one-shot, save-safe and active warning pass');
`+h.match(/function campaignAdvice\(\)\{[\s\S]*?\n\}(?=\nfunction advice\()/)[0].replace('function campaignAdvice()','function campaignAdviceForTest()').replace(/return g&&at\?\[/g,'return g&&at?[').replace(/\]:null/g,'][0]:null'))();
assert(h.includes("villageCore(x,o.x,o.y,.95)")&&h.includes('Riverside village'));
console.log('Riverside period landmark registered; no new simulation building.');
