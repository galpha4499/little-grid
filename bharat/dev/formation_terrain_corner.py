"""Recover an actual dry campaign movement step that would clip impassable terrain before its final slot."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_FORMATION_TERRAIN_CORNER_V1' not in s:
 a="routeOrder?.routeFinal||campaignActive()&&u.s===0&&(u.o?.a==='go'&&wl[cell(a,b)]||u.k==='citizen'&&['build','work'].includes(u.o?.a))"
 b="routeOrder?.routeFinal||routeOrder&&!routeOrder.atk&&ground[cell(a,b)]>1||campaignActive()&&u.s===0&&(u.o?.a==='go'&&wl[cell(a,b)]||u.k==='citizen'&&['build','work'].includes(u.o?.a))"
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
 a="// BHARAT_WORKER_CORNER_ROUTES_V1: builders and workers also recover from blocked wall/terrain corners."
 b=a+"\n // BHARAT_FORMATION_TERRAIN_CORNER_V1: explicit non-attacking formation orders use the same recovery for mountain/forest cuts before final-slot routing."
 assert s.count(a)==1;p.write_text(s.replace(a,b,1))
