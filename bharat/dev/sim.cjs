const fs=require('fs'),vm=require('vm');const [,,seed,diff,maxT,idle]=process.argv
let h=fs.readFileSync('bharat/index.html','utf8'),i=h.indexOf('<script id=engine>'),c=h.slice(i+18,h.indexOf('</script>',i))
let s0=+seed*7919+13;const M=Object.create(Math);for(const k of Object.getOwnPropertyNames(Math))M[k]=Math[k];M.random=()=>{s0=(s0+0x6D2B79F5)|0;let t=Math.imul(s0^s0>>>15,1|s0);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}
const ctx={Math:M,console,toast(){},now:()=>Number(process.hrtime.bigint())/1e6};vm.createContext(ctx)
new vm.Script(c+`
;globalThis.run=function(diff,maxT,idle){newGame(0,diff,idle?0:1);let bad=0,log=[],T=[],cnt=s=>{let m={};for(let u of S.u)if(u.s===s)m[u.k]=(m[u.k]||0)+1;return JSON.stringify(m)};let seenN=new Set
 console.log('start',cnt(0),cnt(1),'fort',S.b.filter(b=>b.k==='fort').map(b=>[b.x|0,b.y|0]),S.b.filter(b=>!b.s).map(b=>b.k).join(','))
 while(S.won==null&&S.t<maxT&&cities(1).length){let a=now();tick(.1);T.push(now()-a);for(let u of S.u)if(!(u.hp===u.hp)||!(u.x===u.x)||!(u.y===u.y))bad++
  for(let q of news)if(!seenN.has(q)&&seenN.add(q)&&(q.kind==='war'||q.kind==='lab')&&log.length<60)log.push((S.t/60).toFixed(1)+' '+q.txt)
  if(S.sec%300===0&&run.l!==S.sec){run.l=S.sec;console.log((S.t/60)|0,'min',cnt(0),'|',cnt(1),'kills',N(0).kills,N(0).lost)}}
 T.sort((a,b)=>a-b);if(!1)0;return {won:S.won,how:S.how,min:+(S.t/60).toFixed(1),bad,sc:S.sc,avg:+(T.reduce((a,b)=>a+b,0)/T.length).toFixed(2),p99:+T[(T.length*.99)|0].toFixed(1),log,save:(()=>{let t=pack();return unpack(t)})()}}`).runInContext(ctx)
const r=ctx.run(+diff,+(maxT||2400),idle);console.log(r.log.slice(0,idle?40:14).join('\n'));delete r.log;console.log(JSON.stringify(r))
