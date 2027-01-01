"""Optional Grok PR #97 visual adapter for the continuous campaign only.

Source is included inline by the existing generation pipeline. Root owns
the separate, guarded Mature presentation preference (window.MATURE).
Missing/off switch leaves the original render path unmodified.
"""
from pathlib import Path
MARK='BHARAT_MATURE_VISUAL_ADAPTER_V1'

def apply_mature_visual_adapter(s):
    if MARK in s:return s
    src=Path(__file__).with_name('mature-visual-adapter.js').read_text()
    marker='function drawGround(){'
    assert s.count(marker)==1
    s=s.replace(marker,'// '+MARK+'\n'+src+'\n'+marker,1)
    old=' for(let g of graves){let e=S.t-g.t;'
    assert s.count(old)==1
    return s.replace(old,' drawMatureAftermath(x);\n'+old,1)

if __name__=='__main__':
    p=Path('bharat/index.html');before=p.read_text();after=apply_mature_visual_adapter(before)
    if after!=before:p.write_text(after)
