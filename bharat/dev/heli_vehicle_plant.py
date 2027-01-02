"""Use the campaign's existing Auto plant for new helicopter production.

No changes to unit records, prices, limits, power loads or save schema.
Existing paid helicopter queues at legacy airbases remain legal to finish/cancel;
sandbox/practice keep the inherited airbase producer.
"""
MARK='// BHARAT_HELI_VEHICLE_PLANT_V1'
def apply_heli_vehicle_plant(s):
    if MARK in s:return s
    def rep(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(a,s.count(a),n)
        s=s.replace(a,b)
    rep("const CAMPAIGN_BUILD=['city','farm','camp','mine','store','well','barracks','fort','wall','gate','coal','power','pylon','plant','factory','airbase']",
        MARK+"\n// Only new orders change producer. Keep original U records and paid airbase queues.\n"
        "const campaignUnitProducer=(side,k)=>campaignActive()&&side===0&&k==='heli'?'plant':U[k][1];\n"
        "const CAMPAIGN_BUILD=['city','farm','camp','mine','store','well','barracks','fort','wall','gate','coal','power','pylon','plant','factory']")
    # Fresh current royal Map2 has the existing initial industry slot as plant.
    # Default legacy/sandbox scene still starts with the inherited airbase.
    rep("['power',390,1230],['airbase',640,1330]",
        "['power',390,1230],[royalIntro?'plant':'airbase',640,1330]")
    # Preserve first village/fuel and cap reasons in existing order. The exact
    # producer check affects only new orders; structure() remains compatible.
    rep("if(!s&&k==='heli'&&!arrivalHelicopterUnlocked())return 'Get oil and metal flowing first';let [a,m]=U[k][10]",
        "if(!s&&k==='heli'&&!arrivalHelicopterUnlocked())return 'Get oil and metal flowing first';if(campaignActive()&&s===0&&k==='heli'&&b&&b.k!==campaignUnitProducer(s,k))return 'Train helicopters at the Auto plant';let [a,m]=U[k][10]")
    rep("plant:'Builds scout cars.',factory:'Builds supply trucks.',airbase:arrivalHelicopterUnlocked()?'Builds helicopters.':'Helicopter training starts when oil and metal are flowing.'",
        "plant:arrivalHelicopterUnlocked()?'Builds scout cars and helicopters · 3 helicopters total.':'Builds scout cars · helicopters after oil and metal are flowing.',factory:'Builds supply trucks.',airbase:'Existing queued orders only · new helicopters from Auto plant.'")
    rep("built(s,U[k][1])","built(s,campaignUnitProducer(s,k))",2)
    rep("Object.keys(U).some(u=>U[u][1]===k&&!cut('u',u))",
        "Object.keys(U).some(u=>campaignUnitProducer(0,u)===k&&!cut('u',u))||campaignActive()&&k==='airbase'&&built(0,k).some(b=>b.q.length)")
    rep("map(k=>btn('open:'+k,B[k][0],k,{n:built(0,k).reduce((v,b)=>v+b.q.length,0)||null}))",
        "map(k=>btn('open:'+k,campaignActive()&&k==='airbase'?'Legacy airbase':B[k][0],k,{n:built(0,k).reduce((v,b)=>v+b.q.length,0)||null}))")
    rep("for(let k in U)if(U[k][1]===b.k&&k!=='citizen'",
        "for(let k in U)if(campaignUnitProducer(b.s,k)===b.k&&k!=='citizen'")
    rep("if(campaignActive()&&!campaignAllowed('b',b.k))sub='Legacy structure · strategic actions unavailable';",
        "if(campaignActive()&&!campaignAllowed('b',b.k))sub=b.k==='airbase'?campaignBuildingNote('airbase'):'Legacy structure · strategic actions unavailable';")
    # Legacy Train shortcut prioritizes actual old queues over unused old sites.
    rep("const all=built(0,k).filter(b=>b.hp>0),ready=all.filter(",
        "const all=built(0,k).filter(b=>b.hp>0&&(k!=='airbase'||b.q.length)),ready=all.filter(")
    rep("if(!c)return toast('No completed '+(B[k]?.[0]||'production building')+' is ready');choose([c.i])",
        "if(!c)return toast(campaignActive()&&k==='airbase'?'Train helicopters at the Auto plant':'No completed '+(B[k]?.[0]||'production building')+' is ready');choose([c.i])")
    rep("['The helicopter','After the first village and resource base, a nearby available helicopter can deploy selected Paras to dry ground already seen.'],",
        "['The helicopter','After the first village and resource base, a nearby available helicopter can deploy selected Paras to dry ground already seen.'+(campaignActive()?' Train more helicopters at an Auto plant; three total, including queued orders.':'')],")
    return s
