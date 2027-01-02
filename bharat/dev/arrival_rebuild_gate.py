"""Delay first-village modernization until the final rebuilding dialogue is accepted."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_REBUILD_ACK_V1' not in s:
 pairs=[
 ("const openingLocked=()=>!!(S.sc?.map===1&&S.sc.opening>0)","""const openingLocked=()=>!!(S.sc?.map===1&&S.sc.opening>0)
// BHARAT_REBUILD_ACK_V1
const arrivalWorksPending=()=>!!(S.sc?.map===1&&S.sc.worksPending&&!S.sc.worksStarted)
const REBUILD_PLEDGE='You have saved our homes and our families. Our hands and our harvest are yours to rely on. We will work alongside your engineers.'
function restoreArrivalWorks(q){if(q.sc?.map===1&&q.sc.worksPending&&!q.sc.worksStarted){q.dialogue??=[];if(!q.dialogue.some(d=>d.releaseWorks))q.dialogue.push({speaker:'Sindhi farmer',text:REBUILD_PLEDGE,releaseWorks:1})}}"""),
 ("function dismissStory(){let had=openingLocked();S.dialogue?.shift();if(had)S.sc.opening=Math.max(0,S.sc.opening-1);return had&&!openingLocked()}","function dismissStory(){let had=openingLocked(),d=S.dialogue?.shift();if(had)S.sc.opening=Math.max(0,S.sc.opening-1);if(d?.releaseWorks&&arrivalWorksPending()){S.sc.worksPending=0;arrivalStartWorks()}return had&&!openingLocked()}"),
 ("const X=S.sc;if(X.worksStarted)return;X.worksStarted=1","const X=S.sc;if(X.worksStarted||arrivalWorksPending())return;X.worksStarted=1"),
 ("if(j===1&&(!X.secured[0]||!arrivalResourcesReady()))return","if(j===1&&(!X.secured[0]||arrivalWorksPending()||!arrivalResourcesReady()))return"),
 ("if(j===0){arrivalStartWorks();narrative('Paras'","if(j===0){X.worksPending=1;narrative('Paras'"),
 ("narrative('Sindhi farmer','You have saved our homes and our families. Our hands and our harvest are yours to rely on. We will work alongside your engineers.')","narrative('Sindhi farmer',REBUILD_PLEDGE);S.dialogue.at(-1).releaseWorks=1"),
 ("{t:'Get oil flowing and the expedition base working'","{t:'Continue the village rebuilding dialogue',at:()=>arrivalVillages()[0],done:()=>!arrivalWorksPending()},\n {t:'Get oil flowing and the expedition base working'"),
 ("S.sc.map===1&&!S.sc.secured[0])return null;","S.sc.map===1&&(!S.sc.secured[0]||arrivalWorksPending()))return null;"),
 ("const X=S.sc,V=arrivalVillages(),lost=ARRIVAL.lost();","const X=S.sc,V=arrivalVillages(),lost=ARRIVAL.lost();restoreArrivalWorks(S);"),
 ("!X.complete&&X.secured.every(Boolean)&&arrivalResourcesReady()","!X.complete&&!arrivalWorksPending()&&X.secured.every(Boolean)&&arrivalResourcesReady()"),
 ("S.sc?.map===1&&!S.sc.secured[0]&&!s&&!['para','scout','citizen'].includes(k)","S.sc?.map===1&&(!S.sc.secured[0]||arrivalWorksPending())&&!s&&!['para','scout','citizen'].includes(k)"),
 ("if(type==='b'){let a=B[k][6]","if(type==='b'){if(s===0&&arrivalWorksPending()&&['well','mine','barracks','coal','power','pylon','plant','factory','airbase'].includes(k))return 'Continue the village rebuilding dialogue';let a=B[k][6]"),
 ("const waitingEngineer=u=>!!(S.sc?.map===1&&!S.sc.secured[0]&&u?.s===0","const waitingEngineer=u=>!!(S.sc?.map===1&&(!S.sc.secured[0]||arrivalWorksPending())&&u?.s===0"),
 ("const ropeHelis=()=>S.sc?.map===1&&!S.sc.secured[0]?[]:","const ropeHelis=()=>S.sc?.map===1&&(!S.sc.secured[0]||arrivalWorksPending())?[]:"),
 ("S=q;restoreOpening(q);nameMeghnadh()","S=q;restoreOpening(q);restoreArrivalWorks(q);nameMeghnadh()"),
 ("if(!b)return false;if(!S.sc||S.test)return true;","if(!b)return false;if(!S.sc||S.test)return true;if(arrivalWorksPending())return false;"),
 ("<button data-a=storynext>Continue</button>","<button data-a=storynext>'+(d.releaseWorks?'Begin rebuilding':'Continue')+'</button>"),
 ("Engineers remain at the fort until the first village is secured.","Engineers remain at the fort until the village rebuilding dialogue is complete.")]
 for a,b in pairs:
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 p.write_text(s)
