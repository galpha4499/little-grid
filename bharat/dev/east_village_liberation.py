"""Optional fictional occupied village encounter in Map 2 after royal safety.
Requires Riverside civic infrastructure and does not add an objective.
"""
from pathlib import Path
def apply_east_village_liberation(s):
    if 'BHARAT_EAST_VILLAGE_V1' in s:return s
    def r(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:140],s.count(a))
        s=s.replace(a,b,1)
    r("const riversideCivic=o=>!!(S.sc?.riversideLiberated&&o?.riversideCivic===S.sc.riversideLiberated);","const riversideCivic=o=>!!(o?.riversideCivic&&(o.riversideCivic===S.sc?.riversideLiberated||o.riversideCivic===S.sc?.eastLiberated));")
    r('function block(){','''// BHARAT_EAST_VILLAGE_V1
const EAST_SITE={x:850,y:920};
const eastAvailable=()=>!!(campaignActive()&&S.sc?.rescueStakes&&S.sc.royalIntro&&S.sc.map!==1&&S.sc.dahirSafe&&S.sc.safe&&!S.test&&S.won==null&&!S.sc.eastLiberated);
const eastSeen=()=>S.reveal||vis[tcell(EAST_SITE.x,EAST_SITE.y)];
const eastGround=p=>p?.s===0&&p.k==='para'&&p.hp>0&&!p.fly&&!p.boat&&!p.rope&&!carriedPara(p)&&gap(p,EAST_SITE)<110;
const eastGuardAlive=()=>S.u.filter(u=>u.s===1&&u.hp>0&&S.sc?.eastOccupation?.includes(u.i)).length;
function eastIntent(L){
 if(!eastAvailable()||!eastSeen()||S.dialogue?.length||!L.some(eastGround)||place(0,'city',850,920))return null;
 if(!S.sc.eastOccupation)return 'investigate';
 if(eastGuardAlive()||S.u.some(u=>u.s===1&&u.hp>0&&armed(u.k)&&gap(u,EAST_SITE)<145))return null;
 return 'secure'
}
function investigateEast(L){
 if(eastIntent(L)!=='investigate')return false;
 // Reserve the optional encounter only by explicit player choice. No new
 // military city, wave timer, required enemy-base ID or civilian targets.
 const guards=[];for(let i=0;i<6;i++){
   const u=muster(1,i%3===0?'ubow':'uspear',850,870,i);
   u.guard=1;u.eastGuard=1;guards.push(u.i)
 }
 S.sc.eastOccupation=guards;rehash();fog();view.dirty=true;
 say(0,'East village · Occupying soldiers revealed. Clear the guards to free the town.',850,920,'war');return true
}
function secureEast(L){
 if(eastIntent(L)!=='secure')return false;
 const {x,y}=EAST_SITE,c=erect(0,'city',x,y,1);S.sc.eastLiberated=c.i;c.riversideCivic=c.i;c.name='East village';territory();
 for(let [k,a,b] of [['store',915,950],['farm',815,995],['farm',910,995]]){
   let site=!place(0,k,a,b)?[a,b]:suggest(0,k,a,b,85);if(!site)continue;
   let q=erect(0,k,...site,1);q.riversideCivic=c.i;q.traditional=1;
   if(k==='farm'){let [wx,wy]=snap(0,...workSpot(q,0));let u=spawn(0,'citizen',wx,wy);u.villager=1;u.riversideCivic=c.i;give(u,{a:'work',id:q.i})}
 }
 for(let j=0;j<8;j++)growCity(c,true);
 block();rehash();territory();const oldBudget=budget;budget=max(60,budget);rewire();wireUp(99);budget=oldBudget;survey();fog();grid();S.stale=1;view.dirty=true;
 say(0,'East village liberated · Local homes and farms join Sindh',x,y,'lab');return true
}
function block(){''')
    start=s.index('function host(){');end=s.index('\n}',start)+2;old=s[start:end];new=old.replace("u=>u.s===1)","u=>u.s===1&&!u.eastGuard)").replace("u=>u.s===1&&u.hp>0)","u=>u.s===1&&u.hp>0&&!u.eastGuard)")
    assert new!=old and 'mineU=S.u.filter(u=>u.s===1&&!u.eastGuard)' in new
    s=s[:start]+new+s[end:]
    r("if(riversideAvailable()&&ART.pastTown", "if(eastAvailable()&&ART.pastTown&&(S.reveal||seen[tcell(850,920)])&&onscreen(850,920,100))list.push([920,6,{x:850,y:920,east:true}]);if(riversideAvailable()&&ART.pastTown")
    r("const label=riversideSeen()?'Riverside village · unsecured':'Riverside village';","const label=b.east?(eastSeen()?(S.sc.eastOccupation?(eastGuardAlive()?'East village · occupied':'East village · guards cleared'):'East village · investigate'):'East village'):(riversideSeen()?'Riverside village · unsecured':'Riverside village');")
    r("S.sc.riversideLiberated===b.i&&\n        b.k==='city'&&b.x===590&&b.y===875;","b.k==='city'&&((S.sc.riversideLiberated===b.i&&b.x===590&&b.y===875)||(S.sc.eastLiberated===b.i&&b.x===850&&b.y===920));")
    r("if(riversideIntent(L))a+=btn('secure-riverside','Secure village','city');","if(riversideIntent(L))a+=btn('secure-riverside','Secure village','city');const east=eastIntent(L);if(east)a+=btn(east==='secure'?'secure-east':'investigate-east',east==='secure'?'Free East village':'Investigate East village','city');")
    r("if(v==='secure-riverside'){","if(v==='investigate-east'||v==='secure-east'){if(!dlg.open&&started&&(v==='investigate-east'?investigateEast(units()):secureEast(units()))){save();ui(true)}return}\n if(v==='secure-riverside'){")
    return s
if __name__=='__main__':
 p=Path('bharat/index.html');p.write_text(apply_east_village_liberation(p.read_text()))
