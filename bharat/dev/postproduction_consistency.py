"""Last copy/landmark corrections, no new mechanics."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_POSTPRODUCTION_V1' not in s:
 def rep(a,b):
  global s
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 rep("{t:'Break the Umayyad camp in the north'","{t:'Capture the remaining Umayyad strongholds'")
 rep("st('Current objective',goal()?.t||'Complete')","st('Current objective',campaignAdvice()?.[0]||goal()?.t||'Complete')")
 rep("capture the invading army’s camp.","capture both invading strongholds.")
 rep("['Take the camp','Wear down enemy forces and camp defences, then send special forces or allied spearmen to occupy it. Keep all three royals alive.']","['Take the strongholds','Wear down enemy forces and both stronghold defences, then send Paras or allied spearmen to occupy them. Keep all three royals alive.']")
 rep("Walls down. Send infantry to take it.","Walls down. Send Paras or Sindhi spearmen to occupy it.")
 rep("if(mineU.every(waitingVIP))return toast('Send Paras to the fortified royal village first')","if(mineU.every(waitingVIP))return toast(mineU.some(u=>u.k==='dahir')?'Defeat the besiegers and approach Raja Dahir with Paras':'Send Paras to the fortified royal village first')")
 rep("The king is safe. The princesses are beyond the village, across the river. Send Paras north to the fortified royal village. Approach both princesses, then tap the ground beside this Expedition Fort with your Paras selected. They will follow.","The king is safe. The princesses are across the river, at the fortified royal village. Bring them home under Para escort.")
 rep("First, liberate both villages and establish the expedition base. Then protect Raja Dahir, reunite his family at the fort, and capture both invading strongholds.","First, liberate both villages and establish the expedition base. Then protect Raja Dahir and lead him back. Select Paras and approach the princesses across the river; move the Paras to the Expedition Fort, and the royals follow. Capture both invading strongholds last.")
 rep("Dahir lives. His daughters are free. The invading strongholds have fallen. Sindh stands. <strong>Paras: Jai Bhawani!</strong>","Dahir lives. His daughters are free. The invading strongholds have fallen. Sindh stands.<br><em>Meghnadh: We have saved Sindh. Bharatvarsh awaits.</em><br><strong>Paras: Jai Bhawani!</strong>")
 rep("function plate(b){\n if(b.k!=='city')","""// BHARAT_POSTPRODUCTION_V1
function plate(b){
 if(b.old){const scale=clamp(1/z,.55,1.4);x.save();x.translate(b.x,b.y+48);x.scale(scale,scale);x.font='600 11px system-ui';x.textAlign='center';x.textBaseline='middle';let label='Fortified royal village',w=x.measureText(label).width+16;x.fillStyle='#24251bcc';x.beginPath();x.roundRect(-w/2,-8,w,16,8);x.fill();x.fillStyle='#e0cda4';x.fillText(label,0,0);x.restore();return}
 if(b.k!=='city')""")
 p.write_text(s)
