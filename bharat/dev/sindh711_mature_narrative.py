"""Optional, default-off mature narrative for Sindh 711.
Original, non-explicit historical fiction. Display-only additions to existing cards.
"""
from pathlib import Path
import json

# Prepared lines adapted from the Mature Dialogue teammate:
# costFarmer, intentLetter, intentOrders and suryaAnswer.
BEATS = json.loads(r'''[
  {
    "id": "plea",
    "map": 1,
    "speaker": "Village elder",
    "cue": "The invaders approach the Devi temple at the heart of our village. Please protect it, and our families.",
    "extra": "They have already carried women away from other villages to send as tribute to the Caliph. Every woman of Sindh is in danger; our wives, sisters and mothers are gathered here beneath the lamps."
  },
  {
    "id": "shrine",
    "map": 1,
    "speaker": "Village priest",
    "cue": "You carry weapons we cannot comprehend. Yet you protected the Devi temple as though it were your own. We trust you.",
    "extra": "The families who reached this shrine are alive. Refugees from Debal are also coming through our gates; no one reached their town in time.",
    "sources": [
      "debal"
    ],
    "quote": "One of those survivors tells the priest what followed the fall of Debal: “What remained of the cash and slaves and other spoils was collected and sent to Hajjáj along with the two daughters of the ruler of Debal.”"
  },
  {
    "id": "farmer",
    "map": 1,
    "speaker": "Sindhi farmer",
    "cue": "You have saved our homes and our families. Our hands and our harvest are yours to rely on. We will work alongside your engineers.",
    "extra": "I am a farmer. I did not seek this war. During the attack, my wife and sisters hid beneath the granary floor. Now the survivors from Debal sleep in our courtyard, still calling at night for the women who were dragged away from them."
  },
  {
    "id": "pilgrims",
    "map": 1,
    "speaker": "East Village elder",
    "cue": "Both villages are safe. Pilgrims who saw you defend our Devi shrine carried word to Multan’s priests. The priests told Raja Dahir. Now the king is surrounded. He needs you.",
    "legacy": [
      "Both villages are safe. Word has reached Raja Dahir. But the king is surrounded. He needs you now."
    ],
    "extra": "Those pilgrims had also seen women taken from raided settlements, bound together and driven west as tribute.",
    "sources": [
      "sent"
    ],
    "quote": "Before leaving, the pilgrims told us that the conqueror of Síwistán “sent the booty and the slaves, with a report of his victory to Hajjáj”, leaving the town’s remaining families to search its empty houses."
  },
  {
    "id": "warning",
    "map": 2,
    "speaker": "Major Meghnadh",
    "cue": "Scouts report a royal party surrounded by the invading force. Dahir’s scattered guards have joined us. Bring the king out alive.",
    "extra": "Dahir’s guards say the invading column has seized women from every settlement it has plundered on its way to the king.",
    "sources": [
      "plunder"
    ],
    "quote": "One guard hands over a dispatch taken from the column’s riders, which boasts that they “captured many spoils, money, stuffs, animals, slaves and food-grain”, as though the captive women were goods."
  },
  {
    "id": "orders",
    "map": 2,
    "speaker": "Muhammad ibn al-Qasim · Umayyad camp",
    "cue": "Hajjaj awaits word of our conquest. Bring me Dahir’s daughters. The Caliph shall receive them as captives.",
    "extra": "Take the women of every village we conquer as well. They are spoils, tribute for the Caliph. Dahir’s daughters shall be delivered to his harem in Damascus.",
    "sources": [
      "orders"
    ],
    "quote": "Al-Qasim unfolds Hajjaj’s written orders and reads them to his captains: “My distinct orders are that all those who are fighting men (ahl harb) should be assassinated, and their sons and daughters imprisoned and retained as hostages.”"
  },
  {
    "id": "dahir",
    "map": 2,
    "speaker": "Raja Dahir",
    "cue": "I am Raja Dahir of Sindh. Multan’s priests told me how you protected their pilgrims. Now I owe you my life. Surya Devi and Parimal Devi shelter at the Sun Temple of Multan across the river. Protect the shrine of Surya and bring them home.",
    "legacy": [
      "I am Raja Dahir of Sindh. Your strange weapons saved my life. Now I beg you to save theirs. Surya Devi and Parimal Devi are sheltering in the fortified village across the river. Bring my daughters home."
    ],
    "extra": "The invaders would carry my daughters to the Caliph’s harem and seize every woman sheltering with them.",
    "sources": [
      "sold"
    ],
    "quote": "Dahir tells the Paras what Multan’s priests had heard of captive noblewomen sent to the Caliph after earlier raids: “He sold some of those female slaves of royal birth, and some he presented to others.”"
  },
  {
    "id": "sanctuary",
    "map": 2,
    "speaker": "Major Meghnadh",
    "cue": "The king is safe. Across the river, the princesses shelter in the fortified court of the Multan Sun Temple. Protect the shrine of Aditya and bring them home under Para escort.",
    "legacy": [
      "The king is safe. The princesses are across the river, at the fortified royal village. Bring them home under Para escort."
    ],
    "extra": "The king tells us that women fleeing the raids have taken refuge in that court with his daughters.",
    "sources": [
      "fifth"
    ],
    "quote": "A letter found among the besiegers sets out the invaders’ standing practice with captives: “In order to detach the usual one-fifth share of the State, a selection was made from the slaves and other spoils.” This army would do the same to the women of Multan."
  },
  {
    "id": "sisters",
    "map": 2,
    "speaker": "Major Meghnadh",
    "cue": "Surya Devi. Parimal Devi. We are here to defend the Sun Temple and bring you home. Stay with the Paras in your royal carriage. We will lead you south to your father.",
    "legacy": [
      "Surya Devi. Parimal Devi. Stay with the Paras in your royal carriage. We will lead you south to your father at the Expedition Fort."
    ],
    "extra": "Surya Devi: “We are daughters of Sindh. No court will have us as spoils.” Parimal Devi: “The women who fled to this temple deserve the same freedom. When we reach our father, we will tell him what they suffered.”"
  },
  {
    "id": "pursuit",
    "map": 2,
    "speaker": "Expedition scout",
    "cue": "Umayyad troops are closing in on the carriage. Keep it moving!",
    "extra": "They mean to seize both sisters for the Caliph, and they will cut down anyone who shields the carriage.",
    "sources": [
      "dispatch"
    ],
    "quote": "From within the carriage, Surya Devi recalls what the refugees at the Sun Temple said of women taken from fallen towns — “The Khalífah ordered them to be taken into his seraglio” — and the Paras close around the carriage."
  },
  {
    "id": "homeSurya",
    "map": 2,
    "speaker": "Surya Devi",
    "cue": "Father! We feared we had lost you.",
    "extra": "At the temple, each night we feared the gates would break and every woman there would be carried away. We are home, Father, but many women of Sindh are still their captives."
  },
  {
    "id": "rally",
    "map": 2,
    "speaker": "Parimal Devi",
    "cue": "Send word to the villages, Father. Let our people know we are safe.",
    "extra": "Let those still under the invading army hear us too. We must bring back the women they carried away."
  },
  {
    "id": "kingRally",
    "map": 2,
    "speaker": "Raja Dahir",
    "cue": "My daughters have returned. From this day, Sindh will stand with the expedition. Send word: we will defend our homes together.",
    "extra": "Listen to how the invaders have counted our people, and let that give strength to every village that joins us.",
    "sources": [
      "treasury"
    ],
    "quote": "Raja Dahir reads to the assembled villagers from a report seized during his rescue. An invading officer boasts that in a raided settlement “slaves and cattle have all come into our possession, and the usual fifth part of the same has already been sent to the Khalífah’s treasury.” Dahir lowers the letter. “Our people are not their tribute.”"
  },
  {
    "id": "firstStronghold",
    "map": 2,
    "speaker": "Major Meghnadh",
    "cue": "The first stronghold has fallen. One remains. Finish the liberation of Sindh.",
    "extra": "Inside the captured stronghold, the Paras find a few surviving women locked in darkness. Others were taken onward to the last invading camp.",
    "sources": [
      "rawar"
    ],
    "quote": "One of the freed women tells the Paras that the invaders killed the defenders of her settlement. She continues: “The other dependants and servants were taken prisoners, with their wives and children.”"
  },
  {
    "id": "epilogue",
    "map": 2,
    "speaker": "Major Meghnadh",
    "cue": "The gate closed behind us, but the road ahead is open. We have saved Sindh. Bharatvarsh awaits.",
    "extra": "Across Sindh, families search the invaders’ fallen strongholds for the women carried away. Some are reunited; others find only the belongings of those who never returned. Chamunda Mata, watch over the lost, and over those who must live with their loss."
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
function sindhMatureBeat(d){
 if(!sindhMatureEnabled||!campaignActive()||!d)return null;
 return SINDH_MATURE_BEATS.find(b=>b.map===(S.sc.map===1?1:2)&&b.speaker===d.speaker&&(b.cue===d.text||b.legacy?.includes(d.text)))||null;
}
function sindhMatureText(d){
 const b=sindhMatureBeat(d);
 return b?b.extra:'';
}
function sindhMatureHtml(d,safe){
 const b=sindhMatureBeat(d);
 return b?'<br><br>'+safe(b.extra)+(b.quote?'<br><br>'+safe(b.quote):''):'';
}
function sindhMatureToggle(){
 return '<div class=sets><button class=set data-a="sindhmature" aria-pressed="'+(sindhMatureEnabled?'true':'false')+'"><span>Mature narrative</span><b>'+(sindhMatureEnabled?'On':'Off')+'</b></button></div><p class=ver>Optional non-explicit dialogue about the threatened abduction of the women of Sindh, captivity and the human cost of war.</p>';
}
""".replace('__DATA__', data)

    rep("function storyLine(d,safe,tag){", layer + "function storyLine(d,safe,tag){")
    rep(
        "+'>'+safe(text)+'</'+tag+'>'}",
        '''+'>'+safe(text)+sindhMatureHtml(d,safe)+'</'+tag+'>'}''',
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
