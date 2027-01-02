"""Royal chapter automation develops existing settlements; founding is a deliberate player choice."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_ROYAL_MANUAL_EXPANSION_V1' not in s:
    a,b=["for(let [k,want] of plan){if(have(k)>=want||seenK[k])continue","// BHARAT_ROYAL_MANUAL_EXPANSION_V1\n  for(let [k,want] of plan){if(P&&s===0&&campaignActive()&&S.sc.royalIntro&&k==='city')continue;if(have(k)>=want||seenK[k])continue"]
    assert s.count(a)==1,(a,s.count(a));p.write_text(s.replace(a,b,1))
