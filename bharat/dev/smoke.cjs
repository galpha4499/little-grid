const fs=require('fs'),assert=require('node:assert/strict');
const h=new TextDecoder('utf-8',{fatal:true}).decode(fs.readFileSync('bharat/index.html'));
assert(/<\/html>\s*$/i.test(h),'Incomplete generated document');
const scripts=[...h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
assert.equal(scripts.length,2,'Expected complete engine and controller scripts');
scripts.forEach(s=>new Function(s));
new Function(h.split('<script id=engine>')[1].split('</script>')[0] + `
 testGame(1);showAll();
 const roster=new Set(S.u.map(u=>u.k));for(const b of S.b)for(const p of b.planes||[])roster.add(p.k);
 const missing=Object.keys(U).filter(k=>!roster.has(k)&&!zed(k)&&!cut('u',k));
 if(missing.length)throw Error('Demo roster missing '+missing.join(', '));
 if(!unpack(pack()))throw Error('Save/restore invalid');
 for(let i=0;i<25;i++)tick(.1);
 if(S.u.some(u=>!Number.isFinite(u.x)||!Number.isFinite(u.y)||!Number.isFinite(u.hp)))throw Error('Invalid unit state');
 console.log('Non-plague roster: '+roster.size+'; save/restore and ticks OK');
`)();
assert(h.includes("HOME_='akhandBharat711'"));
assert(h.includes('BHARAT_THEME_V2'));
console.log('Both scripts parse, scenario save namespace unchanged, theme present.');
