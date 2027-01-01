const fs=require('fs'),vm=require('vm');let h=fs.readFileSync('bharat/index.html','utf8'),i=h.indexOf('<script id=engine>'),c=h.slice(i+18,h.indexOf('</script>',i))
const ctx={console,toast(){}};vm.createContext(ctx)
new vm.Script(c+`
newGame(0,1);let P=()=>S.u.filter(u=>u.k==='para'),f=byId.get(S.sc.fort),CC=cities(0)[0],a=null,b=null,t0=0
let d0=field(0,f.x,f.y+45)?.[cell(CC.x,CC.y-60)];console.log('path cost to fort',d0,'advice',advice_())
function advice_(){let g=goal();return g&&[g.t,g.at()?.k]}
send(P(),f.x+10,f.y+55);let back=0
for(let n=0;n<4200&&S.won==null;n++){tick(.1);if(!a&&P().some(u=>gap(u,f)<75)){a=S.t;}if(a&&!back&&S.sc.met){back=1;send(P(),CC.x,CC.y+70)}if(S.sc.safe&&!b){b=S.t;break}}
console.log('reached',a,'home',b,'paras left',P().length,'ladies',S.u.filter(u=>VIPS.includes(u.k)).map(u=>[u.k,u.x|0,u.y|0,u.hp]),'goal now',advice_())
let t=S.t;for(let n=0;n<1000&&S.won==null;n++)tick(.1);console.log('spearmen later',S.u.filter(u=>u.k==='sspear').length,'time',S.t|0,S.won,'oil',N(0).res.oil|0)
// duels: each side alone in the open, what is left and when it ends
function duel(A,B,far=90){newGame(0,1);S.u=[];byId=new Map(S.b.map(b=>[b.i,b]));S.calm=1;S.sc=null;let put=(s,L,x)=>L.forEach(([k,n])=>{for(let i=0;i<n;i++){let u=muster(s,k,x,700,i);give(u,{a:'go',x:600,y:720,gx:600,gy:720,atk:true})}});put(0,A,600-far);put(1,B,600+far);let t=S.t;while(S.t-t<150&&S.u.some(u=>u.s===0)&&S.u.some(u=>u.s===1))tick(.1);let m=s=>S.u.filter(u=>u.s===s).map(u=>u.k+':'+(u.hp|0)).join(' ')||'none';console.log(A.join('+'),'v',B.join('+'),'->',(S.t-t)|0,'s | ours',m(0),'| theirs',m(1).slice(0,90))}
duel([['para',1]],[['uspear',4]]);duel([['para',2]],[['uspear',6],['ubow',4]]);duel([['para',1]],[['uhorse',4]]);duel([['troops',1]],[['uspear',2]]);duel([['heavy',1]],[['uspear',12]]);duel([['heavy',1]],[['ubow',10]]);duel([['heavy',1]],[['usiege',3]]);duel([['sspear',3]],[['uspear',3]]);duel([['sspear',3]],[['uhorse',3]]);duel([['eleph',1]],[['uspear',5]]);duel([['dahir',1],['sspear',3]],[['uspear',5]])
`).runInContext(ctx)
