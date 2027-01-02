"""Precise wording when a specific Board press is no longer valid."""
from pathlib import Path

OLD = """function scoutTransportAction(v,a,b){
 if(!campaignActive()||!started||openingLocked()||dlg.open||S.won!=null||mode||boxMode||menuPage||powerGod>=0)return toast('Select a scout or nearby Para group first');
 const L=units(),d=scoutTransportChoices(L).find(q=>q.action===v+':'+a+':'+b);
 if(!d){
  const i=v==='board-scout'?scoutBoardIntent(L):scoutDisembarkIntent(L);
  return toast(i?.reason||'Transport selection changed · select the unit again')
 }
 if(!d.intent.ready)return toast(d.intent.reason||'Transport unavailable');"""

NEW = """function scoutTransportAction(v,a,b){
 if(!campaignActive()||!started||openingLocked()||dlg.open||S.won!=null||mode||boxMode||menuPage||powerGod>=0)return toast('Select a scout or nearby Para group first');
 const L=units(),d=scoutTransportChoices(L).find(q=>q.action===v+':'+a+':'+b);
 if(!d){
  // BHARAT_STALE_BOARD_NOTICE_V1 — a named action that is no longer offered
  // must not borrow the reason of a different nearby squad.
  if(v==='board-scout'){
   const para=byId.get(a),scout=byId.get(b);
   if(para&&scout&&carriedPara(para))return toast('This Para group is already aboard');
   if(para&&scout&&gap(para,scout)>SCOUT_BOARD_NEAR)return toast('That Para group is no longer nearby · select the unit again');
   return toast('Transport selection changed · select the unit again');
  }
  const i=scoutDisembarkIntent(L);
  return toast(i?.reason||'Transport selection changed · select the unit again');
 }
 if(!d.intent.ready)return toast(d.intent.reason||'Transport unavailable');"""

def apply_stale_board_notice(s):
    if 'BHARAT_STALE_BOARD_NOTICE_V1' in s:
        return s
    assert s.count(OLD) == 1, 'expected exactly one scoutTransportAction header'
    return s.replace(OLD, NEW, 1)

if __name__ == '__main__':
    p = Path('bharat/index.html')
    p.write_text(apply_stale_board_notice(p.read_text()))
