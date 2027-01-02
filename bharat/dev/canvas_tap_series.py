"""A canvas double tap must be two consecutive taps, not separated by a drag/pinch/cancellation."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_CANVAS_TAP_SERIES_V1' not in s:
 a='let pts=new Map(),drag=null,pinch=0,lastTap={t:0,x:0,y:0},hold=0'
 b=a+'\n// BHARAT_CANVAS_TAP_SERIES_V1: a completed non-tap gesture ends the previous tap series.'
 assert s.count(a)==1;s=s.replace(a,b,1)
 a='cv.onpointerup=cv.onpointercancel=e=>{clearTimeout(hold);pts.delete(e.pointerId);let d=drag;if(pts.size)return;drag=null;if(flash0){flash0=0;return}'
 b='cv.onpointerup=cv.onpointercancel=e=>{if(e.type===\'pointercancel\'||flash0||drag?.moved||drag?.box||boxMode)lastTap.t=-Infinity;clearTimeout(hold);pts.delete(e.pointerId);let d=drag;if(pts.size)return;drag=null;if(flash0){flash0=0;return}'
 assert s.count(a)==1;s=s.replace(a,b,1);p.write_text(s)
