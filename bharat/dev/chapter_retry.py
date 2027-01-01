"""Quick retry after campaign defeat, preserving chapter/difficulty and saved checkpoint."""
from pathlib import Path

def apply_chapter_retry(s):
    if 'BHARAT_CHAPTER_RETRY_V1' in s:
        return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)

    rep(" let [v,k,q]=s.split(':'),n=N(0),b=one()", """ let [v,k,q]=s.split(':'),n=N(0),b=one()
 // BHARAT_CHAPTER_RETRY_V1
 if(v==='retry'){
  if(!retryEligible()||dlg.dataset.k!=='over')return;
  if(campaignSaveExists())return confirmRetry();
  retryChapter();return;
 }
 if(v==='retryyes'){if(retryEligible()&&dlg.dataset.k==='retry-confirm')retryChapter();return}
 if(v==='retrycancel'||v==='close'&&dlg.dataset.k==='retry-confirm'){if(retryEligible()&&dlg.dataset.k==='retry-confirm')over();return}""")
    rep('function over(){paused=true;let w=S.won', '''function retryEligible(){return !!(S&&S.won===1&&S.sc&&!S.test&&!S.prac)}
function retryStage(){return S.sc?.map===1?1:2}
function confirmRetry(){
 page('Restart Map '+retryStage()+'?','<p>A campaign save is present. Restarting this chapter replaces that save. Your completed Map 1 checkpoint stays available.</p><button class="btn big" data-a=retrycancel>Cancel</button><button class="btn big go" data-a=retryyes>Try again</button>','retry-confirm')
}
function retryChapter(){
 if(!retryEligible())return;
 const stage=retryStage(),diff=S.diff??1,name=nameOf(0),royal=!!S.sc.royalIntro,arrivalComplete=!!S.sc.arrivalComplete,demo=S.demo||0;
 newGame(0,diff,demo,stage,stage===2&&royal);
 // This is a retry, not a new story: skip only the opening material already seen.
 if(stage===1)S.sc.opening=0;
 if(stage===2&&arrivalComplete)S.sc.arrivalComplete=1;
 S.dialogue=[];S.tut=null;N(0).name=name;setup.diff=diff;
 godSelect(-1);flashGod=null;sel=[];mode=null;menuPage='';boxMode=false;
 z=stage===1?max(1.6,vw/750):max(.95,vw/1000);look(stage===1?230:470,stage===1?1000:1325);
 started=true;paused=false;dlg.close();acc=0;last=performance.now();lastFog=-1;
 cineWorld=S;cineOpening=0;if(stage===1)openingReturn();else cancelCine();paintFog();save();ui(true);
 toast('Map '+stage+' restarted · '+DIFF[diff][0]);
}
function over(){paused=true;let w=S.won''')
    rep("""+'</table>'+storyRecap()+'<button class="btn big go" data-a=new>New game</button>','over')}""", """+'</table>'+storyRecap()+(retryEligible()?'<button class="btn big go" data-a=retry>Try again · Map '+retryStage()+'</button><button class="btn big" data-a=new>Back to title</button>':'<button class="btn big go" data-a=new>New game</button>'),'over')}""")
    for a,b in [('A protected village fell. Begin a new game to try again.','A protected village fell.'),('The expedition fort fell. Begin a new game to try again.','The expedition fort fell.'),('The expedition could not protect both of Dahir’s daughters. Begin a new game to try again.','The expedition could not protect both of Dahir’s daughters.')]:
        rep(a,b)
    # Escape from the retry confirmation returns to the existing defeat screen.
    rep("dlg.addEventListener('cancel',e=>{", "dlg.addEventListener('cancel',e=>{if(dlg.dataset.k==='retry-confirm'){e.preventDefault();over();return}")
    return s

if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_chapter_retry(p.read_text()))
