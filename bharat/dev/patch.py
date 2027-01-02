import re,shutil,sys
p='bharat/index.html'
s=open('earth-lite/index.html').read()
def r(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f'{c} matches, want {n}: {a[:90]}')
    s=s.replace(a,b)
eng=open('bharat/dev/engine.js').read();drw=open('bharat/dev/draw.js').read()
# engine
r("const mult=(a,b,d)=>",eng+"const mult=(a,b,d)=>")
r("const names=['United States','China']","const names=['The Expedition','The Umayyad army']")
r("civ=k=>['citizen','van','merchant'].includes(k)","civ=k=>['citizen','van','merchant','surya','parimal'].includes(k)")
r("[['Washington','New York','Chicago','Houston','Denver','Atlanta','Seattle','Boston'],['Beijing','Shanghai','Shenzhen','Wuhan','Chengdu','Harbin','Guangzhou','Nanjing']","[SCEN.town,[SCEN.camp]")
r("if(k==='city'&&s===2)b.h=undefined","if(k==='city'&&s)b.h=undefined")
r("if(c.k==='city'&&c.s<2&&c.done>=1){growCity(c)" if "if(c.k==='city'&&c.s<2&&c.done>=1){growCity(c)" in s else "for(let c of S.b)if(c.k==='city'&&c.s<2&&c.done>=1){growCity(c)","for(let c of S.b)if(c.k==='city'&&c.s<1&&c.done>=1){growCity(c)" if "for(let c of S.b)if(c.k==='city'&&c.s<2&&c.done>=1){growCity(c)" not in s else "if(c.k==='city'&&c.s<1&&c.done>=1){growCity(c)")
# speed: a squad sprints, slows while firing, and never waits for the slowest
r("return u.pace?min(v,u.pace):v}","if(u.k==='para')return v*(u.show>2.3?.68:1);return u.pace?min(v,u.pace):v}")
r("give(u,{a:'go',x:a,y:b,gx,gy,atk:mode==='attack'&&!civ(u.k),pace:slow})","if(u.k==='para')[a,b]=cover(a,b);give(u,{a:'go',x:a,y:b,gx,gy,atk:mode==='attack'&&!civ(u.k),pace:slow})")
r("let row={armour:0,","let row={eleph:0,foot:0,horse:0,bow:2,siege:3,vip:3,armour:0,")
r("if(war&&(!o||o.atk)){","if(u.panic>0)return stampede(u,dt)\n if(u.stun>0){u.stun-=dt;return}\n if(war&&(!o||o.atk&&u.k!=='para')){")
r("const room=u=>","const room=u=>cls(u.k)==='eleph'?34:cls(u.k)==='siege'?34:cls(u.k)==='horse'?28:cls(u.k)==='foot'||cls(u.k)==='bow'?20:")
# damage
r("g.k==='general'&&g.s===t.s&&g!==t&&gap(g,t)<130))v*=.75","(g.k==='general'||g.k==='qasim')&&g.s===t.s&&g!==t&&gap(g,t)<130))v*=.75\n  if(t.s===1&&S.sc?.down)v*=1.25")
r("if((cls(t.k)==='inf'||cls(t.k)==='at')&&t.still>4&&!t.boat)v*=.6","if((cls(t.k)==='inf'||cls(t.k)==='at')&&(t.still>4||t.k==='para'&&t.still>.6&&covered(t.x,t.y))&&!t.boat)v*=.6")
r("  t.hp-=v;t.hit=S.t;if(t.s===0&&!(S.alarm>S.t)){","  t.hp-=v;t.hit=S.t;if(t.k==='eleph'&&!t.pdone&&t.hp>0&&t.hp<maxHp(t.s,t.k)*SCEN.panic.below){t.pdone=1;t.panic=SCEN.panic.time;t.p