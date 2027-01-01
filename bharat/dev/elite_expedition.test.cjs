const fs=require('fs'),assert=require('node:assert/strict');const h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
new Function(e+`
const check=(v,m)=>{if(!v)throw Error(m)};newGame(0,1,0,1);for(let card=0;card<3;card++)dismissStory();
let u=S.u.find(u=>u.k==='para');check(U.para[4]===120&&U.para[8]===32&&U.para[5]===19,'Unexpected elite stats');u.still=0;u.fortified=1;let hp=u.hp;hurt(u,10,null,1);check(Math.abs(hp-u.hp-6)<.001,'Fortify multiplier incorrect');give(u,{a:'go',x:u.x+10,y:u.y});check(!u.fortified,'Move did not cancel fortify');u.fortified=1;give(u,null);check(unpack(pack())&&S.u.some(u=>u.fortified),'Saved fortify missing');check(cut('u','troops'),'Regular infantry not disabled');console.log('Elite fortification, cancellation and saves pass');
`)();
assert(h.includes("btn('fortify'")&&h.includes("v==='fortify'"));console.log('Fortify button present');
