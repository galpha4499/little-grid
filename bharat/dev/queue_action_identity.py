"""Prevent a live queue's moving row from cancelling a different paid order."""
from pathlib import Path

def apply_queue_action_identity(s):
    if 'BHARAT_QUEUE_ACTION_IDENTITY_V1' in s:
        return s
    def rep(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(a,s.count(a))
        s=s.replace(a,b)
    rep("function queueHtml(b){", """// BHARAT_QUEUE_ACTION_IDENTITY_V1 — transient UI identities, never saved or put into the engine.
const queueActionIds=new WeakMap();let queueActionSerial=0;
function queueActionId(q){if(!queueActionIds.has(q))queueActionIds.set(q,String(++queueActionSerial));return queueActionIds.get(q)}
function queueHtml(b){""")
    rep("""data-a="cancel:'+i+'" """, """data-a="cancel:'+i+':'+queueActionId(q)+'" """,2)
    rep("""data-a="lcancel:'+i+'" """, """data-a="lcancel:'+i+':'+queueActionId(q)+'" """) if """data-a="lcancel:'+i+'" """ in s else rep("""data-a="lcancel:'+i+'">""", """data-a="lcancel:'+i+':'+queueActionId(q)+'">""")
    rep("else if(v==='cancel'){const old=b?.q?.[+k];if(!old)return;const label=", "else if(v==='cancel'){const old=b?.q?.[+k];if(!old||q!=null&&queueActionId(old)!==q){if(q!=null){toast('That order is no longer in this queue slot');ui(true)}return}const label=")
    rep("else if(v==='lcancel'){cancel(researchBase(0),+k);ui()}","else if(v==='lcancel'){const l=researchBase(0),old=l?.q?.[+k];if(!old||q!=null&&queueActionId(old)!==q){if(q!=null){toastIn('That order is no longer in this queue slot');ui(true)}return}cancel(l,+k);ui()}")
    return s

if __name__=='__main__':
    p=Path('bharat/index.html');p.write_text(apply_queue_action_identity(p.read_text()))
