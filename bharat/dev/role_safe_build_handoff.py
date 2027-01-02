from pathlib import Path
p=Path('bharat/index.html')
s=p.read_text()
if 'BHARAT_ROLE_SAFE_BUILD_HANDOFF_V1' not in s:
 pairs=[["let q=S.b.find(z=>z.s===u.s&&z.done<1&&gap(z,u)<260);give(u,q?{a:'build',id:q.i}:null);if(!q)u.idle=2","/* BHARAT_ROLE_SAFE_BUILD_HANDOFF_V1 */ let q=S.b.find(z=>z.s===u.s&&z.done<1&&gap(z,u)<260&&(!campaignActive()||u.s!==0||workerCan(u,z)));give(u,q?{a:'build',id:q.i}:null);if(!q)u.idle=2"]]
 for a,b in pairs:
  assert s.count(a)==1, a[:100]
  s=s.replace(a,b,1)
 p.write_text(s)
