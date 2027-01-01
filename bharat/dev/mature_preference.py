"""Separate, default-off presentation preference; never stored in the world save."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_MATURE_PREFERENCE_V1' not in s:
 def rep(a,b):
  global s
  assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
 a="const $=q=>document.querySelector(q),cv=$('#cv'),mini=$('#mini'),dlg=$('#dlg'),NEXT=0,HOME_='akhandBharat711',KEY=HOME_+'.world.v1'"
 rep(a,a+"""
// BHARAT_MATURE_PREFERENCE_V1 — opt-in visual/text preference, isolated from campaign saves.
const MATURE_KEY=HOME_+'.mature';
window.MATURE=false;
try{window.MATURE=localStorage.getItem(MATURE_KEY)==='1'}catch{}
function setMature(on){window.MATURE=on===true;try{localStorage.setItem(MATURE_KEY,window.MATURE?'1':'0')}catch{}}
""")
 rep("if(v==='storyfocus'){", "if(v==='mature'){if(campaignActive()&&dlg.dataset.k==='menu'){setMature(!window.MATURE);menu();ui(true)}return}\n if(v==='storyfocus'){")
 rep("+row('tipset','Advice',tips?'On':'Off')+row('autolv'", "+row('tipset','Advice',tips?'On':'Off')+(campaignActive()?row('mature','Mature presentation (blood / darker dialogue)',window.MATURE?'On':'Off'):'')+row('autolv'")
 p.write_text(s)
