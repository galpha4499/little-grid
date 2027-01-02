"""Portrait phone resource buttons meet 44px touch targets.

Layout stays single-row on 390px phones; narrow phones wrap cleanly.
No change to values, economy, or desktop/landscape.
"""
from pathlib import Path

MARK = '/* BHARAT_MOBILE_RESOURCE_TARGETS_V1'

def apply_mobile_resource_targets(s):
    if MARK in s:
        return s
    anchor = '/* BHARAT_MOBILE_BUILD_TABS_V1'
    assert s.count(anchor) == 1
    css = '''/* BHARAT_MOBILE_RESOURCE_TARGETS_V1: portrait resource buttons are easy to tap. */
@media (max-width:600px) and (orientation:portrait){
 #res{gap:4px}
 #res button{min-height:44px;padding:6px 4px;border-radius:8px}
 #res svg{width:18px;height:18px}
}
@media (max-width:350px) and (orientation:portrait){
 #res{grid-template-columns:repeat(3,1fr);gap:3px}
 #res button{min-height:44px}
}
'''
    return s.replace(anchor, css + anchor, 1)

if __name__ == '__main__':
    p = Path('bharat/index.html')
    p.write_text(apply_mobile_resource_targets(p.read_text()))
