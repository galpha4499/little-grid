"""Render village worker groups with separate openly licensed civilian atlases."""
from pathlib import Path
import re
root=Path('bharat');p=root/'index.html';s=p.read_text()
if 'BHARAT_VILLAGER_RENDER_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a[:120],s.count(a))
        s=s.replace(a,b,1)
    rep(' if(citizen){\n  const job=',""" if(citizen&&u.villager&&PAST.village1?.i&&PAST.village2?.i){
  // BHARAT_VILLAGER_RENDER_V1. Traditional workers use the same unarmed bodies and frozen ground scale.
  for(const [ox,oy,n] of workerGroup){let key=(u.i+n)%2?'village1':'village2',act=moving?'walk':'idle',i=moving?D(pose.step*8):D(idle*2+n)%2;pastFrame(x,key,0,act,i,facing,a+ox,b+oy)}
  return true
 }
 if(citizen){
  const job=""")
    rep('War elephant and Sindhi spearmen based on art from','War elephant, Sindhi spearmen and villagers based on art from')
    rep('github.com/galpha4499/little-grid/blob/main/bharat/past/CREDITS.md','github.com/galpha4499/little-grid/blob/astra/bharat-demo/bharat/past/CREDITS.md')
    p.write_text(s)
sw=root/'sw.js';s=sw.read_text();s=re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'16'",s,count=1);sw.write_text(s)
