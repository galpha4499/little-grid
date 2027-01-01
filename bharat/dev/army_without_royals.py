"""The Army button and a box selection leave the royals where they are; tap a royal to select one."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_ARMY_WITHOUT_ROYALS_V1' not in s:
 def rep(a,b):
  global s
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 rep("const waitingVIP=u=>","// BHARAT_ARMY_WITHOUT_ROYALS_V1\nconst royalUnit=u=>!!(S.sc&&!S.test&&(u?.k==='dahir'||VIPS.includes(u?.k)))\nconst waitingVIP=u=>")
 rep("let L=S.u.filter(u=>u.s===0&&!civ(u.k)&&!naval(u.k)&&u.k!=='scout'),all=","let L=S.u.filter(u=>u.s===0&&!civ(u.k)&&!naval(u.k)&&u.k!=='scout'&&!royalUnit(u)),all=")
 rep("war=L.filter(u=>!civ(u.k));if(war.length)L=war;","war=L.filter(u=>!civ(u.k)&&!royalUnit(u));if(war.length)L=war;")
 p.write_text(s)
