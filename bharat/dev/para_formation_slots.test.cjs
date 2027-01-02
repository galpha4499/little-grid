const fs=require('fs'),h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
for(const m of h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))new Function(m[1]);
const without=e.replace(/ if\(campaignActive\(\)\)\{\n  const P=plans\.filter\(q=>q\.u\.k==='para'\)[\s\S]*?\n \}\n for\(let p of plans\)/,'\n for(let p of plans)');
if(without===e)throw Error('Missing scoped assignment block');
const test=`
{
 const ck=(v,m)=>{if(!v)throw Error(m)};
 newGame(0,1,0,2,true);let P=[590,610,630,650].map(x=>spawn(0,'para',x,650));send(P,620,700,'move');
 const sum=P.reduce((s,u)=>s+dist(u.x,u.y,u.o.x,u.o.y),0),slots=P.map(u=>[u.o.x,u.o.y]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]),order=P.map(u=>[u.o.atk,u.o.pace,speedOf(u)]);let arrived=0;
 for(let i=0;i<500;i++){budget=5;for(let u of P)if(u.o){let o=u.o;if(go(u,o.x,o.y,.1,o.gx,o.gy)){ck(dist(u.x,u.y,o.x,o.y)<4,'Abandoned slot');give(u,null);arrived++}}if(P.every(u=>!u.o))break}
 ck(arrived===4,'Para formation failed to arrive');
 newGame(0,1,0,2,true);let M=[spawn(0,'scout',590,650),spawn(0,'para',610,650),spawn(0,'para',630,650),spawn(0,'eleph',650,650)];send(M,620,700,'attack');
 return {sum,slots,order,mixed:M.map(u=>[u.k,u.o.x,u.o.y,u.o.gx,u.o.gy,u.o.pace,u.o.atk,speedOf(u)])};
}
`;
const before=new Function(without+test)(),after=new Function(e+test)();
require('node:assert/strict').deepEqual(after.slots,before.slots,'Formation changed');
require('node:assert/strict').deepEqual(after.order,before.order,'Para speed/combat orders changed');
for(let i of [0,3])require('node:assert/strict').deepEqual(after.mixed[i],before.mixed[i],'Non-Para slot changed');
for(let i of [1,2])require('node:assert/strict').deepEqual(after.mixed[i].slice(3),before.mixed[i].slice(3),'Para pace/attack changed in mixed group');
if(after.sum>before.sum*.85)throw Error('No meaningful reduction in crossing distance');
console.log('Identical formation slots and order semantics, no non-Para change; route distance '+before.sum.toFixed(1)+' -> '+after.sum.toFixed(1)+' ('+((1-after.sum/before.sum)*100).toFixed(1)+'% less)');
