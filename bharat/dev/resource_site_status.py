from pathlib import Path
p=Path('bharat/index.html')
s=p.read_text()
if 'BHARAT_RESOURCE_SITE_STATUS_V1' not in s:
 pairs=[["const workers=b=>S.u.reduce((v,u)=>v+(u.o?.a==='work'&&u.o.id===b.i?1:0),0)","const workers=b=>S.u.reduce((v,u)=>v+(u.o?.a==='work'&&u.o.id===b.i?1:0),0)\n// BHARAT_RESOURCE_SITE_STATUS_V1 — local contribution on the same basis as economy().\nfunction campaignResourceSiteStatus(b){\n if(!campaignActive()||b?.s!==0||b.done<1||!JOB[b.k]||!campaignAllowed('b',b.k))return null;\n const assigned=S.u.filter(u=>u.s===b.s&&u.hp>0&&u.o?.a==='work'&&u.o.id===b.i),\n capacity=slots(b),arrived=min(capacity,assigned.filter(u=>u.at).length),\n onRoad=assigned.filter(u=>!u.at).length,\n paused=b.off>0?'Site offline':cityOf(b)?.as?'Town assimilating':!ships(b)?'No storehouse link':'',\n working=paused?0:arrived,value=Math.round(working*perWorker(b.s,b.k,b)),resource=RNAME[JOB[b.k]].toLowerCase();\n return arrived+'/'+capacity+' on site'+(onRoad?' · '+onRoad+' en route':'')+' · '+(value?'+':'')+value+' '+resource+'/30s'+(paused?' · '+paused:!assigned.length?' · No workers':'');\n}"],["  sub=campaignQueueStatus(b)||sub;","  sub=campaignQueueStatus(b)||campaignResourceSiteStatus(b)||sub;"]]
 for a,b in pairs:
  assert s.count(a)==1, a[:100]
  s=s.replace(a,b,1)
 p.write_text(s)
