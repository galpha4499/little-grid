"""Gentle opt-out story prose scrolling only, never a story or gameplay gate."""
MARK='// BHARAT_STORY_AUTO_SCROLL_V1'

def apply_story_autoscroll(s):
    if MARK in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)
    rep("let readingWorld=null,readingCard=null,readingMarkup='';",'''let readingWorld=null,readingCard=null,readingMarkup='';
// BHARAT_STORY_AUTO_SCROLL_V1. UI-only: one currently mounted prose pane.
let storyAuto=null,storyAutoObserver=null;
const STORY_SCROLL_DELAY=2500,STORY_SCROLL_PX_PER_MS=.012,STORY_SCROLL_STEP=80;
function storyAutoStop(st){st.active=false;st.blocked=true;st.waiting=false}
function storyAutoBind(q,card){
 const pane=card?q.querySelector?.('.story')?.querySelector?.('p'):null,old=storyAuto;
 if(pane&&old&&old.world===S&&old.card===card&&old.pane===pane)return;
 storyAutoObserver?.disconnect?.();storyAutoObserver=null;
 storyAuto=null;if(!pane)return;
 // A different render of the same logical card respects a prior reading choice.
 const same=old&&old.world===S&&old.card===card;
 const st=storyAuto={world:S,card,pane,pending:true,active:false,waiting:false,
  blocked:!!(same&&(old.blocked||old.active)||pane.scrollTop>1),expected:pane.scrollTop||0,position:0,last:0,next:0};
 const stop=()=>{if(storyAuto===st)storyAutoStop(st)};
 for(const ev of ['pointerdown','touchstart','wheel'])pane.addEventListener?.(ev,stop,{passive:true});
 pane.addEventListener?.('keydown',e=>{
  // Leave normal keyboard scrolling to the focused paragraph, not the map.
  if(['ArrowUp','ArrowDown','PageUp','PageDown','Home','End',' '].includes(e.key)){
   stop();e.stopPropagation()
  }
 });
 pane.addEventListener?.('scroll',()=>{
  // Programmatic scroll events may arrive after a later auto step; compare the
  // current position, not the event count. Detect scrollbar/assistive scrolling.
  if(storyAuto===st&&Math.abs(pane.scrollTop-st.expected)>.75)storyAutoStop(st)
 },{passive:true});
 if(typeof ResizeObserver!=='undefined'){
  storyAutoObserver=new ResizeObserver(()=>{if(storyAuto===st)st.pending=true});
  storyAutoObserver.observe(pane)
 }
}
function storyAutoResize(){if(storyAuto)storyAuto.pending=true}
function storyAutoMeasure(){
 const st=storyAuto;if(!st||!st.pending&&!st.waiting)return;
 const p=st.pane;st.pending=false;st.waiting=false;
 if(st.world!==S||S.dialogue?.[0]!==st.card||p.isConnected===false){storyAutoStop(st);return}
 if(document.hidden||dlg.open){st.active=false;st.waiting=!st.blocked;return}
 const overflow=p.clientHeight>0&&p.scrollHeight-p.clientHeight>1;
 // Only genuinely scrollable prose enters the keyboard tab sequence.
 if(overflow)p.tabIndex=0;else p.removeAttribute?.('tabindex');
 if(!overflow){st.active=false;return}
 if(!cineMotion()){storyAutoStop(st);return}
 if(st.active||st.blocked)return;
 st.position=st.expected=p.scrollTop;st.last=performance.now()+STORY_SCROLL_DELAY;st.next=st.last;st.active=true
}
function storyAutoFrame(now){
 const st=storyAuto;if(!st?.active)return;
 const p=st.pane;
 if(st.world!==S||S.dialogue?.[0]!==st.card||p.isConnected===false){storyAutoStop(st);return}
 if(document.hidden||dlg.open){st.active=false;st.waiting=true;return}
 if(now<st.next)return;
 if(!cineMotion()||Math.abs(p.scrollTop-st.expected)>.75){storyAutoStop(st);return}
 // Amortized on the existing animation loop, no interval or separate RAF.
 // Fractional distance is retained because browsers round scrollTop writes.
 const limit=Math.max(0,p.scrollHeight-p.clientHeight);
 if(limit<=1){st.active=false;st.pending=true;return}
 // Automatic render-detail fallback is not a user motion preference.
 // Keep the reading affordance even on slower phones, but reduce DOM writes.
 const step=ease>=2?240:ease>0?160:STORY_SCROLL_STEP;
 st.position=Math.min(limit,st.position+Math.min(400,Math.max(0,now-st.last))*STORY_SCROLL_PX_PER_MS);
 st.last=now;st.next=now+step;
 const target=Math.min(limit,Math.floor(st.position));
 if(target!==p.scrollTop){p.scrollTop=target;st.expected=p.scrollTop}
 if(limit-st.expected<=1){p.scrollTop=limit;st.expected=p.scrollTop;storyAutoStop(st)}
}''')
    rep("q.dataset.h=html;paint(q);q.scrollLeft=l;return true\n}\nconst put=(q,s)=>",
        "q.dataset.h=html;paint(q);q.scrollLeft=l;storyAutoBind(q,card);return true\n}\nconst put=(q,s)=>")
    rep("put(cf,c);cf.hidden=!c;document.body.style.setProperty('--ph',($('#panel').offsetHeight||$('#side').offsetHeight)+'px')",
        "put(cf,c);cf.hidden=!c;document.body.style.setProperty('--ph',($('#panel').offsetHeight||$('#side').offsetHeight)+'px');storyAutoMeasure()")
    rep("cineFrame(now);draw(paused||openingLocked()?",
        "if(storyAuto?.active)storyAutoFrame(now);cineFrame(now);draw(paused||openingLocked()?")
    rep("addEventListener('resize',()=>{layout();if(pageReady)ui(true)});layout();",
        "addEventListener('resize',()=>{layout();storyAutoResize();if(pageReady)ui(true)});layout();")
    anchor='/* BHARAT_MOBILE_BUILD_TABS_V1'
    rep(anchor,"/* BHARAT_STORY_AUTO_SCROLL_FOCUS_V1 */\n#msg .story>p[tabindex=\"0\"]:focus-visible{outline:1px solid #d8b47b;outline-offset:-1px;border-radius:3px}\n"+anchor)
    return s
