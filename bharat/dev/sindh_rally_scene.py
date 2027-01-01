"""Royal reunion and villagers' visible rally; new copy matches fortified village."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_SINDH_RALLY_V1' not in s:
 def rep(a,b):
  global s
  assert s.count(a)==1,(a[:120],s.count(a));s=s.replace(a,b,1)
 rep("Our special AI translators let us speak your language. Tell him we did not come for his land. We came to defend it.","Our special AI translators let us speak your language. We did not come for your land. We came to defend it.")
 rep("Now I ask you for theirs. Surya Devi and Parimal Devi are trapped at the old fort. Bring my daughters home.","Now I beg you to save theirs. Surya Devi and Parimal Devi are sheltering in the fortified village across the river. Bring my daughters home.")
 rep("Bring Paras to the princesses at the Old Royal Fort","Bring Paras to the princesses at the fortified royal village")
 rep("Send Paras north to the Old Royal Fort.","Send Paras north to the fortified royal village.")
 rep("Send Expedition special forces to the old fort first","Send Paras to the fortified royal village first")
 rep("b.old?'Old royal fort':nameB(b)","b.old?'Fortified royal village':nameB(b)")
 rep("A column has left the Umayyad camp. It is heading for the old fort, where Dahir’s daughters are","A column has left the Umayyad camp. It is heading for the fortified village where Dahir’s daughters are")
 rep("Send special forces to the old fort and Surya Devi and Parimal Devi will follow them.","Send special forces to the fortified royal village and Surya Devi and Parimal Devi will follow them.")
 rep("We have come home. We will not abandon our people.","Send word to the villages, Father. Let our people know we are safe.")
 rep("My daughters have returned. From this day, Sindh will stand with the expedition. We will defend our kingdom together.","My daughters have returned. From this day, Sindh will stand with the expedition. Send word: we will defend our homes together.")
 rep("safe:'Surya Devi and Parimal Devi are home. Word spreads, and Sindh rallies to them'","safe:'The royal family is safe. Word spreads: Sindh rallies behind the expedition'")
 rep("rally:'Spearmen have come in to join Dahir’s daughters'","rally:'Volunteers from Sindh have taken up arms to defend their villages'")
 rep("rescuePursuit(X,ladies);if(c&&X.met&&ladies.length===VIPS.length","rescuePursuit(X,ladies);if(c&&(!X.royalIntro||!!king())&&X.met&&ladies.length===VIPS.length")
 # The dialogue is triggered exactly when the real allied reinforcements spawn.
 rep("rehash();say(0,'Sindh has rallied behind the expedition',c.x,c.y,'lab')","rehash();narrative('Sindhi villagers','Jai Bhawani! We will fight for our motherland!');say(0,'Jai Bhawani! Sindh has rallied behind the expedition',c.x,c.y,'lab')")
 rep("}else if(/Qasim/.test(d.speaker))","}else if(d.speaker==='Sindhi villagers')p=royalHome();else if(/Qasim/.test(d.speaker))")
 rep("function story(){","// BHARAT_SINDH_RALLY_V1\nfunction story(){")
 p.write_text(s)
