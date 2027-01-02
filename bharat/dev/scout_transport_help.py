"""Explain existing scout transport controls in campaign help."""
from pathlib import Path

def apply_scout_transport_help(s):
    marker = "// BHARAT_SCOUT_TRANSPORT_HELP_V1"
    if marker in s:
        return s
    old = " ['The Paras','Small, mobile and exceptionally capable. Select Fortify when defending a position; moving releases it. Scout cars help reveal terrain.'],\n"
    assert s.count(old) == 1, s.count(old)
    entry = " ...(campaignActive()?[['Scout transport','Select a single Para group near an empty scout car and choose Board scout, or select the scout and choose Board nearby Paras. Each scout carries one Para group across connected dry ground. Select the occupied scout and choose Disembark to release the Paras onto open ground. Paras must disembark before meeting the king or the princesses.']]:[]),\n"
    s = s.replace(old, old + entry, 1)
    anchor = "// BHARAT_CAMPAIGN_HELP_V1\n"
    assert s.count(anchor) == 1
    return s.replace(anchor, marker + " — existing scout boarding and release controls.\n" + anchor, 1)

if __name__ == "__main__":
    p = Path("bharat/index.html")
    p.write_text(apply_scout_transport_help(p.read_text()))
