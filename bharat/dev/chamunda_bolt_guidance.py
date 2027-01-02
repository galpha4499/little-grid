"""Attribute the game's existing Bolt to Chamunda Mata without changing mechanics."""
from pathlib import Path

def apply_chamunda_bolt_guidance(s):
    if 'BHARAT_CHAMUNDA_BOLT_GUIDANCE_V1' in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    # The ordinary status line is accessible and no new scene or menu is introduced.
    rep('<div id=toast class=wood hidden></div>','<div id=toast class=wood role=status aria-live=polite hidden></div>')
    rep("['Jai Chamunda','Worshippers replenish divine power. Mend heals allies and Bolt strikes visible enemy troops.']",
        "['Jai Chamunda','Worshippers replenish divine power. Mend heals allies; Bolt channels Chamunda Mata’s lightning against visible enemy troops.']")
    rep('function godSelect(i){','// BHARAT_CHAMUNDA_BOLT_GUIDANCE_V1 — fictional devotional attribution; selection and casting rules unchanged.\nfunction godSelect(i){')
    rep("'Touch visible enemy troops to strike'","'Chamunda Mata’s lightning · tap visible enemy troops'")
    return s

if __name__=='__main__':
    p=Path('bharat/index.html');p.write_text(apply_chamunda_bolt_guidance(p.read_text()))
