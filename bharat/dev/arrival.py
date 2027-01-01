"""Two compact campaign maps, with explicit checkpoint progression. Run after demo handover."""
from pathlib import Path
import re
root=Path('bharat');html=root/'index.html';s=html.read_text()
if 'BHARAT_ARRIVAL_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a[:110],s.count(a))
        s=s.replace(a,b,1)
    rep('const cell=(x,y)=>','''// BHARAT_ARRIVAL_V1
const BASE_GROUND=ground.slice(),ARRIVAL_BOUNDS=[80,650,1100,1190],FULL_BOUNDS=[0,0,W,H]
const region=(stage=S?.sc?.map)=>stage===1?ARRIVAL_BOUNDS:FULL_BOUNDS
const inRegion=(x,y,r=region())=>x>=r[0]&&y>=r[1]&&x<r[2]&&y<r[3]
function setMapRegion(stage){const r=region(stage);ground.set(BASE_GROUND);for(let y=0;y<GH;y++)for(let x=0;x<GW;x++)if(!inRegion(x*C+5,y*C+5,r))ground[y*GW+x]=3;let n=0;for(let i=0;i<landCell.length;i++){let x=i%TW*TC+10,y=D(i/TW)*TC+10;landCell[i]=inRegion(x,y,r)&&at(x,y)!==1?1:0;n+=landCell[i]}landCell.total=n;fields.clear();view.border=true;view.roads=null}
const cell=(x,y)=>''')
    rep('const chapter=()=>CHAPTERS[S.sc?.ch||0],goal=', '''const arrivalVillages=()=>S.sc.villages.map(id=>byId.get(id))
const arrivalResourceReady=k=>built(0,k).some(b=>k==='barracks'||ships(b)&&workers(b)>0)
const arrivalResourcesReady=()=>['well','mine','barracks'].every(arrivalResourceReady)
const arrivalResourceAdvice=()=>{let k=['well','mine','barracks'].find(k=>!arrivalResourceReady(k));let b=k&&mine(0,k)[0];return b?'see:'+b.i:k?'b:'+k:null}
const ARRIVAL={id:'arrival',title:'Map 1 · Two villages',goals:[
 {t:'Discover and secure the first river village',at:()=>arrivalVillages()[0],done:()=>S.sc.secured[0]},
 {t:'Secure oil, metal and production',at:()=>arrivalVillages()[0],done:arrivalResourcesReady,action:arrivalResourceAdvice},
 {t:'Discover and secure the second village',at:()=>arrivalVillages()[1],done:()=>S.sc.secured[1]}],
 lost:()=>!S.b.some(b=>b.i===S.sc.hq&&b.s===0&&b.hp>0)?'base':arrivalVillages().some(v=>!v||v.s!==0||v.hp<=0)?'village':null}
const chapter=()=>S.sc?.map===1?ARRIVAL:CHAPTERS[S.sc?.ch||0],goal=''')
    rep('function setScene(){','''function arrivalScene(){
 const d=S.diff??1;S.sc={map:1,ch:0,wave:0,next:[40,35,30][d],secured:[0,0],found:[0,0],villages:[],worksStarted:0,complete:0}
 const n=N(0);Object.assign(n.res,SCEN.stock);n.r.age=1;n.lv.mil=n.lv.civ=4
 let h=erect(0,'city',230,1000,1);h.cap0=1;h.name='Expedition Fort';S.sc.hq=h.i;territory()
 for(let [j,cx,cy,name] of [[0,550,875,'River village'],[1,850,920,'East village']]){
  let v=erect(0,'city',cx,cy,1);v.name=name;S.sc.villages.push(v.i);territory()
  for(let [k,x,y] of [['farm',cx-15,cy+92],['farm',cx+45,cy+80],['farm',cx-30,cy+100],['store',cx-20,cy+55],['camp',cx+100,cy+105]]){
   let pos=suggest(0,k,x,y,150);if(!pos)continue
   let b=erect(0,k,...pos,1);b.traditional=1;if(k==='farm'||k==='camp'){let u=muster(0,'citizen',pos[0],pos[1]+23,2);u.villager=1;give(u,{a:'work',id:b.i})}
  }
  holdBlock=1;for(let i=0;i<6;i++){let x=cx+65,y=cy-10+i*12;if(i===2||i===3)continue;if(!place(0,'wall',x,y))erect(0,'wall',x,y,1)}if(!place(0,'gate',cx+65,cy+20))erect(0,'gate',cx+65,cy+20,1);holdBlock=0;block()
  for(let i=0;i<6;i++)growCity(v,1)
 }
 for(let i=0;i<3;i++)muster(0,'citizen',245,1060,i)
 let i=0;for(let k of ['para','para','para','para','scout','scout'])muster(0,k,230,1080,i++)
 block();rehash();territory();budget=60;rewire();wireUp(99);survey();fog();grid();for(let n of nations())economy(n)
}
function arrivalStartWorks(){
 const X=S.sc;if(X.worksStarted)return;X.worksStarted=1
 for(let [k,x,y] of [['well',560,1075],['mine',425,890],['barracks',500,1010]]){
  if(mine(0,k).length)continue
  let pos=suggest(0,k,x,y,200);if(!pos)continue
  let b=erect(0,k,...pos,0),crew=crewFor(0,b,1);if(crew.length)give(crew[0],{a:'build',id:b.i})
 }
}
function arrivalHost(){
 const X=S.sc,d=S.diff??1;if(X.complete||X.wave>=2)return
 if(S.tut!=null){X.next++;return}
 let j=X.wave
 if(j===1&&(!X.secured[0]||!arrivalResourcesReady()))return
 if(j===1&&!X.resourceTime){X.resourceTime=1;X.next=S.t+35
  let v=arrivalVillages()[0];muster(0,'heavy',v.x-20,v.y+75,1);muster(0,'heli',v.x+25,v.y+70,2);say(0,'The engineers have restored a battle tank and helicopter.',v.x,v.y,'lab')
 }
 let v=arrivalVillages()[j];if(!v||(!X.found[j]&&S.t<X.next))return
 let n=j?[14,17,20][d]:[10,12,14][d],L=[]
 for(let i=0;i<n;i++)L.push(muster(1,['uspear','ubow','uspear','uhorse'][i%4],j?930:740,j?1050:900,i))
 X.wave++;march(L,v);say(0,'Invading force approaching '+v.name,v.x,v.y,'war')
}
function arrivalStory(){
 const X=S.sc,V=arrivalVillages(),lost=ARRIVAL.lost();if(lost)return win(1,lost)
 for(let j=0;j<2;j++)if(!X.found[j]&&S.u.some(u=>u.s===0&&u.hp>0&&!ANCIENT.has(u.k)&&armed(u.k)&&u.k!=='citizen'&&gap(u,V[j])<150)){X.found[j]=1;say(0,'Discovered '+V[j].name,V[j].x,V[j].y,'lab')}
 if(X.wave>0&&!X.secured[X.wave-1]&&!S.u.some(u=>u.s===1&&u.hp>0)){
  let j=X.wave-1;X.secured[j]=1;X.found[j]=1;say(0,V[j].name+' secured',V[j].x,V[j].y,'lab');if(j===0)arrivalStartWorks()
 }
 if(!X.complete&&X.secured.every(Boolean)&&arrivalResourcesReady()){X.complete=1;view.stageReady=1;say(0,'Both villages secured. Raja Dahir awaits.',V[1].x,V[1].y,'lab')}
}
function setScene(){''')
    rep('function host(){\n let c=','function host(){\n if(S.sc?.map===1)return arrivalHost()\n let c=')
    rep('let X=S.sc;if(!X||S.won!=null)return;let c=','let X=S.sc;if(!X||S.won!=null)return;if(X.map===1)return arrivalStory();let c=')
    rep("if(type==='u'){let [a,m]=U[k][10]", "if(type==='u'){if(S.sc?.map===1&&!S.sc.secured[0]&&!s&&!['para','scout','citizen'].includes(k))return 'Secure the first village to unlock production';let [a,m]=U[k][10]")
    rep('function tick(dt){\n if(S.won!=null)return','function tick(dt){\n if(S.won!=null||S.sc?.complete)return')
    rep('function place(s,k,x,y){\n let [,,,,hx,hy]=B[k];',"function place(s,k,x,y){\n let [,,,,hx,hy]=B[k];if(S.sc?.map===1&&(!inRegion(x-hx,y-hy)||!inRegion(x+hx,y+hy)))return 'Outside this map';")
    rep('function newGame(power=0,diff=1,demo=0){','function newGame(power=0,diff=1,demo=0,stage=2){')
    rep('byId.clear();fields.clear();fx=[];news=[];seen.fill(0);acc1=0;if(demo)S.reveal=1\n for(let s','byId.clear();fields.clear();fx=[];news=[];seen.fill(0);acc1=0;view.stageReady=0;view.over=0;view.roads=null;if(demo)S.reveal=1\n S.sc=stage===1?{map:1}:null;setMapRegion(stage);if(stage===1){arrivalScene();return}\n for(let s')
    rep('delete q.seen;S=q;for(const c','delete q.seen;S=q;setMapRegion(q.sc?.map===1?1:2);view.stageReady=0;view.over=0;for(const c')
    rep("let g=goal(),at=g&&g.at();return g&&at?[!S.sc.met&&!S.sc.safe?'Send Expedition special forces to Dahir’s daughters':g.t,'see:'+at.i]:null","let g=goal(),at=g&&g.at();if(S.sc?.map===1)return g&&at?[g.t,g.action?.()||'see:'+at.i]:null;return g&&at?[!S.sc.met&&!S.sc.safe?'Send Expedition special forces to Dahir’s daughters':g.t,'see:'+at.i]:null")
    old=next(l for l in s.splitlines() if l.startswith('function clampCam(){'))
    rep(old,'function clampCam(){let [x0,y0,x1,y1]=region(),w=x1-x0,h=y1-y0;z=clamp(z,min(2.6,max(vw/w,vh/h,.42)),2.6);let a=vw/2/z,b=vh/2/z,top=90/z,bot=100/z;cx=clamp(cx,x0+min(a,w/2),x0+max(w-a,w/2));cy=clamp(cy,y0+min(b-top,h/2),y0+max(h-b+bot,h/2))}')
    rep(' x.drawImage(ART.land,0,0,W,H)\n',' x.save();if(S.sc?.map===1){let r=region();x.beginPath();x.rect(r[0],r[1],r[2]-r[0],r[3]-r[1]);x.clip()}x.drawImage(ART.land,0,0,W,H)\n')
    rep(' if(started){threatArrows();passOver()}\n}',' x.restore();if(started){threatArrows();passOver()}\n}')
    rep('const jump=e=>{let r=mini.getBoundingClientRect();cx=(e.clientX-r.x)/r.width*W;cy=(e.clientY-r.y)/r.height*H;clampCam()}','const jump=e=>{let r=mini.getBoundingClientRect(),[a,b,c,d]=region();cx=a+(e.clientX-r.x)/r.width*(c-a);cy=b+(e.clientY-r.y)/r.height*(d-b);clampCam()}')
    rep(" if(N(0).sat>0){let w=watch(0);g.fillStyle"," if(S.sc?.map===1){let [a,b,c,d]=region();g.drawImage(mini,a*f,b*h,(c-a)*f,(d-b)*h,0,0,192,220);mini.style.height=(mini.clientWidth*(d-b)/(c-a))+'px'}else mini.style.height=''\n if(N(0).sat>0){let w=watch(0);g.fillStyle")
    rep('if(wx<0||wy<0||wx>W||wy>H)return','if(!inRegion(wx,wy))return')
    old=next(l for l in s.splitlines() if "else if(v==='begin'){" in l)
    rep(old,''' else if(v==='begin'){save();newGame(0,setup.diff,0,1);godSelect(-1);flashGod=null;N(0).name=setup.name||names[0];sel=[];mode=null;menuPage='';z=max(1.6,vw/750);look(230,1000);started=true;paused=false;dlg.close();save();ui(true)}
 else if(v==='begin2'){save();newGame(0,setup.diff);godSelect(-1);flashGod=null;N(0).name=setup.name||names[0];sel=[];mode=null;menuPage='';z=max(.95,vw/1000);look(470,1325);if(!learnt)teach();started=true;paused=false;dlg.close();save();ui(true)}
 else if(v==='chapter2'){if(S.sc?.map!==1||!S.sc.complete)return;let name=N(0).name,diff=S.diff;try{localStorage.setItem(HOME_+'.arrival.complete',pack())}catch{return toast('Could not save the completed settlements. Free browser storage before continuing.')}newGame(0,diff);S.sc.arrivalComplete=1;N(0).name=name;godSelect(-1);flashGod=null;sel=[];mode=null;menuPage='';z=max(.95,vw/1000);look(470,1325);started=true;paused=false;dlg.close();paintFog();save();ui(true)}''')
    rep('function startPage(){','''function arrivalCompletePage(){paused=true;save();page('Map 1 complete · Two villages secured','<p>Both villages are secure and your resource base stands. Raja Dahir has heard of your arrival.</p><p>Map 2 starts a prepared new deployment. The completed settlements are saved as a checkpoint; your name and difficulty carry forward.</p><button class="btn big go" data-a=chapter2>Continue to Map 2 · Raja Dahir</button>','chapter');let close=dlg.querySelector('[data-a=close]');if(close)close.hidden=true}
function startPage(){if(S.sc?.map===1&&S.sc.complete)return arrivalCompletePage()
''')
    rep("on?'<p>'+SCEN.name+'. Demo</p>':'<p><b>'+SCEN.name+'. Demo</b></p>'","on?'<p>'+(S.sc?.map===1?'Map 1 · The two villages':'Map 2 · Raja Dahir and the rescue')+'</p>':'<p><b>Map 1 · The two villages</b></p>'")
    rep("+(on?'New game':'Play')+'</button><button class=\"btn big\" data-a=test>Testing ground</button>'","+(on?'New campaign':'Play Map 1')+'</button><button class=\"btn big\" data-a=begin2>Map 2 · Sindh demo</button><button class=\"btn big\" data-a=test>Testing ground</button>'")
    rep("else if(v==='close')dlg.close();","else if(v==='close'){if(!(S.sc?.map===1&&S.sc.complete))dlg.close()}")
    rep('if(!started||S.won!=null)e.preventDefault()','if(!started||S.won!=null||S.sc?.complete)e.preventDefault()')
    rep("h={ascension:'","h={village:'A protected village fell. Begin a new game to try again.',base:'The expedition fort fell. Begin a new game to try again.',ascension:'")
    rep('if(view.over){view.over=0;if(!S.prac)','if(view.stageReady){view.stageReady=0;arrivalCompletePage()}if(view.over){view.over=0;if(!S.prac)')
    rep('else{if(!resumed)newGame(0,1);started=resumed}','else{if(!resumed)newGame(0,1,0,1);started=resumed}')
    rep('else look(470,1325);paintFog()','else look(S.sc?.map===1?230:470,S.sc?.map===1?1000:1325);paintFog()')
    rep("st('Current objective',goal()?.t||'Complete')","st('Chapter',S.sc?.map===1?'Map 1 · Arrival':'Map 2 · Raja Dahir')+st('Current objective',goal()?.t||'Complete')")
    rep("if(v.s===u.s||v.fly||!seesAt(u.s,v.x,v.y))return;", "if(v.s===u.s||v.fly||!seesAt(u.s,v.x,v.y)||S.sc?.map===1&&u.s===1&&v.s===0&&v.villager)return;")
    rep("function hurt(t,v,from,s){","function hurt(t,v,from,s){if(S.sc?.map===1&&s===1&&t?.s===0&&t.villager)return;")
    rep("start:{para:4,troops:2,heavy:2,gun:1,heli:1,dahir:1","start:{para:4,scout:2,truck:1,heavy:1,gun:1,heli:1,dahir:1")
    rep("const CUT={u:[]", "const CUT={u:['troops']")
    rep("['eleph','dahir','sspear','sbow','para','troops','heavy','gun','heli']", "['eleph','dahir','sspear','sbow','para','scout','truck','heavy','gun','heli']")
    rep("const keys=['para','troops','sspear','sbow','eleph','dahir','surya','parimal']", "const keys=['para','scout','sspear','sbow','eleph','dahir','surya','parimal']")
    rep("Object.keys(U).filter(k=>!zed(k)&&!air(k)", "Object.keys(U).filter(k=>!cut('u',k)&&!zed(k)&&!air(k)")
    rep("Object.keys(U).filter(k=>!ANCIENT.has(k)&&!zed(k))", "Object.keys(U).filter(k=>!cut('u',k)&&!ANCIENT.has(k)&&!zed(k))")
    html.write_text(s)
sw=root/'sw.js';s=sw.read_text();s=re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'14'",s,count=1);sw.write_text(s)
