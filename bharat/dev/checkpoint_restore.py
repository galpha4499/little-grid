"""Restore access to the completed Map 1 checkpoint and protect active campaign saves."""
from pathlib import Path

def apply_checkpoint_restore(s):
    if 'BHARAT_CHECKPOINT_REVIEW_V1' in s:
        return s

    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)

    # Confirm only reversibly opening a new campaign when there is valid existing progress.
    rep(" let [v,k,q]=s.split(':'),n=N(0),b=one()",
        """ let [v,k,q]=s.split(':'),n=N(0),b=one()
 // BHARAT_CHECKPOINT_REVIEW_V1
 if(checkpointReview){
  if(v==='checkpointreturn'){location.reload();return}
  if(v==='checkpointbrowse'||v==='close'){dlg.close();paused=true;ui(true);return}
  if(v==='new'||v==='menu'&&!k){checkpointReviewPage();return}
  if(!['clear','back','unfold'].includes(v))return;
 }
 if(v==='checkpoint'){reviewArrivalCheckpoint();return}
 if(dlg.dataset.k==='replace-campaign'&&(v==='close'||v==='confirmcancel')){startPage();return}
 if(v==='confirmbegin'){
  if(dlg.dataset.k!=='replace-campaign'||!['begin','begin2'].includes(k))return;
  v=k;
 }else if((v==='begin'||v==='begin2')&&campaignSaveExists()){confirmCampaignReset(v);return}""")
    rep('function startPage(){', '''let checkpointReview=false
function arrivalCheckpoint(){
 try{const raw=localStorage.getItem(HOME_+'.arrival.complete'),q=JSON.parse(raw);
  return q&&q.v===1&&q.sc?.map===1&&q.sc.complete&&q.won==null&&!q.test&&!q.prac&&Array.isArray(q.u)&&Array.isArray(q.b)?raw:null
 }catch{return null}
}
function campaignSaveExists(){
 if(started&&S&&!S.test&&!S.prac&&S.won==null)return true;
 try{const raw=localStorage.getItem(slotKey()),q=raw&&JSON.parse(raw);return !!(q&&q.v===1&&!q.test&&!q.prac&&q.won==null&&Array.isArray(q.u)&&Array.isArray(q.b))}catch{return false}
}
function confirmCampaignReset(v){
 paused=true;
 page(v==='begin2'?'Start Map 2?':'Start a new campaign?',
  '<p>This replaces your current campaign progress. Your completed Map 1 checkpoint, if any, remains available for review.</p><button class="btn big" data-a=confirmcancel>Keep current campaign</button><button class="btn big go" data-a="confirmbegin:'+v+'">Start '+(v==='begin2'?'Map 2':'new campaign')+'</button>','replace-campaign')
}
function checkpointReviewPage(){
 paused=true;page('Map 1 checkpoint','<p>Both settlements as they stood at the end of Map 1. This is a review copy; your current campaign is unchanged.</p><button class="btn big go" data-a=checkpointbrowse>Return to the completed settlements</button><button class="btn big" data-a=checkpointreturn>Return to campaign or start page</button>','checkpoint-review')
}
function reviewArrivalCheckpoint(){
 const raw=arrivalCheckpoint();if(!raw)return toast('No completed Map 1 checkpoint is available.');
 // Preserve the current campaign first; a failed write must never switch worlds.
 if(started&&S&&!S.test&&!S.prac&&S.won==null){save();if(!storageOK)return toast('Could not save the current campaign. Keep it open and free browser storage before reviewing the checkpoint.')}
 let old=null;try{old=S?pack():null;if(!unpack(raw))throw Error('Invalid checkpoint')}catch{
  if(old){try{if(!unpack(old))throw Error('Cannot restore active world')}catch{location.reload();return}}
  return toast('The completed Map 1 checkpoint could not be opened. Your campaign is unchanged.')
 }
 checkpointReview=true;S.prac=1;S.tut=null;S.dialogue=[];
 view.stageReady=0;view.over=0;sel=[];mode=null;menuPage='';godSelect(-1);flashGod=null;
 z=max(1.6,vw/750);look(550,875);started=true;paused=true;cancelCine();paintFog();dlg.close();ui(true);
 toast('Completed Map 1 · review only. Use Menu to return to your current campaign.')
}
function startPage(){if(checkpointReview)return checkpointReviewPage();''')
    # A checkpoint becomes available after the original chapter2 action stores it.
    rep("+'<h3>Your people</h3>'", """+(arrivalCheckpoint()?'<button class="btn big" data-a=checkpoint>Review completed Map 1</button>':'')+'<h3>Your people</h3>'""")
    rep('function menu(){paused=true;let n=N(0)', 'function menu(){if(checkpointReview)return checkpointReviewPage();paused=true;let n=N(0)')
    rep("dlg.addEventListener('cancel',e=>{if(!started||S.won!=null||S.sc?.complete)e.preventDefault()})",
        "dlg.addEventListener('cancel',e=>{if(dlg.dataset.k==='replace-campaign'){e.preventDefault();startPage();return}if(!started||S.won!=null||S.sc?.complete)e.preventDefault()})")
    return s

if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_checkpoint_restore(p.read_text()))
