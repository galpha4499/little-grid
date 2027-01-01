"""Apply the standalone Bharat visual/art and roster pass to generated HTML.
Run automatically after dev/patch.py or manually from repo root. Idempotent."""
from pathlib import Path
import re

root=Path('bharat')
html=root/'index.html'
s=html.read_text()
marker='/* BHARAT_THEME_V2 */'
if marker not in s:
    def rep(a,b,n=1):
        global s
        count=s.count(a)
        if count!=n: raise SystemExit(f'{count} matches, expected {n}: {a[:100]}')
        s=s.replace(a,b)
    css=(root/'dev/theme.css').read_text()
    rep('</style></head>',marker+'\n'+css+'\n</style></head>')
    rep('<meta name="theme-color" content="#102533">','<meta name="theme-color" content="#24281f">')
    rep('name="apple-mobile-web-app-title" content="Singularity"','name="apple-mobile-web-app-title" content="Bharat"')
    rep('<title>Akhand Bharat</title>','<title>Akhand Bharat: The Last Expedition</title>')
    rep("page('Akhand Bharat',NOTE_", "page('Akhand Bharat: The Last Expedition',NOTE_")
    # Terrain alone receives the ochre grade before buildings, units, labels and effects.
    rep(' x.drawImage(ART.land,0,0,W,H)\n',' x.drawImage(ART.land,0,0,W,H)\n x.save();x.globalCompositeOperation=\'multiply\';x.fillStyle=\'#c4b69c\';x.fillRect(0,0,W,H);x.restore()\n')
    rep("g.drawImage(ART.land,0,0,192,220)","g.drawImage(ART.land,0,0,192,220);g.save();g.globalCompositeOperation='multiply';g.fillStyle='#c4b69c';g.fillRect(0,0,192,220);g.restore()")
    # Only the standalone scenario: restore the approved modern roster and required production buildings.
    rep("u:['sf','mech','mlrs','truck','general','van','merchant','boat','carrier','bomber','scout'],b:['tower','liberty','collider','space','smelter','refinery','factory','plant']","u:[],b:['tower','liberty','collider','space','smelter']")
    # Match the approved half-resolution worker atlas from PR #83.
    rep("job===4&&sheet.width===2304?3:job","job===4&&sheet.height/sheet.width<.65?3:job")
    # Test ground includes civilian vehicles as well as combat units. The optional plague button remains separate.
    rep("!['transport','merchant','van'].includes(k)&&!(ANCIENT.has(k)","!['transport'].includes(k)&&!(ANCIENT.has(k)")
    rep("if(c&&ladies.every(u=>nearest(cities(0),u.x,u.y).d<SCEN.home))","if(c&&ladies.length===VIPS.length&&VIPS.every(k=>ladies.some(u=>u.k===k))&&ladies.every(u=>nearest(cities(0),u.x,u.y).d<SCEN.home))")
    html.write_text(s)
sw=root/'sw.js'
s=sw.read_text()
s=re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'3'",s,count=1)
sw.write_text(s)
# The existing standalone save key and PWA scope stay unchanged.
m=root/'manifest.json'
s=m.read_text()
s=s.replace('"name":"Akhand Bharat"','"name":"Akhand Bharat: The Last Expedition"').replace('"background_color":"#102533"','"background_color":"#24281f"').replace('"theme_color":"#102533"','"theme_color":"#24281f"')
m.write_text(s)
