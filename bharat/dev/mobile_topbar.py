"""Give portrait touch phones full-size top-bar touch targets."""
from pathlib import Path

MARK = '/* BHARAT_MOBILE_TOPBAR_V1'
END = '/* END BHARAT_MOBILE_TOPBAR_V1 */'

def apply_mobile_topbar(s):
    if MARK in s:
        return s
    # Keep the existing Build category block last; its tests read it to the end.
    anchor = '/* BHARAT_MOBILE_BUILD_TABS_V1'
    assert s.count(anchor) == 1
    css = '''/* BHARAT_MOBILE_TOPBAR_V1: portrait touch phone resources, Pause and Menu are easy to tap. */
@media (max-width:600px) and (orientation:portrait) and (pointer:coarse){
 :root{--hud-msg-top:56px}
 #top #res{min-width:0}
 #top #res button{box-sizing:border-box;min-width:44px;min-height:44px;height:44px;touch-action:manipulation}
 #top #stat button:is(*){box-sizing:border-box;width:44px;min-width:44px;min-height:44px;height:44px;flex:none;touch-action:manipulation}
}
@media (max-width:349px) and (orientation:portrait) and (pointer:coarse){
 :root{--hud-msg-top:104px}
 #top{flex-wrap:wrap;justify-content:flex-end;row-gap:4px}
 #top #res{flex:1 0 100%}
 #top.opening-stock{row-gap:0}
 :root:has(#top.opening-stock){--hud-msg-top:56px}
}
/* END BHARAT_MOBILE_TOPBAR_V1 */
'''
    return s.replace(anchor, css + anchor, 1)

if __name__ == '__main__':
    p = Path('bharat/index.html')
    p.write_text(apply_mobile_topbar(p.read_text()))
