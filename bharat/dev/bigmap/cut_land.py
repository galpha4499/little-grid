"""Cut the land as Astra delivers it into the files the game loads.

python3 cut_land.py <art folder> <out folder> [W H]
Art: land_cC_rR.png (or .webp, .jpg), C and R from 0, each 1024 x 1024 px: an 880 x 880 core (400 units) plus 72 px of
overlap on every side, 2.2 px per map unit. The overlap past the edge of the map is thrown away.
A single picture of the whole map also works: one file named land.*
Out: whole.webp (0.5 px a unit), m_CC_RR.webp (400 units, 440 px), f_CC_RR.webp (200 units, 440 px).
"""
import glob, os, sys
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
CORE, LAP, PX = 880, 72, 2.2


def ramp(n):   # blends the overlaps, so small differences between neighbours do not show as a line
    a = np.ones(n, np.float32)
    r = (np.arange(2 * LAP, dtype=np.float32) + .5) / (2 * LAP)
    a[:2 * LAP], a[-2 * LAP:] = r, r[::-1]
    return a


def find(d, name):
    for e in ('png', 'webp', 'jpg'):
        if os.path.exists(f'{d}/{name}.{e}'):
            return f'{d}/{name}.{e}'


def assemble(d, w, h):
    one = find(d, 'land')
    if one:
        im = Image.open(one).convert('RGB')
        return im if im.size == (w, h) else im.resize((w, h), Image.LANCZOS)
    size, cols, rows = CORE + 2 * LAP, -(-w // CORE), -(-h // CORE)
    acc, wt = np.zeros((h + 2 * size, w + 2 * size, 3), np.float32), np.zeros((h + 2 * size, w + 2 * size, 1), np.float32)
    k = (ramp(size)[:, None] * ramp(size)[None, :])[..., None] + 1e-4
    for r in range(rows):
        for c in range(cols):
            p = find(d, f'land_c{c}_r{r}')
            assert p, f'missing land_c{c}_r{r}'
            im = Image.open(p).convert('RGB')
            assert im.size == (size, size), f'{p} is {im.size}, expected {size} x {size}'
            y, x = r * CORE - LAP + size, c * CORE - LAP + size
            acc[y:y + size, x:x + size] += np.asarray(im, np.float32) * k
            wt[y:y + size, x:x + size] += k
    a = acc[size:size + h, size:size + w] / wt[size:size + h, size:size + w]
    return Image.fromarray(np.clip(a + .5, 0, 255).astype(np.uint8))


def cut(im, out, W, H, q=82):
    os.makedirs(out, exist_ok=True)
    total, n = 0, 0
    def save(p, name):
        nonlocal total, n
        p.save(f'{out}/{name}.webp', quality=q, method=6); total += os.path.getsize(f'{out}/{name}.webp'); n += 1
    save(im.resize((W // 2, H // 2), Image.LANCZOS), 'whole')
    for lv, unit, src in (('m', 400, im.resize((round(W * 1.1), round(H * 1.1)), Image.LANCZOS)), ('f', 200, im)):
        d = src.width / W
        for j in range(-(-H // unit)):
            for i in range(-(-W // unit)):
                save(src.crop((round(i * unit * d), round(j * unit * d), round(min(W, (i + 1) * unit) * d), round(min(H, (j + 1) * unit) * d))), f'{lv}_{i:02d}_{j:02d}')
    print(n, 'files', round(total / 1e6, 2), 'MB')


if __name__ == '__main__':
    d, out = sys.argv[1:3]
    W, H = (int(v) for v in sys.argv[3:5]) if len(sys.argv) > 4 else (3200, 2800)
    cut(assemble(d, round(W * PX), round(H * PX)), out, W, H)
