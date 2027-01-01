"""Keep the campaign's reports and capacity messages aligned with civic-only progression."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep("return 'Population limit. Grow a city or research Military'","return campaignActive()?'Population limit. Grow a settlement or expand settlement administration':'Population limit. Grow a city or research Military'",2)
rep("return 'City limit. Research Civics'","return campaignActive()?'City limit. Expand settlement administration':'City limit. Research Civics'")
rep("+r(LITE?'Satellites':'Wonder points',n=>LITE?n.sat||0:wonderPts(n.s))","+(campaignActive()?'':r(LITE?'Satellites':'Wonder points',n=>LITE?n.sat||0:wonderPts(n.s)))")
p.write_text(s)
