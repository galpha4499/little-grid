"""Keep campaign rescue/capture advice honest immediately after scout boarding.
Also identify the existing northern royal sanctuary's actual non-production role.
No simulation, order, save, art or map changes.
"""
MARK='// BHARAT_TRANSPORT_OBJECTIVE_ACCURACY_V1'

def apply_transport_objective_accuracy(s):
    if MARK in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:120],s.count(a));s=s.replace(a,b,1)
    rep("const near=visible&&S.u.some(u=>u.s===0&&u.hp>0&&['inf','at','foot','horse'].includes(cls(u.k))&&!u.boat&&!naval(u.k)&&gap(u,at)<78);",
        MARK+"\n   const near=visible&&S.u.some(u=>u.s===0&&u.hp>0&&!carriedPara(u)&&['inf','at','foot','horse'].includes(cls(u.k))&&!u.boat&&!naval(u.k)&&gap(u,at)<78);")
    rep("const p=byId.get(S.sc.escortPara),valid=p&&p.s===0&&p.k==='para'&&p.hp>0&&!p.fly&&!p.boat&&!p.rope;",
        "const p=byId.get(S.sc.escortPara),valid=p&&p.s===0&&p.k==='para'&&p.hp>0&&!p.fly&&!p.boat&&!p.rope&&!carriedPara(p);")
    # This is the one current northern old-fort object, whose training dock is
    # intentionally absent. Generic old/direct-start fort or test/practice
    # wording must not be changed.
    rep("if(expeditionHQ(b))sub='Expedition headquarters · '+Math.ceil(b.hp)+' health · engineers and light vehicles';",
        "if(expeditionHQ(b))sub='Expedition headquarters · '+Math.ceil(b.hp)+' health · engineers and light vehicles';\n  if(b.old&&S.sc?.royalIntro&&campaignActive()&&S.sc.fort===b.i&&b.done>=1)sub='Fortified sanctuary · royal refuge';")
    # Fictional story rationale only: leave live resource totals, placement
    # validation and old noncampaign descriptions intact.
    rep("fort:'Defends the expedition and trains engineers.',coal:",
        "fort:'Defends the expedition and trains engineers.',well:'Dark oil patch · integrated fuel converter · one engineer',coal:")
    rep("sub=campaignQueueStatus(b)||campaignResourceSiteStatus(b)||sub;",
        "sub=campaignQueueStatus(b)||campaignResourceSiteStatus(b)||sub;\n  if(campaignActive()&&b.k==='well'&&b.done>=1)sub+=' · vehicle-fuel converter';")
    return s
