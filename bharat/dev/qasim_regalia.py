"""Original restrained cavalry cloth standard; no model/engine changes."""
from pathlib import Path
MARK='BHARAT_QASIM_REGALIA_V1'
def apply_qasim_regalia(s):
    if MARK in s:return s
    src=Path(__file__).with_name('qasim_regalia.js').read_text()
    old="""function qasimBanner(p){
 x.save();x.strokeStyle='#775337';x.lineWidth=1.25;x.beginPath();x.moveTo(p.x+1,p.y-12);x.lineTo(p.x+1,p.y-40);x.stroke()
 x.fillStyle='#a83c2d';x.beginPath();x.moveTo(p.x+1,p.y-40);x.lineTo(p.x+13,p.y-37);x.lineTo(p.x+1,p.y-31);x.fill();x.restore()
}"""
    assert s.count(old)==1
    s=s.replace(old,'// '+MARK+chr(10)+src,1)
    old='  if(k===\'qasim\'&&j===1)qasimBanner(pos)'
    assert s.count(old)==1
    s=s.replace(old,'  if(k===\'qasim\'&&j===1)qasimBanner(pos,m,now)',1)
    return s
if __name__=='__main__':
    p=Path('bharat/index.html');s=p.read_text();p.write_text(apply_qasim_regalia(s))
