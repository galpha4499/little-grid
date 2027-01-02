"""Optional, default-off mature narrative for Sindh 711.
Original, non-explicit historical fiction. Display-only additions to existing cards.
"""
from pathlib import Path
import json

# Prepared lines adapted from the Mature Dialogue teammate:
# costFarmer, intentLetter, intentOrders and suryaAnswer.
BEATS = json.loads(r'''[
  {
    "id": "shrine",
    "map": 1,
    "speaker": "Village priest",
    "cue": "You carry weapons we cannot comprehend. Yet you protected the Devi temple as though it were your own. We trust you.",
    "extra": "Our families hid behind this shrine, afraid the invading army would drag them away as captives."
  },
  {
    "id": "farmer",
    "map": 1,
    "speaker": "Sindhi farmer",
    "cue": "You have saved our homes and our families. Our hands and our harvest are yours to rely on. We will work alongside your engineers.",
    "extra": "I am a farmer. I did not seek this war. I only stayed."
  },
  {
    "id": "pilgrims",
    "map": 1,
    "speaker": "East Village elder",
    "cue": "Both villages are safe. Word has reached Raja Dahir. But the king is surrounded. He needs you now.",
    "extra": "Pilgrims told the priests of Surya’s Sun Temple in Multan that Hajjaj ordered Dahir’s daughters taken to Damascus. They carried that warning to the king."
  },
  {
    "id": "warning",
    "map": 2,
    "speaker": "Major Meghnadh",
    "cue": "Scouts report a royal party surrounded by the invading force. Dahir’s scattered guards have joined us. Bring the king out alive.",
    "extra": "The pilgrims of Multan warned of a darker purpose: the invaders mean to abduct the king’s daughters for the Caliph’s harem."
  },
  {
    "id": "orders",
    "map": 2,
    "speaker": "Muhammad ibn al-Qasim · Umayyad camp",
    "cue": "Hajjaj awaits word of our conquest. Bring me Dahir’s daughters. The Caliph shall receive them as captives.",
    "extra": "Dahir’s daughters go to Damascus, to the Caliph’s harem. Bring them unharmed. They are his share of Sindh."
  },
  {
    "id": "dahir",
    "map": 2,
    "speaker": "Raja Dahir",
    "cue": "I am Raja Dahir of Sindh. Your strange weapons saved my life. Now I beg you to save theirs. Surya Devi and Parimal Devi are sheltering in the fortified village across the river. Bring my daughters home.",
    "extra": "The invaders would seize them for the Caliph’s harem. The daughters of Sindh are not tribute."
  },
  {
    "id": "sanctuary",
    "map": 2,
    "speaker": "Major Meghnadh",
    "cue": "The king is safe. The princesses are across the river, at the fortified royal village. Bring them home under Para escort.",
    "extra": "At the fortified Sun Temple of Multan, priests and pilgrims shelter with them. We will protect that sanctuary as we protected the Devi shrine. Chamunda Mata, lend us strength."
  },
  {
    "id": "sisters",
    "map": 2,
    "speaker": "Major Meghnadh",
    "cue": "Surya Devi. Parimal Devi. Stay with the Paras in your royal carriage. We will lead you south to your father at the Expedition Fort.",
    "extra": "Surya Devi: “We are daughters of Sindh. No court will have us as spoils.” Parimal Devi: “We heard the soldiers would take us to Damascus. We are ready to go home.”"
  },
  {
    "id": "pursuit",
    "map": 2,
    "speaker": "Expedition scout",
    "cue": "Umayyad troops are closing in on the carriage. Keep it moving!",
    "extra": "A captain shouted that the princesses must never reach their father. The pursuers would still carry them to Damascus."
  },
  {
    "id": "homeSurya",
    "map": 2,
    "speaker": "Surya Devi",
    "cue": "Father! We feared we had lost you.",
    "extra": "Behind the sanctuary walls, we feared being carried away where no one could reach us. We have come home free."
  },
  {
    "id": "rally",
    "map": 2,
    "speaker": "Parimal Devi",
    "cue": "Send word to the villages, Father. Let our people know we are safe.",
    "extra": "Other families have lost their homes to this army. Let them know we will not leave them in fear."
  },
  {
    "id": "firstStronghold",
    "map": 2,
    "speaker": "Major Meghnadh",
    "cue": "The first stronghold has fallen. One remains. Finish the liberation of Sindh.",
    "extra": "Villages under the invading army still live in fear of captivity and loss. We fight on for them."
  },
  {
    "id": "epilogue",
    "map": 2,
    "speaker": "Major Meghnadh",
    "cue": "The gate closed behind us, but the road ahead is open. We have saved Sindh. Bharatvarsh awaits.",
    "extra": "Chamunda Mata, watch over those who did not survive this war, and the families who must rebuild."
  }
]''')

def apply_sindh711_mature_narrative(s):
    marker = '// BHARAT_SINDH711_MATURE_NARRATIVE_V1'
    if marker in s:
        return s

    def rep(a, b):
        nonlocal s
        assert s.count(a) == 1, (a[:120], s.count(a))
        s = s.replace(a, b, 1)

    data = ',\n'.join(' ' + json.dumps(b, ensure_ascii=False, separators=(',', ':')) for b in BEATS)
    layer = marker + r""" — render-only; separate preference, no campaign save fields.
const SINDH_MATURE_KEY='akhandBharat711.sindh711.matureNarrative';
let sindhMatureEnabled=false;
try{sindhMatureEnabled=localStorage.getItem(SINDH_MATURE_KEY)==='1'}catch{}
const SINDH_MATURE_BEATS=Object.freeze([
__DATA__
].map(Object.freeze));
function sindhMatureText(d){
 if(!sindhMatureEnabled||!campaignActive()||!d)return '';
 const b=SINDH_MATURE_BEATS.find(b=>b.map===(S.sc.map===1?1:2)&&b.speaker===d.speaker&&b.cue===d.text);
 return b?b.extra:'';
}
function sindhMatureToggle(){
 return '<div class=sets><button class=set data-a="sindhmature" aria-pressed="'+(sindhMatureEnabled?'true':'false')+'"><span>Mature narrative</span><b>'+(sindhMatureEnabled?'On':'Off')+'</b></button></div><p class=ver>Optional non-explicit dialogue about threatened abduction, captivity and the human cost of war.</p>';
}
""".replace('__DATA__', data)

    rep("function storyLine(d,safe,tag){", layer + "function storyLine(d,safe,tag){")
    rep(
        "+'>'+safe(text)+'</'+tag+'>'}",
        "+'>'+safe(text)+(sindhMatureText(d)?'<br><br>'+safe(sindhMatureText(d)):'')+'</'+tag+'>'}"
    )
    rep(
        "+row('rename:0','Rename nation','›')+'</div>'",
        "+row('rename:0','Rename nation','›')+'</div>'+(campaignActive()?sindhMatureToggle():'')"
    )
    rep('<button class="btn big" data-a=test>Testing ground</button>\',\'start\')', '<button class="btn big" data-a=test>Testing ground</button>\'+sindhMatureToggle(),\'start\')')
    rep(
        "if(v==='storyfocus'){",
        """if(v==='sindhmature'){
 if(!dlg.open)return;
 const start=dlg.dataset.k==='start';
 if(!start&&!(dlg.dataset.k==='menu'&&campaignActive()))return;
 sindhMatureEnabled=!sindhMatureEnabled;
 try{localStorage.setItem(SINDH_MATURE_KEY,sindhMatureEnabled?'1':'0')}catch{}
 if(start)startPage();else menu();
 ui(true);return;
 }
 if(v==='storyfocus'){"""
    )
    return s

if __name__ == '__main__':
    p = Path('bharat/index.html')
    p.write_text(apply_sindh711_mature_narrative(p.read_text()))
