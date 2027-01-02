"""Keep airborne rope passengers out of ordinary ground separation until they land."""
from pathlib import Path
p=Path('bharat/index.html')
s=p.read_text()
if 'BHARAT_GROUNDED_ROPE_COLLISION_V1' not in s:
 a='if(v===u||v.at||naval(v.k)!==naval(u.k)'
 b='if(v===u||v.at||campaignActive()&&v.s===0&&v.fly?.rope||naval(v.k)!==naval(u.k)'
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b,1)
 a=' // Keep units from standing inside one another. Big vehicles need more room than soldiers.'
 b=a+'\n // BHARAT_GROUNDED_ROPE_COLLISION_V1: an airborne rope passenger must not push a grounded unit before landing.'
 assert s.count(a)==1;p.write_text(s.replace(a,b,1))
