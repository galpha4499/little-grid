const fs=require('fs');const h=fs.readFileSync('bharat/index.html','utf8');const engine=h.split('<script id=engine>')[1].split('</script>')[0];new Function(engine+`
const check=(v,m)=>{if(!v)throw Error(m)};
for(let d=0;d<3;d++){newGame(0,d);const first=S.sc.next;S.tut=0;const before=S.u.filter(u=>u.s===1).length;for(let i=1;i<=60;i++){S.t=i;S.sec=i;host()}check(S.sc.col===0&&S.sc.wave===0&&S.u.filter(u=>u.s===1).length===before,'Tutorial dispatched enemies');check(S.sc.next===first+60&&S.sc.tutDelay===60,'Tutorial did not shift deadlines');check(unpack(pack()),'Tutorial save failed');S.tut=null;S.t=104;S.sec=104;host();check(S.sc.col===0,'Column dispatched too soon');S.t=105;S.sec=105;host();check(S.sc.col===1,'Column not dispatched at shifted deadline');S.t=first+59;S.sec=S.t;host();check(S.sc.wave===0,'Wave too soon');S.t=first+60;S.sec=S.t;host();check(S.sc.wave===1,'Wave not dispatched after tutorial')}
newGame();win(0,'singularity');check(S.won==null,'Singularity bypass');win(0,'overrun');check(S.won==null,'Plague bypass');
for(let k of ['surya','parimal','dahir']){newGame();S.u=S.u.filter(u=>u.k!==k);story();check(S.won===1&&S.how===(k==='dahir'?'dahir':'daughters'),'Missing VIP not a defeat: '+k)}
newGame();S.sc.safe=1;S.u=S.u.filter(u=>u.k!=='surya');story();check(S.won===1&&S.how==='daughters','Post-rescue VIP loss not a defeat');
newGame();let q=cities(1)[0];capture(q,0);story();check(S.won==null,'Camp capture bypassed rescue');
newGame();let lead=S.u.find(u=>u.k==='para'),sis=S.u.find(u=>u.k==='surya');lead.x=sis.x+10;lead.y=sis.y;story();check(S.sc.met,'Contact missing');let h=cities(0)[0];for(let u of S.u.filter(u=>VIPS.includes(u.k))){u.x=h.x;u.y=h.y}story();check(S.sc.safe===1,'Valid rescue failed');q=cities(1)[0];capture(q,0);story();check(S.won===0&&S.how==='sindh','Valid mission victory blocked');
newGame();delete S.sc.tutDelay;check(unpack(pack()),'Old campaign save incompatible');S.t=45;host();check(S.sc.col===1,'Old save first column failed');
testGame(1);win(0,'sindh');check(S.won==null,'Testing ground prematurely ended');console.log('All campaign guard regressions passed.');
`)();
