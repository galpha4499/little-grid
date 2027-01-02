"""Scope: slightly more breathing room for action buttons on narrow portrait phones. No layout redesign."""
from pathlib import Path
MARK='BHARAT_MOBILE_ACTION_SPACING_V1'
def apply_mobile_action_spacing(s):
    if MARK in s: return s
    css='''
/* '''+MARK+''' */
@media (max-width:400px) and (orientation:portrait){
  .act{width:72px;min-height:78px;font-size:11px}
  .act canvas{width:28px;height:28px}
}
'''
    # Insert after existing style close or a known point; for simplicity after first style
    s=s.replace('</style>', css+'</style>',1)
    return s
if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_mobile_action_spacing(p.read_text()))
