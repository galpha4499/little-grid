"""Owner playtest: larger historical formations, no changes to player stats."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_INVASION_SCALE_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    rep('let n=j?[14,17,20][d]:[10,12,14][d],L=[]','/* BHARAT_INVASION_SCALE_V1 */ let n=j?[24,30,36][d]:[18,22,26][d],L=[]')
    rep('size:[10,14,20],grow:[2,3,4.5],most:[36,52,70],cap:170','size:[14,20,28],grow:[3,4,6],most:[48,68,90],cap:170')
    p.write_text(s)
