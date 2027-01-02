"""Ensure portrait phone action buttons keep generous touch targets."""
from pathlib import Path

MARK = '/* BHARAT_MOBILE_PORTRAIT_ACTS_V1'

def apply_mobile_portrait_acts(s):
    if MARK in s:
        return s
    anchor = '</style></head>'
    assert s.count(anchor) == 1
    css = '''/* BHARAT_MOBILE_PORTRAIT_ACTS_V1: portrait phones keep comfortable action buttons. */
@media (max-width:480px) and (orientation:portrait){
 #acts .act{min-width:72px;min-height:76px}
 #acts .act canvas{width:32px;height:32px}
}
@media (max-width:360px) and (orientation:portrait){
 #acts .act{min-width:68px;min-height:72px;font-size:11.5px}
 #acts .act canvas{width:28px;height:28px}
}
'''
    return s.replace(anchor, css + anchor, 1)

if __name__ == '__main__':
    p = Path('bharat/index.html')
    p.write_text(apply_mobile_portrait_acts(p.read_text()))
