"""A restrained, in-world label for the existing assigned Para SF escort."""
from pathlib import Path

def apply_royal_escort_marker(s):
    marker='// BHARAT_ROYAL_ESCORT_MARKER_V1'
    if marker in s:
        return s
    anchor='function drawScoutRideMark(u,f,g=x){'
    assert s.count(anchor)==1
    layer="""// BHARAT_ROYAL_ESCORT_MARKER_V1 — one existing escort ID, no added state.
function drawRoyalEscortMark(f,g=x){
 const p=currentRoyalEscort();
 if(!p||handGod?.u===p||!onscreen(p.x,p.y,40)||!(S.reveal||vis[tcell(p.x,p.y)])||
    !VIPS.every(k=>S.u.some(u=>u.k===k&&u.s===0&&u.hp>0)))return false;
 // Use exactly the already-painted Para group position, never advance its
 // render cache. Draw before normal fog; no separate reveal or tracking.
 const q=eased.get(p),a=q?.x??p.px+(p.x-p.px)*f,b=q?.y??p.py+(p.y-p.py)*f,
       scale=clamp(1/z,.55,2),label='Royal escort';
 g.save();g.translate(a,b+17*scale);g.scale(scale,scale);
 g.font='700 11px system-ui';g.textAlign='center';g.textBaseline='middle';
 const w=Math.ceil(g.measureText(label).width)+14;
 g.fillStyle='#22251eee';g.strokeStyle='#e2ba75';g.lineWidth=1.1;
 g.beginPath();g.roundRect(-w/2,-7,w,14,4);g.fill();g.stroke();
 g.beginPath();g.moveTo(-4,-7);g.lineTo(0,-11);g.lineTo(4,-7);g.closePath();g.fill();g.stroke();
 g.fillStyle='#f7e8bf';g.fillText(label,0,.2);g.restore();return true
}
"""
    s=s.replace(anchor,layer+anchor,1)
    old=' for(let [,k,u] of list)if(k===1&&u.s===0&&u.k===\'scout\')drawScoutRideMark(u,f);'
    assert s.count(old)==1
    return s.replace(old,old+'\n drawRoyalEscortMark(f);',1)

if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_royal_escort_marker(p.read_text()))
