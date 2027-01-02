// Real pointer/controller mode and campaign city rally. No simulated click on a
// nonexistent target, no artificial terrain or fabricated orders.
const path=require('node:path'),assert=require('node:assert/strict'),page=require('./page_stub.cjs');
(async()=>{
 for(const [w,h] of [[390,844],[844,390],[1366,768]]){
  const p=page(path.resolve(__dirname,'../..'),{w,h,touch:w<1000});await p.settle();
  for(const map of [1,2]){
   p.E(`
   newGame(0,1,0,${map},true);started=true;paused=false;sel=[];mode=null;boxMode=false;dlg.open=false;layout();
   while(S.dialogue?.length)dismissStory();S.tut=null;N(0).autoLv=0;
   globalThis.rallyCity=${map}===1?arrivalVillages()[0]:royalHome();
   globalThis.rallyWater=null;
   for(let y=765;y<835&&!rallyWater;y+=3)for(let x=590;x<720&&!rallyWater;x+=5)if(at(x,y)===1&&inRegion(x,y))rallyWater=[x,y];
   if(!rallyWater)throw Error('No river in map');
   globalThis.rallyDry=Array.from({length:6},(_,i)=>snap(0,rallyCity.x+40+i*10,rallyCity.y+45)).filter(([x,y])=>at(x,y)===0&&inRegion(x,y));
   if(rallyDry.length<2)throw Error('No dry rally');
   globalThis.rallyClick=(a,b)=>{
    z=1.4;look(a,b);let q={clientX:(a-cx)*z+vw/2,clientY:(b-cy)*z+vh/2,pointerType:vw<1000?'touch':'mouse',button:0,pointerId:1,isPrimary:true};
    cv.onpointerdown({...q,type:'pointerdown'});cv.onpointerup({...q,type:'pointerup'})
   };
   choose([rallyCity.i]);act('rally:'+rallyCity.i);
   `);
   assert(p.E("mode?.m==='rally'"));
   p.st.now+=500;p.E('rallyClick(...rallyDry[0])');
   assert(p.E('rallyCity.rally!=null&&mode===null'));
   const prior=p.E('JSON.stringify(rallyCity.rally)');
   p.E("act('rally:'+rallyCity.i)");p.st.now+=500;p.E('rallyClick(...rallyWater)');
   assert.equal(p.E('JSON.stringify(rallyCity.rally)'),prior,'Water rally overwrote prior land order');
   assert(p.E("mode?.m==='rally'&&mode.b===rallyCity.i"));
   assert(p.E("$('#toast').textContent.includes('land rally point')"));
   p.st.now+=500;p.E('rallyClick(...rallyDry[1])');
   assert(p.E('mode===null&&at(rallyCity.rally.x,rallyCity.rally.y)===0'));
   console.log(w+'×'+h+' Map'+map+' actual city rally action: rejected river preserves old rally and editing mode, legal land then accepted')
  }
 }
})().catch(e=>{console.error(e);process.exitCode=1});
