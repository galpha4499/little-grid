# Royal carriage art
The original carriage geometry uses the existing Umayyad Round 2 preparation tree and pinned CC BY-SA 3.0 horses; attribution in `../../../past/CARRIAGE-CREDITS.md`. This is a cosmetic travel sprite, not a new simulation unit.
Recreate the Round 2 environment per its README (including its existing camera helper). Create /tmp/royal-wagon, copy wagon.py and pack_wagon.py there, and prepare the additional pinned horse_walk.dae under art/animation/quadraped/ if it is absent from the prior source tree. Obtain it from the pinned Wildfire Games commit identified in CARRIAGE-CREDITS.md.
For each row 0 through 4, run:
```
cd /tmp/royal-wagon
mkdir -p full
blender -b --factory-startup --python-expr "import sys;sys.argv=['wagon.py','wagon','/tmp/royal-wagon/full/wagon_0.png','2.25','0','0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15','20'];__file__='/tmp/royal-wagon/wagon.py';exec(compile(open(__file__).read(),__file__,'exec'))"
```
Replace both 0s for each successive row; pack with `python pack_wagon.py`. Copy wagon.webp and wagon.json into the scenario past/ folder as carriage.webp and carriage.json.
