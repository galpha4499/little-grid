"""Campaign-only restricted production and controls; preserve existing save objects and test ground."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_CAMPAIGN_SCOPE_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a[:150],s.count(a))
        s=s.replace(a,b,1)
    rep("const CUT={u:['troops'],b:['tower','liberty','collider','space','smelter','deep','library','univ'],t:['inf','arm','art','nav','tax','pat','workT','oilT']},cut=(type,k)=>", """// BHARAT_CAMPAIGN_SCOPE_V1: explicit allowed production; legacy structures remain inspectable.
const campaignActive=()=>!!S?.sc&&!S.test&&!S.prac
const CAMPAIGN_BUILD=['city','farm','camp','mine','store','well','barracks','fort','wall','gate','coal','power','pylon','plant','factory','airbase']
const campaignAllowed=(type,k)=>type==='b'?CAMPAIGN_BUILD.includes(k):type==='u'?EXPEDITION_TRAIN.includes(k)||SINDH_TRAIN.includes(k)&&S.sc?.map!==1&&!!S.sc.safe:type==='t'?['stone','age'].includes(k):type==='sch'
const CUT={u:['troops'],b:['tower','liberty','collider','space','smelter','deep','library','univ'],t:['inf','arm','art','nav','tax','pat','workT','oilT']},cut=(type,k)=>campaignActive()?!campaignAllowed(type,k):""")
    rep("if(cut(type,k))return 'Left out of this version'","if(cut(type,k))return campaignActive()?'Not available in the Sindh campaign':'Left out of this version'")
    # An existing queued item is preserved and can be cancelled/refunded, but cannot produce forbidden new objects.
    rep("function complete(b,q){\n let n=N(b.s),s=b.s","function complete(b,q){\n if(campaignActive()&&!campaignAllowed(q.ty,q.k))return;\n let n=N(b.s),s=b.s")
    rep("if(b.q.length&&!c?.as||b.q.length&&WAR.includes(b.k)){let q=b.q[0];q.t+=","if(b.q.length&&!c?.as||b.q.length&&WAR.includes(b.k)){let q=b.q[0];if(campaignActive()&&!campaignAllowed(q.ty,q.k))return;q.t+=")
    # All new strategic actions are blocked at their engine entry point, not merely hidden by UI.
    rep("function launch(b,k,x,y){\n","function launch(b,k,x,y){\n if(campaignActive())return 'Strategic launches are not available in this campaign';\n")
    rep("function whyStrike(s,k){\n","function whyStrike(s,k){\n if(campaignActive())return 'Strategic AI actions are not available in this campaign';\n")
    rep("function sortie(b,p,t){if(!t","function sortie(b,p,t){if(campaignActive())return false;if(!t")
    rep("function impact(m){\n","function impact(m){\n if(campaignActive())return;\n")
    # Existing strategic and disallowed production facilities remain visible, but are not a gameplay menu.
    rep("if(b.planes)a=btn('air:'","if(b.planes&&!campaignActive())a=btn('air:'")
    rep("if(b.k==='data'){let m=n.mind||0;","if(b.k==='data'&&!campaignActive()){let m=n.mind||0;")
    rep("if(b.miss){a+=order_('m'","if(b.miss&&!campaignActive()){a+=order_('m'")
    rep("if(expeditionHQ(b))sub='Expedition headquarters", "if(campaignActive()&&!campaignAllowed('b',b.k))sub='Legacy structure · strategic actions unavailable';\n  if(expeditionHQ(b))sub='Expedition headquarters")
    rep("else if(v==='air'){mode={m:'air',b:+k};ui(true)}else if(v==='launch'){mode={m:'launch',k,b:b.i,x:0,y:0};ui(true)}","else if(v==='air'){if(campaignActive())return toast('Aircraft strikes are not available in this campaign');mode={m:'air',b:+k};ui(true)}else if(v==='launch'){if(campaignActive())return toast('Strategic launches are not available in this campaign');mode={m:'launch',k,b:b.i,x:0,y:0};ui(true)}")
    rep("if(LITE)body+='<p>Each new age raises your population limit, lets you found more cities, widens your border and opens new units.</p>';","if(campaignActive())body+='<p>Improve settlement administration to expand population and city capacity. Train research engineers at the fort and use mined metal to upgrade walls. New strategic technologies remain unavailable.</p>';else if(LITE)body+='<p>Each new age raises your population limit, lets you found more cities, widens your border and opens new units.</p>';")
    # Retain the age key and civic capacity mechanics, but do not announce strategic technology or convert legacy tanks.
    rep("if(q.k==='age'){if(LITE)n.lv.mil=n.lv.civ=2*(age(n)+1);say(-1,", "if(q.k==='age'){if(LITE)n.lv.mil=n.lv.civ=2*(age(n)+1);if(campaignActive())say(s,'Settlement administration expanded · more people and towns',b.x,b.y,'lab');else say(-1,")
    rep("if(age(n)===1)for(let u of S.u)if(u.s===s&&u.k==='tank')","if(!campaignActive()&&age(n)===1)for(let u of S.u)if(u.s===s&&u.k==='tank')")
    rep("'<div class=row><h2>Expedition research</h2><button class=btn data-a=close aria-label=\"Close\">✕</button></div><p>'+AGES[A]+' Age'", "'<div class=row><h2>Expedition research</h2><button class=btn data-a=close aria-label=\"Close\">✕</button></div><p>'+(campaignActive()?'Settlement capacity '+(A+1):AGES[A]+' Age')")
    rep("q.ty==='t'?T[q.k][0]:q.k||q.ty","q.ty==='t'?campaignActive()&&q.k==='age'?'Settlement administration':T[q.k][0]:q.k||q.ty")
    rep("<strong>Advance to the '+AGES[A+1]+' Age</strong>","<strong>'+(campaignActive()?'Expand settlement administration':'Advance to the '+AGES[A+1]+' Age')+'</strong>")
    rep("(w||T.age[5])","(w||(campaignActive()?'Raises population and city capacity. No new strategic technology.':T.age[5]))")
    rep("['Enter the next age','library']","[campaignActive()?'Expand settlement administration':'Enter the next age','library']")
    rep("st('Age',AGES[age(n)])","st(campaignActive()?'Settlement capacity':'Age',campaignActive()?age(n)+1:AGES[age(n)])")
    rep("r('Age',n=>AGES[age(n)])","r(campaignActive()?'Settlement capacity':'Age',n=>campaignActive()?age(n)+1:AGES[age(n)])")
    # Keep the existing engine definitions but don't advertise forbidden campaign products via structure descriptions.
    rep("const nameB=b=>b.sea", """const campaignBuildingNote=k=>campaignActive()?({barracks:'Trains Paras, missile teams and allied Sindhi troops.',plant:'Builds scout cars.',factory:'Builds supply trucks.',airbase:'Builds helicopters.',fort:'Defends the expedition and trains engineers.'}[k]||B[k][7]):B[k][7]
const nameB=b=>b.sea""")
    rep("B[mode.k][7]));a=''}","campaignBuildingNote(mode.k)));a=''}")
    rep("B[b.k][7]\n  if(campaignActive()", "campaignBuildingNote(b.k)\n  if(campaignActive()")
    # Do not recommend a forbidden late-game building when the campaign has no current mission hint.
    rep("if(!k('data'))return b('data','Build a data centre')","if(campaignActive())return '';if(!k('data'))return b('data','Build a data centre')")
    p.write_text(s)
