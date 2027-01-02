"""Keep the chosen helicopter through preview and confirmation, not a moving nearest match."""
def apply_rope_selected_craft(s):
    if 'BHARAT_SELECTED_CRAFT_V1' in s:
        return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    rep("function ropePlan(L){","""// BHARAT_SELECTED_CRAFT_V1: optional restriction, never an eligibility override.
function ropePlan(L,craftIds=null){""")
    rep("for(let h of ropeHelis()){\n  let nearby=", """for(let h of ropeHelis()){
  if(craftIds&&!craftIds.includes(h.i))continue;
  let nearby=""")
    rep("function ropeDrop(L,x,y){\n let plan=ropePlan(L);", """function ropeDrop(L,x,y,craftIds=null){
 let plan=ropePlan(L,craftIds);""")
    rep("function airdrop(L,x,y){let ropes=ropeDrop(L,x,y),","function airdrop(L,x,y,craftIds=null){let ropes=ropeDrop(L,x,y,craftIds),")
    rep(""" const plan=ropePlan(P),selectedCraftOK=explicit.length||H.includes(plan?.h);
 if(plan&&selectedCraftOK)return""",""" const plan=ropePlan(P,explicit.length?null:H.map(h=>h.i));
 if(plan)return""")
    rep(" else if(plan&&!selectedCraftOK)reason='Another helicopter is nearer · select the Paras to deploy';\n","")
    rep("plan=ropePlan(groups),\n ready=!!plan","plan=ropePlan(groups,[m.craft]),\n ready=!!plan")
    rep("const n=airdrop(r.groups,mode.x,mode.y),deployed=","const n=airdrop(r.groups,mode.x,mode.y,[mode.craft]),deployed=")
    return s
