"""Optional, event-matched dialogue adaptation from the owner's Grok PR #97.

Render canonical dialogue differently, preserving exactly the original engine,
event timing, story queue and saves. Not an independent story track.
"""
from pathlib import Path

def apply_grok_mature_dialogue(s):
    if 'BHARAT_GROK_MATURE_DIALOGUE_V1' in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)
    rep("function storyLine(d,safe,tag){",r"""// BHARAT_GROK_MATURE_DIALOGUE_V1
// Adapted from Grok PR #97: costFarmer, threatOrders, found, fear, aftermath.
// Unseen ladders, heralds, empty villages, bodies/rites and other unimplemented
// scenes are deliberately omitted. Canonical dialogue is never rewritten in S.
const MATURE_LINES=Object.freeze({
 costFarmer:'You have saved our homes and our families. I am a farmer. I did not seek this war. We will work alongside your engineers.',
 threatOrders:'Hajjaj awaits word of our conquest. Bring me Dahir’s daughters alive. The Caliph shall receive them in chains.',
 found:'Surya Devi: “They were coming for us. Our carriage waits. Lead us to our father.”',
 fear:'Umayyad troops are closing in on the carriage. They want the princesses alive. Keep it moving!',
 aftermath:'The road ahead is open. We have saved Sindh. We will remember the price of this victory. Bharatvarsh awaits.'
});
if(typeof window!=='undefined')window.MATURE_LINES=MATURE_LINES;
function matureStoryLine(text){
 if(typeof window==='undefined'||window.MATURE!==true||!campaignActive())return text;
 switch(text){
  case 'You have saved our homes and our families. Our hands and our harvest are yours to rely on. We will work alongside your engineers.':return MATURE_LINES.costFarmer;
  case 'Hajjaj awaits word of our conquest. Bring me Dahir’s daughters. The Caliph shall receive them as captives.':return MATURE_LINES.threatOrders;
  case 'Surya Devi: “Our carriage is ready. Please lead us to our father.”':return MATURE_LINES.found;
  case 'Umayyad troops are closing in on the carriage. Keep it moving!':return MATURE_LINES.fear;
  case 'The gate closed behind us, but the road ahead is open. We have saved Sindh. Bharatvarsh awaits.':return MATURE_LINES.aftermath;
  default:return text
 }
}
function storyLine(d,safe,tag){""")
    # storyLine is shared by the active card AND the end-of-scene recap.
    rep(":d.text;return '<'+tag+",":matureStoryLine(d.text);return '<'+tag+")
    # Actual contact toast is projected at render time too; the stored news
    # and event trigger remain identical. It is internal/static text only.
    rep("+q.txt+'</button>').join('')","+matureStoryLine(q.txt)+'</button>').join('')")
    return s

if __name__=='__main__':
    p=Path('bharat/index.html');p.write_text(apply_grok_mature_dialogue(p.read_text()))
