"""Quiet cinematic typography for the existing chapter/story/result surfaces.
No camera, simulation, dialogue, save, art-loading or audio changes.
Apply after cinematic_story.py and rescue guidance/other story copy patches.
"""
from pathlib import Path

MARK='BHARAT_CINEMATIC_UI_V1'
CSS=r'''
/* BHARAT_CINEMATIC_UI_V1: the same bronze and charcoal, arranged like a film title. */
#dlg .film-eyebrow,#dlg .film-subtitle{display:block;font-family:system-ui,sans-serif;text-transform:uppercase;letter-spacing:.12em}
#dlg .film-eyebrow{font-weight:700;font-size:10px;line-height:1.35;letter-spacing:.15em;color:#d7b780;margin-bottom:5px}
#dlg .film-title{display:block;font:700 clamp(26px,6.7vw,40px)/1.07 Georgia,serif;letter-spacing:.015em;color:#f4e9d6;text-wrap:balance}
#dlg .film-subtitle{font-weight:600;font-size:12px;line-height:1.35;color:#d7b780;margin-top:7px}
#dlg .film-heading{display:block;min-width:0;overflow-wrap:break-word}
dialog[data-k=start] h2:has(.film-heading){font-weight:700;letter-spacing:0;text-transform:none}
dialog[data-k=chapter]>.row:first-child,dialog[data-k=over]>.row:first-child:has(.film-heading){padding-bottom:12px;border-bottom:1px solid #c7a57355}
#dlg[data-k=chapter] .chapter-cut{font-size:11px;line-height:1.35;letter-spacing:.13em;margin:12px 0 7px}
#msg .cinematic-card{border-top-color:#bc9769;border-top-width:2px;box-shadow:0 5px 16px #14140d88}
#msg .cinematic-card>.scene-tag{padding-bottom:5px;border-bottom:1px solid #b6a18333;letter-spacing:.095em}
#msg .cinematic-card>strong{display:block;font:700 15px/1.2 Georgia,serif;color:#f1dfb8}
#msg .cinematic-card>p{font-size:13px;line-height:1.43}
#msg .cinematic-card>p.ancient-sindhi{font-size:18px;line-height:1.5}
#msg .cinematic-card.story-royal{border-top-color:#e1bd83}
#msg .cinematic-card .story-actions button{min-height:44px}
#msg .cinematic-card .story-actions button:first-child{color:#28231a;background:linear-gradient(180deg,#dfbc81,#bc9a60);border-color:#e1c48d;font-weight:700}
#msg .cinematic-card .story-actions button[data-a=storyfocus]{color:#eadcc8;background:#26271fee;border-color:#b6a18377}
@media(max-height:520px){#dlg .film-title{font-size:25px}#dlg .film-subtitle{margin-top:4px}}
'''

def apply_cinematic_ui(s):
    if MARK in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:120],s.count(a))
        s=s.replace(a,b,1)
    rep("page('Akhand Bharat: The Last Expedition',", "page('<span class=film-heading><span class=film-eyebrow>Sindh · 711 CE</span> <span class=film-title>Akhand Bharat</span> <span class=film-subtitle>The Last Expedition</span></span>',")
    rep("page('Map 1 complete · Two villages secured',", "page('<span class=film-heading><span class=film-eyebrow>I · Campaign checkpoint</span> <span class=film-title>Two villages secured</span></span>',")
    rep("page(w===0?'Victory':w===1?'Defeat':'Armageddon',", "page(w===0&&S.how==='sindh'?'<span class=film-heading><span class=film-eyebrow>Victory · Campaign complete</span> <span class=film-title>Sindh stands</span></span>':w===0?'Victory':w===1?'Defeat':'Armageddon',")
    # Use speaker identity, not current game stage or dialogue strings; queued story cards may be older.
    rep("'<div class=\"story cinematic-card\"><small class=\"scene-tag\">", "'<div class=\"story cinematic-card'+(/Raja Dahir|Surya Devi|Parimal Devi/.test(d.speaker)?' story-royal':'')+'\"><small class=\"scene-tag\">")
    rep('</style></head>',CSS+'\n</style></head>')
    return s

if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_cinematic_ui(p.read_text()))
