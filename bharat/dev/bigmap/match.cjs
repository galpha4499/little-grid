// Plays a computer match and prints a fingerprint of the whole game every two minutes, with the time each tick took.
// node match.cjs <page.html> <seed> <0|1|2> <seconds> [demo 0|1]
const fs=require('fs'),vm=require('vm'),crypto=require('crypto');const [,,file,seed,diff,maxT,demo='1']=process.argv
let h=fs.readFileSync(file,'utf8'),i=h.indexOf('<script id=engine>'),c=h.slice(i+18,h.indexOf('</script>',i))
let s0=+seed*7919+13;const M=Object.create(Math);for(const k of Object.getOwnPropertyNames(Math))M[k]=Math[k];M.random=()=>{s0=(s0+0x6D2B79F5)|0;let t=Math.imul(s0^s0>>>15,1|s0);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}
const ctx={Math:M,console,toast(){},now:()=>Number(process.hrtime.bigint())/1e6,sha:t=>crypto.createHash('sha1').update(t).digest('hex').slice(0,10)};vm.createContext(ctx)
new vm.Script(c+`
;globalThis.run=function(diff,maxT,demo){let a=now();newGame(0,diff,demo);let start=now()-a,T=[],P=[],bad=0,most=0
 while(S.won==null&&S.t<maxT){let a=now();tick(.1);T.push(now()-a);most=Math.max(most,S.u.length)
  if(T.length%1200===0){P.push(sha(pack()));for(let u of S.u)if(!(u.x>=0&&u.x<=W&&u.y>=0&&u.y<=H&&u.hp===u.hp))bad++}}
 let q=[...T].sort((a,b)=>a-b),txt=pack(),ok=unpack(txt);return {won:S.won,min:+(S.t/60).toFixed(1),start:+start.toFixed(0),avg:+(T.reduce((a,b)=>a+b,0)/T.length).toFixed(2),p99:+q[(q.length*.99)|0].toFixed(1),p999:+q[(q.length*.999)|0].toFixed(1),top:+q[q.length-1].toFixed(0),units:most,cities:[cities(0).length,cities(1).length],bld:S.b.length,bad,saveKB:txt.length>>10,loads:ok,end:sha(txt),prints:sha(P.join())}}`).runInContext(ctx)
console.log(JSON.stringify({file:file.split('/').pop(),seed:+seed,...ctx.run(+diff,+maxT,+demo)}))
