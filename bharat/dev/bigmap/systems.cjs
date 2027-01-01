// Checks the other systems on a large map: city spots, work sites, harbours, rigs, marches, fog, satellites, saves.
// node systems.cjs <page.html>
const fs=require('fs'),vm=require('vm');let h=fs.readFileSync(process.argv[2],'utf8'),i=h.indexOf('<script id=engine>'),c=h.slice(i+18,h.indexOf('</script>',i))
let s0=5;const M=Object.create(Math);for(const k of Object.getOwnPropertyNames(Math))M[k]=Math[k];M.random=()=>{s0=(s0+0x6D2B79F5)|0;let t=Math.imul(s0^s0>>>15,1|s0);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}
const ctx={Math:M,console,toast(){},now:()=>Number(process.hrtime.bigint())/1e6};vm.createContext(ctx)
new vm.Script(c+`
;(()=>{let say=(...a)=>console.log(...a)
 // 1. Every city spot, in the real rules
 let fail={city:[],camp:[],mine:[],coal:[],farm:[],barracks:[]},oil=0,docks=[],seaOk=0
 for(let [x,y,name] of SITES){newGame(0,1);S.b=S.b.filter(()=>0);S.belts=[];S.u=[];byId.clear();clearHomes();block();territory()
  let p=place(0,'city',x,y)?null:[x,y];if(!p){fail.city.push(name+': '+place(0,'city',x,y));p=suggest(0,'city',x,y,90);if(!p)continue}
  let b=erect(0,'city',p[0],p[1],1);territory();N(0).r.age=2
  for(let k of ['farm','farm','farm','farm','farm','barracks','camp','mine','coal','store','library','univ','power','fort']){let q=suggest(0,k,x,y,330);if(!q)(fail[k]??=[]).push(name);else if(k!=='coal'&&k!=='mine')erect(0,k,q[0],q[1],1)}
  if(OILS.some(([a,c])=>!place(0,'well',a,c)&&ownerAt(a,c)===0))oil++
  let d=suggest(0,'dock',x,y,300);if(d){docks.push(name);let e=erect(0,'dock',d[0],d[1],1),g=suggest(0,'deep',d[0],d[1],250),l=suggest(0,'lift',d[0],d[1],300);if(g&&l)seaOk++}}
 say('city spots',SITES.length,'| not placed or missing something:',JSON.stringify(fail),'| with oil inside the first border:',oil);say('spots that can reach the sea:',docks.length,docks.join(', '),'| with room for a sea data centre and elevator:',seaOk)
 // 2. Marches: does a squad get there, and how long does it take
 newGame(0,1);S.calm=1;let go_=(a,b)=>{let A=SITES.find(q=>q[2]===a),B_=SITES.find(q=>q[2]===b);for(let u of S.u)byId.delete(u.i);S.u=[];let L=[0,1,2,3,4,5].map(i=>{let [x,y]=snap(0,A[0]+i*12-30,A[1]+44);return spawn(0,'troops',x,y)});rehash();send(L,B_[0],B_[1]+44,'move');let t0=S.t,T=[];while(T.length<4000&&L.some(u=>u.o)){for(let q of S.u)if(!L.includes(q))q.hp=0;for(let u of L)u.hp=99;S.sc=null;S.won=null;let w=now();tick(.1);T.push(now()-w)}T.sort((p,q)=>p-q)
  say('march',a,'to',b,(S.t-t0).toFixed(0)+'s, arrived',L.filter(u=>dist(u.x,u.y,B_[0],B_[1]+44)<90).length+'/6','stragglers',JSON.stringify(L.filter(u=>dist(u.x,u.y,B_[0],B_[1]+44)>=90).map(u=>[u.x|0,u.y|0,u.o&&[u.o.x|0,u.o.y|0]])),'slowest tick',T[T.length-1].toFixed(1)+'ms')}
 for(let [a,b] of [['Nerun','Tiz'],['Nerun','Kabul'],['Nerun','Pataliputra'],['Nerun','Madurai'],['Kabul','Thaton'],['Nerun','Rasa']])go_(a,b)
 // 3. Many far orders at once
 newGame(0,1);S.calm=1;let w0=[];for(let i=0;i<60;i++){let [x,y]=snap(0,STARTS[0][0]+i%10*9-40,STARTS[0][1]+50+D(i/10)*9),u=spawn(0,'troops',x,y),q=SITES[i%SITES.length];let [a,b]=snap(0,q[0],q[1]);give(u,{a:'go',x:a,y:b})}
 for(let i=0;i<100;i++){S.sc=null;S.won=null;let w=now();tick(.1);w0.push(now()-w)}say('60 soldiers sent to 43 cities at once: slowest tick',Math.max(...w0).toFixed(1)+'ms, still waiting after 10 s:',S.u.filter(u=>u.s===0&&u.k==='troops'&&u.o&&u.still>9).length)
 // 4. Explorers, fog, satellites, saves
 for(let u of S.u)if(u.s===0&&armed(u.k)){u.o=null;u.explore=1}let e0=[],s1=seen.reduce((a,b)=>a+b,0);for(let i=0;i<600;i++){S.won=null;let w=now();tick(.1);e0.push(now()-w)}say('a minute of exploring: seen cells',s1,'to',seen.reduce((a,b)=>a+b,0),'of',seen.length,'slowest tick',Math.max(...e0).toFixed(1)+'ms')
 let f0=now();for(let i=0;i<50;i++)fog();say('fog',((now()-f0)/50).toFixed(2)+'ms');f0=now();for(let i=0;i<50;i++)territory();say('borders',((now()-f0)/50).toFixed(2)+'ms')
 let c0=cities(0)[0],n=N(0);n.r.age=2;for(let k of ['dish','pad','orbit']){let p=suggest(0,k,c0.x,c0.y,420);if(p){let b=erect(0,k,p[0],p[1],1);b.pw=1}}n.sat=3;n.orb=0;block();fog();say('satellites: watch state',watch(0),'| cells in view',vis.reduce((a,b)=>a+b,0),'of',vis.length)
 let txt=pack();let w=now(),ok=unpack(txt);say('save',(txt.length/1024).toFixed(0)+'KB loads:',ok,(now()-w).toFixed(0)+'ms same again:',pack()===txt)
})()`).runInContext(ctx)
