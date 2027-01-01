const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0],pair=h.match(/function royalCarriagePair\(f=1\)\{[\s\S]*?\n\}/)[0];
new Function(e+pair+`
const check=(v,m)=>{if(!v)throw Error(m)};
newGame(0,1,0,1);for(let card=0;card<3;card++)dismissStory();S.t=S.sc.next+1;arrivalHost();check(S.sc.wave===1,'Wave did not start');
check(!S.dialogue.some(d=>d.text.includes('Please protect it')),'Premature plea before translator');
let v=arrivalVillages()[0],p=S.u.find(u=>u.k==='para');p.x=v.x;p.y=v.y;arrivalStory();
let texts=S.dialogue.map(d=>d.text),translator=texts.findIndex(t=>t.includes('Switch on the translator')),plea=texts.findIndex(t=>t.includes('Please protect it'));
check(translator>=0&&plea>translator,'First contact order');
newGame(0,1,0,2,true);let a=S.u.find(u=>u.k==='surya'),b=S.u.find(u=>u.k==='parimal'),dest=cities(0).find(expeditionHQ);
check(!royalCarriagePair(),'Carriage appeared before contact');S.sc.dahirSafe=1;S.sc.met=1;
let loc=snap(4,dest.x,dest.y+70);Object.assign(a,{x:loc[0],y:loc[1],px:loc[0],py:loc[1],mv:1,o:{a:'go'}});Object.assign(b,{x:loc[0],y:loc[1],px:loc[0],py:loc[1],mv:1,o:{a:'go'}});
let before=pack(),join=royalCarriagePair();check(join&&join.a===a&&join.b===b,'Healthy escort pair absent');check(pack()===before,'Carriage mutates saved state');
b.hp=0;check(!royalCarriagePair(),'Carriage masks death');b.hp=120;b.x+=80;check(!royalCarriagePair(),'Carriage masks separated passengers');b.x=a.x;b.o=null;b.mv=0;check(!royalCarriagePair(),'Carriage masks stationary passenger');b.o={a:'go'};b.mv=1;S.sc.safe=1;check(!royalCarriagePair(),'Carriage after reunion');
console.log('Translator order, cosmetic pair and fallback states pass')
`)();
const m=JSON.parse(fs.readFileSync('bharat/past/carriage.json'));assert.equal(m.bearings,16);assert.equal(m.px,2);assert.equal(m.cells.length,16*Object.values(m.rows).reduce((v,r)=>v+r[1],0));assert(fs.statSync('bharat/past/carriage.webp').size>0);
assert(h.includes('function storyRecap()')&&h.includes("storyRecap()+'<button class=\"btn big go\" data-a=chapter2")&&h.includes("storyRecap()+(retryEligible()?")&&h.includes("data-a=retry>Try again"));
assert(h.includes('if(S.sc&&!S.test&&(!lorryAllowed(a)||!lorryAllowed(b)))continue'));
assert(h.includes('ladies.every(u=>gap(c,u)<SCEN.home)'));
assert(fs.readFileSync('bharat/sw.js','utf8').includes('./past/carriage.webp'));
console.log('Carriage atlas, final story recap, correct rescue location, utility wire gate and cache registration pass');
