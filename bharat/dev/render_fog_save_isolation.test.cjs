// Real campaign exploration and drawing at phone dimensions using actual page functions.
const page=require('./page_stub.cjs'),assert=require('node:assert/strict');
(async()=>{const p=page(process.argv[2]||'.',{w:390,h:844,touch:true});await p.settle();const E=p.E;
 E(`let seed=1337;Math.random=()=>{seed=(seed+0x6D2B79F5)|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
 newGame(0,1,0,2,true);started=true;paused=false;while(S.dialogue?.length)dismissStory();
 var qaHeli=S.u.find(u=>u.s===0&&u.k==='heli'),qaCamp=byId.get(S.sc.finalBases[0]);send([qaHeli],qaCamp.x,qaCamp.y,'move')`);
 assert(!E('qaCamp.sn||vis[tcell(qaCamp.x,qaCamp.y)]'),'Initially unrevealed base');
 E('for(let i=0;i<1000&&S.won==null&&qaHeli.hp>0&&!vis[tcell(qaCamp.x,qaCamp.y)];i++){tick(.1);while(S.dialogue?.length)dismissStory()}');
 assert(E('qaHeli.hp>0&&vis[tcell(qaCamp.x,qaCamp.y)]'),'Actual unit reveals enemy base');
 const before=E('pack()'),beforeMarked=E('!!qaCamp.sn');
 E('look(qaCamp.x,qaCamp.y);paintFog();draw(1);draw(.5);draw(0)');
 assert(E('pack()')===before,'Drawing the revealed base must not mutate serialized world');
 assert(beforeMarked&&E('qaCamp.sn===1'),'Fog marks revealed building without needing a rendered frame');
 assert(E('unpack(pack())'),'Round trip');E('qaCamp=byId.get(qaCamp.i);qaHeli=byId.get(qaHeli.i);send([qaHeli],517,1261,"move")');
 E('for(let i=0;i<1000&&S.won==null&&qaHeli.hp>0&&vis[tcell(qaCamp.x,qaCamp.y)];i++){tick(.1);while(S.dialogue?.length)dismissStory()}');
 assert(E('!vis[tcell(qaCamp.x,qaCamp.y)]&&qaCamp.sn===1'),'Previously spotted base remains known when visibility returns to fog');
 console.log('Actual exploration and repeated phone draw render purity, saved discovery before draw, save/reload and retained fog memory PASS');
})().catch(e=>{console.error(e);process.exit(1)});
