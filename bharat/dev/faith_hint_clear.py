"""Lift the faith hint clear of the Mend and Bolt bar."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
a=".divinity #toast{bottom:calc(var(--b) + 62px)}"
if a in s:
 assert s.count(a)==1;s=s.replace(a,".divinity #toast{bottom:calc(var(--b) + 82px)}");p.write_text(s)
import re
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'34'",sw.read_text(),count=1))
