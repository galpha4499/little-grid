"""Optional neutral Riverside settlement: explicit grounded contact, actual civic economy."""
from pathlib import Path

def apply_riverside_liberation(s):
    if 'BHARAT_RIVERSIDE_LIBERATION_V1' in s:return s
    def r(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:150],s.count(a))
        s=s.replace(a,b,1)
    r('function block(){', '''// BHARAT_RIVERSIDE_LIBERATION_V1
const RIVERSIDE_SITE={x:590,y:875};
const riversideAvailable=()=>!!(campaignActive()&&S.sc?.rescueStakes&&S.sc.royalIntro&&S.sc.map!==1&&!S.test&&S.won==null&&!S.sc.riversideLiberated&&!cities(0).some(b=>gap(b,RIVERSIDE_SITE)<60));
const riversideCivic=o=>!!(S.sc?.riversideLiberated&&o?.riversideCivic===S.sc.riversideLiberated);
const riversideSeen=()=>S.reveal||vis[tcell(RIVERSIDE_SITE.x,RIVERSIDE_SITE.y)];
const riversideThreat=()=>S.u.some(u=>u.s===1&&u.hp>0&&armed(u.k)&&gap(u,RIVERSIDE_SITE)<145);
const riversideGround=p=>p?.s===0&&p.k==='para'&&p.hp>0&&!p.fly&&!p.boat&&!p.rope&&!carriedPara(p)&&gap(p,RIVERSIDE_SITE)<110;
function riversideIntent(L){return riversideAvailable()&&riversideSeen()&&!S.dialogue?.length&&L.some(riversideGround)&&!riversideThreat()&&!place(0,'city',RIVERSIDE_SITE.x,RIVERSIDE_SITE.y)}
function secureRiverside(L){
 if(!riversideIntent(L))return false;
 const {x,y}=RIVERSIDE_SITE,c=erect(0,'city',x,y,1);S.sc.riversideLiberated=c.i;c.riversideCivic=c.i;c.name='Riverside village';territory();
 for(let [k,a,b] of [['store',655,905],['farm',555,950],['farm',650,950]]){
   let site=!place(0,k,a,b)?[a,b]:suggest(0,k,a,b,85);if(!site)continue;
   let q=erect(0,k,...site,1);q.riversideCivic=c.i;q.traditional=1;
   if(k==='farm'){let [wx,wy]=snap(0,...workSpot(q,0));let u=spawn(0,'citizen',wx,wy);u.villager=1;u.riversideCivic=c.i;give(u,{a:'work',id:q.i})}
 }
 for(let j=0;j<8;j++)growCity(c,true);
 block();rehash();territory();const oldBudget=budget;budget=max(60,budget);rewire();wireUp(99);budget=oldBudget;survey();fog();grid();S.stale=1;view.dirty=true;
 say(0,'Riverside village secured · Local homes and farms join Sindh',x,y,'lab');return true;
}
function block(){''')
    r("if(!WALLS.includes(b.k)&&!['farm','dock','rig','well'].includes(b.k)&&!b.sea){sb+=b.i;", "if(!riversideCivic(b)&&!WALLS.includes(b.k)&&!['farm','dock','rig','well'].includes(b.k)&&!b.sea){sb+=b.i;")
    r("if(v.s===u.s||v.fly||!seesAt(u.s,v.x,v.y)||S.sc?.map===1", "if(riversideCivic(v)||v.s===u.s||v.fly||!seesAt(u.s,v.x,v.y)||S.sc?.map===1")
    r("for(let b of S.b)if(b.s!==u.s&&!WALLS.includes(b.k)&&!(b.k==='city'&&b.hp<=0)){", "for(let b of S.b)if(!riversideCivic(b)&&b.s!==u.s&&!WALLS.includes(b.k)&&!(b.k==='city'&&b.hp<=0)){")
    r("function hurt(t,v,from,s){if(carriedPara(t))", "function hurt(t,v,from,s){if(riversideCivic(t)||carriedPara(t))")
    r("if((b.k==='city'||b.k==='fort')&&b.hp>0&&!b.as&&!b.hive&&b.cd<=0)", "if(!riversideCivic(b)&&(b.k==='city'||b.k==='fort')&&b.hp>0&&!b.as&&!b.hive&&b.cd<=0)")
    r("if((v.s===b.s)!==!!wild||v.fly||hidden(v,b.s))", "if(riversideCivic(v)||(v.s===b.s)!==!!wild||v.fly||hidden(v,b.s))")
    r("function siege(b,dt){", "function siege(b,dt){if(riversideCivic(b))return;")
    r("function capture(b,s){", "function capture(b,s){if(riversideCivic(b))return;")
    r("if(v.s!==u.s&&seesAt(u.s,v.x,v.y)&&!hidden(v,u.s))L.push(v)", "if(!riversideCivic(v)&&v.s!==u.s&&seesAt(u.s,v.x,v.y)&&!hidden(v,u.s))L.push(v)")
    r("if(b.s!==u.s&&gap(b,u)<360&&!(b.k==='city'&&b.hp<=0)", "if(!riversideCivic(b)&&b.s!==u.s&&gap(b,u)<360&&!(b.k==='city'&&b.hp<=0)")
    r("if(S.sc?.rescueStakes&&S.sc?.map!==1&&!S.test&&ART.pastTown&&(S.reveal||seen[tcell(590,875)])", "if(riversideAvailable()&&ART.pastTown&&(S.reveal||seen[tcell(590,875)])")
    r("let w=x.measureText('Riverside village').width+16;", "const label=riversideSeen()?'Riverside village · unsecured':'Riverside village';let w=x.measureText(label).width+16;")
    r("x.fillText('Riverside village',0,0)", "x.fillText(label,0,0)")
    # Noncombatant crews cannot grant free invulnerable scouting. The city,
    # store and farms retain normal local vision over their own district.
    r("if(u.s===0&&!carriedPara(u))see(u.x,u.y,sight(0,u.k))","if(u.s===0&&!carriedPara(u)&&!riversideCivic(u))see(u.x,u.y,sight(0,u.k))")
    # Both the dock and its confirmation handler share this guard.
    r("function razeProblem(b){", "function razeProblem(b){\n if(riversideCivic(b))return 'The village and its farms are under your protection';")
    r("if(transportUI)a+=btn(transportUI.action", "if(riversideIntent(L))a+=btn('secure-riverside','Secure village','city');if(transportUI)a+=btn(transportUI.action")
    r("if(v==='board-scout'||v==='disembark-scout')", "if(v==='secure-riverside'){if(!dlg.open&&started&&secureRiverside(units())){save();ui(true)}return}\n if(v==='board-scout'||v==='disembark-scout')")
    r("home_=nearest(cities(0),c.x,c.y)?.o", "home_=nearest(cities(0).filter(b=>!riversideCivic(b)),c.x,c.y)?.o")
    r("farms=S.b.filter(b=>b.s===0&&['farm','camp','mine'].includes(b.k))", "farms=S.b.filter(b=>b.s===0&&!riversideCivic(b)&&['farm','camp','mine'].includes(b.k))")
    r("nearest(S.b.filter(b=>b.s===0&&!WALLS.includes(b.k)&&!(b.k==='city'&&b.hp<=0)),u.x,u.y)", "nearest(S.b.filter(b=>b.s===0&&!riversideCivic(b)&&!WALLS.includes(b.k)&&!(b.k==='city'&&b.hp<=0)),u.x,u.y)")
    r("spots=[...cities(s),...S.b.filter(b=>b.s===s&&b.k==='gate')]", "spots=[...cities(s).filter(b=>!riversideCivic(b)),...S.b.filter(b=>b.s===s&&b.k==='gate')]")
    r("let homes=cities(s);if(!homes.length)return", "let homes=cities(s).filter(b=>!riversideCivic(b));if(!homes.length)return")
    return s
if __name__=='__main__':
 p=Path('bharat/index.html');p.write_text(apply_riverside_liberation(p.read_text()))
