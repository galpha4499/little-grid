"""Keep live input gated until core artwork and the actual start page are ready."""
from pathlib import Path

def apply_startup_input_gate(s):
    if 'BHARAT_STARTUP_INPUT_GATE_V1' in s:
        return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1, (a[:100],s.count(a))
        s=s.replace(a,b,1)
    rep("const DEAD=['dead_worker'", "// BHARAT_STARTUP_INPUT_GATE_V1: do not expose controls before startup has opened the title.\nlet pageReady=false;\nconst DEAD=['dead_worker'")
    rep("function act(s){\n", "function act(s){\n if(!pageReady)return;\n")
    rep("cv.onpointerdown=e=>{", "cv.onpointerdown=e=>{if(!pageReady)return;")
    rep("cv.onwheel=e=>{e.preventDefault();if(openingLocked())return;", "cv.onwheel=e=>{e.preventDefault();if(!pageReady)return;if(openingLocked())return;")
    rep("const jump=e=>{if(openingLocked())return;", "const jump=e=>{if(!pageReady)return;if(openingLocked())return;")
    rep("\naddEventListener('keydown',e=>{", "\naddEventListener('keydown',e=>{if(!pageReady)return;")
    rep("addEventListener('pointerdown',e=>{let b=e.target.closest?.('[data-a]');", "addEventListener('pointerdown',e=>{if(!pageReady)return;let b=e.target.closest?.('[data-a]');")
    rep("addEventListener('resize',()=>{layout();ui(true)});layout();", "addEventListener('resize',()=>{layout();if(pageReady)ui(true)});layout();")
    rep("ui(true);paint($('#panel'));drawMini();startPage();requestAnimationFrame(frame)", "ui(true);paint($('#panel'));drawMini();startPage();pageReady=true;requestAnimationFrame(frame)")
    rep("document.addEventListener('visibilitychange',()=>{if(document.hidden&&started){save();paused=true;ui()}})", "document.addEventListener('visibilitychange',()=>{if(pageReady&&document.hidden&&started){save();paused=true;ui()}})")
    # The camp renderer already supplies a built-in no-art fallback; allow the
    # title to boot when only those optional texture sheets fail to decode.
    rep("if(k==='grandTemple'||k==='grandGateway'||k==='pastTownLife'||k==='royalResidence'||k==='deviTemple')return;",
        "if(k==='grandTemple'||k==='grandGateway'||k==='pastTownLife'||k==='royalResidence'||k==='deviTemple'||k==='umayyadCamp'||k==='umayyadOutpost'||k==='umayyadBurned')return;")
    return s

if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_startup_input_gate(p.read_text()))
