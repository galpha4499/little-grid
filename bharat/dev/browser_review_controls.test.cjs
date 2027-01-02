const fs=require('fs'),assert=require('node:assert/strict'),h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0],tap=h.slice(h.indexOf('function orderGoal(o)'),h.indexOf('let pts=new Map(),drag=null')),army=h.match(/else if\(v==='army'\)\{[^\n]+/)[0].replace(/^else /,'');
for(const m of h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))new Function(m[1]);
new Function(e+`{
`+tap+`
const ck=(v,m)=>{if(!v)throw Error(m)};
let sel=[],mode=null,boxMode=false,target=null,objective=null,msg='',v='army';
const units=()=>sel.map(i=>byId.get(i)).filter(o=>o&&!o.q&&o.s===0),one=()=>sel.length===1?byId.get(sel[0]):null,choose=ids=>{sel=ids},hitTest=()=>target,toWorld=(a,b)=>[a,b],objectiveTarget=()=>objective,toast=s=>{msg=s},look=()=>{},ui=()=>{},onscreen=()=>true;
// Extracted actual control functions run against actual engine with deterministic pointer/selection stubs.
newGame(0,1,0,1);while(openingLocked())dismissStory();let p=S.u.find(u=>u.k==='para'),vill=arrivalVillages()[0];
sel=[p.i];target=objective=vill;tap(vill.x,vill.y,false,false);ck(sel[0]===p.i&&p.o?.a==='go'&&p.o.atk,'Village objective tap did not order selected soldiers');
target=arrivalVillages()[1];objective=vill;for(let u of S.u.filter(u=>u.s===1))u.x=0;p.o=null;tap(target.x,target.y,false,false);ck(sel[0]===p.i&&p.o?.a==='go','Inactive named second village tap did not order soldiers');
target=erect(0,'city',vill.x+60,vill.y+100,1);objective=null;tap(target.x,target.y,false,false);ck(sel[0]===target.i,'Unrelated village not normally selectable');
newGame(0,1,0,2,true);p=S.u.find(u=>u.k==='para');let king0=king(),home=royalHome(),fort=byId.get(S.sc.fort);
sel=[p.i];target=objective=king0;tap(king0.x,king0.y,false,false);ck(sel[0]===p.i&&p.o?.a==='go','King tap did not move escort');ck(!king0.o,'Escort tap gave king a new order');
sel=[p.i];target=home;objective=king0;p.o=null;tap(home.x,home.y,false,false);ck(sel[0]===p.i&&p.o?.a==='go','Expedition fort tap deselected escort while not marked');
S.sc.dahirMet=S.sc.dahirSafe=1;sel=[p.i];target=fort;objective=S.u.find(u=>u.k==='surya');p.o=null;tap(fort.x,fort.y,false,false);ck(sel[0]===p.i&&p.o?.a==='go','Old Royal Fort tap deselected escort while princess is marked');
sel=[];target=king0;tap(king0.x,king0.y,false,false);ck(sel[0]===king0.i,'Royal cannot be directly selected');
`+army+`
ck(!sel.includes(king0.i)&&sel.includes(p.i),'Army button selects Raja Dahir or excludes Paras');
testGame(1);ck(!royalUnit({k:'dahir'}),'Testing ground royals restricted');
console.log('Actual tap/controller: village, king, HQ, royal fort, unrelated targets, direct royal selection and Army pass');
}
`)();
assert(h.includes('BHARAT_ORDER_STORY_TARGETS_V2'));assert(h.includes("S.u.filter(u=>u.s===0&&!royalUnit(u)&&!carriedPara(u)&&u.x>a-4")&&h.includes("if(!(S.sc&&!S.test&&S.tut==null))choose([o.i])"));
assert(h.includes("['menu','renamen','help','report','gallery','start'].includes(k)&&S.won==null&&!S.sc?.complete&&!checkpointReview"));
assert(h.includes(".divinity #toast{bottom:calc(var(--b) + 82px)}"));
