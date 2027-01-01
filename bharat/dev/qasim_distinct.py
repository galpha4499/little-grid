"""Dedicated commander atlas without changing generic escorts, formation or stats."""
from pathlib import Path
import json,re
root=Path('bharat');p=root/'index.html';s=p.read_text()
m=re.search(r'^const PAST=(\{[^\n]+\})$',s,re.M);assert m
T=json.loads(m[1]);d=json.loads((root/'past/uqasim.json').read_text())
T['qasim']=dict(f='uqasim',px=d['px'],side=1,r=d['rows'],c=[v for c in d['cells'] for v in c])
s=s.replace(m[0],'const PAST='+re.sub(r'(\d)\.0(?=[,\]])',r'\1',json.dumps(T,separators=(',',':'))))
def rep(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
rep('PAST.qasim=PAST.uhorse\n','')
rep("for(const k in PAST)if(k!=='qasim')artReady.then","for(const k in PAST)artReady.then")
rep("pastFrame(x,k,u.s,...pick(p.j,k==='ucamel'?48:24,.75),bearing,p.x,p.y)","pastFrame(x,k==='qasim'&&p.j!==0?'uhorse':k,u.s,...pick(p.j,k==='ucamel'?48:24,.75),bearing,p.x,p.y)")
rep("pastFrame(x,g.k,g.s,'fall',D((e-p.j*.06)*5),bearing,p.x,p.y)","pastFrame(x,g.k==='qasim'&&p.j!==0?'uhorse':g.k,g.s,'fall',D((e-p.j*.06)*5),bearing,p.x,p.y)")
p.write_text(s)
sw=root/'sw.js';t=sw.read_text();sw.write_text(t.replace('const files=[',"const files=['./past/uqasim.webp',",1))
