"""Scope: live historical infantry gait and stable stationary ranks only."""
from pathlib import Path
MARK='BHARAT_HISTORICAL_FOOT_MOTION_V1'
def apply_historical_foot_motion(s):
    if MARK in s:return s
    src=Path(__file__).with_name('historical_foot_motion.js').read_text()
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    rep('const HIST_STRIDE={uhorse:14,qasim:14,ucamel:20,eleph:18,dahir:18,surya:8,parimal:8,wagon:24};',
        'const HIST_STRIDE={uhorse:14,qasim:14,ucamel:20,eleph:18,dahir:18,surya:8,parimal:8,wagon:24,sspear:10,uspear:10,sbow:8.5,ubow:8.5};')
    rep('function drawPast(u,a,b,f){','// '+MARK+'\n'+src+'\nfunction drawPast(u,a,b,f){')
    rep(' if(HISTORICAL_MOTION_KEYS.has(k))return drawHistoricalMotion(u,a,b,yaw,now,since);',
        ' if(HISTORICAL_MOTION_KEYS.has(k))return drawHistoricalMotion(u,a,b,yaw,now,since);\n if(HIST_FOOT_MOTION_KEYS.has(k))return drawHistoricalFootMotion(u,a,b,yaw,now,since);')
    return s
if __name__=='__main__':
    p=Path('bharat/index.html');s=p.read_text();p.write_text(apply_historical_foot_motion(s))
