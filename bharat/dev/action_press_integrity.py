"""Keep action buttons responsive across HUD redraws, without accepting cancelled touches."""
from pathlib import Path

def apply_action_press_integrity(s):
    if 'BHARAT_ACTION_PRESS_INTEGRITY_V1' in s:
        return s
    a="""// Buttons are redrawn while the war runs, so presses are matched by action rather than by element.
let press=null
addEventListener('pointerdown',e=>{if(!pageReady)return;let b=e.target.closest?.('[data-a]');press=b&&!b.disabled?{a:b.dataset.a,x:e.clientX,y:e.clientY}:null},true)
addEventListener('pointerup',e=>{let p=press;press=null;if(p&&Math.hypot(e.clientX-p.x,e.clientY-p.y)<12){view.pressed=performance.now();act(p.a)}},true)
addEventListener('pointercancel',()=>press=null,true)
addEventListener('click',e=>{let b=e.target.closest?.('[data-a]');if(b&&performance.now()-(view.pressed||-999)>450&&!b.disabled)act(b.dataset.a)})"""
    b="""// BHARAT_ACTION_PRESS_INTEGRITY_V1 — allow redraws, but only a complete tap on the same action.
let press=null
const pressDistance=(e,p)=>Math.hypot(e.clientX-p.x,e.clientY-p.y)
addEventListener('pointerdown',e=>{
 if(!pageReady)return;
 if(press&&press.id!==e.pointerId){press.cancelled=true;view.pressed=performance.now();return}
 let b=e.target.closest?.('[data-a]');
 press=e.button===0&&e.isPrimary!==false&&b&&!b.disabled?{a:b.dataset.a,x:e.clientX,y:e.clientY,id:e.pointerId,cancelled:false}:null
},true)
addEventListener('pointermove',e=>{if(press?.id===e.pointerId&&pressDistance(e,press)>=12)press.cancelled=true},true)
addEventListener('pointerup',e=>{
 let p=press;if(!p||p.id!==e.pointerId)return;
 press=null;view.pressed=performance.now();
 // A touch may have implicit capture and the original button may have been redrawn.
 // The current visible action at release is the authority, not the old DOM node.
 let b=document.elementFromPoint(e.clientX,e.clientY)?.closest?.('[data-a]');
 if(!p.cancelled&&pressDistance(e,p)<12&&b&&!b.disabled&&b.dataset.a===p.a)act(p.a)
},true)
addEventListener('pointercancel',e=>{if(press?.id===e.pointerId){press=null;view.pressed=performance.now()}},true)
addEventListener('click',e=>{let b=e.target.closest?.('[data-a]');if(b&&!b.disabled&&(e.detail===0||performance.now()-(view.pressed||-999)>450))act(b.dataset.a)})"""
    assert s.count(a)==1, s.count(a)
    return s.replace(a,b,1)

if __name__=='__main__':
    p=Path('bharat/index.html');p.write_text(apply_action_press_integrity(p.read_text()))
