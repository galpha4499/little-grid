from pathlib import Path
p=Path('bharat/index.html')
s=p.read_text()
old="if(mineU.every(waitingVIP))return toast(mineU.some(u=>u.k==='dahir')?'Defeat the besiegers and approach Raja Dahir with Paras':'Send Paras to the fortified royal village first');for(let u of mineU)u.explore=0;"
new="""if(mineU.every(waitingVIP))return toast(mineU.some(u=>u.k==='dahir')?'Defeat the besiegers and approach Raja Dahir with Paras':'Send Paras to the fortified royal village first');
  // BHARAT_REJECTED_WATER_ORDER_V1: a rejected campaign ground tap does not cancel an existing command; docks are not available.
  if(campaignActive()&&at(wx,wy)===1&&!mineU.some(u=>naval(u.k)||flies(u.k))&&!has(0,'dock'))return toast('Ground units cross at bridges · choose a land destination');
  for(let u of mineU)u.explore=0;"""
assert s.count(old)==1
p.write_text(s.replace(old,new))
