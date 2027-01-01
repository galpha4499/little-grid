"""v45 actual royal escort and final occupation status, UI-only.

No new storyline, cards, automatic orders, path changes, time/save fields,
camera resets or new mechanics. Apply after continuous_onboarding.
"""
from pathlib import Path
MARK='// BHARAT_ROYAL_RESCUE_FEEDBACK_V1'

def apply_royal_rescue_feedback(s):
    if MARK in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:140],s.count(a))
        s=s.replace(a,b,1)
    # Expose the exact shared escort already stored by followRoyalPair; a
    # locator for it must not silently change the king/fort objective itself.
    rep('function supplyTipHtml(a){','''// BHARAT_ROYAL_RESCUE_FEEDBACK_V1 — current escort, no new game state.
function currentRoyalEscort(){
 const X=S.sc;
 if(!X?.royalIntro||S.test||S.prac||!X.dahirSafe||!X.met||X.safe||S.won!=null)return null;
 const p=byId.get(X.escortPara);
 return p&&p.s===0&&p.k==='para'&&p.hp>0&&!p.fly&&!p.boat&&!p.rope?p:null
}
function royalEscortTip(){
 const p=currentRoyalEscort();if(!p||sel.includes(p.i))return '';
 return '<button class=tip data-a=escortlocate aria-label="Select the Para squad escorting the princesses">'+
 svg('<circle cx="12" cy="12" r="7"/><path d="M12 2v5M12 17v5M2 12h5M17 12h5"/>')+
 '<span>Select royal escort<small class=locate-hint>Find the assigned Para squad</small></span></button>'
}
function royalEscortHint(L){
 const p=currentRoyalEscort();if(!p||!L.some(u=>u.i===p.i))return null;
 const h=royalHome();
 if(h&&gap(p,h)<SCEN.home)return 'Escort at the fort · wait for both princesses.';
 return 'Royal escort selected · locate the fort above, then tap it to advance.';
}
function supplyTipHtml(a){''')
    # Prioritize this one mission-specific control while active rather than
    # waiting out the generic news cooldown; never add it during dialogue.
    rep("+(started&&!tut?storyHtml():'')+(mission&&started&&tips",
        "+(started&&!tut?storyHtml():'')+(mission&&started&&!tut&&!mode&&!dlg.open&&!S.dialogue?.length&&!alert&&!bomb?royalEscortTip():'')+(mission&&started&&tips")
    rep("!fresh.length&&!alert&&!bomb&&!(S.sc?.map===1&&!arrivalResourcesReady())?supplyTipHtml(campaignSupplyAdvice())",
        "!fresh.length&&!alert&&!bomb&&!royalEscortTip()&&!(S.sc?.map===1&&!arrivalResourcesReady())?supplyTipHtml(campaignSupplyAdvice())")
    rep("openingParasHint(L)?openingParasHint(L):dug?",
        "openingParasHint(L)?openingParasHint(L):royalEscortHint(L)?royalEscortHint(L):dug?")
    rep("if(v==='locateparas'){if(locateOpeningParas())ui(true);return}",
        """if(v==='locateparas'){if(locateOpeningParas())ui(true);return}
 if(v==='escortlocate'){
  // Only an explicit tap selects the currently assigned escort; no orders.
  const p=currentRoyalEscort();if(p){choose([p.i]);look(p.x,p.y);ui(true)}return
 }""")
    # All mission logic remains in campaignAdvice for existing engine-only
    # tests and to ensure older saves retain their original generic guidance.
    old="if(S.sc?.safe&&S.sc.finalBases?.length&&at?.k==='city'&&at.s===1){let count=S.sc.finalBases.filter(i=>byId.get(i)?.s===0).length;return [at.hp<=0?'Walls down at '+at.name+'. Send Paras or Sindhi spearmen to occupy it.':'Final battle · '+(count+1)+'/'+S.sc.finalBases.length+' · Capture '+at.name,'see:'+at.i]}"
    new="""if(S.sc?.safe&&S.sc.finalBases?.length&&at?.k==='city'&&at.s===1){
 const count=S.sc.finalBases.filter(i=>byId.get(i)?.s===0).length,total=S.sc.finalBases.length;
 let title='Final battle · '+count+'/'+total+' taken';
 const visible=S.reveal||vis[tcell(at.x,at.y)];
 // Use the actual siege accumulator; it resets itself when attackers
 // withdraw or defenders regain numerical superiority. Never predict it.
 if(at.hp<=0){
  if(visible&&at.grab>0){
   title=count+'/'+total+' taken · Occupying '+at.name+' · Hold for ~'+max(1,Math.ceil(3-at.grab))+'s'
  }else{
   const near=visible&&S.u.some(u=>u.s===0&&u.hp>0&&['inf','at','foot','horse'].includes(cls(u.k))&&!u.boat&&!naval(u.k)&&gap(u,at)<78);
   title=count+'/'+total+' taken · Walls down at '+at.name+(near?' · Clear defenders and hold position':' · Send Paras or Sindhi spearmen to occupy it')
  }
 }else title+=' · Capture '+at.name+(visible?' · Walls '+clamp(Math.ceil(at.hp/at.mx*100),1,100)+'%':'');
 return [title,'see:'+at.i]
}"""
    rep(old,new)
    # Keep the original pre-contact royal goal, but explain the real assigned
    # escort and how many princesses are actually inside the safe home radius.
    rep("return g&&at?[g.t,'see:'+at.i]:null;\n}if(S.sc?.map!==1",
        """return g&&at?[g.t,'see:'+at.i]:null;
}if(S.sc?.royalIntro&&S.sc.dahirSafe&&!S.sc.safe&&g&&at){
 if(!S.sc.met)return ['Send Paras to both princesses at the royal village','see:'+at.i];
 const h=royalHome(),ladies=S.u.filter(u=>VIPS.includes(u.k)&&u.s===0&&u.hp>0);
 const saved=h?ladies.filter(u=>gap(u,h)<SCEN.home).length:0;
 const p=byId.get(S.sc.escortPara),valid=p&&p.s===0&&p.k==='para'&&p.hp>0&&!p.fly&&!p.boat&&!p.rope;
 const chase=S.sc.pursuit&&S.sc.pursuitIds?.some(i=>byId.get(i)?.hp>0&&byId.get(i).s===1);
 const title=(chase?'Umayyad pursuit! · ':'Royal carriage · ')+saved+'/2 safe · '+(valid?'Return escort Para to Expedition Fort':'Find a Para escort');
 return g&&at?[title,'see:'+at.i]:null;
}if(S.sc?.map!==1""")
    return s

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve();a.output.write_text(apply_royal_rescue_feedback(a.source.read_text()))
