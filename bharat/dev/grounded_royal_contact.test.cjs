// Actual Map 2 combat and legal helicopter deployment; no moved actors or deleted enemies.
const fs=require('fs'),h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8');
const engine=h.split('<script id=engine>')[1].split('</script>')[0];
new Function(engine+`{
 let seed=1337;Math.random=()=>{seed=(seed+0x6D2B79F5)|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
 const ck=(v,m)=>{if(!v)throw Error(m)};
 newGame(0,1,0,2,true);while(S.dialogue?.length)dismissStory();
 const aliveGuards=()=>S.sc.royalGuard.filter(i=>byId.get(i)?.hp>0);
 let kingUnit=king(),paras=S.u.filter(u=>u.s===0&&u.k==='para'),heli=S.u.find(u=>u.s===0&&u.k==='heli');
 // Other lawful units defeat all besiegers while the Paras remain at base.
 for(let i=0,last=-100;i<1500&&aliveGuards().length&&S.won==null;i++){
  if(S.t-last>=7){
   let army=S.u.filter(u=>u.s===0&&u.hp>0&&armed(u.k)&&u.k!=='para'&&!royalUnit(u)&&u.k!=='citizen'),target=byId.get(aliveGuards()[0]);
   if(army.length&&target)send(army,target.x,target.y+20,'attack');last=S.t
  }tick(.1)
 }
 ck(!aliveGuards().length&&!S.sc.dahirMet&&kingUnit.hp>0&&heli.hp>0,'Actual besieger fight');
 ck(paras.every(p=>gap(p,kingUnit)>ROYAL_CONTACT),'Ground contact must not already exist');
 let para=paras[0],paraId=para.i,heliId=heli.i;
 give(heli,{a:'go',x:para.x,y:para.y,atk:false});
 for(let i=0;i<1000&&gap(heli,para)>45&&heli.hp>0;i++)tick(.1);
 ck(dropReady(para),'Legal pickup');
 let dest=[kingUnit.x,kingUnit.y];ck(dropGround(...dest),'Actual seen/dry destination');
 ck(airdrop([para],...dest)===1,'Actual deployment');
 // Fight, flight and landing advance only by ordinary engine ticks.
 let airborneNearby=false,roundtrip=false,n=0;
 while(para.fly&&n++<100){
  tick(.1);
  if(para.fly&&gap(para,kingUnit)<ROYAL_CONTACT){
   airborneNearby=true;ck(!S.sc.dahirMet,'Airborne Para must not meet Dahir');
   ck(!S.dialogue.some(d=>d.speaker==='Raja Dahir'),'No premature reveal');
   if(!roundtrip&&at(para.x,para.y)!==1){
    roundtrip=true;const before=S.t;ck(unpack(pack()),'midflight save migration');
    para=byId.get(paraId);heli=byId.get(heliId);kingUnit=king();
    ck(para.fly&&heli.rope&&!S.sc.dahirMet&&Math.abs(S.t-before)<.01,'Midflight contact state changed');
   }
  }
 }
 ck(airborneNearby&&roundtrip&&!para.fly,'Observed real flight and landing');
 for(let i=0;i<20&&!S.sc.dahirMet;i++)tick(.1);
 ck(S.sc.dahirMet&&S.dialogue.some(d=>d.speaker==='Raja Dahir'),'Ground contact after landing');
 ck(S.dialogue.filter(d=>d.speaker==='Raja Dahir').length===1,'Duplicate reveal');
 // Return this actual squad, and the reserve Paras, to the Expedition Fort.
 const home=royalHome();
 for(let i=0,last=-100;i<1200&&!S.sc.dahirSafe&&S.won==null;i++){
  if(S.t-last>=8){send(S.u.filter(u=>u.s===0&&u.k==='para'&&u.hp>0),home.x,home.y+38,'move');last=S.t}
  while(S.dialogue?.length)dismissStory();tick(.1)
 }
 ck(S.sc.dahirSafe&&king().hp>0&&!S.sc.safe,'Ordinary ground escort progressed to daughters');
 console.log('Grounded Dahir contact: actual guard fight, legal deployment, airborne wait/save/reload, single reveal after landing, actual escort to fort PASS');
}`)();
