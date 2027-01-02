"""Apply existing local dry-corner recovery to a directly ordered single scout move."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_SOLO_SCOUT_TERRAIN_V1' not in s:
 a='||routeOrder&&!routeOrder.atk&&ground[cell(a,b)]>1'
 b=a+"||campaignActive()&&u.s===0&&u.k==='scout'&&u.o?.a==='go'&&!u.o.atk&&u.o.x===u.o.gx&&u.o.y===u.o.gy&&ground[cell(a,b)]>1"
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
 a=' // BHARAT_FORMATION_TERRAIN_CORNER_V1: explicit non-attacking formation orders use the same recovery for mountain/forest cuts before final-slot routing.'
 b=a+'\n // BHARAT_SOLO_SCOUT_TERRAIN_V1: the single scout move uses existing local dry-corner recovery instead of clipping forest/mountain.'
 assert s.count(a)==1;p.write_text(s.replace(a,b,1))
