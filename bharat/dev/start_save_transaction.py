"""Starting a campaign writes only the new world, not the default/stale world first."""
from pathlib import Path

def apply_start_save_transaction(s):
    if 'BHARAT_START_SAVE_TRANSACTION_V1' in s:
        return s
    for action in ('begin','begin2'):
        a="else if(v==='"+action+"'){save();newGame("
        b="else if(v==='"+action+"'){/* BHARAT_START_SAVE_TRANSACTION_V1: never save the replaced world before the intended one. */newGame("
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    return s

if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_start_save_transaction(p.read_text()))
