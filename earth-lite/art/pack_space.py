"""Packs the satellite programme and space elevator for the game.

Run from the repository root, with the folder that holds Astra's finished pictures:
  python earth-lite/art/pack_space.py library/future earth-lite/space.webp

Nothing is redrawn or resized. Empty margins are cut off to save memory on phones. The flying rocket is cut
out of two launch frames, so it can rise smoothly, and the climber car is cut off its piece of tether,
because the game draws the tether itself. It prints the cells for SKY in index.html.
"""
import sys
from pathlib import Path
from PIL import Image
src,out=Path(sys.argv[1]),sys.argv[2]
ROW=704
im=Image.new('RGBA',(1144,ROW*2))
# name: picture, frame, box cut from the cell, place on the sheet
CELLS={'pad':('launch-complex',0,(84,190,518,540),(0,0)),'bare':('rocket-launch',7,(84,190,518,540),(0,352)),
       'lift':('space-elevator',0,(14,10,514,546),(436,0)),'dish':('tracking-station',0,(58,138,266,280),(936,0)),
       'orbit':('constellation-control',0,(58,122,266,282),(936,144))}
for row,team in enumerate(('blue','red')):
    art=lambda k:Image.open(src/k/f'v1-{team}.png').convert('RGBA')
    for k,i,box,(u,v) in CELLS.values():
        a=art(k);a=a.crop((a.height*i,0,a.height*(i+1),a.height));im.paste(a.crop(box),(u,v+row*ROW))
    launch=art('rocket-launch');frame=lambda i:launch.crop((672*i,0,672*i+672,672))
    # Nose and body from frame 5, engines and flame from frame 6, where the tower is no longer behind them.
    rocket=Image.new('RGBA',(96,336));X0,CUT,SHIFT=312,180,111
    rocket.paste(frame(5).crop((X0,0,X0+96,CUT)),(0,0))
    rocket.paste(frame(6).crop((X0,CUT-SHIFT,X0+96,336-SHIFT)),(0,CUT))
    rocket.paste((0,0,0,0),(0,300,34,336))             # a corner of the tower
    im.paste(rocket,(936,306+row*ROW))
    im.paste(art('climber').crop((336*3+120,76,336*3+216,128)),(590,548+row*ROW))
    im.paste(art('satellite').crop((96,116,240,218)),(436,548+row*ROW))
im.save(out,quality=88,method=6)
print({k:[*p,b[2]-b[0],b[3]-b[1],b[0],b[1],Image.open(src/n/'v1-blue.png').height] for k,(n,i,b,p) in CELLS.items()})
