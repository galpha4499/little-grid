"""Readability-only animation of the original Sindhi and Umayyad bow sprites."""
def apply_historical_archer_cadence(s):
    if 'BHARAT_HISTORICAL_ARCHER_CADENCE_V1' in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)
    rep("function drawHistoricalFootMotion(u,a,b,yaw,now,since){",'''// BHARAT_HISTORICAL_ARCHER_CADENCE_V1 — use the authored six/four-pose
// strips with visual anticipation, a held silhouette and relaxed recovery.
// Existing shot events are authoritative. No added arrow or simulation state.
function historicalBowFrame(k,n,elapsed,cd,ready,member=0){
 if(k!=='sbow'&&k!=='ubow')return -1;
 const sindhi=k==='sbow',held=sindhi?3:2,release=sindhi?4:3;
 const e=elapsed-member*.07;
 // An observed shot supplies the release beat. The other miniatures hold
 // their drawn pose until their existing visual stagger catches up.
 if(elapsed>=0&&elapsed<.6+member*.07){
  if(e<0)return min(held,n-1);
  if(e<.16)return min(release,n-1);
  if(sindhi)return min(5,n-1); // last authored relaxed pose
  // Four-frame strip ends on follow-through; return to original low bow
  // for its recovery instead of freezing at the widest pose.
  return min(e<.30?3:0,n-1)
 }
 if(!ready||!Number.isFinite(cd)||cd<=0||cd>.42)return -1;
 const p=clamp((.42-cd-member*.018)/.42,0,1);
 const row=sindhi?(p<.18?0:p<.42?1:p<.64?2:3):(p<.32?0:p<.65?1:2);
 return min(row,n-1)
}
function drawHistoricalFootMotion(u,a,b,yaw,now,since){''')
    rep("  if(e>=0&&e<.6&&q.r.attack){\n   act='attack';n=q.r.attack[1];i=D(e/.6*n);bearing=historicalBearing(p,yaw)",
        '''  const bow=(k==='sbow'||k==='ubow')&&q.r.attack;
  const ready=!!(bow&&!m.moving&&!u.mv&&u.tg&&typeof byId!=='undefined'&&byId.get(u.tg)?.hp>0);
  const bowFrame=bow?historicalBowFrame(k,q.r.attack[1],since,u.cd,ready,j):-1;
  if(bowFrame>=0){
   act='attack';n=q.r.attack[1];i=bowFrame;bearing=historicalBearing(p,yaw)
  }else if(!bow&&e>=0&&e<.6&&q.r.attack){
   act='attack';n=q.r.attack[1];i=D(e/.6*n);bearing=historicalBearing(p,yaw)''')
    return s
