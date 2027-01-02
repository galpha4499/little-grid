// Full engine flight, legal visible destination and ordinary tick(), then save/reload while over the river.
const fs=require('fs'),h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8');
const e=h.split('<script id=engine>')[1].split('</script>')[0];
new Function(e+`{
 const ck=(v,m)=>{if(!v)throw Error(m)};
 let seed=1337;Math.random=()=>{seed=(seed+0x6D2B79F5)|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
 newGame(0,1,0,2,true);while(S.dialogue?.length)dismissStory();
 let Heli=S.u.find(u=>u.s===0&&u.k==='heli'),P=S.u.filter(u=>u.s===0&&u.k==='para'),ids=P.map(u=>u.i),hid=Heli.i;
 ck(P.every(dropReady)&&dropGround(630,710),'Initial actual pickup and visible dry destination');
 let wetTarget=null;for(let y=10;y<H&&!wetTarget;y+=10)for(let x=10;x<W;x+=10)if(at(x,y)===1){wetTarget=[x,y];break}
 ck(wetTarget,'Actual map water exists');
 const wi=tcell(...wetTarget),oldSeen=seen[wi];seen[wi]=1; // isolate terrain legality independently of fog
 ck(!dropGround(...wetTarget)&&airdrop(P,...wetTarget)===0&&!Heli.rope&&P.every(p=>!p.fly),'Invalid seen water destination must not deploy');
 seen[wi]=oldSeen;
 ck(airdrop(P,-1,0)===0,'Off-map destination must not deploy');
 ck(airdrop(P,630,710)===P.length,'Legal selected flight');
 let raw,prior,after,wet=false;
 for(let i=0;i<100&&P[0].fly;i++){
  tick(.1);while(S.dialogue?.length)dismissStory();
  if(P.every(p=>p.fly)&&P.some(p=>at(p.x,p.y)===1)){
   raw=pack();prior=JSON.parse(raw).u.filter(u=>ids.includes(u.i));ck(unpack(raw),'Save while actually airborne above river must load');P=ids.map(i=>byId.get(i));Heli=byId.get(hid);
   ck(Heli.rope&&P.every(p=>p.fly?.rope===hid),'Deployment retained');
   after=P.map((p,j)=>dist(p.x,p.y,prior[j].x,prior[j].y));wet=true;
   ck(after.every(d=>d<.03),'Reload displaced airborne passenger away from saved position: '+after.join(','));
   break
  }
 }
 ck(wet,'Actual airborne over-water tick not observed');
 for(let i=0;i<150&&P.some(p=>p.fly);i++){tick(.1);while(S.dialogue?.length)dismissStory()}
 ck(!Heli.rope&&P.every(p=>!p.fly&&at(p.x,p.y)!==1&&p.dropT>S.t),'All groups landed exactly once on dry ground with cooldown');
 ck(ids.every(id=>S.u.filter(u=>u.i===id).length===1),'No duplicate units after restore');
 // The flight has revealed the river. Even water which is now seen remains illegal for a deployment.
 fog();let seenWater=null;for(let y=10;y<H&&!seenWater;y+=10)for(let x=10;x<W;x+=10)if(at(x,y)===1&&seen[tcell(x,y)]){seenWater=[x,y];break}
 ck(seenWater&&!dropGround(...seenWater),'Actual seen water after flight must remain invalid');
 console.log('Airborne save: legal 4-group river-crossing deployment, no reload displacement, dry landing and cooldown PASS');
}`)();
