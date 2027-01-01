"""Original compact temple at period village centres; no new economy mechanic."""
from pathlib import Path
import re
root=Path('bharat');p=root/'index.html';s=p.read_text()
if 'BHARAT_DEVI_TEMPLE_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a[:120],s.count(a))
        s=s.replace(a,b,1)
    rep('space:0,pastTown:0}','space:0,pastTown:0,temple:0}')
    rep("'rigcopter','space','pastTown'].includes(k)","'rigcopter','space','pastTown','temple'].includes(k)")
    rep('function pastPiece(i,a,b,k=1,g=x){','''// BHARAT_DEVI_TEMPLE_V1
function templePiece(a,b,k=1,g=x){if(ART.temple)g.drawImage(ART.temple,0,0,132,180,a-22*k,b-38*k,44*k,60*k);else pastPiece(2,a,b,k,g)}
function pastPiece(i,a,b,k=1,g=x){''')
    rep('for(const [i,dx,dy,k] of pieces)pastPiece(i,b.x+dx*f,b.y+dy*f,k*f);','for(const [i,dx,dy,k] of pieces){if(i===2)templePiece(b.x+dx*f,b.y+dy*f,k*f);else pastPiece(i,b.x+dx*f,b.y+dy*f,k*f)}')
    rep('pastPiece(i,a+dx*f,b+dy*f,k*f,g)}','i===2?templePiece(a+dx*f,b+dy*f,k*f,g):pastPiece(i,a+dx*f,b+dy*f,k*f,g)}')
    rep("else if(k==='city'&&!s&&ART.pastTown)pastPiece(2,18,25,.7,g);","else if(k==='city'&&!s&&ART.pastTown)templePiece(18,25,.7,g);")
    p.write_text(s)
sw=root/'sw.js';t=sw.read_text();t=t.replace("const files=[","const files=['./temple.webp',",1) if './temple.webp' not in t else t
t=re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'27'",t,count=1);sw.write_text(t)
