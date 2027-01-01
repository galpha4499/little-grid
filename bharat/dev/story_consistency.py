"""Narrative continuity and source framing, without changing scenario goals."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_STORY_CONSISTENCY_V1' not in s:
 def rep(a,b):
  global s
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 pairs=[
 ("para:['Expedition special forces'","para:['Paras'"),
 ("'Brahmanabad','Aror','Multan','Alor','Rawar'","'Brahmanabad','Aror','Multan','Debal','Rawar'"),
 ('The engineers have restored a scout car and helicopter; a missile team has joined them.','The engineers have restored another scout car and the helicopter; a missile team has joined them.'),
 ('The helicopter can fly, the scout car is ready, and the missile team has joined us.','The helicopter can fly, another scout car is ready, and the missile team has joined us.'),
 ('You stood between our families and the mleccha barbarians invading our land. We have oil and metal nearby. Make your base here.','You stood between our families and the invading army. Black oil seeps from the ground nearby, and there is ore in the hills. Make your base here.'),
 ("else narrative('Village elder','Both villages are safe.","else narrative('East Village elder','Both villages are safe."),
 ('I trained this battalion in secret for a decade. Then AI opened a wormhole into the past. We seized the prototype and crossed. The gate closed behind us.','I trained this battalion in secret for a decade. Politics had failed our people. When AI opened a wormhole into the past, we took control of our own base, seized the prototype and crossed. The gate closed behind us.'),
 ("X.dahirMet=1;narrative('Muhammad ibn al-Qasim · Umayyad camp'","X.dahirMet=1;if(S.u.some(u=>u.k==='qasim'&&u.s===1&&u.hp>0))narrative('Muhammad ibn al-Qasim · Umayyad camp'"),
 ("X.epilogue=1;narrative('Raja Dahir','Sindh is free. My people owe you their lives.')","X.epilogue=1;narrative('Raja Dahir',S.u.some(u=>u.k==='qasim'&&u.s===1&&u.hp>0)?'Al-Qasim survives, but his army holds no stronghold in Sindh. My people owe you their lives.':'Al-Qasim has fallen, and his strongholds are taken. Sindh is free. My people owe you their lives.')"),
 ('Inspired by historical accounts of Sindh recorded in the Chachnama.','Inspired by the Chachnama, a thirteenth-century telling of the fall of Sindh.'),
 ('Dahir lives. His daughters are free.','Dahir lives. His daughters are safe.'),
 ('First, liberate both villages','First, defend both villages'),
 ]
 for a,b in pairs:rep(a,b)
 s=s.replace('The daughters await Expedition special forces','The daughters await the Paras')
 rep('function narrative(speaker,text){','// BHARAT_STORY_CONSISTENCY_V1\nfunction narrative(speaker,text){')
 p.write_text(s)
