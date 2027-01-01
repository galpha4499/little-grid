"""Best-effort cross-tab save protection without changing the campaign save schema.
A tab never removes or autosaves over a different observed save. Explicit
replacement confirmation adopts only the exact save seen when it was opened.
Apply after checkpoint_restore, chapter_retry and save_notice.
"""
from pathlib import Path

def apply_multitab_save_guard(s):
    if 'BHARAT_MULTITAB_SAVE_GUARD_V1' in s:
        return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)

    # Track exact stored text in this tab's memory, not in user save data.
    rep("let spare=null // an unreadable save, kept until it has been copied", """let spare=null // an unreadable save, kept until it has been copied
// BHARAT_MULTITAB_SAVE_GUARD_V1
let slotSeen=undefined,slotConflict=false,replaceSeen=undefined;
function currentSlot(){try{return localStorage.getItem(slotKey())}catch{return undefined}}
function slotChanged(raw=currentSlot()){return raw!==null&&raw!==undefined&&raw!==slotSeen}
function reportSlotConflict(){
 if(!slotConflict)toast('Another tab changed the campaign save. This tab will not overwrite it.');
 slotConflict=true;storageOK=false;
}
function markSlotReplacement(){replaceSeen=currentSlot()}
function allowSlotReplacement(){
 const raw=currentSlot();
 if(raw!==undefined&&replaceSeen!==undefined&&raw!==replaceSeen)return false;
 slotSeen=raw;slotConflict=false;return true;
}
function removeDefeatedSave(){
 try{const raw=localStorage.getItem(slotKey());if(slotChanged(raw)){reportSlotConflict();return}
  localStorage.removeItem(slotKey());slotSeen=null;slotConflict=false;
 }catch{}
}""")
    rep("function save(){if(!S||S.won!=null||S.test||S.prac)return;try{keepSpare();localStorage.setItem(slotKey(),pack());storageOK=true}catch{if(storageOK)toast('This game could not be saved. Free some browser storage');storageOK=false}}",
        """function save(){if(!S||S.won!=null||S.test||S.prac)return;try{
 const raw=localStorage.getItem(slotKey());if(slotChanged(raw)){reportSlotConflict();return}
 keepSpare();const next=pack();localStorage.setItem(slotKey(),next);slotSeen=next;slotConflict=false;storageOK=true;
 }catch{if(storageOK)toast('This game could not be saved. Free some browser storage');storageOK=false}}""")
    rep("let resumed=false;try{let q=localStorage.getItem(KEY);", "let resumed=false;try{let q=localStorage.getItem(KEY);slotSeen=q;")
    rep("if(!S.prac)try{localStorage.removeItem(slotKey())}catch{}over()", "if(!S.prac)removeDefeatedSave();over()")
    # Do not overwrite another tab's saved world during a chapter transition.
    rep("else if(v==='chapter2'){if(S.sc?.map!==1||!S.sc.complete)return;", "else if(v==='chapter2'){if(S.sc?.map!==1||!S.sc.complete)return;if(slotChanged()){reportSlotConflict();return}")
    # A deliberate replacement remains possible, but re-confirm if storage
    # changed again after the dialog opened. Normal single-tab flow is identical.
    rep("if(campaignSaveExists())return confirmRetry();", "if(campaignSaveExists()||slotChanged())return confirmRetry();")
    rep("if(v==='retryyes'){if(retryEligible()&&dlg.dataset.k==='retry-confirm')retryChapter();return}",
        "if(v==='retryyes'){if(retryEligible()&&dlg.dataset.k==='retry-confirm'){if(!allowSlotReplacement())return confirmRetry();retryChapter()}return}")
    rep("function confirmRetry(){\n page(", "function confirmRetry(){\n markSlotReplacement();page(")
    rep("function confirmCampaignReset(v){\n paused=true;", "function confirmCampaignReset(v){\n markSlotReplacement();paused=true;")
    rep("if(dlg.dataset.k!=='replace-campaign'||!['begin','begin2'].includes(k))return;\n  v=k;",
        "if(dlg.dataset.k!=='replace-campaign'||!['begin','begin2'].includes(k))return;\n  if(!allowSlotReplacement())return confirmCampaignReset(k);v=k;")
    rep("(v==='begin'||v==='begin2')&&campaignSaveExists()", "(v==='begin'||v==='begin2')&&(campaignSaveExists()||slotChanged())")
    # Distinguish save conflicts from genuine quota failures.
    rep("(storageOK?'':'<p><strong>Not saving.</strong> This browser has no room for the game. Free some storage, then carry on.</p>')",
        "(storageOK?'':slotConflict?'<p><strong>Not saving.</strong> Another tab changed the campaign save. Reload to continue that saved campaign, or explicitly start a new campaign.</p>':'<p><strong>Not saving.</strong> This browser has no room for the game. Free some storage, then carry on.</p>')")
    # The checkpoint review also refuses to overwrite a newer save.
    rep("save();if(!storageOK)return toast('Could not save the current campaign. Keep it open and free browser storage before reviewing the checkpoint.')",
        "save();if(!storageOK)return toast(slotConflict?'Another tab changed the campaign save. Reload it before reviewing the checkpoint.':'Could not save the current campaign. Keep it open and free browser storage before reviewing the checkpoint.')")
    return s

if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_multitab_save_guard(p.read_text()))
