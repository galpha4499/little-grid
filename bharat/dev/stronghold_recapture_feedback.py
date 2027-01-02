"""Explain existing campaign capture and recapture status without changing simulation."""
def apply_stronghold_recapture_feedback(s):
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)
    rep("N(s).res.wealth+=80;say(-1,(s?''+nameOf(1)+' has taken ':'You have taken ')+b.name+(b.cap0?', a capital!':'. Assimilating for 60s'),b.x,b.y,s?'war':'lab');block()",
        """N(s).res.wealth+=80;
 // BHARAT_STRONGHOLD_RECAPTURE_FEEDBACK_V1 — report the existing owner transition, not a new event.
 const returningCamp=campaignActive()&&S.sc?.safe&&S.sc.finalBases?.includes(b.i)&&old===0&&s===1;
 say(-1,returningCamp?'Invaders retook: '+b.name+' · '+S.sc.finalBases.filter(i=>byId.get(i)?.s===0).length+'/'+S.sc.finalBases.length+' taken':(s?''+nameOf(1)+' has taken ':'You have taken ')+b.name+(b.cap0?', a capital!':'. Assimilating for 60s'),b.x,b.y,s?'war':'lab');block()""")
    rep("function campaignAdvice(){",
        """function campSecuringStatus(b){
 if(!campaignActive()||!S.sc?.safe||!S.sc.finalBases?.includes(b.i)||b.s!==0||!(b.as>0))return null;
 const threat=b.grab>0&&(S.reveal||vis[tcell(b.x,b.y)]);
 return threat?'Being retaken · secure the camp':'Securing · '+Math.ceil(b.as)+'s · can be retaken';
}
function campaignAdvice(){""")
    rep("const count=S.sc.finalBases.filter(i=>byId.get(i)?.s===0).length,total=S.sc.finalBases.length;\n let title='Final battle · '+count+'/'+total+' taken';",
        """const count=S.sc.finalBases.filter(i=>byId.get(i)?.s===0).length,total=S.sc.finalBases.length;
 const threatened=S.sc.finalBases.map(i=>byId.get(i)).filter(b=>b?.s===0&&b.as>0&&b.grab>0&&(S.reveal||vis[tcell(b.x,b.y)])).sort((a,b)=>b.grab-a.grab)[0];
 if(threatened)return [count+'/'+total+' taken · '+threatened.name+' being retaken · Hold the camp','see:'+threatened.i];
 let title='Final battle · '+count+'/'+total+' taken';""")
    rep("b.as?'Assimilating · '+Math.ceil(b.as)+'s':w?workers(b)",
        "b.as?(campSecuringStatus(b)||'Assimilating · '+Math.ceil(b.as)+'s'):w?workers(b)")
    return s
