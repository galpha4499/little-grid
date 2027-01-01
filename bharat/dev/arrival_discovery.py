"""Claude's reviewed Map 1 timing fix: farmers never trigger expedition discovery."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
a="!ANCIENT.has(u.k)&&armed(u.k)&&gap(u,V[j])<150"
b="!ANCIENT.has(u.k)&&armed(u.k)&&u.k!=='citizen'&&gap(u,V[j])<150"
assert s.count(a)==1
p.write_text(s.replace(a,b,1))
