"""Normal only: 150-second first post-rescue wave; preserve Easy/Hard and saved wave clocks."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
a='wave:{first:[210,170,140]';b='wave:{first:[210,150,140]'
assert s.count(a)==1 or s.count(b)==1
p.write_text(s.replace(a,b,1))
