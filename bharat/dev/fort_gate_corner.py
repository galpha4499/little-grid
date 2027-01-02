"""Keep an explicit friendly campaign move out of blocked fort-wall cells."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_FORT_GATE_CORNER_V1' not in s:
 a="if(dry&&(at(a,b)===1||routeOrder?.routeFinal&&!step(domain(u),cell(a,b)))){let c=cell(u.x,u.y)"
 b="""// BHARAT_FORT_GATE_CORNER_V1: coarse lookahead near a gate may clip an adjacent wall; use the existing local corner recovery.
 if(dry&&(at(a,b)===1||(routeOrder?.routeFinal||campaignActive()&&u.s===0&&u.o?.a==='go'&&wl[cell(a,b)])&&!step(domain(u),cell(a,b)))){let c=cell(u.x,u.y)"""
 assert s.count(a)==1,(a,s.count(a));p.write_text(s.replace(a,b,1))
