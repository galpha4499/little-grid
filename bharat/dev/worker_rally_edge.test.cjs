const path=require('node:path'),assert=require('node:assert/strict'),page=require('./page_stub.cjs');
(async()=>{
 for (const [w,h] of [[390,844],[844,390],[1366,768]]){
  const p=page(path.resolve(__dirname,'../..'),{w,h,touch:w<1000});await p.settle();
  for(const map of [1,2]){
   p.E(`
   newGame(0,1,0,${map},true);started=true;paused=false;sel=[];mode=null;boxMode=false;dlg.open=false;layout();
   while(S.dialogue?.length)dismissStory();S.tut=null;N(0).autoLv=0;
   globalThis.rallyCity=${map}===1?arrivalVillages()[0]:royalHome();
   globalThis.rallyClick=(a,b)=>{
    z=1.4;look(a,b);let q={clientX:(a-cx)*z+vw/2,clientY:(b-cy)*z+vh/2,pointerType:vw<1000?'touch':'mouse',button:0,pointerId:1,isPrimary:true};
    if(q.clientX<0||q.clientX>vw||q.clientY<0||q.clientY>vh)throw Error('Offscreen target '+JSON.stringify(q));
    cv.onpointerdown({...q,type:'pointerdown'});cv.onpointerup({...q,type:'pointerup'})
   };
   globalThis.sites=[];
   for(let y=750;y<=840;y+=5)if(at(528,y)===0&&at(580,y)===1&&step(0,cell(528,y)))sites.push(['bridge',528,y]);
   if(!sites.length)throw Error('Bridge dry tiles not found');
   globalThis.r=region();
   for(let j=0;j<r[2]-r[0]-30;j+=10){
    let x=r[0]+j+15;
    if(at(x,r[1]+12)===0&&step(0,cell(x,r[1]+12))){sites.push(['inner-north',x,r[1]+12]);break}
   }
   sites.push(['outside-north',(r[2]+r[0])/2,r[1]-12], ['outside-south',(r[2]+r[0])/2,r[3]+12]);
   for(let y=r[1]+20;y<r[3]-20;y+=10){
    if(at(r[2]-12,y)===0&&step(0,cell(r[2]-12,y))){sites.push(['inner-east',r[2]-12,y]);break}
   }
   globalThis.examples=[sites[0],...sites.filter(s=>s[0]!=='bridge'),sites.find(s=>s[0]==='bridge'&&s[2]>sites[0][2])];
   choose([rallyCity.i]);
   `);
   for(let i=0;i<p.E('examples.length');i++){
    p.E("act('rally:'+rallyCity.i);$('#toast').textContent='';");
    p.st.now+=500;
    let prior=p.E('JSON.stringify(rallyCity.rally)||null');
    let [kind,x,y]=p.E(`examples[${i}]`);
    p.E(`rallyClick(...examples[${i}].slice(1))`);
    if(kind.startsWith('outside')){
     assert.equal(p.E('JSON.stringify(rallyCity.rally)'),prior,kind+' overwritten');
     assert(p.E("mode?.m==='rally'&&mode.b===rallyCity.i"),kind+' edit mode');
     assert.match(p.E("$('#toast').textContent"),/inside the map/,kind+' feedback');
    }else{
     assert(p.E('mode===null'));
     assert(p.E(`Math.hypot(rallyCity.rally.x-${x},rallyCity.rally.y-${y})<.01`),kind+' coordinate');
     assert(p.E('inRegion(rallyCity.rally.x,rallyCity.rally.y)&&at(rallyCity.rally.x,rallyCity.rally.y)===0'));
     assert.match(p.E("$('#toast').textContent"),/will gather here/);
    }
   }
   console.log(w+'×'+h+' Map'+map+' valid bridge/interior accepted, visible top/bottom outside taps explained and previous rally retained; next bridge accepted');
  }
 }
})().catch(e=>{console.error(e);process.exitCode=1});
