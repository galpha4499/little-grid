"""Use consistent settlement names throughout the campaign Districts/Pray dialog."""
from pathlib import Path

def apply_campaign_district_settlement_wording(s):
    marker = " // BHARAT_CAMPAIGN_DISTRICT_SETTLEMENT_WORDING_V1 — campaign dialog display text only.\n"
    if marker in s:
        return s
    changes = [
        (
            """let details='<p>'+['Small city','Large city','Major city'][lv]+' · '+count+' completed buildings. '+(lv<2?'Reach '+(lv?6:3)+' to grow. Farms and walls do not count.':'Highest city level.')+'</p>'""",
            """let details='<p>'+(campaignActive()?['Small settlement','Large settlement','Major settlement']:['Small city','Large city','Major city'])[lv]+' · '+count+' completed buildings. '+(lv<2?'Reach '+(lv?6:3)+' to grow. Farms and walls do not count.':campaignActive()?'Highest settlement level.':'Highest city level.')+'</p>'"""
        ),
        (
            "<p>Keep land around the city clear for homes. Shop income counts toward the commerce limit.</p>",
            "<p>Keep land around the '+(campaignActive()?'settlement':'city')+' clear for homes. Shop income counts toward the commerce limit.</p>"
        ),
        (
            "c.full?'This city is full. Found another'",
            "c.full?(campaignActive()?'This settlement is full. Found another':'This city is full. Found another')"
        ),
        (
            "The clock tower speeds up training and research in this city and its buildings.</p>'",
            "The clock tower speeds up training and research in this '+(campaignActive()?'settlement':'city')+' and its buildings.</p>'"
        ),
    ]
    start = s.index("function districtPage(c,scroll=0){")
    end = s.index("\n}\n", start) + 3
    body = s[start:end]
    for old, new in changes:
        assert body.count(old) == 1, (old, body.count(old))
        body = body.replace(old, new, 1)
    return s[:start] + marker + body + s[end:]

if __name__ == "__main__":
    p = Path("bharat/index.html")
    p.write_text(apply_campaign_district_settlement_wording(p.read_text()))
