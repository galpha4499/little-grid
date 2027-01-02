"""Subtle material contrast for the royal sisters and both foot archer sheets.

Run with pristine v67 and candidate bharat/ paths; use --verify after generation.
No runtime filters. Reuse the v67 edge-safe, per-cell luminance operation.
"""
import argparse, hashlib, io, json
from pathlib import Path
import numpy as np
from PIL import Image
from civilian_detail_recovery import sharpen

SOURCES = {
    "sarcher": "19d5317f4ff01d0b561db034736c0e46a366801e01a5583fda379e456772ad8f",
    "uarcher": "06d78595f6a9f2330110d06839b7453c5fe08dc84e05aec409586c361a6fe8a1",
    "surya": "6a9b4ae744728f8a4e35cb491e1dce095843baccff631d1dcdb0138a6de8a35f",
    "parimal": "5cf57ab42aa8178ff4ff4d1d439d139ce481bb88e47bc8e110a7a4fe884f8c82",
}

def process(source, destination, name, verify):
    meta = source / (name + ".json")
    src = source / (name + ".webp")
    dst = destination / src.name
    assert src.resolve() != dst.resolve()
    assert hashlib.sha256(src.read_bytes()).hexdigest() == SOURCES[name], "Use pristine v67"
    assert meta.read_bytes() == (destination / meta.name).read_bytes()
    atlas = json.loads(meta.read_text())
    royal = name in ("surya", "parimal")
    if royal:
        assert atlas["rows"] == {"idle": [0,2], "walk": [2,8]} and len(atlas["cells"]) == 160
    original = np.asarray(Image.open(src).convert("RGBA"))
    result = original.copy()
    for x,y,w,h,*_ in atlas["cells"]:
        cell = original[y:y+h,x:x+w]
        # Avoid creating pinpricks at the folds in the two small veils.
        result[y:y+h,x:x+w] = sharpen(cell, gain=.60, sigma=.70, cap=12.) if royal else sharpen(cell)
    out = io.BytesIO()
    Image.fromarray(result).save(out, "WEBP", lossless=True, method=6, exact=True)
    actual = np.asarray(Image.open(io.BytesIO(out.getvalue())).convert("RGBA"))
    assert np.array_equal(result, actual), "Encoding changed pixels"
    assert np.array_equal(original[:,:,3],actual[:,:,3])
    delta = actual[:,:,:3].astype(np.int16) - original[:,:,:3]
    assert not delta[original[:,:,3] < 180].any()
    assert np.abs(delta).max() <= (12 if royal else 15) and np.ptp(delta, axis=2).max() <= 1
    n = int(np.count_nonzero(delta.any(axis=2)))
    assert n > 1000
    if verify:
        assert dst.read_bytes() == out.getvalue()
    else:
        assert dst.read_bytes() == src.read_bytes(), "Refusing to overwrite unrelated artwork"
    print(name, "changed interior pixels", n, "added bytes", len(out.getvalue())-src.stat().st_size)

    return dst, out.getvalue(), len(out.getvalue())-src.stat().st_size

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("destination", type=Path)
    p.add_argument("--verify", action="store_true")
    args = p.parse_args()
    pending = [process(args.source / "past", args.destination / "past", name, args.verify)
               for name in SOURCES]
    assert sum(item[2] for item in pending) < 500000, "Check combined download size"
    if not args.verify:
        for dst,data,_ in pending:
            dst.write_bytes(data)
