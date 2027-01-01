"""Small drawing faults found in the visual review. No artwork, size, speed or rule changes.
Run from the repository root, after the other scripts."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
def rep(a,b):
    global s
    if b in s:return
    assert s.count(a)==1,(a[:90],s.count(a));s=s.replace(a,b,1)
# Feet: one walk cycle has to cover the ground its steps cover, or the feet skate.
# Villagers step 10 units (they borrowed the modern worker's 16.12), archers 7.5, camels 48 (two gaits to a cycle).
rep("i=moving?D(pose.step*8):D(idle*2+n)%2;pastFrame(x,key,0,act,i,facing,a+ox,b+oy)","i=moving?D(pastStep(u,a,b)/10*8+n*3)%8:D(idle*2+n)%2;pastFrame(x,key,0,act,i,facing,a+ox,b+oy)")
rep("pick(p.j,24,.75)","pick(p.j,k==='ucamel'?48:24,.75)")
rep("pick(p.j,11,.6)","pick(p.j,k==='sbow'||k==='ubow'?7.5:11,.6)")
# Power line: it stopped 62 units short of a town centre, to meet the homes. The fort has none, so the wire hung in the air.
rep(":[q.x+(o.x-q.x)*62/max(62,gap(q,o)),q.y+(o.y-q.y)*50/max(50,gap(q,o))-22],P=",":expeditionHQ(q)?[q.x+(o.x-q.x)*22/max(22,gap(q,o)),q.y+(o.y-q.y)*12/max(12,gap(q,o))-16]:[q.x+(o.x-q.x)*62/max(62,gap(q,o)),q.y+(o.y-q.y)*50/max(50,gap(q,o))-22],P=")
# Health bars of the elephants were set for the taller stand-in figures.
rep("u.k==='dahir'?58:46","u.k==='dahir'?38:36")
p.write_text(s)

