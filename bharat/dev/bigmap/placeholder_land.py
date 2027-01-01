"""Paint a plain stand-in land, so that the large map can be tested before there is any art.

python3 placeholder_land.py <world.json> <out folder outside the repository>
Reads W, H and the run-length strings ground (a land, b water, c forest, d rock) and, if present, biome,
with biomeColors as a list of [r,g,b] or '#rrggbb' in letter order. Cells are 10 units.
"""
import json, os, re, sys
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cut_land import cut

GROUND = [(122, 148, 70), (24, 92, 150), (44, 82, 44), (128, 122, 112)]


def runs(s, n):
    a = [ord(m[1]) - 97 for m in re.finditer(r'([a-z])(\d*)', s) for _ in range(int(m[2] or 1))]
    assert len(a) == n, (len(a), n)
    return np.array(a)


def paint(w):
    W, H = w['W'], w['H']; gw, gh = W // 10, H // 10
    g = runs(w['ground'], gw * gh).reshape(gh, gw)
    col = np.array(GROUND, np.uint8)[g]
    if w.get('biome') and w.get('biomeColors'):
        b = runs(w['biome'], gw * gh).reshape(gh, gw)
        C = [tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) if isinstance(c, str) else tuple(c) for c in w['biomeColors']]
        tint = np.array(C, np.uint8)[b]
        col = np.where((g == 0)[..., None], tint, col)
    size = (round(W * 2.2), round(H * 2.2))
    im = Image.fromarray(col.astype(np.uint8)).resize(size, Image.BICUBIC).filter(ImageFilter.GaussianBlur(5))
    a = np.asarray(im, np.int16)
    rng = np.random.default_rng(7)
    for s, k in ((1, 9), (4, 9), (24, 12)):
        n = Image.fromarray(rng.integers(0, 255, (size[1] // s + 1, size[0] // s + 1), np.uint8)).resize(size, Image.BICUBIC)
        a = a + ((np.asarray(n, np.int16) - 128) * k // 128)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


if __name__ == '__main__':
    w, out = json.load(open(sys.argv[1])), os.path.abspath(sys.argv[2])
    assert not out.startswith(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..'))), 'write outside the repository'
    cut(paint(w), out, w['W'], w['H'])
