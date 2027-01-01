const fs=require('fs'),h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
new Function(e+`
const ck=(v,m)=>{if(!v)throw Error(m)};ck(SCEN.wave.first.join()==='210,150,140','Wrong difficulties');newGame(0,1,0,2,true);ck(S.sc.next===150,'Normal initial timer');for(let i=0;i<200;i++)tick(.1);ck(!S.sc.wave&&S.sc.next>150,'King-home delay changed');S.sc.dahirMet=S.sc.dahirSafe=1;let due=S.sc.next;S.t=due-1;host();ck(!S.sc.wave,'Wave early');S.t=due;host();ck(S.sc.wave===1&&S.sc.next===due+SCEN.wave.gap[1],'Wave did not arrive at scheduled time');newGame(0,1,0,2,true);S.sc.next=170;ck(unpack(pack())&&S.sc.next===170,'Old saved schedule changed');console.log('Normal first wave 150s; king gate and old schedule preserved');
`)();
