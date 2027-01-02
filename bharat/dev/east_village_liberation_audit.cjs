// Actual played snapshots from east_village_campaign_playtest, no fabricated
// rescued royals, unlock or enemy death fixtures. Supply checkpoint directory.
const fs=require('node:fs'),assert=require('node:assert/strict'),page=require('./page_stub.cjs');
const folder=process.argv[2];if(!folder)throw Error('Run campaign with EAST_CHECKPOINT_DIR first');
(async()=>{
 for(const [w,h] of [[390,844],[844,390],[1366,768]]){
  const p=page('.',{w,h,touch:w!==1366});await p.settle();
  for(const mode of ['pre','occupied','secured']){
   const raw=fs.readFileSync(folder+'/'+mode+'-1.json','utf8');
   p.E(`if(!unpack(${JSON.stringify(raw)}))throw Error('checkpoint reload');started=true;paused=false;dlg.open=false;sel=[];layout();while(S.dialogue?.length)dismissStory();`);
   const out=p.E(`(()=>{
    let P=S.u.filter(u=>!u.s&&u.k==='para'&&u.hp>0);
    const before=pack();choose([]);act('investigate-east');act('secure-east');if(pack()!==before)throw Error('stale/no selection action');
    choose(P.map(u=>u.i));ui(true);let html=$('#acts').innerHTML;
    const beforeCities=cities(0).length;
    if(${JSON.stringify(mode)}==='pre'){
      if(!html.includes('investigate-east')||html.includes('secure-east'))throw Error('pre action');
      act('investigate-east');
      if(eastGuardAlive()!==6||cities(0).length!==beforeCities)throw Error('premature city or guard count');
      act('investigate-east');act('secure-east');if(eastGuardAlive()!==6||cities(0).length!==beforeCities)throw Error('duplicate or early capture');
    }else if(${JSON.stringify(mode)}==='occupied'){
      if(eastGuardAlive()!==6||html.includes('investigate-east')||html.includes('secure-east'))throw Error('occupied reload');
      // Advance the real simulation and ordinary army order; no synthetic
      // elimination or unlocking of the guards. Then use the actual dock.
      const all=S.u.filter(u=>!u.s&&!civ(u.k)&&!VIPS.includes(u.k)&&u.k!=='dahir'&&armed(u.k)&&u.hp>0);
      send(all,850,920,'attack');let steps=0;for(;steps<900&&!eastIntent(P);steps++){tick(.1);while(S.dialogue?.length)dismissStory()}
      if(eastIntent(P)!=='secure')throw Error('real battle did not clear');
      choose(P.filter(u=>u.hp>0).map(u=>u.i));ui(true);
      if(!$('#acts').innerHTML.includes('secure-east'))throw Error('missing free town action');
      const old=JSON.stringify(N(0).res),cap=popCap(N(0)),n=cities(0).length;
      act('secure-east');const c=byId.get(S.sc.eastLiberated);
      if(!c||c.h.length!==8||cities(0).length!==n+1||popCap(N(0))<=cap||JSON.stringify(N(0).res)!==old)throw Error('actual free action failed');
      act('secure-east');if(cities(0).length!==n+1)throw Error('duplicated freed city');
    }else{
      const c=byId.get(S.sc.eastLiberated);
      if(!c||c.s||c.name!=='East village'||c.h.length!==8||!riversideVillageArt(c)||html.includes('investigate-east')||html.includes('secure-east'))throw Error('secured reload');
      if(!razeProblem(c)||!riversideCivic(c))throw Error('unguarded civilian district');
    }
    return true
   })()`);assert(out)
  }
  console.log('East village actual checkpoint dock and reload '+w+'x'+h+' PASS')
 }
})().catch(e=>{console.error(e);process.exitCode=1});
