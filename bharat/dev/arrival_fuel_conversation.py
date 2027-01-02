"""Natural fictional local fuel discovery; only existing rebuilding dialogue."""
MARK = '// BHARAT_ARRIVAL_FUEL_CONVERSATION_V1'
ELDER_OLD = 'You stood between our families and the invading army. Black oil seeps from the ground nearby, and there is ore in the hills. Make your base here.'
MAJOR_OLD = 'Engineers, work with the farmers and timber workers. We will start the oil well, mine and military base. Keep the well and mine staffed and connected to a storehouse.'
ASK = 'Our engineers need fuel for the scout cars. Does oil seep from the ground anywhere nearby?'
ELDER = 'Beyond the fields, black oil seeps from the ground. There is ore in the hills too. Make your base here.'
ENGINEER = 'Our rig carries a fuel converter. We can use that oil to keep the scouts and helicopters running.'
MAJOR = 'Then let’s get the well and mine staffed and connected to a storehouse. We’ll rebuild here together.'

def apply_arrival_fuel_conversation(s):
    if MARK in s:
        return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)
    rep("function restoreOpening(q){", MARK+'''
const ARRIVAL_FUEL_ASK='''+repr(ASK)+''';
const ARRIVAL_FUEL_ELDER='''+repr(ELDER)+''';
const ARRIVAL_FUEL_ENGINEER='''+repr(ENGINEER)+''';
const ARRIVAL_FUEL_BUILD='''+repr(MAJOR)+''';
// An unfinished old rebuilding conversation is upgraded only at the exact
// authored pending sequence, preserving the read position and release marker.
function restoreArrivalFuelDialogue(q){
 if(q.sc?.map!==1||q.test||q.prac||!q.sc.worksPending||q.sc.worksStarted||!Array.isArray(q.dialogue))return;
 const a=q.dialogue;
 const j=a.findIndex(d=>d?.releaseWorks&&d.speaker==='Sindhi farmer'&&d.text===REBUILD_PLEDGE);
 const major=a[j-1],elder=a[j-2];
 if(major?.speaker!=='Major Meghnadh'||major.text!=='''+repr(MAJOR_OLD)+''')return;
 major.text=ARRIVAL_FUEL_BUILD;
 a.splice(j-1,0,{speaker:'Expedition engineer',text:ARRIVAL_FUEL_ENGINEER});
 // If the original elder has already been read, do not replay the question.
 if(elder?.speaker==='Village elder'&&elder.text==='''+repr(ELDER_OLD)+'''){
  elder.text=ARRIVAL_FUEL_ELDER;
  a.splice(j-2,0,{speaker:'Major Meghnadh',text:ARRIVAL_FUEL_ASK})
 }
}
function restoreOpening(q){''')
    # Leave the exact existing priest/farmer cues unchanged, including the
    # farmer's acknowledgment and the existing modern-production release gate.
    rep("narrative('Village elder',"+repr(ELDER_OLD)+");narrative('Major Meghnadh',"+repr(MAJOR_OLD)+")",
        "narrative('Major Meghnadh',ARRIVAL_FUEL_ASK);narrative('Village elder',ARRIVAL_FUEL_ELDER);narrative('Expedition engineer',ARRIVAL_FUEL_ENGINEER);narrative('Major Meghnadh',ARRIVAL_FUEL_BUILD)")
    rep("S=q;restoreOpening(q);restoreArrivalWorks(q);",
        "S=q;restoreOpening(q);restoreArrivalWorks(q);restoreArrivalFuelDialogue(q);")
    return s
