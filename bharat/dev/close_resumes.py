"""Closing How to play, Report, the gallery or the title page with the cross resumes the game, as closing the menu does."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_CLOSE_RESUMES_V1' not in s:
 def rep(a,b):
  global s
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 rep("function page(title,body,k=''){dlg.dataset.k=k;","// BHARAT_CLOSE_RESUMES_V1\nfunction page(title,body,k=''){dlg.dataset.k=k||{'How to play':'help',Report:'report'}[title]||'';")
 rep("else if((k==='menu'||k==='renamen')&&S.won==null)","else if(['menu','renamen','help','report','gallery','start'].includes(k)&&S.won==null&&!S.sc?.complete)")
 p.write_text(s)
