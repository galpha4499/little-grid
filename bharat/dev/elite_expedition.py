"""Fictional elite squad game controls and opening engineer hold."""
from pathlib import Path
import re
root=Path('bharat');p=root/'index.html';s=p.read_text()
if 'BHARAT_ELITE_EXPEDITION_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)
    rep("14,100,19,.75,98,30,'inf'","14,120,19,.75,98,32,'inf'")
    rep("14,92,13,1.1,72,22,'inf'","14,105,13,1.1,72,26,'inf'")
    rep("Fast and quiet. Fires on the run, outranges every bow, and settles behind cover by itself.","Elite expedition squad. Fast movement, resilient and powerful. Fortify to hold position.")
    rep('const workerCan=(u,b)=>!u.villager||',"""// BHARAT_ELITE_EXPEDITION_V1
const waitingEngineer=u=>!!(S.sc?.map===1&&!S.sc.secured[0]&&u?.s===0&&u.k==='citizen'&&!u.villager)
const elite=u=>u?.k==='para'||u?.k==='sf'
const workerCan=(u,b)=>!waitingEngineer(u)&&(!u.villager||""")
    rep("['farm','camp'].includes(typeof b==='string'?b:b?.k)\nconst waitingVIP=","['farm','camp'].includes(typeof b==='string'?b:b?.k))\nconst waitingVIP=")
    rep("if(o&&(waitingVIP(u)||['build','work'].includes(o.a)&&!workerCan(u,byId.get(o.id))))return;if(o&&u.villager&&['build','work'].includes(o.a)){let b=byId.get(o.id);if(b)b.traditional=1}u.o=o;","if(o&&(waitingVIP(u)||waitingEngineer(u)||['build','work'].includes(o.a)&&!workerCan(u,byId.get(o.id))))return;if(o&&u.villager&&['build','work'].includes(o.a)){let b=byId.get(o.id);if(b)b.traditional=1}if(o)u.fortified=0;u.o=o;")
    rep('function think(u,dt){\n if(waitingVIP(u))','function think(u,dt){\n if(waitingEngineer(u)){if(u.o)give(u,null);u.mv=0;return}\n if(waitingVIP(u))')
    rep("u.cd-=dt;u.mv=0;u.still+=dt;u.look-=dt;if(u.show>0)u.show-=dt\n let o=","u.cd-=dt;u.mv=0;u.still+=dt;u.look-=dt;if(u.show>0)u.show-=dt\n if(elite(u)&&u.fortified&&!u.boat){let t=pick(u,reach(u));if(t&&gap(u,t)-radius(t)<=reach(u))fight(u,t,dt);return}\n let o=")
    rep("(t.still>4||t.k==='para'&&t.still>.6&&covered(t.x,t.y))","(t.still>4||elite(t)&&t.fortified||t.k==='para'&&t.still>.6&&covered(t.x,t.y))")
    rep("give(u,null);u.explore=0;n++}if(n)say(0,'Special forces are in the air'","give(u,null);u.fortified=0;u.explore=0;n++}if(n)say(0,'Special forces are in the air'")
    rep("dug=L.every(u=>u.still>4&&(cls(u.k)==='inf'||cls(u.k)==='at'))","dug=L.every(u=>(u.still>4||u.fortified)&&(cls(u.k)==='inf'||cls(u.k)==='at'))")
    rep("att?'Losing health in enemy land. Bring a supply truck.':dug?","L.every(waitingEngineer)?'Engineers remain at the fort until the first village is secured.':att?'Losing health in enemy land. Bring a supply truck.':dug?")
    rep("else{a+=btn('stop','Hold here','fort');","else{a+=btn('stop','Hold here','fort');if(L.some(elite))a+=btn('fortify',L.filter(elite).every(u=>u.fortified)?'Leave fortification':'Fortify','wall',{on:L.filter(elite).every(u=>u.fortified)});")
    rep("else if(v==='stop'){for(let u of units()){give(u,null);u.post=null;u.explore=0}}","else if(v==='fortify'){let L=units().filter(u=>elite(u)&&!u.fly&&!u.boat),on=!L.every(u=>u.fortified);for(let u of L){give(u,null);u.fortified=on?1:0;u.explore=0;u.post=null}toast(on?'Fortified position · reduced damage while stationary':'Fortification released');ui(true)}\n else if(v==='stop'){for(let u of units()){give(u,null);u.fortified=0;u.post=null;u.explore=0}}")
    p.write_text(s)
sw=root/'sw.js';s=sw.read_text();s=re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'20'",s,count=1);sw.write_text(s)
