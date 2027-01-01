"""Use period-inspired Siddham display of spoken Sindhi, including old saves.

Exact 711 vernacular orthography is not attested. Font is a local licensed
Noto Sans Siddham subset embedded inline for mobile/offline rendering.
"""
from pathlib import Path
import base64,re,json
root=Path('bharat');p=root/'index.html';s=p.read_text()
OLD='توهان ڪير آهيو؟ هي گهوڙن کانسواءِ هلندڙ گاڏيون ڪهڙيون آهن؟'
LINE='𑖝𑖪𑖿𑖮𑖯𑖽 𑖎𑖸𑖨𑖿 𑖁𑖮𑖰𑖧𑖺𑗂 𑖮𑖱 𑖑𑖺𑖚𑖡𑖿 𑖏𑖯𑖽 𑖭𑖪𑖯𑖂 𑖮𑖩𑖽𑖟𑖚𑖿 𑖐𑖯𑖚𑖰𑖧𑖳𑖽 𑖎𑖮𑖚𑖰𑖧𑖳𑖽 𑖁𑖮𑖰𑖡𑖿𑗂'
if 'BHARAT_SIDDHAM_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a[:90],s.count(a))
        s=s.replace(a,b,1)
    rep("narrative('Village elder · Sindhi','"+OLD+"')","narrative('Village elder · Sindhi','"+LINE+"')")
    # Existing saves may contain the prior script: change display only.
    rep("function storyRecap(){","""// BHARAT_SIDDHAM_V1
function storyLine(d,safe,tag){let early=d.speaker==='Village elder · Sindhi';let text=early?"""+json.dumps(LINE,ensure_ascii=False)+""":d.text;return '<'+tag+(early?' class="ancient-sindhi" lang="sd-Sidd" dir="ltr"':' dir="auto"')+'>'+safe(text)+'</'+tag+'>'}
function storyRecap(){""")
    rep("'</strong><br><span dir=auto>'+safe(d.text)+'</span></p>'","'</strong><br>'+storyLine(d,safe,'span')+'</p>'")
    rep("'</strong><p dir=auto>'+safe(d.text)+'</p><button data-a=storynext>Continue</button></div>'","'</strong>'+storyLine(d,safe,'p')+'<button data-a=storynext>Continue</button></div>'")
    font=base64.b64encode((root/'dev/fonts/siddham.woff').read_bytes()).decode()
    rep('</style></head>',"\n@font-face{font-family:BhSiddham;src:url(data:font/woff;base64,"+font+") format('woff');font-display:swap}\n.ancient-sindhi{font-family:BhSiddham,sans-serif!important;font-size:18px!important;line-height:1.55!important;font-weight:400;overflow-wrap:normal;word-break:normal;text-align:left}\n</style></head>")
    p.write_text(s)
