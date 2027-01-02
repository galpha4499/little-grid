"""Make Map 2 entry contingent on a durable active save, preserving its completed checkpoint."""
from pathlib import Path

def apply_chapter_transition_save(s):
    if 'BHARAT_CHAPTER_TRANSITION_SAVE_V1' in s:
        return s
    old = """ else if(v==='chapter2'){if(S.sc?.map!==1||!S.sc.complete)return;if(slotChanged()){reportSlotConflict();return}let name=N(0).name,diff=S.diff;try{localStorage.setItem(HOME_+'.arrival.complete',pack())}catch{return toast('Could not save the completed settlements. Free browser storage before continuing.')}newGame(0,diff,0,2,true);S.sc.arrivalComplete=1;N(0).name=name;godSelect(-1);flashGod=null;sel=[];mode=null;menuPage='';z=max(.95,vw/1000);look(470,1325);started=true;paused=false;dlg.close();cineWorld=S;cancelCine();if(cineMotion())cineFlash=performance.now();paintFog();save();ui(true)}"""
    new = """ else if(v==='chapter2'){
  if(S.sc?.map!==1||!S.sc.complete)return;
  if(slotChanged()){reportSlotConflict();return}
  const name=N(0).name,diff=S.diff,completed=pendingChapterSnapshot?.world===S?pendingChapterSnapshot.raw:pack();
  try{localStorage.setItem(HOME_+'.arrival.complete',completed)}catch{return toast('Could not save the completed settlements. Free browser storage before continuing.')}
  // BHARAT_CHAPTER_TRANSITION_SAVE_V1: do not expose a playable Map 2 until its active save is durable.
  newGame(0,diff,0,2,true);S.sc.arrivalComplete=1;N(0).name=name;save();
  if(!storageOK){
   // The completed world is our own validated checkpoint, not an untrusted import.
   unpack(completed);pendingChapterSnapshot={world:S,raw:completed};view.stageReady=0;view.over=0;sel=[];mode=null;menuPage='';paused=true;paintFog();ui(true);
   return toast(slotConflict?'Another tab changed the campaign save. Reload it before continuing.':'Map 1 is saved. Map 2 could not be saved; free browser storage, then tap Continue again.');
  }
  pendingChapterSnapshot=null;godSelect(-1);flashGod=null;sel=[];mode=null;menuPage='';z=max(.95,vw/1000);look(470,1325);started=true;paused=false;dlg.close();cineWorld=S;cancelCine();if(cineMotion())cineFlash=performance.now();paintFog();ui(true)
 }"""
    assert s.count(old)==1,('chapter2 action anchor',s.count(old))
    assert s.count('let checkpointReview=false')==1
    return s.replace('let checkpointReview=false','let checkpointReview=false, pendingChapterSnapshot=null',1).replace(old,new,1)

if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_chapter_transition_save(p.read_text()))
