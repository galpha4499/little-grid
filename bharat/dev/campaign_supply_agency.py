"""Expose existing oil flow and unblock advice about commissioned construction.

No production, consumption, price, unit, timer, map, narrative or save changes.
The Oil inspection uses the same non-mutating draw calculation as burn().
"""
MARK='// BHARAT_CAMPAIGN_SUPPLY_AGENCY_V1'
def apply_campaign_supply_agency(s):
    if MARK in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    rep("function burn(){\n let n=N(0),b=0;for(let u of S.u)if(u.s===0&&(u.mv||u.show>0))b+=SCEN.fuel[cls(u.k)]||0",
        MARK+"\n// Same per-second consumption; share the read-only sum with Oil inspection.\nfunction currentVehicleFuelUse(){\n let b=0;for(let u of S.u)if(u.s===0&&(u.mv||u.show>0))b+=SCEN.fuel[cls(u.k)]||0;return b\n}\nfunction burn(){\n let n=N(0),b=currentVehicleFuelUse()")
    rep("let b=mine(0,'barracks')[0];return b?['Military base under construction · let the crew finish','see:'+b.i]:supplyBuild('barracks',n)",
        """const bases=mine(0,'barracks').filter(b=>b.hp>0&&b.done<1);
  if(!bases.length)return supplyBuild('barracks',n);
  const building=b=>S.u.some(u=>u.s===0&&u.hp>0&&u.k==='citizen'&&workerCan(u,b)&&u.o?.a==='build'&&u.o.id===b.i);
  const staffed=bases.find(building);
  if(staffed)return ['Military base under construction · let the crew finish','see:'+staffed.i];
  const b=bases[0];
  // Any one completed barracks satisfies the existing milestone. If the
  // commissioned crew was moved or lost, tell the player how to resume it.
  return ['Military base unfinished · select an engineer, then tap the site','see:'+b.i]""")
    # Reuse existing resource tap; estimated ongoing activity, not a promise
    # about future orders, prices, purchases or when an individual unit stops.
    rep("else if(v==='res'){let c=comCap(n),s=campaignSupplyAdvice(k);toast(RNAME[k]",
        """else if(v==='res'){let c=comCap(n),s=campaignSupplyAdvice(k);
  if(campaignActive()&&k==='oil'){
   const income=n.rate.oil||0,draw=30*currentVehicleFuelUse(),net=Math.round(income-draw);
   return toast('Oil/30s now: +'+Math.round(income)+' in · ~'+Math.round(draw)+' used · ~'+(net>=0?'+':'')+net+' net'+(s?' · '+s[0]:''))
  }
  toast(RNAME[k]""")
    return s
