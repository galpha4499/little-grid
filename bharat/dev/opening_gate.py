"""Freeze only the first three Map 1 narration cards; preserve save and campaign flow."""
from pathlib import Path
import re
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_OPENING_GATE_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    rep('function arrivalScene(){\n const d=S.diff??1;S.sc={map:1,ch:0,wave:0,next:', '''// BHARAT_OPENING_GATE_V1. Opening cards are an engine-level checkpoint, not a modal pause.
const OPENING_PREFIXES=['Ten years ago, Bhagwati Chamunda came to me in a dream.','I trained this battalion in secret for a decade.','Sindh. The year is 711.']
const openingLocked=()=>!!(S.sc?.map===1&&S.sc.opening>0)
function restoreOpening(q){
 if(q.sc?.map!==1)return;
 let remaining=0;
 for(const d of q.dialogue||[]){if(d.speaker==='Major Meghnadh'&&OPENING_PREFIXES.some(v=>String(d.text).startsWith(v)))remaining++;else break}
 q.sc.opening=q.t===0&&!q.sc.wave&&!q.sc.complete?Math.min(3,remaining,Number.isFinite(q.sc.opening)?Math.max(0,q.sc.opening):3):0;
}
function dismissStory(){let had=openingLocked();S.dialogue?.shift();if(had)S.sc.opening=Math.max(0,S.sc.opening-1);return had&&!openingLocked()}
function arrivalScene(){
 const d=S.diff??1;S.sc={map:1,ch:0,wave:0,opening:3,next:''')
    rep('if(S.won!=null||S.sc?.complete)return\n S.t+=dt;', 'if(S.won!=null||S.sc?.complete||openingLocked())return\n S.t+=dt;')
    rep('function arrivalHost(){','function arrivalHost(){\n if(openingLocked())return')
    rep('function arrivalStory(){','function arrivalStory(){\n if(openingLocked())return')
    rep('delete q.seen;S=q;nameMeghnadh();','delete q.seen;S=q;restoreOpening(q);nameMeghnadh();')
    rep("if(v==='storynext'){S.dialogue?.shift();save();ui(true);return}", "if(v==='storynext'){if(dismissStory()){paused=false;acc=0;last=performance.now()}save();ui(true);return}\n if(started&&openingLocked()&&!dlg.open)return;")
    rep('function tap(sx,sy,dbl,right){','function tap(sx,sy,dbl,right){\n if(openingLocked())return')
    rep('cv.onpointerdown=e=>{cv.setPointerCapture','cv.onpointerdown=e=>{if(openingLocked())return;cv.setPointerCapture')
    rep('cv.onwheel=e=>{e.preventDefault();','cv.onwheel=e=>{e.preventDefault();if(openingLocked())return;')
    rep('const jump=e=>{let r=mini.getBoundingClientRect()','const jump=e=>{if(openingLocked())return;let r=mini.getBoundingClientRect()')
    rep("addEventListener('keydown',e=>{if(dlg.open||", "addEventListener('keydown',e=>{if(openingLocked()&&!dlg.open)return;if(dlg.open||")
    rep('if(![-1,1,3].includes(i))return;','if(![-1,1,3].includes(i)||i>=0&&openingLocked())return;')
    rep('divine.hidden=!started||dlg.open||S.won!=null','divine.hidden=!started||dlg.open||S.won!=null||openingLocked()')
    rep('if(!paused&&!document.hidden&&S&&S.won==null){acc+=','if(openingLocked())acc=0;\n else if(!paused&&!document.hidden&&S&&S.won==null){acc+=')
    rep('draw(paused?1:min(1,acc/.1));pointAt();','draw(paused||openingLocked()?1:min(1,acc/.1));pointAt();')
    rep('function objectiveTarget(){if(!started||','function objectiveTarget(){if(openingLocked()||!started||')
    p.write_text(s)
