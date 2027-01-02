"""A fuel conversation at the village should frame the local commander only."""
MARK='/* BHARAT_ARRIVAL_FUEL_CAMERA_V1 */'

def apply_arrival_fuel_camera(s):
    if MARK in s:return s
    old="/translator|translat|engineers|farmers|temple|villages/i.test(what)){"
    new="/translator|translat|engineers|farmers|temple|villages/i.test(what)||"+MARK+"what===ARRIVAL_FUEL_BUILD){"
    assert s.count(old)==1,s.count(old)
    return s.replace(old,new,1)
