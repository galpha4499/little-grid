"""Review fixes, no new mechanics: say when a save fails or cannot be opened."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_SAVE_NOTICE_V1' not in s:
 def rep(a,b):
  global s
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 # storageOK was recorded but never shown, so a full or blocked browser lost progress without a word.
 rep("storageOK=true}catch{storageOK=false}}","storageOK=true}catch{if(storageOK)toast('This game could not be saved. Free some browser storage');storageOK=false}} // BHARAT_SAVE_NOTICE_V1")
 rep("row('rename:0','Rename nation','›')+'</div>","row('rename:0','Rename nation','›')+'</div>'+(storageOK?'':'<p><strong>Not saving.</strong> This browser has no room for the game. Free some storage, then carry on.</p>')+'")
 # A save this version cannot read was kept as a backup, but the player only saw a new game.
 rep("<span class=film-subtitle>The Last Expedition</span></span>',NOTE_+","<span class=film-subtitle>The Last Expedition</span></span>',NOTE_+(spare!==null?'<p><strong>Your last game could not be opened in this version.</strong> A copy stays on this device. Choose a campaign to start again.</p>':'')+")
 p.write_text(s)
import re
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'33'",sw.read_text(),count=1))

