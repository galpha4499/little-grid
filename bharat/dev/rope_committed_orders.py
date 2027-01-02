"""Committed expedition helicopter groups retain their chosen deployment.
Keep null-order semantics, noncampaign behavior and legacy SF drops."""
def apply_rope_committed_orders(s):
    if 'BHARAT_ROPE_COMMITTED_ORDERS_V1' in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)
    rep('const give=(u,o)=>{if(o&&(carriedPara(u)||',
        '''// BHARAT_ROPE_COMMITTED_ORDERS_V1 — formation and command guard.
const committedRope=u=>campaignActive()&&!!(u?.rope||u?.fly?.rope);
const give=(u,o)=>{if(o&&(committedRope(u)||carriedPara(u)||''')
    rep("L=list.filter(u=>u.k!=='van'&&!carriedPara(u)).sort",
        "L=list.filter(u=>u.k!=='van'&&!carriedPara(u)&&!committedRope(u)).sort")
    return s
