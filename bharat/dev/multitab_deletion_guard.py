"""Treat another tab ending/removing a known campaign as a save conflict.

No save schema or keys changed. Apply after multitab_save_guard.py.
"""
from pathlib import Path

def apply_multitab_deletion_guard(s):
    if 'BHARAT_MULTITAB_DELETION_GUARD_V1' in s:return s
    old="function slotChanged(raw=currentSlot()){return raw!==null&&raw!==undefined&&raw!==slotSeen}"
    new="""// BHARAT_MULTITAB_DELETION_GUARD_V1
// A known save removed in another tab is a change, not permission to revive it.
// Unknown reads still behave as before; a newly read empty slot is safe.
function slotChanged(raw=currentSlot()){return raw!==undefined&&(slotSeen!==undefined?raw!==slotSeen:raw!==null)}"""
    assert s.count(old)==1
    s=s.replace(old,new,1)
    before="markSlotReplacement();page('Restart Map '+retryStage()+'?','<p>A campaign save is present. Restarting this chapter replaces that save. Your completed Map 1 checkpoint stays available.</p>"
    after="markSlotReplacement();page('Restart Map '+retryStage()+'?','<p>'+(replaceSeen===null?'Another tab ended or removed this campaign. Restarting creates a new save here.':'A campaign save is present. Restarting this chapter replaces that save.')+' Your completed Map 1 checkpoint stays available.</p>"
    assert s.count(before)==1
    return s.replace(before,after,1)

if __name__=='__main__':
    p=Path('bharat/index.html');p.write_text(apply_multitab_deletion_guard(p.read_text()))
