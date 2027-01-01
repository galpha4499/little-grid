"""Owner's tested-demo corrections. Only the scenario's UI and historical visuals."""
from pathlib import Path
import re
root=Path('bharat');p=root/'index.html';s=p.read_text()
if 'BHARAT_OWNER_POLISH_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a[:120],s.count(a))
        s=s.replace(a,b,1)
    rep('aria-label="Toggle God Mode"><span id=godOpen>✦ Faith</span>','aria-label="Toggle Jai Chamunda"><span id=godOpen>Jai Chamunda</span>')
    rep('<button value="0">Lift<small>12</small></button>','')
    rep('<button value="2">Ward<small>35</small></button>','')
    rep("powerGod<0?0:-1","powerGod<0?1:-1")
    rep('function godSelect(i){','function godSelect(i){\n // BHARAT_OWNER_POLISH_V1\n if(![-1,1,3].includes(i))return;')
    rep('let {a,b,i,u,reason}=h\n if(paused','let {a,b,i,u,reason}=h\n if(i!==1&&i!==3)return;\n if(paused')
    rep('Tap Faith to use your powers: Lift carries a friendly ground unit, Mend heals, Ward shields an area for 12 seconds and Bolt strikes enemies, the dead included.','Tap Jai Chamunda to use Mend, which heals nearby allies, or Bolt, which strikes visible enemy troops.')
    rep("const liftPreview=location.search==='?preview=lift'","const liftPreview=false")
    rep('function traffic(){', '''function lorryAllowed(b){
 if(!b)return false;if(!S.sc||S.test)return true;
 let c=cityOf(b);if(b.traditional&&(!c||expeditionHQ(c)))c=nearest(cities(b.s).filter(v=>!expeditionHQ(v)),b.x,b.y)?.o;
 c=c||nearest(cities(b.s),b.x,b.y)?.o;if(!c||expeditionHQ(c))return true;if(c.s!==0)return false;
 if(S.sc.map===1){const i=S.sc.villages?.indexOf(c.i)??-1;return i<0||!!S.sc.secured?.[i]}
 return !!S.sc.safe
}
function traffic(){''')
    rep("let A=built(s,'store').filter(spotted),n=lorries","let A=built(s,'store').filter(b=>spotted(b)&&lorryAllowed(b)),n=lorries")
    rep("served(s).filter(q=>q[0]===a)","served(s).filter(q=>q[0]===a&&lorryAllowed(q[1]))")
    rep("byId.get(l.a).s===l.s&&t>=l.t0","byId.get(l.a).s===l.s&&lorryAllowed(byId.get(l.a))&&lorryAllowed(byId.get(l.b))&&t>=l.t0")
    rep("if(!a||!b||!spotted(a)||!onscreen((a.x+b.x)/2","if(!a||!b||!lorryAllowed(a)||!lorryAllowed(b)||!spotted(a)||!onscreen((a.x+b.x)/2")
    rep("return out.filter(o=>onscreen(o.x,o.y,30)&&(o.s===0||S.reveal||vis[tcell(o.x,o.y)]))","return out.filter(o=>onscreen(o.x,o.y,30)&&(o.s===0||S.reveal||vis[tcell(o.x,o.y)])&&!(S.sc?.map===1&&!S.test&&arrivalVillages().some((v,i)=>v&&!S.sc.secured?.[i]&&dist(v.x,v.y,o.x,o.y)<110)))")
    rep("const domain=u=>naval(u.k)?2:zed(u.k)?3:(u.s===1?4:0)+(has(u.s,'dock')?1:0)","const landOnly=u=>ANCIENT.has(u.k)||!!u.villager\nconst domain=u=>naval(u.k)?2:zed(u.k)?3:(u.s===1?4:0)+(!landOnly(u)&&has(u.s,'dock')?1:0)")
    rep("function go(u,x,y,dt,gx=x,gy=y){","""function restoreLandUnit(u){
 if(!landOnly(u)||(!u.boat&&at(u.x,u.y)!==1))return
 u.boat=0;u.wait=0;if(at(u.x,u.y)===1){let [a,b]=snap(domain(u),u.x,u.y);if(at(a,b)===1){const c=cities(u.s)[0]||cities(0)[0];if(c)[a,b]=snap(domain(u),c.x,c.y+45)}u.x=u.px=a;u.y=u.py=b;give(u,null)}
}
function go(u,x,y,dt,gx=x,gy=y){
 if(landOnly(u)){restoreLandUnit(u);if(at(x,y)===1)[x,y]=snap(domain(u),x,y);if(at(gx,gy)===1)[gx,gy]=snap(domain(u),gx,gy);if(at(x,y)===1||at(gx,gy)===1)return true}""")
    rep("if(f[q]<f[best]&&!(j>3&&(!step(dom,cy*GW+a)||!step(dom,b*GW+cx))))","if(f[q]<f[best]&&(!landOnly(u)||ground[q]!==1)&&!(j>3&&(!step(dom,cy*GW+a)||!step(dom,b*GW+cx))))")
    rep("if(!flies(u.k)&&!naval(u.k)){let w=at(a,b)===1;","if(landOnly(u)&&at(a,b)===1){u.boat=0;u.mv=0;return true}\n if(!flies(u.k)&&!naval(u.k)){let w=at(a,b)===1;")
    rep("block();rehash();territory();fog()\n // Games saved before storehouses","block();for(let u of S.u)restoreLandUnit(u);rehash();territory();fog()\n // Games saved before storehouses")
    rep("let k=u.boat?'transport':u.k,h=","let k=u.boat&&!landOnly(u)?'transport':u.k,h=")
    rep("if(old&&!u.boat)drawAncient(u,a,b,f)","if(old&&(!u.boat||landOnly(u)))drawAncient(u,a,b,f)")
    rep("function hurt(t,v,from,s){","const historicalFX=o=>!!o&&(ANCIENT.has(o.k)||o.villager||o.old||o.traditional||o.q&&(o.s===1||o.k==='city'&&!expeditionHQ(o)))\nfunction hurt(t,v,from,s){")
    rep("fx.push({k:t.q?'ruin':'boom',a:t.x,b:t.y,c:t.x,d:t.y,l:t.q?1.6:.7,m:t.q?1.6:.7})","if(historicalFX(t)||historicalFX(from)||civ(t.k)){if(t.q)fx.push({k:'dustfall',a:t.x,b:t.y,c:t.x,d:t.y,l:.9,m:.9})}else fx.push({k:t.q?'ruin':'boom',a:t.x,b:t.y,c:t.x,d:t.y,l:t.q?1.6:.7,m:t.q?1.6:.7})")
    rep("k:cls(k)==='arty'||cls(k)==='siege'?'shell':","k:k==='usiege'?'stone':cls(k)==='arty'?'shell':")
    rep("k:b.s||b.old?'arrow':'shot'","k:b.s||historicalFX(b)?'arrow':'shot'")
    rep("if(f.k==='nuke'){blooms.push","if(f.k==='stone'||f.k==='dustfall'){let T=t+(f.k==='stone'?f.m*.67:0);for(let j=0;j<6;j++)mote('dust',c+spread(4),d+spread(3),{t:T,l:.65+roll()*.35,r:3,e:10,u:spread(22),v:spread(12),w:5,k:.52,d:3});if(f.k==='stone')for(let j=0;j<4;j++)mote('chunk',c,d,{t:T,l:.5,u:spread(18),v:spread(12),w:15+roll()*10,g:100,r:.9,k:.7});return}\n if(f.k==='nuke'){blooms.push")
    rep("['boom','ruin','nuke'].includes(f.k)","['boom','ruin','nuke','dustfall'].includes(f.k)")
    rep("lift=f.k==='shell'?min(86,18+far*.32)","lift=f.k==='shell'||f.k==='stone'?min(86,18+far*.32)")
    rep("if(f.k==='shell'){disc(f.a+(f.c-f.a)*q","if(f.k==='stone'){disc(f.a+(f.c-f.a)*q,f.b+(f.d-f.b)*q,2.5,1.3,'#302b22',.3);disc(a,b,2.8,2.3,'#6d6252');return}\n if(f.k==='shell'){disc(f.a+(f.c-f.a)*q")
    rep("Your engineers may establish a base.')","Your engineers may establish a base.');narrative('Major Meghnadh','Our engineers will work with your farmers and timber workers. Together we will rebuild the walls, restore production and establish a strong base.');narrative('Sindhi farmer','You have saved our homes and our families. Our harvests, our hands and our courage are with you. We will work alongside your engineers.')")
    rep('#msg .story p{margin:5px 0 6px}#msg .story button{padding:5px 10px;min-height:26px}', '#msg .story p{margin:5px 0 6px;max-height:min(140px,24vh);overflow:auto}#msg .story button{padding:5px 10px;min-height:38px}')
    rep('fresh=tut&&!tut.goal?[]:news.filter','fresh=(tut&&!tut.goal||started&&S.dialogue?.length)?[]:news.filter')
    rep("function clearLine(dom,x,y,a,b){let n=Math.ceil(Math.hypot(a-x,b-y)/6)","function clearLine(dom,x,y,a,b,fine=false){let n=Math.ceil(Math.hypot(a-x,b-y)/(fine?1:6))")
    rep("d<110&&clearLine(dom,u.x,u.y,x,y)","d<110&&clearLine(dom,u.x,u.y,x,y,landOnly(u))")
    rep("for(let i=0;i<4;i++){let cx=e%GW,cy=(e/GW)|0,best=e;for(let j=0;j<8;j++){let a=cx+DX[j],b=cy+DY[j];if(a<0||b<0||a>=GW||b>=GH)continue;let q=b*GW+a;if(f[q]<f[best]&&(!landOnly(u)||ground[q]!==1)","for(let i=0;i<(landOnly(u)?1:4);i++){let cx=e%GW,cy=(e/GW)|0,best=e;for(let j=0;j<8;j++){let a=cx+DX[j],b=cy+DY[j];if(a<0||b<0||a>=GW||b>=GH)continue;let q=b*GW+a;if(f[q]<f[best]&&(!landOnly(u)||ground[q]!==1)")
    rep("if(landOnly(u)&&at(a,b)===1){u.boat=0;u.mv=0;return true}","if(landOnly(u)&&at(a,b)===1){let c=cell(u.x,u.y),cx=c%GW*C+5,cy=D(c/GW)*C+5,dx=cx-u.x,dy=(cy-u.y)*YK,m=Math.hypot(dx,dy)||1,ss=min(sp*dt,m);u.x+=dx/m*ss;u.y+=dy/m*ss/YK;u.boat=0;u.mv=1;return false}")
    p.write_text(s)
sw=root/'sw.js';t=sw.read_text();t=re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'25'",t,count=1);sw.write_text(t)
