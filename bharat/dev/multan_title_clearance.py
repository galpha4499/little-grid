"""Keep the current larger northern shrine's title off its rescue approach.
Same original plate/name, font and width; only its visual anchor moves above
the new tower. Legacy southern sanctuary and any small art fallback stay.
"""
from pathlib import Path

def apply_multan_title_clearance(s):
    if 'BHARAT_MULTAN_TITLE_CLEARANCE_V1' in s:return s
    a="if(b.old){const scale=clamp(1/z,.55,1.4);x.save();x.translate(b.x,b.y+48);"
    b="""if(b.old){const scale=clamp(1/z,.55,1.4);
  // BHARAT_MULTAN_TITLE_CLEARANCE_V1 — the original lower title could cover
  // the actual royal carriage at y+40 on its escape approach. Keep the title
  // above the monumental tower instead, only on its genuine current site.
  const titleY=b.y+(S.sc?.royalIntro&&!S.test&&!S.prac&&S.sc.fort===b.i&&sunTempleCache?.monumental?-69:48);
  x.save();x.translate(b.x,titleY);"""
    assert s.count(a)==1
    return s.replace(a,b,1)

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve();a.output.write_text(apply_multan_title_clearance(a.source.read_text()))
