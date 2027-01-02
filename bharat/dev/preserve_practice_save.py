"""Preserve current campaign before temporarily entering testing ground or tutorial."""
from pathlib import Path

def apply_preserve_practice_save(s):
    if 'BHARAT_PRESERVE_PRACTICE_SAVE_V1' in s:
        return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1, (a[:100],s.count(a))
        s=s.replace(a,b,1)
    rep("function act(s){", """// BHARAT_PRESERVE_PRACTICE_SAVE_V1
// These excursions are temporary, not consent to discard current progress.
function preserveBeforePractice(){
 if(!started||!S||S.won!=null||S.test||S.prac)return true;
 save();if(storageOK)return true;
 toast(slotConflict?'Another tab changed the campaign save. Reload it before entering practice.':'Current campaign could not be saved. Free browser storage before entering practice.');
 return false;
}
function act(s){""")
    rep("else if(v==='test'){if(started)save();testGame(setup.diff);","else if(v==='test'){if(!preserveBeforePractice())return;testGame(setup.diff);")
    rep("else if(v==='teach'){if(started)save();let real=false;","else if(v==='teach'){if(!preserveBeforePractice())return;let real=false;")
    return s

if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_preserve_practice_save(p.read_text()))
