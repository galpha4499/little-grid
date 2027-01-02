"""Preserve the real liberated Riverside village's original decorative footprint.
Apply alongside the independent actual liberation gameplay layer (which owns
the pseudo-site visibility, saved city ID and label). No new asset, simulation
object, market mechanic, housing lot or fabricated allegiance marker.
"""
from pathlib import Path

def apply_riverside_visual_continuity(s):
    if 'BHARAT_RIVERSIDE_VISUAL_CONTINUITY_V1' in s:return s
    a='function drawPastCity(b){'
    b='''// BHARAT_RIVERSIDE_VISUAL_CONTINUITY_V1 — the actual optional liberated village.
// Exact previous village silhouette, same real ownership badge and physical
// district homes/production. No second decorative city or fake faction flag.
function riversideVillageArt(b){
 return !!b&&campaignActive()&&S.sc.map!==1&&S.sc.riversideLiberated===b.i&&
        b.k==='city'&&b.x===590&&b.y===875;
}
function drawRiversideVillageArt(b,g=x){
 villageCore(g,b.x,b.y,.95,0);
 // A modest reopened stall on actual friendly control only. The existing
 // cloth/grain decal retains its prior 22×14 stamp; no fake income or worker.
 if(b.s===0&&b.done>=1&&b.hp>0){
  const goods=marketCourtyardGoods();
  g.drawImage(goods,b.x-42*.95,b.y+26*.95,22*.95,14*.95);
 }
}
function drawPastCity(b){'''
    assert s.count(a)==1
    s=s.replace(a,b,1)
    a=""" x.save();x.globalAlpha=done?.35+.6*b.done:1;const kind=S.sc?.map===1?(b.i===S.sc.villages?.[0]?'river':b.i===S.sc.villages?.[1]?'east':'major'):'major';if(ART.grandTemple)grandSindhCore(x,b.x,b.y,f,level(b),kind);else villageCore(x,b.x,b.y,f,level(b));"""
    b=""" x.save();x.globalAlpha=done?.35+.6*b.done:1;
 if(riversideVillageArt(b))drawRiversideVillageArt(b);
 else{const kind=S.sc?.map===1?(b.i===S.sc.villages?.[0]?'river':b.i===S.sc.villages?.[1]?'east':'major'):'major';if(ART.grandTemple)grandSindhCore(x,b.x,b.y,f,level(b),kind);else villageCore(x,b.x,b.y,f,level(b));}"""
    assert s.count(a)==1
    s=s.replace(a,b,1)
    a="function drawCity(b){\n if(expeditionHQ(b))return drawExpeditionFort(b)\n if(b.s===1)return drawCamp(b)"
    b="function drawCity(b){\n if(expeditionHQ(b))return drawExpeditionFort(b)\n if(ART.pastTown&&riversideVillageArt(b))return drawPastCity(b)\n if(b.s===1)return drawCamp(b)"
    assert s.count(a)==1
    return s.replace(a,b,1)

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve();a.output.write_text(apply_riverside_visual_continuity(a.source.read_text()))
