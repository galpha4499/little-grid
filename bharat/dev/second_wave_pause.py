"""Give the player the full 35-second briefing pause before the second Map 1 wave."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_SECOND_WAVE_PAUSE_V1' not in s:
 a=" let v=arrivalVillages()[j];if(!v||(!X.found[j]&&S.t<X.next))return"
 b=""" // BHARAT_SECOND_WAVE_PAUSE_V1: first contact can start wave one early; wave two always waits after oil.
 let v=arrivalVillages()[j];if(!v||(S.t<X.next&&(j===1||!X.found[j])))return"""
 assert s.count(a)==1,(a,s.count(a));p.write_text(s.replace(a,b,1))
