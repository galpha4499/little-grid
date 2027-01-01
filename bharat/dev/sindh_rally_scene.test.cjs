const fs=require('fs'),assert=require('node:assert/strict'),h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];new Function(e+`
const ck=(v,m)=>{if(!v)throw Error(m)}, shout='Jai Bhawani! We will fight for our motherland!';
newGame(0,1,0,2,true);let H0=royalHome(),K=king(),X=S.sc;X.dahirMet=X.dahirSafe=X.met=1;K.x=H0.x;K.y=H0.y;let ladies=S.u.filter(u=>VIPS.includes(u.k)),p=S.u.find(u=>u.k==='para');p.x=H0.x;p.y=H0.y;
ladies.forEach(u=>{u.x=H0.x;u.y=H0.y});let before=Object.fromEntries(SINDH.map(k=>[k,S.u.filter(u=>u.k===k&&u.s===0).length]));story();
ck(X.safe&&X.united,'Royal reunion did not rally Sindh');ck(S.dialogue.filter(d=>d.speaker==='Sindhi villagers'&&d.text===shout).length===1,'Missing or duplicate rally declaration');
let after=Object.fromEntries(SINDH.map(k=>[k,S.u.filter(u=>u.k===k&&u.s===0).length]));ck(after.sspear-before.sspear===4&&after.sbow-before.sbow===3&&after.eleph-before.eleph===1,'Visible allied reinforcement missing');
ck(unpack(pack()),'Rally save failed');story();ck(S.dialogue.filter(d=>d.speaker==='Sindhi villagers'&&d.text===shout).length===1,'Rally repeated after reload');
console.log('Royal reunion, actual Sindhi reinforcements, exact rally dialogue and save persistence pass');
`)();
assert(h.includes('BHARAT_SINDH_RALLY_V1')&&h.includes('Fortified royal village')&&h.includes('BHARAT_CINEMATIC_UI_V1'));
