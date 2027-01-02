"""v47 truthful campaign controls: protected objective razing and locked intro.

No combat, core simulation, plot, camera framing, save fields, resource or
order rule changes. A destructive UI command may not remove a required
campaign objective; ordinary owned structures retain their existing action.
"""
from pathlib import Path
MARK='// BHARAT_CAMPAIGN_UI_GUARDRAILS_V1'

def apply_campaign_ui_guardrails(s):
    if MARK in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:150],s.count(a))
        s=s.replace(a,b,1)

    # Required villages are currently friendly from campaign start; deleting
    # one bypasses combat and makes arrivalStory declare immediate defeat.
    # Captured final strongholds are tracked by ID for the remaining count.
    rep('function ui(force){\n if(!S)return;let n=N(0),cap=comCap(n)',
        '''// BHARAT_CAMPAIGN_UI_GUARDRAILS_V1 — protect only the stated mission objects.
function razeProblem(b){
 if(!b||!b.q||b.s!==0)return 'Only your own structures can be razed';
 if(campaignActive()){
  const X=S.sc;
  if(expeditionHQ(b)||X.hq===b.i)return 'The Expedition Fort is a required campaign objective';
  if(X.villages?.includes(b.i))return 'Protect the required village; it cannot be razed';
  if(X.fort===b.i)return 'The fortified royal village is a required campaign objective';
  if(X.finalBases?.includes(b.i))return 'This stronghold counts towards the campaign objective';
 }
 if(b.cap0)return 'A capital cannot be razed';
 if(b.k==='city'&&cities(0).length<2)return 'You cannot raze your last city';
 return ''
}
function ui(force){
 if(!S)return;let n=N(0),cap=comCap(n),openingHud=started&&openingLocked()&&!dlg.open;
 // Narration locks action input. Leave the resource readouts and minimap
 // visible for orientation, but do not advertise disabled commands.
 $('#top').classList.toggle('opening-stock',openingHud);
 $('#mini').classList.toggle('opening-map',openingHud);
 $('#stat').hidden=openingHud''')
    rep("'<button data-a=\"res:'+r+'\" class=\"'+(n.raw[r]>=cap?'cap':'')",
        """'<button data-a="res:'+r+'"'+(openingHud?' disabled':'')+' class="'+(n.raw[r]>=cap?'cap':'')""")
    rep("mission=started&&(!tut||tut.goal)?campaignAdvice():null",
        "mission=started&&!openingHud&&(!tut||tut.goal)?campaignAdvice():null")
    rep("||(!mission&&(tut?tut.goal:tips)&&!mode&&started?",
        "||(!mission&&!openingHud&&(tut?tut.goal:tips)&&!mode&&started?")
    rep("$('#panel').hidden=!h;$('#side').hidden=!!h",
        "$('#panel').hidden=openingHud||!h;$('#side').hidden=openingHud||!!h")
    rep("(b.cap0?'':'<button data-a=raze>Raze</button>')+X)",
        "(razeProblem(b)?'':'<button data-a=raze>Raze</button>')+X)")
    old="""else if(v==='raze'){page('Raze this building?','<p>'+(b.k==='city'?b.name:B[b.k][0])+' will be removed. Nothing is refunded.</p><div class=row><button class="btn big" data-a=close>Keep it</button><button class="btn big" data-a="razeyes:'+b.i+'">Raze</button></div>')}
 else if(v==='razeyes'){let c=byId.get(+k);if(c){if(c.k==='city'&&cities(0).length<2){dlg.close();return toast('You cannot raze your last city')}byId.delete(c.i);S.b=S.b.filter(q=>q!==c);block();S.stale=1;sel=[]}dlg.close();ui(true)}"""
    new="""else if(v==='raze'){const problem=razeProblem(b);if(problem)return toast(problem);
  page('Raze this building?','<p>'+productionHtmlSafe(b.k==='city'?b.name:B[b.k][0])+' will be removed. Nothing is refunded.</p><div class=row><button class="btn big" data-a=close>Keep it</button><button class="btn big" data-a="razeyes:'+b.i+'">Raze</button></div>','raze-confirm');dlg.dataset.razeTarget=String(b.i)
 }
 else if(v==='razeyes'){
  // A stale/doubled button or changed ownership may not destroy the wrong
  // object. The user must have explicitly opened this exact confirmation.
  if(!dlg.open||dlg.dataset.k!=='raze-confirm'||dlg.dataset.razeTarget!==String(k))return;
  const c=byId.get(+k),problem=razeProblem(c);if(problem){dlg.close();return toast(problem)}
  byId.delete(c.i);S.b=S.b.filter(q=>q!==c);block();S.stale=1;sel=[];dlg.close();ui(true)
 }"""
    rep(old,new)
    # A title without an active game is not dismissible. Do not offer a
    # decorative cross which just immediately reopens the same title.
    rep("function page(title,body,k=''){dlg.dataset.k=k||{'How to play':'help',Report:'report'}[title]||'';dlg.innerHTML='<div class=row><h2>'+title+'</h2><button class=btn data-a=close aria-label=\"Close\">✕</button></div>'+body;",
        """function page(title,body,k=''){dlg.dataset.k=k||{'How to play':'help',Report:'report'}[title]||'';
 const closeOK=k!=='start'||!!(started&&S&&S.won==null&&!S.sc?.complete);
 dlg.innerHTML='<div class=row><h2>'+title+'</h2>'+(closeOK?'<button class=btn data-a=close aria-label="Close">✕</button>':'')+'</div>'+body;""")
    rep("else if(v==='close'){if(!(S.sc?.map===1&&S.sc.complete))dlg.close()}",
        """else if(v==='close'){if(dlg.dataset.k==='start'&&(!started||S.won!=null))return;if(!(S.sc?.map===1&&S.sc.complete))dlg.close()}""")
    # Exact existing controls and engineering release; no changes to story.
    rep("['Controls','Drag the map and pinch or scroll to zoom. Select a unit, then tap open ground to move or an enemy to attack. Hold or drag to select a group.']",
        """['Controls','Touch: drag the map, pinch to zoom, tap a unit then ground or an enemy. Hold and drag to box-select. Mouse: right-drag the map, scroll to zoom, left-drag a selection box, and right-click to order selected units.']""")
    rep("Engineers stay in the fort until the first village is safe. Local crews",
        "Engineers stay in the fort until the first village is safe and the rebuilding dialogue is complete. Local crews")
    rep('</style></head>','''/* BHARAT_CAMPAIGN_UI_GUARDRAILS_V1: locked narration has an informational HUD. */
.opening-stock #res button[disabled]{opacity:1;cursor:default;pointer-events:none}
#mini.opening-map{pointer-events:none}
</style></head>''')
    return s

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve();a.output.write_text(apply_campaign_ui_guardrails(a.source.read_text()))
