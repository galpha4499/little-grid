"""v52: align mixed-selection tactical controls with actual executable orders."""
MARK='// BHARAT_COMMAND_DOCK_TRUTH_V1'

def apply_command_dock_truth(s):
    if MARK in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:200],s.count(a))
        s=s.replace(a,b,1)

    rep("const selectableArmy=u=>u?.s===0&&u.hp>0&&!u.q&&!civ(u.k)&&!royalUnit(u);",
        """const selectableArmy=u=>u?.s===0&&u.hp>0&&!u.q&&!civ(u.k)&&!royalUnit(u);
// BHARAT_COMMAND_DOCK_TRUTH_V1 — labels/handlers share the same eligibility.
const groundExplorer=u=>selectableArmy(u)&&!naval(u.k)&&!flies(u.k)&&!u.fly;
const groundFortifier=u=>selectableArmy(u)&&elite(u)&&!u.fly&&!u.boat;
const allExploring=L=>L.length>0&&L.every(u=>u.explore);
const allFortified=L=>L.length>0&&L.every(u=>u.fortified);""")
    rep("let m=mix(L),k=m[0][0],hp=L.reduce",
        "let ex=L.filter(groundExplorer),ft=L.filter(groundFortifier),m=mix(L),k=m[0][0],hp=L.reduce")
    rep("L.every(u=>u.explore)?'Exploring. Tap the ground to take back control.':",
        "allExploring(ex)?(ex.length<L.length?'Ground units exploring. Tap the ground to take back control.':'Exploring. Tap the ground to take back control.'):")
    rep("if(L.some(elite))a+=btn('fortify',L.filter(elite).every(u=>u.fortified)?'Leave fortification':'Fortify','wall',{on:L.filter(elite).every(u=>u.fortified)});if(L.some(u=>!civ(u.k)&&!naval(u.k)&&!flies(u.k)))a+=btn('explore',L.every(u=>u.explore)?'Stop exploring':'Explore','scout',{on:L.every(u=>u.explore)})",
        "if(ft.length)a+=btn('fortify',allFortified(ft)?'Leave fortification':'Fortify','wall',{on:allFortified(ft)});if(ex.length)a+=btn('explore',allExploring(ex)?'Stop exploring':'Explore','scout',{on:allExploring(ex)})")
    rep("else if(v==='fortify'){let L=units().filter(u=>elite(u)&&!u.fly&&!u.boat),on=!L.every(u=>u.fortified);",
        "else if(v==='fortify'){let L=units().filter(groundFortifier);if(!L.length)return toast('Select grounded special forces');let on=!allFortified(L);")
    rep("else if(v==='explore'){let L=units().filter(u=>!civ(u.k)&&!naval(u.k)&&!flies(u.k)&&!u.fly);if(!L.length)return;let on=L.every(u=>u.explore);",
        "else if(v==='explore'){let L=units().filter(groundExplorer);if(!L.length)return toast('Select ground army units to explore');let on=allExploring(L);")
    rep("else if(v==='home'){let L=units(),c=nearest(cities(0),L[0].x,L[0].y)?.o;if(c)send(L,c.x,c.y+50,'move')}",
        """else if(v==='home'){
  const L=units().filter(u=>u.hp>0&&!waitingVIP(u)&&!waitingEngineer(u)&&u.k!=='van');
  if(!L.length)return toast('No selected units can fall back yet');
  const c=nearest(cities(0),L[0].x,L[0].y)?.o;
  if(!c)return toast('No friendly settlement to fall back to');
  // Explicit movement replaces exploration, as with an ordinary ground tap.
  for(const u of L){u.explore=0;u.xgoal=null}
  send(L,c.x,c.y+50,'move');view.ord=S.t;toast('Falling back to '+c.name);ui(true)
 }""")
    return s
