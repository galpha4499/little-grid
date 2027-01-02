"""A retry may still be played when local storage is unavailable, but never hide its failed save."""
from pathlib import Path

def apply_retry_save_truth(s):
    if 'BHARAT_RETRY_SAVE_TRUTH_V1' in s:
        return s
    a=" toast('Map '+stage+' restarted · '+DIFF[diff][0]);"
    b=""" // BHARAT_RETRY_SAVE_TRUTH_V1: save() may have reported quota or a conflict; do not overwrite its warning with success.
 if(!storageOK)return toast(slotConflict?'Another tab changed the campaign. This retry is not saved. Reload to continue the saved campaign.':'Map '+stage+' restarted, but not saved. Free browser storage and keep this page open.');
 toast('Map '+stage+' restarted · '+DIFF[diff][0]);"""
    assert s.count(a)==1,(a,s.count(a))
    return s.replace(a,b,1)

if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_retry_save_truth(p.read_text()))
