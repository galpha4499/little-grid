const fs=require('node:fs'),assert=require('node:assert/strict');
const file=process.argv[2]||'bharat/index.html',check=process.argv[3]||'checkpoints/pre-1.json',e=fs.readFileSync(file,'utf8').split('<script id=engine>')[1].split('</script>')[0];
new Function('assert','eastSave',e+`
 let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
 for(const east of [false,true]){
  if(east)assert(unpack(eastSave));else newGame(0,1,0,2,true);
  while(S.dialogue?.length)dismissStory();
  const site=east?EAST_SITE:RIVERSIDE_SITE,P=S.u.filter(v=>v.s===0&&v.k==='para'&&v.hp>0),p=P[0],c=S.u.find(v=>v.s===0&&v.k==='scout'&&v.hp>0);
  assert(p&&c);assert(!p.ride);
  // Staged nearby legal positions on the real map; test only contact prerequisites.
  const set=(o,a,b)=>{o.x=o.px=a;o.y=o.py=b;give(o,null);o.mv=0;o.post=null;o.tg=0};
  let ok=false;
  for(let r of [38,54,68])for(let j=0;j<16&&!ok;j++){
   let a=site.x+Math.cos(j*TAU/16)*r,b=site.y+Math.sin(j*TAU/16)*r/YK;
   if(!rideDry(a,b)||!rideDry(a+10,b)||!clearLine(0,a,b,a+10,b,true))continue;
   set(c,a,b);set(p,a+10,b);rehash();fog();
   if(!scoutBoardReason(p,c)&&scoutReleaseSpot(c,p))ok=true
  }
  assert(ok,'legal local board');
  if(east)assert(eastIntent([p])==='investigate');else assert(riversideIntent([p]));
  assert.equal(boardScout(p,c),'');assert(carriedPara(p));
  assert(east?!eastIntent([p]):!riversideIntent([p]));
  assert(east?!investigateEast([p]):!secureRiverside([p]));
  assert.equal(disembarkScout(c,p),'');assert(!carriedPara(p)&&rideDry(p.x,p.y));fog();
  if(east){
   assert(eastIntent([p])==='investigate','disembarked group can explicitly investigate');
   assert(investigateEast([p]));assert.equal(eastGuardAlive(),6);
   assert(!secureEast([p]),'vehicle does not bypass occupying guards');
  }else{
   assert(riversideIntent([p]));assert(secureRiverside([p]));
  }
  console.log('Settlement transport contact requires grounded Para:',east?'East':'Riverside');
 }
`)(assert,fs.readFileSync(check,'utf8'));
