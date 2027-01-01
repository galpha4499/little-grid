"""Three helicopter airframes available in the expedition; queue counts reserve slots."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_HELICOPTER_CAP_V1' not in s:
 a='const queued=s=>';assert s.count(a)==1
 s=s.replace(a,"// BHARAT_HELICOPTER_CAP_V1\nconst HELICOPTER_CAP=3,helicopterCount=s=>S.u.filter(u=>u.s===s&&u.k==='heli'&&u.hp>0).length+S.b.reduce((v,b)=>v+(b.s===s&&b.hp>0?b.q.filter(q=>q.ty==='u'&&q.k==='heli').length:0),0)\nconst queued=s=>",1)
 a="if(type==='u'){if(S.sc?.map===1";assert s.count(a)==1
 s=s.replace(a,"if(type==='u'){if(campaignActive()&&s===0&&k==='heli'&&helicopterCount(s)>=HELICOPTER_CAP)return 'Expedition can field at most 3 helicopters';if(S.sc?.map===1",1)
 p.write_text(s)
