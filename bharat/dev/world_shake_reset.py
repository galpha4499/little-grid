"""Don't apply the previous world's impact animation to a new map or save."""
def apply_world_shake_reset(s):
    if 'BHARAT_WORLD_SHAKE_RESET_V1' in s:
        return s
    start = "function draw(f=1){\n if(!S||!ART.land)return\n"
    assert s.count(start) == 1
    return s.replace(start, start + """ // BHARAT_WORLD_SHAKE_RESET_V1: drawGround sets world after the camera transform.
 if(world!==S){quake=0;grainMask=null}
""", 1)
