"""Give portrait phone Build category tabs full-size touch targets."""
from pathlib import Path

MARK = '/* BHARAT_MOBILE_BUILD_TABS_V1'

def apply_mobile_build_tabs(s):
    if MARK in s:
        return s
    anchor = '</style></head>'
    assert s.count(anchor) == 1
    css = '''/* BHARAT_MOBILE_BUILD_TABS_V1: portrait phone Build categories are easy to tap. */
@media (max-width:600px) and (orientation:portrait){
 #head .n>span:has(>.btab){display:flex;flex-wrap:wrap;gap:4px;margin-top:3px}
 #head .n .btab{display:inline-flex;align-items:center;justify-content:center;flex:1 0 auto;min-width:44px;min-height:44px;margin:0;padding:4px 7px;font-size:13px;line-height:1.2;touch-action:manipulation}
}
@media (max-width:350px) and (orientation:portrait){
 #head .n>span:has(>.btab){gap:3px}
 #head:has(>.n .btab){gap:5px}
 #head .n .btab{padding:4px 3px;font-size:12.5px}
}
'''
    return s.replace(anchor, css + anchor, 1)

if __name__ == '__main__':
    p = Path('bharat/index.html')
    p.write_text(apply_mobile_build_tabs(p.read_text()))
