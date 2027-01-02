"""A replacement royal escort must reach the carriage before it leads the sisters."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_LOCAL_ROYAL_REPLACEMENT_V1' not in s:
 a="  const P=S.u.filter(u=>eligible(u)&&(X.met||L.some(v=>gap(v,u)<ROYAL_CONTACT)));"
 b="""  // BHARAT_LOCAL_ROYAL_REPLACEMENT_V1: first contact and replacement both need a nearby living Para.
  const P=S.u.filter(u=>eligible(u)&&L.some(v=>gap(v,u)<ROYAL_CONTACT));"""
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
 a=""" const title=(chase?'Umayyad pursuit! · ':'Royal carriage · ')+saved+'/2 safe · '+(valid?'Return escort Para to Expedition Fort':'Find a Para escort');
 return g&&at?[title,'see:'+at.i]:null;"""
 b=""" const title=(chase?'Umayyad pursuit! · ':'Royal carriage · ')+saved+'/2 safe · '+(valid?'Return escort Para to Expedition Fort':'Bring a Para to the carriage');
 return g&&at?[title,'see:'+(valid?at.i:ladies[0]?.i||at.i)]:null;"""
 assert s.count(a)==1,(a,s.count(a));p.write_text(s.replace(a,b,1))
