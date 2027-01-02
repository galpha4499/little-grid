const page=require('./page_stub.cjs'),assert=require('node:assert/strict');
(async()=>{
 for(const [w,h,touch] of [[390,844,true],[1366,768,false]]){
  const p=page('.',{w,h,touch});await p.settle();
  for(const change of ['nearer','busy','lost','outside','passenger']){
   const result=p.E(`(()=>{
    newGame(0,1,0,2,true);started=true;paused=false;sel=[];mode=null;dlg.open=false;
    while(openingLocked())dismissStory();seen.fill(1);
    const h=S.u.find(u=>!u.s&&u.k==='heli'),P=S.u.filter(u=>!u.s&&u.k==='para');
    const other=spawn(0,'heli',h.x+300,h.y);
    P.forEach((u,i)=>{u.x=u.px=h.x+8+i*4;u.y=u.py=h.y+8+i;u.tg=0;u.post=null});
    choose([h.i]);act('rope-deploy');
    const ids=mode.ids.slice(),a=h.x+20,b=h.y-30;
    look(a,b);tap((a-cx)*z+vw/2,(b-cy)*z+vh/2);
    if(!dropGround(mode.x,mode.y)||!ropeModeState(mode).ready)throw Error('initial selection');
    other.px=other.x=P[1].x;other.py=other.y=P[1].y;
    const group=ids.map(i=>byId.get(i));
    if(ropePlan(group)?.h!==other||ropeDockIntent(group)?.h!==other)throw Error('Para-only planning changed');
    if(ropeDockIntent([h])?.h!==h)throw Error('picked helicopter lost to nearer one');
    switch('${change}'){
     case 'busy':h.fly={t:0,T:1};break;
     case 'lost':h.hp=0;break;
     case 'outside':h.x+=500;break;
     case 'passenger':group[0].x+=500;break;
    }
    ui(true);const ready=ropeModeState(mode).ready,before=pack();act('yes');
    return {ready,held:before===pack(),n:group.filter(u=>u.fly?.rope===h.i).length,alternate:!!other.rope,assigned:!!h.rope};
   })()`);
   const ok=change==='nearer';
   assert.equal(result.ready,ok);assert.equal(result.held,!ok);assert.equal(result.assigned,ok);
   assert.equal(result.alternate,false);assert.equal(result.n,ok?4:0);
  }
  console.log(w+'x'+h+': selected aircraft, nearest automatic pickup and four invalidation cases PASS');
 }
})().catch(e=>{console.error(e);process.exit(1)});
