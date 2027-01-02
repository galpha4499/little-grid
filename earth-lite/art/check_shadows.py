"""Verify the crop guards used by the district renderer and offline asset list."""
from pathlib import Path
from PIL import Image
root = Path(__file__).resolve().parents[1]
names = ("town.webp", "district-shade.webp")
town, shade = [Image.open(root / f).getchannel("A") for f in names]
assert town.size == (1980, 180) and shade.size == (1440, 864)
assert all("'./" + f + "'" in (root / "sw.js").read_text() for f in names)
for i in range(15):
    _, top, _, bottom = town.crop((132*i, 0, 132*i+132, 180)).getbbox()
    assert top >= 60 and bottom <= 174, ("town margin", i, top, bottom)
for i in range(30):
    x, y = (i % 5)*288, (i // 5)*144
    tile = shade.crop((x, y, x+288, y+144))
    left, top, right, bottom = tile.getbbox()
    crop = (116,64,206,102) if i < 15 else (40,22,248,140)
    assert left >= crop[0] and top >= crop[1] and right <= crop[2] and bottom <= crop[3], ("shade margin", i)
    assert 30 < tile.getextrema()[1] <= 110
print("15 town cells and 30 cast shadows fit their render rectangles")
