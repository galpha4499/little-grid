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
p.write_text(s)
