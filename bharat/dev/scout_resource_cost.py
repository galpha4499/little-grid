"""Campaign scouts cost metal and oil; original test-ground costs and old queue refunds remain."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
a='base=U[k][2];let c=cls(k)';b="base=campaignActive()&&s===0&&k==='scout'?{metal:30,oil:20}:U[k][2];let c=cls(k)"
assert s.count(a)==1 or s.count(b)==1
p.write_text(s.replace(a,b,1))
