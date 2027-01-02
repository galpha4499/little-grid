"""Use consistent campaign terminology in the existing worship dialog."""
from pathlib import Path

def apply_campaign_worship_wording(s):
    marker = " // BHARAT_CAMPAIGN_WORSHIP_WORDING_V1 — campaign worship and settlement names.\n"
    if marker in s:
        return s
    changes = [
        ("+' power per second. Assignments use idle citizens first, then nearby workers.'+(campaignActive()?' Keep oil and metal crews working when possible.':'')+",
         "+(campaignActive()?' divine power per second. Assignments use idle villagers and engineers first, then nearby workers. Keep oil and metal crews working when possible.':' power per second. Assignments use idle citizens first, then nearby workers.')+"),
        ("page('City districts',details+'<button class=\"btn big go\" data-a=close>Back to city</button>','district')",
         "page(campaignActive()?'Settlement districts':'City districts',details+'<button class=\"btn big go\" data-a=close>'+(campaignActive()?'Back to settlement':'Back to city')+'</button>','district')"),
    ]
    for old, new in changes:
        assert s.count(old) == 1, (old, s.count(old))
        s = s.replace(old, new, 1)
    anchor = "function districtPage(c,scroll=0){"
    assert s.count(anchor) == 1
    return s.replace(anchor, marker + anchor, 1)

if __name__ == "__main__":
    p = Path("bharat/index.html")
    p.write_text(apply_campaign_worship_wording(p.read_text()))
