"""Contextual campaign logistics guidance. No resource, unit or timing changes."""
from pathlib import Path

def apply_resource_guidance(s):
    if 'BHARAT_RESOURCE_GUIDANCE_V1' in s:
        return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:120],s.count(a))
        s=s.replace(a,b,1)
    rep("function covered(x,y){", r"""// BHARAT_RESOURCE_GUIDANCE_V1
// Advice only: use current structures/crews and existing Build/Connect actions.
const SUPPLY_SOURCE={oil:'well',metal:'mine',food:'farm',timber:'camp'}
const SUPPLY_LOW={oil:55,metal:70,food:70,timber:80,wealth:80}
function supplyBuild(k,n=N(0)){
 let problem=why(0,'b',k),title=B[k][0],spot={well:' on a dark oil patch',mine:' beside rock',farm:' inside a village',camp:' beside trees'}[k]||'';
 if(!problem)return ['Build '+title+spot,'b:'+k];
 let store=built(0,'store')[0],needed=lacks(n,cost(0,'b',k));
 if(store&&needed.length&&needed.every(r=>['food','timber','metal','oil'].includes(r))&&n.res.wealth>=Math.round(n.price[needed[0]]||100)&&!n.embargo)return ['Buy '+needed[0]+' at a storehouse to build '+title,'see:'+store.i];
 return [title+': '+problem,'see:'+(royalHome()?.i||0)]
}
function supplySourceAdvice(r,early=false){
 let n=N(0),k=SUPPLY_SOURCE[r];if(!k)return null;
 let list=mine(0,k).filter(b=>b.hp>0),low=n.res[r]<SUPPLY_LOW[r];
 if(!list.length)return early||low?supplyBuild(k,n):null;
 let finished=list.filter(b=>b.done>=1),live=finished.filter(b=>ships(b)&&S.u.some(u=>u.s===0&&u.hp>0&&u.o?.a==='work'&&u.o.id===b.i&&u.at));
 if(live.length){
  if(!low)return null;
  let open=live.find(b=>workers(b)<slots(b));
  if(open)return ['Low '+r+' · send another worker group here','see:'+open.i];
  let store=built(0,'store')[0];
  if(store&&n.res.wealth>=Math.round(n.price[r]||100)&&!n.embargo)return ['Low '+r+' · buy 100 at the storehouse','see:'+store.i];
  if(!why(0,'b',k))return supplyBuild(k,n);
  return [RNAME[r]+' low · production running; conserve stock','see:'+live[0].i]
 }
 let staff=finished.find(b=>ships(b)&&workers(b)>0);
 if(staff)return [B[k][0]+' · crew on the way','see:'+staff.i];
 let linked=finished.find(b=>ships(b));
 if(linked){
  let label=k==='well'?'an engineer':'a worker';
  return [B[k][0]+' · select '+label+' group, then tap here','see:'+linked.i]
 }
 if(finished.length){
  let store=built(0,'store')[0];
  return store?[B[k][0]+' · tap Connect and select a storehouse','see:'+finished[0].i]:supplyBuild('store',n)
 }
 let next=list[0],assigned=S.u.some(u=>u.s===0&&u.hp>0&&u.o?.a==='build'&&u.o.id===next.i);
 return [B[k][0]+(assigned?' under construction · let the crew finish':' unfinished · select a crew, then tap the site'),'see:'+next.i]
}
function campaignSupplyAdvice(r){
 if(!campaignActive()||S.won!=null||S.sc.complete||openingLocked()||S.sc.map===1&&!S.sc.secured[0])return null;
 let early=S.sc.map!==1||S.sc.map===1&&!arrivalResourcesReady(),n=N(0);
 if(r){
  if(r==='wealth'){let store=built(0,'store')[0];return n.res.wealth<SUPPLY_LOW.wealth&&store?['Low wealth · sell surplus goods at the storehouse','see:'+store.i]:null}
  return supplySourceAdvice(r,early&&['oil','metal'].includes(r))
 }
 // Keep the Map 1 objective on the three commissioned works until complete.
 if(S.sc.map===1&&!arrivalResourcesReady()){
  for(let k of ['oil','metal'])if(!arrivalResourceReady(SUPPLY_SOURCE[k]))return supplySourceAdvice(k,true);
  let b=mine(0,'barracks')[0];return b?['Military base under construction · let the crew finish','see:'+b.i]:supplyBuild('barracks',n)
 }
 // Urgent low stocks first; otherwise establish both oil and metal production.
 for(let k of ['oil','metal','food','timber','wealth'])if(n.res[k]<SUPPLY_LOW[k]){
  let a=k==='wealth'?campaignSupplyAdvice(k):supplySourceAdvice(k);if(a)return a
 }
 for(let k of ['oil','metal'])if(early&&!mine(0,SUPPLY_SOURCE[k]).some(b=>b.done>=1&&ships(b)&&workers(b)>0)){
  let a=supplySourceAdvice(k,true);if(a)return a
 }
 return null
}
function covered(x,y){""")
    rep("Engineers, work with the farmers and timber workers. Rebuild the walls. Restore production and bring the workshops to life.",
        "Engineers, work with the farmers and timber workers. We will start the oil well, mine and military base. Keep the well and mine staffed and connected to a storehouse.")
    rep("narrative('Major Meghnadh','Scouts report a royal party surrounded by the invading force. Dahir’s scattered guards have joined us. Bring the king out alive.')",
        "narrative('Major Meghnadh','Scouts report a royal party surrounded by the invading force. Dahir’s scattered guards have joined us. Bring the king out alive.');narrative('Expedition engineer','Use Build: Oil well on a dark oil patch; Mine beside rock. Send engineers to the well and workers to the mine; connect both to a storehouse.')")
    # Keep the main mission visible. Show one compact supply action when no story/lesson/battle message is competing.
    rep("function ui(force){", """function supplyTipHtml(a){
 if(!a)return '';
 return tipButton('Supply · '+a[0]).replace('data-a=tips','data-a="supply:'+a[1]+'"')
}
function ui(force){""")
    rep("+(started&&!tut?storyHtml():'')+(fresh.map",
        "+(started&&!tut?storyHtml():'')+(mission&&started&&tips&&!tut&&!mode&&!dlg.open&&!S.dialogue?.length&&!fresh.length&&!alert&&!bomb&&!(S.sc?.map===1&&!arrivalResourcesReady())?supplyTipHtml(campaignSupplyAdvice()):'')+(fresh.map")
    # In map 1, the existing mission controls resource building during commissioned works; no second hint.
    # After completion the mission remains untouched. Keep UI actions driven by the tapped control.
    rep("if(S.sc?.map===1)return g&&at?[g.t,g.action?.()||'see:'+at.i]:null;",
        "if(S.sc?.map===1){let s=g?.action===arrivalResourceAdvice?campaignSupplyAdvice():null;return g&&at?s?['Oil and metal · '+s[0],s[1]]:[g.t,g.action?.()||'see:'+at.i]:null;}")
    # Context-specific resource tap preserves original income, with extra actionable plain guidance only when relevant.
    rep("else if(v==='res'){let c=comCap(n);toast(RNAME[k]+' +'+Math.round(n.rate[k])+' every 30s'+(k==='know'?', no limit':n.raw[k]>=c?'. At the commerce limit of '+Math.round(c):'. Limit '+Math.round(c)))}",
        "else if(v==='res'){let c=comCap(n),s=campaignSupplyAdvice(k);toast(RNAME[k]+' +'+Math.round(n.rate[k])+' every 30s'+(s?' · '+s[0]:k==='know'?', no limit':n.raw[k]>=c?'. At the commerce limit of '+Math.round(c):'. Limit '+Math.round(c)))}\n else if(v==='supply'&&campaignActive()){if(k==='b'&&['well','mine','farm','camp','store','barracks'].includes(q)){choose([]);doBuild(q)}else if(k==='see'){let o=byId.get(+q);if(o&&o.s===0&&o.hp>0){choose([o.i]);look(o.x,o.y)}}}")
    return s

if __name__=='__main__':
    p=Path('bharat/index.html');p.write_text(apply_resource_guidance(p.read_text()))
