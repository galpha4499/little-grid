"""Drone fictional reconnaissance presentation using the original satellite artwork."""
from pathlib import Path
def apply_drone_scan(s):
    if 'BHARAT_DRONE_SCAN_SCOUT_V1' in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    rep('function passOver(){',Path(__file__).with_name('drone_scan.js').read_text()+'\nfunction passOver(){')
    rep("if(N(0).sat>0){let w=watch(0);g.fillStyle=", "drawDroneScanPings(g);\n if(N(0).sat>0){let w=watch(0);g.fillStyle=")
    rep("if(expeditionHQ(b))for(const k of HQVEH)a+=order_('u',k,b,campaignUnitLabel(k),k)", "if(expeditionHQ(b)){for(const k of HQVEH)a+=order_('u',k,b,campaignUnitLabel(k),k);a+=droneScanActionCard(b)}")
    rep("if(started&&!dlg.open)manualStoryCamera();", "if(v==='droneScan'){if(+k!==b?.i||!droneScanLaunch(b))toast('Drone is unavailable · finish rebuilding, resume play or wait for cooldown');return}\n if(started&&!dlg.open)manualStoryCamera();")
    return s
if __name__=='__main__':
    p=Path('bharat/index.html');p.write_text(apply_drone_scan(p.read_text()))
