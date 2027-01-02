"""Reject impossible campaign worker-city rally taps on water, keep existing rally and mode."""
from pathlib import Path
def apply_worker_rally_water(s):
    if 'BHARAT_WORKER_RALLY_WATER_V1' in s:return s
    a=" if(campaignActive()&&b?.s===0&&b.k==='city'){\n  const engineer=expeditionHQ(b),role=engineer?'Engineers':'Sindhi villagers';"
    b=""" if(campaignActive()&&b?.s===0&&b.k==='city'){
  // BHARAT_WORKER_RALLY_WATER_V1: a city rally is a land-worker command.
  // Never erase the player's existing work/rally assignment on river taps.
  if(at(x,y)===1&&!has(0,'dock'))return toast('Workers cross at bridges · choose a land rally point');
  const engineer=expeditionHQ(b),role=engineer?'Engineers':'Sindhi villagers';"""
    assert s.count(a)==1
    return s.replace(a,b,1)
if __name__=='__main__':
 p=Path('bharat/index.html');p.write_text(apply_worker_rally_water(p.read_text()))
