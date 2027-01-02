from pathlib import Path
p=Path('bharat/index.html')
s=p.read_text()
old=" choose([d.kind==='board'?scout.i:para.i]);save();\n toast(d.kind==='board'?'Para group aboard · scout selected':'Para group disembarked · Paras selected');"
new=""" choose([d.kind==='board'?scout.i:para.i]);save();
 // BHARAT_SCOUT_TRANSPORT_SAVE_NOTICE_V1: completed local action must not hide the durable save failure.
 if(!storageOK){const done=d.kind==='board'?'Para group aboard':'Paras disembarked';return toast(done+(slotConflict?' · not saved; another tab changed the campaign. Reload to continue the saved campaign.':' · not saved. Free browser storage and keep this page open.'))}
 toast(d.kind==='board'?'Para group aboard · scout selected':'Para group disembarked · Paras selected');"""
assert s.count(old)==1
p.write_text(s.replace(old,new))
