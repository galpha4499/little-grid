// ================================================================ THE SCENARIO
// Sindh, 711. Everything that makes this copy differ from the main game is here or asks SCEN, so that later
// stages and chapters are mostly data: the sides, who starts where, the waves, the chapters and every spoken line.
Object.assign(U,{
 para:['Special forces','barracks',{food:70,metal:30},14,100,19,.75,98,30,'inf',[0,0],'Fast and quiet. Fires on the run, outranges every bow, and settles behind cover by itself.'],
 sspear:['Sindhi spearmen','barracks',{food:30},5,74,7,1.2,15,19,'foot',[0,0],'Dahir’s men. Quick to raise. Strong against horsemen.'],
 sbow:['Sindhi archers','barracks',{food:25,timber:12},6,52,5,1.5,54,19,'bow',[0,0],'Tall bamboo bows. Keep them behind the spears.'],
 eleph:['War elephant','barracks',{food:110,wealth:40},16,560,30,2.2,24,18,'eleph',[0,0],'Breaks a line. Badly hurt, it panics and tramples whoever is near.'],
 dahir:['Raja Dahir','none',{},0,840,30,2,28,19,'eleph',[0,0],'King of Sindh. His men strike harder near him. If he falls, Sindh falls.'],
 surya:['Surya Devi','none',{},0,120,0,1,0,23,'vip',[0,0],'Dahir’s daughter. Bring her home.'],
 parimal:['Parimal Devi','none',{},0,120,0,1,0,23,'vip',[0,0],'Dahir’s daughter. Bring her home.'],
 uspear:['Spearmen in mail','none',{},0,92,8,1.2,15,17,'foot',[0,0],'The main line. Mail does not stop a rifle.'],
 ubow:['Archers','none',{},0,54,4,1.5,54,18,'bow',[0,0],'Massed arrows. They wear soldiers down and do nothing to armour.'],
 uhorse:['Horsemen','none',{},0,98,10,1.3,17,42,'horse',[0,0],'Fast. They ride down soldiers caught in the open.'],
 ucamel:['Camel riders','none',{},0,104,8,1.2,17,35,'horse',[0,0],'Raiders. They go for workers and farms.'],
 usiege:['Catapult','none',{},0,130,46,7.5,150,10,'siege',[0,0],'Outranges most buildings. Slow, and helpless up close.'],
 qasim:['Muhammad ibn al-Qasim','none',{},0,460,15,1.2,18,30,'horse',[0,0],'The Umayyad commander. His men hold firm near him.']})
const SINDH=['sspear','sbow','eleph'],VIPS=['surya','parimal'],ANCIENT=new Set(['sspear','sbow','eleph','dahir','surya','parimal','uspear','ubow','uhorse','ucamel','usiege','qasim'])
// Modern weapons against men in mail, and old weapons against modern ones. Mail and shields stop no rifle; no arrow marks a tank,
// but a crowd with spears and fire can overrun one that is left alone.
{const add=(a,o)=>Object.assign(VS[a]??={},o)
 add('inf',{foot:3,bow:3.2,horse:2.6,eleph:1.2,siege:1.2});add('at',{foot:.8,bow:.8,horse:.7,eleph:2.2,siege:2.4});add('light',{foot:2.4,bow:2.6,horse:2,eleph:1,siege:1.4})
 add('armour',{foot:3,bow:3,horse:2.4,eleph:2.6,siege:3});add('arty',{foot:3,bow:3,horse:1.6,eleph:2,siege:3});add('aa',{foot:.5,bow:.5,horse:.5,eleph:.5,siege:.6})
 add('heli',{foot:3,bow:3,horse:3,eleph:2.6,siege:2.8});add('ship',{foot:2.4,bow:2.4,horse:1.8,eleph:2,siege:2.6});add('air',{foot:1.6,bow:1.6,horse:1.3,eleph:1.6,siege:2})
 const none={heli:0,air:0,sub:0,vip:0}
 add('foot',{inf:1,at:1,civ:1.4,light:.3,armour:.06,arty:1.3,aa:.25,ship:.03,bld:.35,foot:1,bow:1.6,horse:1.5,eleph:1.1,siege:2,sup:1,gen:1,zed:1,...none})
 add('bow',{inf:.7,at:.7,civ:1.4,light:.06,armour:0,arty:.7,aa:.05,ship:0,bld:.07,foot:.9,bow:1.2,horse:1.1,eleph:.5,siege:.3,sup:.5,gen:1,zed:1,...none})
 add('horse',{inf:1.3,at:1.5,civ:1.8,light:.2,armour:.03,arty:2,aa:.3,ship:0,bld:.2,foot:.9,bow:2.2,horse:1,eleph:.35,siege:2.2,sup:1.4,gen:1,zed:1,...none})
 add('eleph',{inf:1.6,at:1.6,civ:1,light:.8,armour:.06,arty:1.6,aa:.8,ship:0,bld:1.6,foot:2,bow:2.2,horse:1.4,eleph:1,siege:2.5,sup:1,gen:1,zed:1.5,...none})
 add('siege',{inf:.8,at:.8,civ:.8,light:1,armour:.03,arty:1,aa:1,ship:.4,bld:3,foot:.9,bow:.9,horse:.3,eleph:.7,sup:1,gen:.5,zed:.8,...none})
 add('vip',{});for(let k of ['inf','at','light','armour','arty','aa','heli','ship','air','zed','sub'])VS[k].vip=0}
// Numbers. By difficulty where there are three.
const SCEN={name:'Akhand Bharat · Sindh, 711',side:['The Expedition','The Umayyad army'],town:['New Dawn','Nerun','Sehwan','Brahmanabad','Aror','Multan','Alor','Rawar'],camp:'The Umayyad camp',
 stock:{food:600,timber:600,metal:600,wealth:500,know:200,oil:160},
 start:{para:4,troops:2,heavy:2,gun:1,heli:1,dahir:1,eleph:3,sspear:5,sbow:4},
 guard:{uspear:36,ubow:22,uhorse:14,ucamel:4,usiege:4,qasim:1},guardMost:80,campHp:5200,
 // Oil burnt each second by a vehicle that is moving or firing. With none left it crawls and fires slowly.
 fuel:{armour:.3,arty:.2,aa:.2,light:.15,heli:.7},
 mix:[['uspear',.42],['ubow',.25],['uhorse',.2],['ucamel',.13]],
 wave:{first:[210,170,140],gap:[150,120,100],size:[10,14,20],grow:[2,3,4.5],most:[36,52,70],cap:170},
 column:{at:45,uspear:5,ubow:3,uhorse:2},regrow:9,
 panic:{below:.42,time:8,hurt:22},rally:80,follow:75,home:170}
// Every spoken line in one place, so that voices could be added later.
const LINES={
 open:'You had all had enough. Special forces and engineers on one base, tired of watching politics spend good people on nothing. When the machines finally learned to bend time, you took the base in one night and hardly a shot was fired. The gate goes one way. On the far side it is the year 711, and an Umayyad army is landing on the coast of Sindh.\n\nNobody is coming to fetch you. Build a camp. Find Raja Dahir. This time Sindh does not fall.',
 column:'A column has left the Umayyad camp. It is heading for the old fort, where Dahir’s daughters are',
 found:'Surya Devi: “You took your time. We can walk, and we can fight. Lead on”',
 safe:'Surya Devi and Parimal Devi are home. Word spreads, and Sindh rallies to them',
 rally:'Spearmen have come in to join Dahir’s daughters',
 wave:n=>'An Umayyad force of '+n+' is marching on you',
 raid:'Camel riders are after your workers',
 qasim:'Muhammad ibn al-Qasim has fallen. His army wavers',
 dahir:'Raja Dahir has fallen',
 panic:'An elephant has panicked',
 dry:'You are out of oil. Tanks and helicopters crawl until you pump more'}
// A chapter: its goal, where a tap on the goal leads, when it is done, when it is lost, and what follows. The demo has one.
// Add chapters here in order. Units, towns and stocks carry over by themselves, because the game simply goes on.
const CHAPTERS=[
 {id:'demo',title:'The demo',start(){},goals:[
  {t:'Bring Dahir’s daughters home from the old fort',at:()=>VIPS.map(k=>S.u.find(u=>u.k===k)).find(Boolean),done:()=>S.sc.safe},
  {t:'Break the Umayyad camp in the north',at:()=>cities(1)[0],done:()=>!cities(1).length}],
  lost:()=>S.sc.dahir&&!S.u.some(u=>u.k==='dahir')&&'dahir'}]
const chapter=()=>CHAPTERS[S.sc?.ch||0],goal=()=>S.sc&&chapter()?.goals.find(g=>!g.done())
// Cover: open ground with a wall, a building, trees or rock beside it.
function covered(x,y){let c=cell(x,y);for(let d of [1,-1,GW,-GW,GW+1,GW-1,-GW-1,-GW+1]){let q=c+d;if(q>=0&&q<ground.length&&(ground[q]>1||bl[q]||wl[q]))return true}return false}
function cover(x,y){
 if(covered(x,y))return [x,y];let best=null,d=1e9
 for(let b=-3;b<=3;b++)for(let a=-3;a<=3;a++){let u=x+a*C,v=y+b*C,e=Math.hypot(a,b);if(e>=d||e>3.2||u<5||v<5||u>W-5||v>H-5||step(0,cell(u,v))!==1||!covered(u,v))continue;d=e;best=[u,v]}
 return best||[x,y]
}
// A frightened elephant runs from whatever hurt it and tramples both sides.
function stampede(u,dt){
 u.panic-=dt;u.cd-=dt;u.mv=0;u.tg=0;u.o=null;let [x,y]=snap(domain(u),clamp(u.x+Math.sin(u.pa)*70,20,W-20),clamp(u.y-Math.cos(u.pa)*50,20,H-20));if(go(u,x,y,dt*1.7))u.pa+=1.3
 if((u.tr=(u.tr||0)-dt)<=0){u.tr=.4;around(u.x,u.y,20,v=>{if(v!==u&&!flies(v.k)&&!naval(v.k)&&cls(v.k)!=='vip'&&cls(v.k)!=='eleph')hurt(v,SCEN.panic.hurt*.4*(cls(v.k)==='armour'?.05:1),null,1-v.s)})}
}
function muster(s,k,x,y,i=0){let [a,b]=snap(0,clamp(x+(i%6-2.5)*18,12,W-12),clamp(y+D(i/6)*17,20,H-12));return spawn(s,k,a,b)}
// An open place for the old fort, out of everybody's land.
function oldFort(){
 for(let r=0;r<420;r+=20)for(let i=0;i<16;i++){let x=700+Math.cos(i*TAU/16)*r,y=850+Math.sin(i*TAU/16)*r/YK,ok=x>90&&x<1000&&y>520&&y<1090;if(ok)for(let b=-34;b<=44&&ok;b+=10)for(let a=-40;a<=40;a+=10){let c=cell(x+a,y+b);if(ground[c]||bl[c]){ok=false;break}}if(ok&&field(0,470,1290)?.[cell(x,y+40)]<OUT)return [x,y]}
 return [640,900]
}
function setScene(){
 let diff=S.diff??1,c=cities(0)[0],q=cities(1)[0];S.sc={ch:0,wave:0,next:SCEN.wave.first[diff],grow:0,col:0,safe:0,rally:0,dahir:1,down:0}
 Object.assign(N(0).res,SCEN.stock);let n=N(0);n.r.age=1;n.lv.mil=n.lv.civ=4
 for(let [k,x,y] of [['barracks',560,1390],['coal',330,1400],['power',390,1230],['airbase',640,1330]]){let p=suggest(0,k,x,y,420);if(p){let b=erect(0,k,p[0],p[1],1);if(k==='coal')for(let i=0;i<2;i++)give(spawn(0,'citizen',p[0]+i*9,p[1]+18),{a:'work',id:b.i})}}
 // The landing camp: a wall across the north with a gate in it.
 holdBlock=1;for(let i=-9;i<=9;i++){let x=c.x+i*12,y=c.y-168,k=i?'wall':'gate';if(i===1||i===-1)continue;if(!place(0,k,x,y))erect(0,k,x,y,1)}holdBlock=0;block()
 let i=0;for(let k of ['eleph','dahir','sspear','sbow','para','troops','heavy','gun','heli'])for(let j=SCEN.start[k];j-->0;i++)muster(0,k,c.x+20,c.y-120,i)
 let [fx_,fy]=oldFort(),f=erect(0,'fort',fx_,fy,1);f.old=1;S.sc.fort=f.i
 for(let [j,k] of VIPS.entries())muster(0,k,fx_+14+j*8,fy+40)
 muster(0,'sspear',fx_-20,fy+40);muster(0,'sbow',fx_-34,fy+44)
 q.mx=q.hp=SCEN.campHp;i=0;for(let k in SCEN.guard)for(let j=SCEN.guard[k];j-->0;i++){let u=muster(1,k,q.x,q.y+70,i);u.guard=1}
}
// The Umayyad side has no industry. Its camp sends columns, and replaces its guard.
function march(L,t){for(let u of L)give(u,{a:'go',x:t.x+(u.i%7-3)*9,y:t.y+40+(u.i%3)*9,gx:t.x,gy:t.y+46,atk:true});for(let u of L){let [x,y]=snap(4,u.o.x,u.o.y);u.o.x=x;u.o.y=y;[u.o.gx,u.o.gy]=snap(4,u.o.gx,u.o.gy);u.goal=t.i}}
function host(){
 let c=cities(1)[0],X=S.sc,d=S.diff??1,V=SCEN.wave;if(!X||!c||c.hp<=0&&c.grab>0)return
 let mineU=S.u.filter(u=>u.s===1),room_=V.cap-mineU.length
 if(!X.col&&S.t>=SCEN.column.at){X.col=1;let f=byId.get(X.fort),L=[],i=0;for(let k of ['uspear','ubow','uhorse'])for(let j=SCEN.column[k];j-->0;i++)L.push(muster(1,k,c.x,c.y+95,i));if(f&&f.s===0){march(L,f);say(0,LINES.column,f.x,f.y,'war')}}
 if(S.t>=X.next){
  X.next=S.t+V.gap[d];X.wave++;let w=X.wave,n=min(room_,V.most[d],Math.round(V.size[d]+V.grow[d]*w)),L=[],home_=nearest(cities(0),c.x,c.y)?.o
  if(n>2&&home_){let i=0;for(let [k,f] of SCEN.mix)for(let j=Math.round(n*f);j-->0;i++)L.push(muster(1,k,c.x,c.y+95,i));for(let j=min(5,D((w+1)/2));j-->0;i++)L.push(muster(1,'usiege',c.x,c.y+95,i))
   let raid=L.filter(u=>u.k==='ucamel'),farms=S.b.filter(b=>b.s===0&&['farm','camp','mine'].includes(b.k)),t=farms.length?farms[D(Math.random()*farms.length)]:home_
   march(L.filter(u=>u.k!=='ucamel'),home_);march(raid,t);say(0,LINES.wave(L.length),c.x,c.y+100,'war')}
 }
 // Anyone left standing about goes on to the nearest thing of yours.
 for(let u of mineU)if(!u.guard&&!u.o&&!u.tg&&u.still>3){let t=nearest(S.b.filter(b=>b.s===0&&!WALLS.includes(b.k)&&!(b.k==='city'&&b.hp<=0)),u.x,u.y)?.o||cities(0)[0];if(t)march([u],t)}
 if(S.sec%SCEN.regrow===0&&room_>0&&mineU.filter(u=>u.guard).length<SCEN.guardMost){let k=['uspear','ubow','uspear','uhorse'][D(Math.random()*4)],u=muster(1,k,c.x,c.y+75,S.sec%6);u.guard=1}
}
function burn(){
 let n=N(0),b=0;for(let u of S.u)if(u.s===0&&(u.mv||u.show>0))b+=SCEN.fuel[cls(u.k)]||0
 n.res.oil=max(0,n.res.oil-b);let dry=n.res.oil<=0?1:0;if(dry&&!n.dry)say(0,LINES.dry,0,0,'war');n.dry=dry
}
const thirsty=u=>u.s===0&&N(0).dry&&SCEN.fuel[cls(u.k)]>0
function story(){
 burn()
 let X=S.sc;if(!X||S.won!=null)return;let c=cities(0)[0],ladies=S.u.filter(u=>VIPS.includes(u.k))
 if(!X.safe&&ladies.length){
  for(let u of ladies){let p=nearest(S.u.filter(v=>v.s===0&&v.k==='para'),u.x,u.y);if(p&&(X.met||p.d<SCEN.follow)){if(!X.met){X.met=1;say(0,LINES.found,u.x,u.y,'lab')}if(p.d>26)give(u,{a:'go',x:p.o.x+(u.k==='surya'?-9:9),y:p.o.y+8,atk:false})}}
  if(c&&ladies.every(u=>nearest(cities(0),u.x,u.y).d<SCEN.home)){X.safe=1;X.rally=S.t+20;say(0,LINES.safe,c.x,c.y,'lab')}
 }
 if(X.safe&&c&&S.t>=X.rally){X.rally=S.t+SCEN.rally;if(popOf(0)<popCap(N(0))&&!c.as){muster(0,'sspear',c.x+40,c.y+60);say(0,LINES.rally,c.x,c.y)}}
 if(!X.down&&!S.u.some(u=>u.k==='qasim')){X.down=1;say(0,LINES.qasim,0,0,'lab')}
 let L=chapter().lost?.();if(L){say(0,LINES[L]||'Lost',0,0,'war');return win(1,L)}
 let ch=chapter();if(ch.goals.every(g=>g.done())){if(CHAPTERS[X.ch+1]){X.ch++;chapter().start()}else win(0,'sindh')}
}
