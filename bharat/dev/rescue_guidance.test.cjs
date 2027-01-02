const fs=require('fs'),assert=require('node:assert/strict'),h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];new Function(e+`
const check=(v,m)=>{if(!v)throw Error(m)};newGame(0,1,0,2,true);
let k=king(),p=S.u.find(u=>u.k==='para'),hq=royalHome();check(goal().at()===k,'First task should highlight king');
p.x=k.x+95;p.y=k.y;for(let u of S.u.filter(u=>u.k==='para'&&u!==p)){u.x=hq.x;u.y=hq.y}
story();check(!S.sc.dahirMet,'Besiegers can be skipped');
S.u=S.u.filter(u=>!S.sc.royalGuard.includes(u.i));rehash();story();check(S.sc.dahirMet&&!S.sc.dahirSafe,'Mixed-formation contact tolerance did not work');check(goal().at()===hq&&goal().t.includes('Expedition Fort'),'King escort marks wrong target');
k.x=hq.x;k.y=hq.y;story();check(S.sc.dahirSafe&&!S.sc.met&&VIPS.includes(goal().at().k),'Princess approach marks wrong target');
let l=S.u.find(u=>u.k==='surya');p.x=l.x+95;p.y=l.y;story();check(S.sc.met&&!S.sc.safe&&goal().at()===hq,'Princess escort must mark the Expedition Fort');check(unpack(pack())&&goal().at()===royalHome(),'Save lost destination');
for(let u of S.u.filter(u=>VIPS.includes(u.k))){u.x=royalHome().x;u.y=royalHome().y}story();check(S.sc.safe&&goal().at()===cities(1)[0],'Camp target after rescue missing');
console.log('All five tasks and correct markers; nearby mixed formation contacts only after guard defeat');
`)();
assert(h.includes("if(!(S.sc&&!S.test&&S.tut==null))choose([o.i]);const temple=S.sc?.dahirSafe&&!S.sc.met&&VIPS.includes(o.k)?byId.get(S.sc.fort):null,shot=multanFraming(temple);if(shot){cancelCine();cx=shot.x;cy=shot.y;z=shot.z;clampCam()}else look(o.x,o.y)"));
assert(h.includes('Tap to locate'));
console.log('Campaign goal locates without replacing escort selection.');
