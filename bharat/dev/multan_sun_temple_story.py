"""Existing two-map narrative causality: local shrine first, Multan across river."""
MARK='// BHARAT_MULTAN_SUN_TEMPLE_STORY_V1'
ELDER_OLD='Both villages are safe. Word has reached Raja Dahir. But the king is surrounded. He needs you now.'
ELDER='Both villages are safe. Pilgrims who saw you defend our Devi shrine carried word to Multan’s priests. The priests told Raja Dahir. Now the king is surrounded. He needs you.'
DAHIR_OLD='I am Raja Dahir of Sindh. Your strange weapons saved my life. Now I beg you to save theirs. Surya Devi and Parimal Devi are sheltering in the fortified village across the river. Bring my daughters home.'
DAHIR='I am Raja Dahir of Sindh. Multan’s priests told me how you protected their pilgrims. Now I owe you my life. Surya Devi and Parimal Devi shelter at the Sun Temple of Multan across the river. Protect the shrine of Surya and bring them home.'
RESCUE_OLD='The king is safe. The princesses are across the river, at the fortified royal village. Bring them home under Para escort.'
RESCUE='The king is safe. Across the river, the princesses shelter in the fortified court of the Multan Sun Temple. Protect the shrine of Aditya and bring them home under Para escort.'
ESCORT_OLD='Surya Devi. Parimal Devi. Stay with the Paras in your royal carriage. We will lead you south to your father at the Expedition Fort.'
ESCORT='Surya Devi. Parimal Devi. We are here to defend the Sun Temple and bring you home. Stay with the Paras in your royal carriage. We will lead you south to your father.'

def apply_multan_sun_temple_story(s):
    if MARK in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:120],s.count(a));s=s.replace(a,b,1)
    rep("const CHAPTERS=[",'''// BHARAT_MULTAN_SUN_TEMPLE_STORY_V1 — existing northern refuge in compressed alternate history.
const MULTAN_SUN_TEMPLE='Multan Sun Temple';
function royalSanctuaryName(b){
 return S.sc?.royalIntro&&!S.test&&!S.prac&&S.sc.fort===b?.i?MULTAN_SUN_TEMPLE:'Fortified royal village'
}
const MULTAN_ELDER='''+repr(ELDER)+''';
const MULTAN_DAHIR='''+repr(DAHIR)+''';
const MULTAN_RESCUE='''+repr(RESCUE)+''';
const MULTAN_ESCORT='''+repr(ESCORT)+''';
const CHAPTERS=[''')
    # The old pre-royal-intro layout is deliberately not labelled as northern Multan.
    rep("{t:'Bring Paras to the princesses at the fortified royal village',at:",
        "{get t(){return S.sc?.royalIntro?'Protect Multan Sun Temple and reach both princesses':'Bring Paras to the princesses at the fortified royal village'},at:")
    for who,old,key in [('East Village elder',ELDER_OLD,'MULTAN_ELDER'),('Raja Dahir',DAHIR_OLD,'MULTAN_DAHIR'),('Major Meghnadh',RESCUE_OLD,'MULTAN_RESCUE'),('Major Meghnadh',ESCORT_OLD,'MULTAN_ESCORT')]:
        rep("narrative("+repr(who)+","+repr(old)+")","narrative("+repr(who)+","+key+")")
    rep("function narrative(speaker,text){S.dialogue??=[];S.dialogue.push({speaker,text})}",
        """function narrative(speaker,text){S.dialogue??=[];S.dialogue.push({speaker,text})}
function restoreMultanTempleDialogue(q){
 if(!q?.sc||q.test||q.prac||!Array.isArray(q.dialogue))return;
 // Only exact authored cards in the appropriate campaign chapter. Do not
 // replace arbitrary player text, Qasim's lines or any other saved scene.
 const entries=q.sc.map===1?[
  ['East Village elder',MULTAN_ELDER,["""+repr(ELDER_OLD)+""",'Both villages are safe. Word has reached Raja Dahir, but the king is surrounded. He needs you now.']]
 ]:q.sc.royalIntro?[
  ['Raja Dahir',MULTAN_DAHIR,["""+repr(DAHIR_OLD)+""",'I am Raja Dahir of Sindh. Your strange weapons saved my life. Now I ask you for theirs. Surya Devi and Parimal Devi are trapped at the old fort. Bring my daughters home.','I am Raja Dahir of Sindh. Your strange machines and weapons are unknown to me, yet you have saved my life. I would not abandon my people or my daughters. Surya Devi and Parimal Devi are trapped at the old fort. I beseech you: bring them home.']],
  ['Major Meghnadh',MULTAN_RESCUE,["""+repr(RESCUE_OLD)+""",'The king is safe. The princesses are beyond the village, across the river. Send Paras north to the Old Royal Fort.','The king is safe. The princesses are beyond the village, across the river. Send Paras north to the fortified royal village. Approach both princesses, then tap the ground beside this Expedition Fort with your Paras selected. They will follow.']],
  ['Major Meghnadh',MULTAN_ESCORT,["""+repr(ESCORT_OLD)+"""]]
 ]:[];
 for(const d of q.dialogue){const m=entries.find(([speaker,,old])=>d?.speaker===speaker&&old.includes(d.text));if(m)d.text=m[1]}
}""")
    rep("S=q;restoreOpening(q);restoreArrivalWorks(q);nameMeghnadh();",
        "S=q;restoreOpening(q);restoreArrivalWorks(q);restoreMultanTempleDialogue(q);nameMeghnadh();")
    # Exact castle object and current northern royal-intro variant; never rename
    # the settlement record or the legacy direct-start southern fort.
    rep("let label='Fortified royal village',w=x.measureText(label).width+16",
        "let label=royalSanctuaryName(b),w=x.measureText(label).width+16")
    rep("b.old?'Fortified royal village':nameB(b)","b.old?royalSanctuaryName(b):nameB(b)")
    rep("o.old?'the royal village':o.q?o.name:U[o.k][0]",
        "o.old?royalSanctuaryName(o):o.q?o.name:U[o.k][0]")
    rep("'Send Paras to the fortified royal village first'","'Send Paras to '+royalSanctuaryName(byId.get(S.sc?.fort))+' first'")
    rep("if(X.fort===b.i)return 'The fortified royal village is a required campaign objective';",
        "if(X.fort===b.i)return royalSanctuaryName(b)+' is a required campaign objective';")
    rep("if(!S.sc.met)return ['Send Paras to both princesses at the royal village','see:'+at.i];",
        "if(!S.sc.met)return ['Protect Multan Sun Temple · Reach both princesses','see:'+at.i];")
    rep("Both villages are secure and your resource base stands. Raja Dahir has heard of your arrival. <strong>Paras: Jai Bhawani!</strong>",
        "Both villages are secure and your resource base stands. Pilgrims carried word of the Devi shrine’s defence to Multan’s priests, who alerted Raja Dahir. His daughters shelter across the river at the Sun Temple. <strong>Paras: Jai Bhawani!</strong>")
    rep("First, defend both villages and establish the expedition base. Then protect Raja Dahir and lead him back. Select Paras and approach the princesses across the river; move the Paras to the Expedition Fort, and the royals follow. Capture both invading strongholds last.",
        "First, defend the villages and establish the expedition base. Then protect Raja Dahir and lead him back. Cross the river to the fortified Multan Sun Temple, protect its court and approach both princesses. Move the Paras to the Expedition Fort; the royals follow. Capture both invading strongholds last.")
    rep("Sindhi farmers, timber workers and miners provide supplies. Protect the Devi temple, build gates and strengthen the village palisades with mined metal.",
        "Sindhi farmers, timber workers and miners provide supplies. Protect the local Devi shrine, build gates and strengthen the palisades with mined metal. The northern royal sanctuary represents the historic Multan Sun Temple on this compressed alternate-history map.")
    rep("Inspired by the Chachnama, a thirteenth-century telling of the fall of Sindh.</p>",
        "Inspired by the Chachnama, a thirteenth-century telling of the fall of Sindh. Geography is compressed.</p>")
    return s
