"""Verify both teams, usable silhouettes and a clear gutter at every bearing."""
from pathlib import Path
from PIL import Image
import numpy as np

path = Path(__file__).resolve().parents[1] / 'base/motor.webp'
im = Image.open(path)
assert im.size == (2048, 3072) and im.mode == 'RGBA'
cells = np.asarray(im).reshape(2,12,128,16,128,4).transpose(0,1,3,2,4,5)
alpha = cells[...,3]
assert np.array_equal(alpha[0], alpha[1])
assert (alpha > 200).sum(axis=(-1,-2)).min() > 450
assert max(alpha[..., [0,-1], :].max(), alpha[..., [0,-1]].max()) < 30
for i in (0,1):
    rgb = cells[i,...,:3].astype('i2')
    colour = rgb[...,2-2*i] - rgb[...,2*i]
    counts = ((colour > 75) & (alpha[i]>200)).sum(axis=(-1,-2))
    assert counts.min() >= 8, np.where(counts < 8)
print('384 cells checked,', path.stat().st_size, 'bytes')
