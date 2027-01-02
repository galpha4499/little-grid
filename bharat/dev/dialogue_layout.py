"""Reserve a shared left HUD column for minimap, faith and power.
Visual CSS only. Apply last in patch.py after the royal carriage patch.
"""
from pathlib import Path

MARK = 'BHARAT_DIALOGUE_LAYOUT_V1'
RULES = r'''
/* BHARAT_DIALOGUE_LAYOUT_V1: reserved left rail, independent of faith label size. */
:root{--hud-rail:104px;--hud-gap:10px;--hud-msg-top:48px}
@media(min-width:760px) and (min-height:600px){:root{--hud-rail:140px}}
@media(max-width:360px){:root{--hud-rail:96px;--hud-gap:8px}}
#mini{left:var(--l);max-width:var(--hud-rail)}
#mini,#msg{top:calc(var(--t) + var(--hud-msg-top))}
body:not(.divinity) #divine,body:not(.divinity) #volt{left:var(--l);width:var(--hud-rail);max-width:var(--hud-rail)}
body:not(.divinity) #divine>button:not([value]){display:block;width:100%;min-width:0;white-space:normal;overflow-wrap:break-word}
body:not(.divinity) #divine #prayers{overflow-wrap:break-word}
#msg{left:calc(var(--l) + var(--hud-rail) + var(--hud-gap));right:var(--r);min-width:0}
#msg>button,#msg>.story,#msg>.tut{min-width:0;max-width:min(320px,100%);overflow-wrap:break-word}
#msg>.tip{min-height:44px}
#msg>.tip span{min-width:0;overflow-wrap:break-word}
#msg>.story p{overflow-wrap:break-word;touch-action:pan-y;overscroll-behavior:contain}
#msg>.story button{min-height:44px;max-width:100%;padding:8px 12px}
@media(max-width:400px){#msg>.story button{padding:10px 14px;font-size:15px}}
@media(max-height:520px){#msg>.story p{max-height:min(105px,20vh)}}
'''

def apply_dialogue_layout(s):
    if MARK in s:return s
    assert s.count('</style></head>')==1, 'dialogue CSS anchor changed'
    return s.replace('</style></head>', RULES+'\n</style></head>')

if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_dialogue_layout(p.read_text()))
