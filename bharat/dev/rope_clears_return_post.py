"""An explicit campaign rope deployment replaces earlier autonomous return positions."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_ROPE_RETURN_POST_V1' not in s:
 # Scope to the Para rope function only. Preserve legacy non-rope SF behavior.
 a='function ropeDrop(L,x,y){'
 b='// BHARAT_ROPE_RETURN_POST_V1: this new deployment supersedes the old autonomous return positions.\n'+a
 assert s.count(a)==1;s=s.replace(a,b,1)
 a='h.rope={x0:h.x,y0:h.y,x1:x,y1:y,t:0,T};give(h,null);h.explore=0;'
 b=a+'if(campaignActive())h.post=null;'
 assert s.count(a)==1;s=s.replace(a,b,1)
 a="u.fly={rope:h.i,x0:h.x,y0:h.y,x1:a,y1:b,safeX:u.x,safeY:u.y,t:0,T};give(u,null);u.fortified=0;u.explore=0"
 b=a+';if(campaignActive())u.post=null'
 assert s.count(a)==1;s=s.replace(a,b,1)
 p.write_text(s)
