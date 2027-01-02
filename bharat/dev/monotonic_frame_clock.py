"""A queued animation timestamp can predate the end of the last briefing click."""
def apply_monotonic_frame_clock(s):
    if "BHARAT_MONOTONIC_FRAME_V1" in s:
        return s
    before = """function frame(now){
 // Effects step down when frames run late and return once there is room again.
 if(!paused&&now-last<200){"""
    after = """function frame(now){
 // BHARAT_MONOTONIC_FRAME_V1: a queued frame may be older than the clock
 // reset in Continue or Retry. Don't simulate backward or count it twice.
 if(now<last)now=last;
 // Effects step down when frames run late and return once there is room again.
 if(!paused&&now>last&&now-last<200){"""
    assert s.count(before)==1
    return s.replace(before,after,1)
