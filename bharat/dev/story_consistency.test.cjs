const fs=require('fs'),assert=require('node:assert/strict'),h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
new Function(e+`
let ok=(v,m)=>{if(!v)throw Error(m)};newGame(0,1,0,1);ok(openingLocked()&&S.dialogue[1].text.includes('Politics had failed')&&S.dialogue.length===3,'opening');ok(unpack(pack())&&openingLocked(),'opening roundtrip');while(openingLocked())dismissStory();ok(!openingLocked(),'cards');
for(let alive of [true,false]){newGame(0,1,0,2,true);let X=S.sc,K=king();S.u=S.u.filter(u=>!X.royalGuard.includes(u.i)&&(alive||u.k!=='qasim'));rehash();let para=S.u.find(u=>u.k==='para'&&!u.s);para.x=K.x;para.y=K.y;royalStory();ok(X.dahirMet,'contact');ok(S.dialogue.some(d=>d.speaker.startsWith('Muhammad ibn al-Qasim'))===alive,'Qasim cutaway');X.dahirMet=X.dahirSafe=X.met=X.safe=X.united=1;X.rally=1e9;for(let c of [...cities(1)])capture(c,0);story();ok(S.won===0&&S.how==='sindh','ending');ok(S.dialogue.some(d=>d.text.includes(alive?'Al-Qasim survives':'Al-Qasim has fallen')),'truthful epilogue');ok(unpack(pack())&&S.sc.epilogue,'save ending')}
console.log('Opening gate, both Qasim branches and epilogue save PASS')
`)();
