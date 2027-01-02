"""Apply existing local corner recovery to an impassable step on a campaign worker's build/work route."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_WORKER_CORNER_ROUTES_V1' not in s:
 a="campaignActive()&&u.s===0&&u.o?.a==='go'&&wl[cell(a,b)]"
 b="campaignActive()&&u.s===0&&(u.o?.a==='go'&&wl[cell(a,b)]||u.k==='citizen'&&['build','work'].includes(u.o?.a))"
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
 a="// BHARAT_FORT_GATE_CORNER_V1: coarse lookahead near a gate may clip an adjacent wall; use the existing local corner recovery."
 b=a+"\n // BHARAT_WORKER_CORNER_ROUTES_V1: builders and workers also recover from blocked wall/terrain corners."
 p.write_text(s.replace(a,b,1))
