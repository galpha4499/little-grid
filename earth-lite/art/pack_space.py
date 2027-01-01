"""Packs the satellite programme and space elevator for the game.

Run from the repository root with the folder that holds Astra's finished pictures:
  python earth-lite/art/pack_space.py library/future earth-lite/space.webp

Nothing is redrawn or resized. The flying rocket is cut out of two launch frames, so it can rise smoothly,
and the climber car is cut off its piece of tether, because the game draws the tether itself.
"""
import sys
from pathlib import Path
from PIL import Image
src,out=Path(sys.argv[1]),sys.argv[2]
SHEET=(672*3+336+144,672*2)
im=Image.new('RGBA',SHEET)
for row,team in enumerate(('blue','red')):
    art=lambda k:Image.open(src/k/f'v1-{team}.png').convert('RGBA')
    y=row*672
    im.paste(art('launch-complex'),(0,y))
    launch=art('rocket-launch');frame=lambda i:launch.crop((672*i,0,672*i+672,672))
    bare=frame(7);bare.paste((0,0,0,0),(0,0,672,150))   # the last flame tip, high above the empty pad
    im.paste(bare,(672,y))
    im.paste(art('space-elevator'),(1344,y))
    im.paste(art('tracking-station'),(2016,y))
    im.paste(art('constellation-control'),(2016,y+336))
    # Nose and body from frame 5, engines and flame from frame 6, where the tower is no longer behind them.
    rocket=Image.new('RGBA',(96,336));a,b=frame(5),frame(6)
    X0,CUT,SHIFT=312,180,111
    rocket.paste(a.crop((X0,0,X0+96,CUT)),(0,0))
    rocket.paste(b.crop((X0,CUT-SHIFT,X0+96,336-SHIFT)),(0,CUT))
    rocket.paste((0,0,0,0),(0,300,34,336))             # a corner of the tower
    im.paste(rocket,(2352,y))
    car=art('climber').crop((336*3,0,336*4,336)).crop((120,70,216,134))
    im.paste(car,(2352,y+336))
    sat=art('satellite').crop((96,116,240,218))
    im.paste(sat,(2352,y+432))
im.save(out,quality=88,method=6)
