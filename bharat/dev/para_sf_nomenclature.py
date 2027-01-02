"""Recognise the campaign's Para (Special Forces) by its official designation.

Visual/UI nomenclature only. Keep U.para, story speaker IDs, legacy cards,
dialogue, save schema, training action IDs and non-campaign presentation intact.
India Ministry of Defence public usage: PIB release PRID 2107177.
"""
MARK = '// BHARAT_PARA_SF_NOMENCLATURE_V1'

def apply_para_sf_nomenclature(s):
    if MARK in s:
        return s
    def rep(a, b, n=1):
        nonlocal s
        assert s.count(a) == n, (a, s.count(a), n)
        s = s.replace(a, b)
    rep("const costs=(c)=>", MARK+"\n// Official display naming stays outside U, the simulation and saved identity.\n"
        "const campaignUnitLabel=(k,full=false)=>campaignActive()&&k==='para'?(full?'Para (Special Forces)':'Para (SF)'):U[k]?.[0]||'Unit';\n"
        "const costs=(c)=>")
    # Small cards are narrow; show the short official form on the button with
    # the full official designation available to assistive technology and hover.
    rep("data-a=\"'+a+'\"><canvas width=72 height=72 data-p=\"'+pic",
        "data-a=\"'+a+'\"'+(campaignActive()&&a==='q:u:para'?' aria-label=\"Train '+campaignUnitLabel('para',true)+'\" title=\"Train '+campaignUnitLabel('para',true)+'\"':campaignActive()&&a==='only:para'?' aria-label=\"Select '+campaignUnitLabel('para',true)+'\" title=\"Select '+campaignUnitLabel('para',true)+'\"':'')+'><canvas width=72 height=72 data-p=\"'+pic")
    rep("if(q.ty==='u')return U[q.k]?.[0]||'Unit';",
        "if(q.ty==='u')return campaignUnitLabel(q.k);")
    rep("order_('u',k,b,U[k][0],k)","order_('u',k,b,campaignUnitLabel(k),k)",2)
    rep("L[0].leader:m.length>1?L.length+' units':(L.length>1?L.length+' × ':'')+U[k][0]",
        "L[0].leader:m.length>1?L.length+' units':(L.length>1?L.length+' × ':'')+campaignUnitLabel(k)")
    rep("btn('only:'+q,U[q][0],q,{n:c})","btn('only:'+q,campaignUnitLabel(q),q,{n:c})")
    rep("campaignQueueName(l,q):U[q.k][0]","campaignQueueName(l,q):campaignUnitLabel(q.k)")
    # Intro and help can safely carry the full designation. Avoid overwriting
    # narrative card/speaker literals used by existing save migration/opt-in cues.
    rep("Two compact chapters · defend the villages, then rally with Raja Dahir.",
        "Lead the expedition’s Para (Special Forces) in two chapters: defend the villages, then rally with Raja Dahir.")
    rep("['The Paras','Small, mobile and exceptionally capable. Select Fortify",
        "[campaignActive()?campaignUnitLabel('para',true):'The Paras',(campaignActive()?'Para (SF) squads are small, mobile and exceptionally capable.':'Small, mobile and exceptionally capable.')+' Select Fortify")
    return s
