const fs=require('fs'),assert=require('node:assert/strict'),h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0],tap=h.slice(h.indexOf('function orderGoal(o)'),h.indexOf('let pts=new Map(),drag=null'));
assert(h.includes('BHARAT_STRONGHOLD_ADVANCE_V1'));
new Function(e+`{
`+tap+`
const ck=(v,m)=>{if(!v)throw Error(m)};
let sel=[],mode=null,boxMode=false,target=null,msg='';
const units=()=>sel.map(i=>byId.get(i)).filter(o=>o&&!o.q&&o.s===0),one=()=>sel.length===1?byId.get(sel[0]):null,choose=ids=>{sel=ids},hitTest=()=>target,toWorld=(a,b)=>[a,b],objectiveTarget=()=>null,toast=s=>{msg=s},look=()=>{},ui=()=>{},onscreen=()=>true;
newGame(0,1,0,2,true);let p=S.u.find(u=>!u.s&&u.k==='para'),s=S.u.find(u=>!u.s&&u.k==='scout');sel=[p.i,s.i];const first=sel.join();
for(const b of cities(1)){target=b;ck(S.u.some(u=>u.s===1&&u.hp>0&&gap(u,b)<220),'Expected guards');tap(b.x,b.y,false,false);ck(sel.join()===first&&[p,s].every(u=>u.o?.a==='go'&&u.o.atk)&&msg.startsWith('Advancing on'),'Guarded stronghold tap must attack-move');b.hp=b.mx*.05;tap(b.x,b.y,false,false);ck(p.o?.a==='hit'&&p.o.id===b.i,'Nearly collapsed stronghold must take direct order');b.hp=0;tap(b.x,b.y,false,false);ck(p.o?.a==='go'&&p.o.atk,'Collapsed stronghold must allow occupation');}
newGame(0,1,0,2,true);p=S.u.find(u=>!u.s&&u.k==='para');target=cities(1)[0];S.u=S.u.filter(u=>u.s!==1||gap(u,target)>=220);rehash();sel=[p.i];tap(target.x,target.y,false,false);ck(p.o?.a==='hit'&&p.o.id===target.i,'Unguarded stronghold direct order changed');console.log('Guarded both strongholds attack-move; unguarded/near collapse direct attack and occupation preserved');
}`)();
