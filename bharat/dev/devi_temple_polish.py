"""Original refined Devi temple optional asset; same silhouette, sites and scale.
Retains original grandTemple and minor shrine as fallbacks. No engine changes.
"""
from pathlib import Path

def apply_devi_temple_polish(s):
    if 'BHARAT_DEVI_TEMPLE_POLISH_V1' in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    rep('royalResidence:0,grandTemple:0','royalResidence:0,grandTemple:0,deviTemple:0')
    rep("'royalResidence','grandTemple','grandGateway'","'royalResidence','grandTemple','deviTemple','grandGateway'")
    rep("if(k==='grandTemple'||k==='grandGateway'||k==='pastTownLife'||k==='royalResidence')return;",
        "if(k==='grandTemple'||k==='grandGateway'||k==='pastTownLife'||k==='royalResidence'||k==='deviTemple')return;")
    rep("function grandTemplePiece(a,b,k=1,g=x){if(ART.grandTemple)g.drawImage(ART.grandTemple,0,0,132,180,a-22*k,b-38*k,44*k,60*k);else templePiece(a,b,k,g)}",
        """// BHARAT_DEVI_TEMPLE_POLISH_V1 — exact shrine cell and ground anchor; old atlas fallback.
function grandTemplePiece(a,b,k=1,g=x){const art=ART.deviTemple||ART.grandTemple;if(art)g.drawImage(art,0,0,132,180,a-22*k,b-38*k,44*k,60*k);else templePiece(a,b,k,g)}""")
    return s

def apply_devi_temple_polish_sw(s):
    if './deviTemple.webp' in s:return s
    return s.replace('const files=[',"const files=['./deviTemple.webp',",1)

def apply_devi_temple_polish_offline_source(s):
    return s.replace("'royalResidence','grandTemple','grandGateway'","'royalResidence','grandTemple','deviTemple','grandGateway'")

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve()
    a.output.write_text(apply_devi_temple_polish(a.source.read_text()))
