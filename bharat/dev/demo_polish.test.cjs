const fs=require('fs'),assert=require('node:assert/strict');
const h=fs.readFileSync('bharat/index.html','utf8'),engine=h.split('<script id=engine>')[1].split('</script>')[0];
new Function(engine+`
 testGame(1);showAll();const display=arrangeTestLineup();
 if(!display)throw Error('No usable open test-ground lineup field');
 const kinds=['para','troops','sspear','sbow','eleph','dahir','surya','parimal'];
 for(const k of kinds){const u=S.u.find(u=>!u.s&&u.k===k);if(!u||dist(u.x,u.y,display.x,display.y)>180)throw Error('Hidden from exhibit: '+k)}
 if(U.sf[0]===U.para[0]||cut('t','para'))throw Error('Airborne unit naming/unlock broken');
 for(let i=0;i<15;i++)tick(.1);
 if(S.u.some(u=>!Number.isFinite(u.x)||!Number.isFinite(u.y)))throw Error('Bad positions');
 console.log('Distinct modern special forces labels, available airborne unlock, open Indian unit testing field and ticks OK.');
`)();
assert(h.includes('function unitGallery()'));assert(h.includes("row('gallery','Unit gallery'"));
assert(!h.includes("A virus will escape from '+nameOf(1)+'’s labs"));
assert(!h.includes("st(nameOf(1)+'’s AI'"));
assert(h.includes('Your mission is to defend Sindh'));
console.log('Scenario tutorial, menu and gallery present.');
