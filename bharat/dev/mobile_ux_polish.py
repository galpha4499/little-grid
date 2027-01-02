"""v56 mobile UX polish: clearer off-screen Para guidance on portrait phone.
Render/UI only. No simulation, selection, camera, or order changes.
"""
from pathlib import Path
MARK = '// BHARAT_MOBILE_UX_POLISH_V1'

def apply_mobile_ux_polish(s: str) -> str:
    if MARK in s:
        return s
    def rep(a, b):
        nonlocal s
        assert s.count(a) == 1, (a[:100], s.count(a))
        s = s.replace(a, b, 1)
    # Refine the off-screen hint for better mobile readability.
    old = "return atFort?'At the fort, off-screen. Tap the temple or nearby ground to advance.':locate?'Paras off-screen · tap Locate to find them.':'Paras off-screen · tap the temple or nearby ground to advance.';"
    new = "return atFort?'At the fort, off-screen. Tap temple or ground to advance.':locate?'Paras off-screen · tap Locate.':'Paras off-screen · tap temple or ground to advance.';"
    rep(old, new)
    # Slightly clearer button label for touch.
    rep("aria-label=\"Locate selected Paras\">Locate</button>",
        "aria-label=\"Locate selected Paras on map\">Locate</button>")
    return s.replace('// BHARAT_CONTINUOUS_ONBOARDING_V1', MARK + '\n// BHARAT_CONTINUOUS_ONBOARDING_V1', 1)

if __name__ == '__main__':
    p = Path('bharat/index.html')
    p.write_text(apply_mobile_ux_polish(p.read_text()))
