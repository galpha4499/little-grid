"""Feedback for out-of-region campaign worker rallies; no routing changes."""
from pathlib import Path
def apply_worker_rally_edge(s):
    if 'BHARAT_WORKER_RALLY_EDGE_V1' in s:return s
    a="let [wx,wy]=toWorld(sx,sy);if(!inRegion(wx,wy)){if(mode?.m==='drop'&&mode.craft){"
    b="""let [wx,wy]=toWorld(sx,sy);if(!inRegion(wx,wy)){
  // BHARAT_WORKER_RALLY_EDGE_V1: preserve the active city edit and explain the boundary.
  if(campaignActive()&&mode?.m==='rally'&&byId.get(mode.b)?.k==='city'&&byId.get(mode.b)?.s===0)return toast('Choose a land rally point inside the map');
  if(mode?.m==='drop'&&mode.craft){"""
    assert s.count(a)==1
    return s.replace(a,b,1)
if __name__=='__main__':
 p=Path('bharat/index.html');p.write_text(apply_worker_rally_edge(p.read_text()))
