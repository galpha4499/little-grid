"""BHARAT_ARRIVAL_WAVE_COMMITMENT_V1: isolated campaign continuity layer."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_ARRIVAL_WAVE_COMMITMENT_V1' not in s:
    pairs=[["if(j===1&&(!X.secured[0]||arrivalWorksPending()||!arrivalResourcesReady()))return","// BHARAT_ARRIVAL_WAVE_COMMITMENT_V1\n if(j===1&&(!X.secured[0]||arrivalWorksPending()||!X.resourceTime&&!arrivalResourcesReady()))return"]]
    for a,b in pairs:
        assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
    p.write_text(s)
