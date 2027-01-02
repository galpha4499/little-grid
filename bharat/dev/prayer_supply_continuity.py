"""Campaign prayer assignment preserves active essential supply when alternatives exist."""
def apply_prayer_supply_continuity(s):
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:90],s.count(a))
        s=s.replace(a,b,1)
    rep("let list=prayersAt(c),cap=prayerLimit(c),start=list.length",
        """let list=prayersAt(c),cap=prayerLimit(c),start=list.length
 // BHARAT_PRAYER_SUPPLY_CONTINUITY_V1 — preserve existing worship choice, prefer spare labour first.
 const liveBefore=add&&campaignActive()?{oil:0,metal:0}:null;
 if(liveBefore)for(const u of S.u){const r=liveSupplyWorker(u);if(r)liveBefore[r]++}""")
    rep("if(!people.length)return toast('Train a citizen or move one closer')\n  while(amount--&&people.length&&list.length<cap)",
        """if(!people.length)return toast('Train a citizen or move one closer')
  if(liveBefore){
   const active={...liveBefore},priority=[],reserve=[];
   for(const u of people){const r=liveSupplyWorker(u);if(r&&active[r]<=1)reserve.push(u);else{priority.push(u);if(r)active[r]--}}
   people=priority.concat(reserve)
  }
  while(amount--&&people.length&&list.length<cap)""")
    rep("toast('Assigned to prayer · '+list.length+'/'+cap)",
        """const stopped=liveBefore?Object.keys(liveBefore).filter(r=>liveBefore[r]>0&&!S.u.some(u=>liveSupplyWorker(u)===r)):[];
 toast('Assigned to prayer · '+list.length+'/'+cap+(stopped.length?' · '+stopped.map(r=>RNAME[r]).join(' and ')+' crew reassigned; restaff to restore supply':''))""")
    rep("Assignments use idle citizens first, then nearby workers.</p>",
        "Assignments use idle citizens first, then nearby workers.'+(campaignActive()?' Keep oil and metal crews working when possible.':'')+'</p>")
    return s
