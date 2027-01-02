"""A map pointer losing capture is cancelled, never an order or a phantom finger."""
MARK='// BHARAT_CANVAS_CAPTURE_RECOVERY_V1'
def apply_canvas_capture_recovery(s):
    if MARK in s:return s
    a="cv.onpointerup=cv.onpointercancel=e=>{if(e.type==='pointercancel'||flash0||drag?.moved||drag?.box||boxMode)lastTap.t=-Infinity;clearTimeout(hold);pts.delete(e.pointerId);let d=drag;if(pts.size)return;drag=null;if(flash0){flash0=0;return}if(!d||e.type==='pointercancel')return"
    b="""// BHARAT_CANVAS_CAPTURE_RECOVERY_V1
cv.onpointerup=cv.onpointercancel=cv.onlostpointercapture=e=>{
 // The browser also emits lostpointercapture after a successful pointerup.
 // Ignore untracked releases so that natural double taps still work.
 if(!pts.has(e.pointerId))return;
 const cancelled=e.type==='pointercancel'||e.type==='lostpointercapture';
 if(cancelled&&handGod?.id===e.pointerId)handGod=null;
 if(e.type==='lostpointercapture')lastTap.t=-Infinity;
 if(e.type==='pointercancel'||flash0||drag?.moved||drag?.box||boxMode)lastTap.t=-Infinity;clearTimeout(hold);pts.delete(e.pointerId);let d=drag;if(pts.size)return;drag=null;if(flash0){flash0=0;return}if(!d||cancelled)return"""
    assert s.count(a)==1
    return s.replace(a,b,1)
