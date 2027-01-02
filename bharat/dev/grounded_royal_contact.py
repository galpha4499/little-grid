"""Use the same grounded-Para eligibility for Dahir that the princess escort already uses."""
from pathlib import Path

def apply_grounded_royal_contact(s):
    if 'BHARAT_GROUNDED_ROYAL_CONTACT_V1' in s:
        return s
    old=" let para=nearest(S.u.filter(u=>u.s===0&&u.k==='para'&&u.hp>0),k.x,k.y)"
    new=""" // BHARAT_GROUNDED_ROYAL_CONTACT_V1: contact and escort are on the ground, not a helicopter overflight.
 let para=nearest(S.u.filter(u=>u.s===0&&u.k==='para'&&u.hp>0&&!u.fly&&!u.boat&&!u.rope),k.x,k.y)"""
    assert s.count(old)==1,('Dahir ground contact anchor',s.count(old))
    return s.replace(old,new,1)

if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_grounded_royal_contact(p.read_text()))
