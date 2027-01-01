"""Optional presentation-only story layout and end-card polish.

Apply after dialogue_layout.py, cinematic_story.py, and story_cutaways.py.
No gameplay, opening camera, selection or victory timing changes.
"""
from pathlib import Path

MARK='BHARAT_STORY_LANDSCAPE_POLISH_V1'
RULES=r'''
/* BHARAT_STORY_LANDSCAPE_POLISH_V1 */
#dlg[data-k=over] .victory-time{color:#c3ac83;font-size:12px;line-height:1.4;margin:8px 0 12px;letter-spacing:.035em}
@media(pointer:coarse){
 /* Only enlarge discrete controls with spare horizontal room. Do not widen the packed resource HUD. */
 #head>button{min-width:44px;min-height:44px;height:44px}
 #head>button[data-a=clear]{width:44px}
 dialog .row>.btn[data-a=close]:not(.big){width:44px;min-width:44px;min-height:44px}
 dialog .btn.big,dialog .three button,#msg .tut button{min-height:44px}
 #msg .story-actions button{min-width:44px;min-height:44px}
}
@media (orientation:landscape) and (max-height:520px) and (min-width:640px){
 /* Keep both objective/resource tips visible on the left. Story occupies a separate right-hand rail. */
 #msg:has(>.story){
  --story-rail:clamp(158px,35%,250px);
  display:block;
  bottom:calc(var(--b) + var(--ph,100px) + 6px);
  min-height:132px;
  z-index:6;
  overflow:visible;
 }
 body:has(#confirm:not([hidden])) #msg:has(>.story){
  bottom:calc(var(--b) + var(--ph,100px) + 62px)
 }
 #msg:has(>.story)>button{
  display:flex;align-items:flex-start;width:var(--story-rail);
  max-width:var(--story-rail);margin:0 0 5px;box-sizing:border-box;
 }
 /* The story's scrollable prose is isolated from its fixed 44px footer. */
 #msg:has(>.story)>.story{
  position:absolute;top:0;left:calc(var(--story-rail) + 8px);right:0;
  width:auto;max-width:none;height:min(100%,218px);max-height:100%;
  box-sizing:border-box;display:grid;
  grid-template-columns:minmax(0,1fr) auto;
  grid-template-rows:auto auto minmax(0,1fr) auto;
  column-gap:6px;row-gap:2px;overflow:hidden;
 }
 #msg:has(>.story)>.story>.scene-tag{grid-column:1/-1;grid-row:1;margin:0;padding-bottom:2px}
 #msg:has(>.story)>.story>strong{grid-column:1/-1;grid-row:2;min-width:0;overflow-wrap:anywhere}
 #msg:has(>.story)>.story>p{
  grid-column:1;grid-row:3;min-height:0;max-height:none;
  margin:2px 0;overflow-y:auto;touch-action:pan-y;overscroll-behavior:contain
 }
 #msg:has(>.story)>.story>.story-vignette{
  grid-column:2;grid-row:3;float:none;width:56px;height:auto;
  max-height:100%;aspect-ratio:1;object-fit:contain;align-self:start;margin:2px 0
 }
 #msg:has(>.story)>.story>.story-actions{
  grid-column:1/-1;grid-row:4;align-self:end;display:flex;flex-wrap:nowrap;gap:5px;
 }
 #msg:has(>.story)>.story>.story-actions button{
  min-width:44px;min-height:44px;white-space:normal;text-align:center
 }
}
'''

def apply_story_landscape_polish(s):
    if MARK in s:return s
    assert s.count('</style></head>')==1
    old="'<p>'+h+' '+D(S.t/60)+' minutes.</p><table>"
    new="""'<p>'+h+'</p><p class="victory-time">Elapsed time · '+D(S.t/60)+' min</p><table>"""
    assert s.count(old)==1
    return s.replace(old,new,1).replace('</style></head>',RULES+'\n</style></head>',1)

if __name__=='__main__':
    p=Path('bharat/index.html')
    before=p.read_text();after=apply_story_landscape_polish(before)
    if after!=before:p.write_text(after)
