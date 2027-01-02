"""Fresh Map 1 intertitle; historical text + separately attributed fictional log."""
def apply_sindh_history_opening(s):
    if 'BHARAT_HISTORY_OPENING_V1' in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:95],s.count(a))
        s=s.replace(a,b,1)
    rep('/* BHARAT_CINEMATIC_UI_V1:', '''/* BHARAT_HISTORY_OPENING_V1: a manual, accessible cinema card. */
#dlg[data-k=history-opening]{background:radial-gradient(ellipse at 50% 5%,#39332a,#171816 72%);border:1px solid #c7a57388;color:#f4e9d6;width:min(560px,calc(100vw - 24px));max-height:calc(100dvh - 24px);box-sizing:border-box;padding:clamp(14px,3.5vw,25px);overflow:auto;overscroll-behavior:contain}
#dlg[data-k=history-opening]::backdrop{background:#10110ff5}
#dlg[data-k=history-opening]>.row{border-bottom:1px solid #c7a57366;padding-bottom:10px;margin-bottom:14px}
#dlg[data-k=history-opening] h2{font:700 clamp(25px,6vw,38px)/1.15 Georgia,serif;color:#e7c78f;letter-spacing:.04em;margin:0}
#dlg[data-k=history-opening] p{font:400 clamp(15px,3.9vw,18px)/1.52 Georgia,serif;color:#f4e9d6;margin:0 0 14px;overflow-wrap:break-word}
#dlg[data-k=history-opening] .history-log{border-top:1px solid #c7a57355;padding-top:14px}
#dlg[data-k=history-opening] .history-label{display:block;font:700 11px/1.4 system-ui,sans-serif;letter-spacing:.10em;color:#d7b780;margin:0 0 6px}
#dlg[data-k=history-opening] button{min-height:44px;width:100%;margin-top:2px}
@media(max-height:440px) and (orientation:landscape){
 #dlg[data-k=history-opening]>.row{margin-bottom:8px;padding-bottom:6px}
 #dlg[data-k=history-opening] .history-columns{display:grid;grid-template-columns:1fr 1fr;gap:18px}
 #dlg[data-k=history-opening] .history-log{padding-top:0;border-top:0;border-left:1px solid #c7a57355;padding-left:12px}
 #dlg[data-k=history-opening] p{font-size:15px;line-height:1.45;margin-bottom:8px}
}
 /* BHARAT_CINEMATIC_UI_V1:''')
    rep('function act(s){', '''// BHARAT_HISTORY_OPENING_V1: the existing three-card world remains saved,
// paused and unchanged under this cover. Only a fresh Play Map 1 starts it.
function showSindhHistory(){
 paused=true;
 page('SINDH · 711–712 CE','<div class="history-columns"><section><small class="history-label">HISTORICAL BACKGROUND</small><p>In 711, Muhammad bin Qasim led an Umayyad army into Sindh. The port of Debal fell. In 712, Raja Dahir died in battle near the Indus. His son Jaisimha fought on.</p></section><section class="history-log"><small class="history-label">PARA (SF) · FICTIONAL EXPEDITION LOG</small><p>For 1,200 years, India fought back against the barbarians. We went back to Sindh to change how that war began.</p></section></div><button class="btn big go" data-a=historycontinue autofocus>Continue</button>','history-opening');dlg.querySelector?.('[data-a=historycontinue]')?.focus?.()
}
function act(s){''')
    rep("let [v,k,q]=s.split(':'),n=N(0),b=one()",
        """let [v,k,q]=s.split(':'),n=N(0),b=one()
 if(dlg.open&&dlg.dataset.k==='history-opening'){
  if(v==='historycontinue'){
   // A repeated click from the removed card cannot consume a story card.
   dlg.dataset.k='history-consumed';dlg.close();paused=false;acc=0;last=performance.now();ui(true)
  }
  return;
 }
 if(v==='historycontinue')return;""")
    rep("else if(v==='begin'){/* BHARAT_START_SAVE_TRANSACTION_V1:",
        "else if(v==='begin'){const historyFresh=!started&&dlg.dataset.k==='start'&&!campaignSaveExists();/* BHARAT_START_SAVE_TRANSACTION_V1:")
    rep("look(230,1000);started=true;paused=false;dlg.close();save();ui(true)}",
        "look(230,1000);started=true;paused=false;if(historyFresh)showSindhHistory();else dlg.close();save();ui(true)}")
    rep("const closeOK=k!=='start'||!!(started&&S&&S.won==null&&!S.sc?.complete);",
        "const closeOK=k!=='history-opening'&&(k!=='start'||!!(started&&S&&S.won==null&&!S.sc?.complete));")
    rep("dlg.addEventListener('cancel',e=>{if(dlg.dataset.k==='retry-confirm')",
        "dlg.addEventListener('cancel',e=>{if(dlg.dataset.k==='history-opening'){e.preventDefault();return}if(dlg.dataset.k==='retry-confirm')")
    rep("if(S.sc&&!S.test){const entries=[",
        "if(S.sc&&!S.test){const entries=[['Historical background','Further reading: Sandeep Balakrishna, <i>Invaders and Infidels</i> (2020), chapter 1.'],")
    return s
