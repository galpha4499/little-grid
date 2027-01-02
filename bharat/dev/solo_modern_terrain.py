"""Extend existing dry-corner recovery to explicit solo moves of other modern expedition units."""
from pathlib import Path

def apply_solo_modern_terrain(s):
    marker = " // BHARAT_SOLO_MODERN_TERRAIN_V1: single Paras, engineers, missile teams and supply trucks also avoid forest/mountain cuts."
    if marker in s:
        return s
    anchor = "||campaignActive()&&u.s===0&&u.k==='scout'&&u.o?.a==='go'&&!u.o.atk&&u.o.x===u.o.gx&&u.o.y===u.o.gy&&ground[cell(a,b)]>1"
    extra = "||campaignActive()&&u.s===0&&!u.villager&&['para','citizen','truck','atgm'].includes(u.k)&&u.o?.a==='go'&&!u.o.atk&&u.o.x===u.o.gx&&u.o.y===u.o.gy&&ground[cell(a,b)]>1"
    comment = " // BHARAT_SOLO_SCOUT_TERRAIN_V1: the single scout move uses existing local dry-corner recovery instead of clipping forest/mountain."
    assert s.count(anchor) == 1, (anchor, s.count(anchor))
    assert s.count(comment) == 1
    return s.replace(anchor, anchor + extra, 1).replace(comment, comment + "\n" + marker, 1)

if __name__ == "__main__":
    p = Path("bharat/index.html")
    p.write_text(apply_solo_modern_terrain(p.read_text()))
