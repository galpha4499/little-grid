"""v46 production menu clarity: explicit existing worker roles and true queue status.

UI-only: no new unit, construction/research rules, prices, durations,
spawn behavior, save fields or automatic orders. Apply after v45 UI layers.
"""
from pathlib import Path
MARK='// BHARAT_PRODUCTION_MENU_CLARITY_V1'

def apply_production_menu_clarity(s):
    if MARK in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:140],s.count(a))
        s=s.replace(a,b,1)
    # Existing six-slot queue limit is enforced by order(); the button must
    # reflect it before the player taps, not only show a failure toast.
    rep("const order_=(ty,k,b,label,pic)=>cut(ty,k)?'':btn('q:'+ty+':'+k,label,pic,{c:cost(0,ty,k),off:!!why(0,ty,k,b)})",
        "const order_=(ty,k,b,label,pic)=>cut(ty,k)?'':btn('q:'+ty+':'+k,label,pic,{c:cost(0,ty,k),off:b.q.length>=6||!!why(0,ty,k,b)})")
    rep("function queueHtml(b){return b.q.map((q,i)=>",
        '''// BHARAT_PRODUCTION_MENU_CLARITY_V1 — describe the existing production slot.
function campaignQueueName(b,q){
 if(q.ty==='u'&&q.k==='citizen')return b.k==='city'&&!expeditionHQ(b)?'Sindhi villagers':'Engineers';
 if(q.ty==='u')return U[q.k]?.[0]||'Unit';
 if(q.ty==='sch')return 'Research engineer';
 if(q.ty==='t')return q.k==='age'?'Settlement administration':T[q.k]?.[0]||'Upgrade';
 if(q.ty==='l')return TRACK[q.k]?.[0]||'Research';
 if(q.ty==='m')return MISSILE[q.k]?.[0]||'Production';
 if(q.ty==='sat')return 'Satellite';
 if(q.ty==='ai')return 'Computer project';
 return 'Order'
}
function queuePercent(q){return clamp(Math.floor((q.t/max(.01,q.T))*20)*5,0,100)}
const productionHtmlSafe=v=>String(v).replace(/[<>&"']/g,c=>({'<':'&lt;','>':'&gt;','&':'&amp;','"':'&quot;',"'":'&#39;'}[c]));
function campaignQueueStatus(b){
 if(!campaignActive()||!b.q.length)return null;
 const q=b.q[0],c=cityOf(b),name=campaignQueueName(b,q),
 waiting=b.off>0||LOAD[b.k]&&!(b.pw>0)||c?.as&&!WAR.includes(b.k)||!campaignAllowed(q.ty,q.k);
 return 'Queue '+b.q.length+'/6'+(b.q.length>=6?' full':'')+' · '+name+' '+queuePercent(q)+'%'+(waiting?' · paused':'')
}
function queueHtml(b){
 if(campaignActive()&&b.q.length)return b.q.map((q,i)=>{
  const name=productionHtmlSafe(campaignQueueName(b,q)),
   pic=q.ty==='u'&&q.k==='citizen'&&b.k==='city'&&!expeditionHQ(b)?'village1':q.ty==='u'||q.ty==='m'?q.k:q.ty==='sch'?'citizen':q.ty==='sat'?'sat':q.ty==='ai'?'data':q.k==='shield'?'shield':'lab';
  return '<button class="act q q-label" data-a="cancel:'+i+'" aria-label="Cancel '+name+'" title="Cancel '+name+'">'+
   '<canvas width=72 height=72 data-p="'+pic+'"></canvas><span class="queue-name">'+name+'</span><small class="queue-status">'+
   (i?'Queued':queuePercent(q)+'%')+' · Cancel</small><u><i style="width:'+(i?0:queuePercent(q))+'%"></i></u></button>'
 }).join('')+'<div class=sep></div>';
 return b.q.map((q,i)=>''')
    # The existing generic 'Worker group' button may silently switch worker
    # type based on whichever city has the shortest queue. Role buttons use
    # the same citizen order and completion logic, but explicit destinations.
    rep('function buildMenu(){',
        '''function roleTrainingCity(role){
 if(!['engineer','villager'].includes(role))return null;
 return cities(0).filter(c=>c.hp>0&&c.done>=1&&!c.as&&(role==='engineer'?expeditionHQ(c):!expeditionHQ(c)))
 .sort((a,b)=>a.q.length-b.q.length||a.i-b.i)[0]||null
}
function roleTrainingName(role){return role==='engineer'?'Engineers':'Sindhi villagers'}
function roleTrainingReason(role,c=roleTrainingCity(role)){
 if(!c)return role==='engineer'?'No expedition fort is ready':'No civilian town is ready';
 if(c.q.length>=6)return 'The queue is full';
 return why(0,'u','citizen',c)
}
function campaignTrainingButtons(){
 return ['engineer','villager'].map(role=>{
  const c=roleTrainingCity(role),name=roleTrainingName(role);
  return btn('train-role:'+role,name,role==='engineer'?'citizen':'village1',{c:cost(0,'u','citizen'),off:!!roleTrainingReason(role,c),n:c?.q.length||null})
 }).join('')
}
function trainCampaignRole(role){
 if(!campaignActive()||!['engineer','villager'].includes(role))return;
 const c=roleTrainingCity(role),problem=roleTrainingReason(role,c);
 if(problem)return toast(problem);
 if(!order(c,'u','citizen'))return toast('Production unavailable');
 toast('Queued '+roleTrainingName(role)+' at '+c.name);ui(true)
}
function buildMenu(){''')
    rep("h=headline('citizen','Train','Population '+popOf(0)+' of '+popCap(n),null,X);a=btn('train','Worker group','citizen',{c:cost(0,'u','citizen'),off:!!why(0,'u','citizen')})+",
        """h=headline('citizen','Train','Population '+popOf(0)+' of '+popCap(n)+(campaignActive()?' · Engineers: fort · Villagers: towns':''),null,X);a=(campaignActive()?campaignTrainingButtons():btn('train','Worker group','citizen',{c:cost(0,'u','citizen'),off:!!why(0,'u','citizen')}))+""")
    rep("if(expeditionHQ(b))sub='Expedition headquarters · '+Math.ceil(b.hp)+' health · engineers and light vehicles';",
        """if(expeditionHQ(b))sub='Expedition headquarters · '+Math.ceil(b.hp)+' health · engineers and light vehicles';
  sub=campaignQueueStatus(b)||sub;""")
    old="""else if(v==='q'){if(k==='ai')q=+q;let w=why(0,k,q,b);if(w)return toast(w);if(b.q.length>=6)return toast('The queue is full');order(b,k,q);if(k==='u'&&!told.has(q)){told.add(q);toast(U[q][11])}ui()}
 else if(v==='cancel'){cancel(b,+k);ui()}
 else if(v==='train'){let c=cities(0).filter(c=>!c.as).sort((a,b)=>a.q.length-b.q.length)[0],w=c?why(0,'u','citizen',c):'No city is ready';if(w)return toast(w);order(c,'u','citizen');toast('Training a citizen in '+c.name)}"""
    new="""else if(v==='q'){if(!b?.q)return toast('Select a production building');if(k==='ai')q=+q;let w=why(0,k,q,b);if(w)return toast(w);if(b.q.length>=6)return toast('The queue is full');if(!order(b,k,q))return toast('Production unavailable');
 if(campaignActive()){const label=campaignQueueName(b,b.q.at(-1));if(k==='u'&&!told.has(q)){told.add(q);toast('Queued '+label+' · '+U[q][11])}else toast('Queued '+label)}else if(k==='u'&&!told.has(q)){told.add(q);toast(U[q][11])}ui()}
 else if(v==='cancel'){const old=b?.q?.[+k];if(!old)return;const label=campaignActive()?campaignQueueName(b,old):'';cancel(b,+k);if(label)toast('Cancelled '+label+' · resources returned');ui()}
 else if(v==='train-role'){trainCampaignRole(k)}
 else if(v==='train'){let c=cities(0).filter(c=>!c.as&&c.done>=1&&c.hp>0).sort((a,b)=>a.q.length-b.q.length)[0],w=c?why(0,'u','citizen',c):'No city is ready';if(w)return toast(w);if(c.q.length>=6)return toast('The queue is full');if(!order(c,'u','citizen'))return toast('Production unavailable');toast('Training a citizen in '+c.name);ui(true)}"""
    rep(old,new)
    # comCap() uses one billion as a sentinel when the cap doesn't apply.
    # Only correct its presentation here; resource accounting is untouched.
    rep("k==='know'?', no limit':n.raw[k]>=c?",
        "k==='know'?', no limit':c>=1e9?'. No commerce limit':n.raw[k]>=c?")
    rep('</style></head>','''/* BHARAT_PRODUCTION_MENU_CLARITY_V1: same scroll rail, readable queue slots. */
#panel #acts .act.q.q-label{width:76px;flex:0 0 76px;min-height:76px;padding:4px 4px 10px;gap:2px}
#panel #acts .act.q.q-label canvas{width:27px;height:27px;margin:0}
#panel #acts .queue-name{font-size:11px;line-height:1.12;font-weight:700;overflow-wrap:anywhere;display:block}
#panel #acts .queue-status{font-size:10px;line-height:1.1;color:var(--soft);margin-top:auto;white-space:nowrap}
@media(max-height:520px){#panel #acts .act.q.q-label{min-height:68px}#panel #acts .act.q.q-label canvas{width:23px;height:23px}}
</style></head>''')
    return s

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve();a.output.write_text(apply_production_menu_clarity(a.source.read_text()))
