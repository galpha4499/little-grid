"""v62: clarify mobile gestures in campaign help for better phone UX."""
MARK='// BHARAT_CAMPAIGN_MOBILE_GESTURES_V1'
def apply_campaign_mobile_gestures(s):
    if MARK in s: return s
    old="['Controls','Touch: drag the map, pinch to zoom, tap a unit then ground or an enemy. Hold and drag to box-select. Mouse: right-drag the map, scroll to zoom, left-drag a selection box, and right-click to order selected units.'],"
    new="['Controls','Touch: drag the map, pinch to zoom, tap a unit then ground or an enemy. Hold and drag to box-select. On a phone, double-tap a unit to focus it. Mouse: right-drag the map, scroll to zoom, left-drag a selection box, and right-click to order selected units.'],"
    assert s.count(old)==1, (old[:80], s.count(old))
    s=s.replace(old, new, 1)
    s=s.replace('// BHARAT_CAMPAIGN_HELP_V1', '// BHARAT_CAMPAIGN_HELP_V1\n'+MARK)
    return s
