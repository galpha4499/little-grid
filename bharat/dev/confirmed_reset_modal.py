"""Consume a confirmed replacement dialog once, before changing the world.

Browser dialog.close() removes the modal synchronously but queues the close
event. A duplicate old action in that gap must not reopen a stale confirmation.
"""
from pathlib import Path

def apply_confirmed_reset_modal(s):
    marker = '// BHARAT_CONFIRMED_RESET_MODAL_V1'
    if marker in s:
        return s
    old = """ if(v==='confirmbegin'){
  if(dlg.dataset.k!=='replace-campaign'||!['begin','begin2'].includes(k))return;
  if(!allowSlotReplacement())return confirmCampaignReset(k);v=k;
"""
    new = """ """ + marker + """
 if(v==='confirmbegin'){
  if(!dlg.open||dlg.dataset.k!=='replace-campaign'||dlg.dataset.replaceTarget!==k||!['begin','begin2'].includes(k))return;
  if(!allowSlotReplacement())return confirmCampaignReset(k);
  // Consume this exact authorization before replacing the world. A browser
  // may dispatch a duplicate click before the queued dialog close event.
  delete dlg.dataset.replaceTarget;dlg.dataset.k='replace-consumed';v=k;
"""
    assert s.count(old)==1
    s=s.replace(old,new,1)
    old = """+'">Start '+(v==='begin2'?'Map 2':'new campaign')+'</button>','replace-campaign')
}"""
    new = """+'">Start '+(v==='begin2'?'Map 2':'new campaign')+'</button>','replace-campaign')
 dlg.dataset.replaceTarget=v;
}"""
    assert s.count(old)==1
    s=s.replace(old,new,1)
    old = "dlg.addEventListener('close',()=>{let k=dlg.dataset.k;"
    new = "dlg.addEventListener('close',()=>{if(dlg.open)return;let k=dlg.dataset.k;"
    assert s.count(old)==1
    return s.replace(old,new,1)

if __name__ == '__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_confirmed_reset_modal(p.read_text()))
