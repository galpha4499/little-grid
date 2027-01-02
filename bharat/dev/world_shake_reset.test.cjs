const assert=require('node:assert/strict'),page=require('./page_stub.cjs');
(async()=>{
 for(const touch of [false,true]){
  // page_stub uses the same media-query flag for reduced motion.
  const p=page('.',{w:390,h:844,touch});await p.settle();const E=p.E;
  E(`newGame(0,1,0,2,true);started=true;paused=false;look(470,1325);paintFog();draw(1);
     var mapTwoFixture=pack(),originalSetTransform=x.setTransform,transforms=[];
     x.setTransform=function(...args){transforms.push(args);return originalSetTransform.apply(this,args)};`);
  const impact=()=>{
   E('S.t=100;draw(1);react({k:"ruin",a:470,b:1250,c:470,d:1250,m:1,l:1});draw(1)');
   assert.equal(E('quake>S.t'),!touch,'Keep same-world motion preference');
  };
  const fresh=()=>{
   const pack=E('pack()');
   E('transforms=[];paintFog();draw(1)');
   assert.equal(E('quake'),0,'No old shake in a new world');
   assert(E('transforms[1][4]===(vw/2-cx*z)*dpr&&transforms[1][5]===(vh/2-cy*z)*dpr'),'First transform is already steady');
   assert.equal(E('pack()'),pack);
  };
  impact();E('newGame(0,1,0,1,true);look(230,1000);var mapOneFixture=pack()');fresh();
  for(const snap of ['mapTwoFixture','mapOneFixture','mapOneFixture']){
   impact();assert(E('unpack('+snap+')'));fresh();
  }
  console.log('New game and both restored worlds: first-frame shake reset, reduced motion='+touch+' PASS');
 }
})().catch(e=>{console.error(e);process.exit(1)});
