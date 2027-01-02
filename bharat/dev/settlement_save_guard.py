"""Restore only existing optional civilian district identity and investigated guard metadata."""
from pathlib import Path
def apply_settlement_save_guard(s):
    if 'BHARAT_SETTLEMENT_SAVE_GUARD_V1' in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    rep('const eastGuardAlive=()=>S.u.filter(u=>u.s===1&&u.hp>0&&S.sc?.eastOccupation?.includes(u.i)).length;',
        '''const eastGuardAlive=()=>S.u.filter(u=>u.s===1&&u.hp>0&&(u.eastGuard===1||Array.isArray(S.sc?.eastOccupation)&&S.sc.eastOccupation.includes(u.i))).length;
// BHARAT_SETTLEMENT_SAVE_GUARD_V1 — no synthetic guards/cities on load.
function restoreSettlementMetadata(q){
 const X=q.sc;if(!campaignActive()||X.map===1)return;
 for(const [key,x,y] of [['riversideLiberated',590,875],['eastLiberated',850,920]]){
  const c=q.b.find(b=>b.k==='city'&&b.s===0&&b.x===x&&b.y===y&&(b.riversideCivic===b.i||X[key]===b.i));
  if(c){X[key]=c.i;c.riversideCivic=c.i}
 }
 const live=q.u.filter(u=>u.s===1&&u.hp>0&&u.eastGuard===1&&Number.isInteger(u.i)&&u.i>0).map(u=>u.i);
 const saved=X.eastOccupation;
 if(saved===undefined&&!live.length)return; // old saves, and optional town not used
 const ids=Array.isArray(saved)?[...new Set(saved.filter(i=>Number.isInteger(i)&&i>0))]:[];
 const valid=ids.length===6||X.eastOccupationRecovered===1&&ids.length>0;
 if(valid||live.length){
  const merged=[...new Set([...ids,...live])];
  if(!valid)X.eastOccupationRecovered=1;
  X.eastOccupation=merged;
  delete X.eastOccupationInvalid;
 }else if(!X.eastLiberated){
  // Ambiguous corrupt saves cannot silently start another occupation or claim free credit.
  X.eastOccupationInvalid=1;
 }
}
''')
    rep("S.sc.dahirSafe&&S.sc.safe&&!S.test&&S.won==null&&!S.sc.eastLiberated);", "S.sc.dahirSafe&&S.sc.safe&&!S.test&&S.won==null&&!S.sc.eastLiberated&&!S.sc.eastOccupationInvalid);")
    rep("block();for(let u of S.u)if(!carriedPara(u))restoreLandUnit(u);syncScoutRides();rehash();territory();fog()", "restoreSettlementMetadata(q);block();for(let u of S.u)if(!carriedPara(u))restoreLandUnit(u);syncScoutRides();rehash();territory();fog()")
    return s
if __name__=='__main__':
    p=Path('bharat/index.html');p.write_text(apply_settlement_save_guard(p.read_text()))
