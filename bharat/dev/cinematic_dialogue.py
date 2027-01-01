"""Concise original cinematic dialogue, retaining triggers and established characters."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_CINEMATIC_DIALOGUE_V1' not in s:
 def rep(a,b):
  global s
  assert s.count(a)==1,(a[:120],s.count(a));s=s.replace(a,b,1)
 rep("Ten years ago, Bhagwati Chamunda came to me in a dream. She placed a rifle in my hands and charged me to defend Bharatvarsh.","Ten years ago, Bhagwati Chamunda came to me in a dream. She placed a rifle in my hands. One charge: defend Bharatvarsh.")
 rep("I trained this battalion in secret for a decade. When AI opened a wormhole into the past, we seized the prototype and crossed. There is no road home.","I trained this battalion in secret for a decade. Then AI opened a wormhole into the past. We seized the prototype and crossed. The gate closed behind us.")
 rep("Sindh. The year is 711. Two villages stand in the path of the invading army. This is where history changes.","Sindh. The year is 711. Two villages stand in the path of an invading army. This time, we are here.")
 rep("Our special AI translators let us speak your language. We are here to protect you and your people.","Our special AI translators let us speak your language. Tell him we did not come for his land. We came to defend it.")
 rep("The invading army threatens the Devi temple at the heart of our village. Please protect it and our families!","The invaders approach the Devi temple at the heart of our village. Please protect it, and our families.")
 rep("You protected the Devi temple as though it were your own. We feared you at first, but you stood with us when it mattered.","You carry weapons we cannot comprehend. Yet you protected the Devi temple as though it were your own. We trust you.")
 rep("You stood between our families and the mleccha barbarians invading our land. We have oil and metal nearby. Your engineers may establish a base.","You stood between our families and the mleccha barbarians invading our land. We have oil and metal nearby. Make your base here.")
 rep("Our engineers will work with your farmers and timber workers. Together we will rebuild the walls, restore production and establish a strong base.","Engineers, work with the farmers and timber workers. Rebuild the walls. Restore production and bring the workshops to life.")
 rep("You have saved our homes and our families. Our harvests, our hands and our courage are with you. We will work alongside your engineers.","You have saved our homes and our families. Our hands and our harvest are yours to rely on. We will work alongside your engineers.")
 rep("The oil well is operational. We can fuel the helicopter and bring additional vehicles into service.","The oil well is operational. The helicopter can fly, the scout car is ready, and the missile team has joined us.")
 rep("Both villages are safe. Word has reached Raja Dahir, but the king is surrounded. He needs you now.","Both villages are safe. Word has reached Raja Dahir. But the king is surrounded. He needs you now.")
 rep("Our scouts report a royal party surrounded by the invading force. Dahir’s scattered guards have joined us, but his people still await word of their king. We must get him out alive.","Scouts report a royal party surrounded by the invading force. Dahir’s scattered guards have joined us. Bring the king out alive.")
 rep("Hajjaj expects word of our conquest. Bring Dahir’s daughters before me; they shall be sent as captives to the Caliph.","Hajjaj expects news of our conquest. Bring Dahir’s daughters before me. They shall be sent captive to the Caliph.")
 rep("I am Raja Dahir of Sindh. Your strange machines and weapons are unknown to me, yet you have saved my life. I would not abandon my people or my daughters. Surya Devi and Parimal Devi are trapped at the old fort. I beseech you: bring them home.","I am Raja Dahir of Sindh. Your strange weapons saved my life. Now I ask you for theirs. Surya Devi and Parimal Devi are trapped at the old fort. Bring my daughters home.")
 rep("Surya Devi, Parimal Devi. Stay with the Paras in your royal carriage. We will lead you south to your father at the Expedition Fort.","Surya Devi. Parimal Devi. Stay with the Paras in your royal carriage. We will lead you south to your father at the Expedition Fort.")
 rep("narrative('Expedition scout','Umayyad troops are closing in on the carriage.')","narrative('Expedition scout','Umayyad troops are closing in on the carriage. Keep it moving!')")
 rep("We feared our father had fallen. You have given us back our family.","Father! We feared we had lost you.")
 rep("We are ready to stand with our people.","We have come home. We will not abandon our people.")
 rep("My daughters are home. From this day, Sindh will stand with the expedition. Our kingdom is not theirs to take.","My daughters have returned. From this day, Sindh will stand with the expedition. We will defend our kingdom together.")
 rep("function narrative(speaker,text){","// BHARAT_CINEMATIC_DIALOGUE_V1\nfunction narrative(speaker,text){")
 p.write_text(s)
