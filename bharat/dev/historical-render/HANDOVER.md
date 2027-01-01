# Past units for Akhand Bharat, rendered from 0 A.D. models

**Finished:** `sheets/` (spearman, war elephant), made by `render-v2/`. Credits in `CREDITS.md`.

**Unfinished:** `unfinished/`. No sheets exist for these yet, only sample stills in `previews/`.

| Unit | State |
|---|---|
| Sindhi archer (`sarcher`) | Samples look right. Needs the full render |
| Raja Dahir (`dahir`) | Standing samples look right. Walk, panic and fall not checked with the king seated |
| Elephant riders in fuller dress (`eleph` in bake4) | Samples look right. Would replace the finished elephant sheet |
| Surya and Parimal (`surya`, `parimal`) | Last edit not checked: calmer arms and step, shawl hanging straight. Older samples show a raised arm |
| Umayyad spearman, archer (`uspear`, `uarcher`) | Written, never rendered |
| Horseman, camel rider, al-Qasim, catapult | Not written. Textures for the riders are in `tex4.py` |

## Making a unit
1. `pip install bpy numpy pillow`. Sparse-clone 0ad/0ad (commit 61a3b95) to `/tmp/zad/src`, and 0ADMods/millenniumad (commit 91636b4) to `/tmp/mill`.
2. Put `tex3.py`, `pm.py`, `pack.py` and `tex4.py` in `/tmp/w`, `dae.py` and `bake4.py` in `/tmp/bake`, and `camera_and_light.py` at `/tmp/w/lf.py`. Make `/tmp/out`, `/tmp/full` and `/tmp/sheets`.
3. Run `tex3.py`, then `tex4.py`. They paint clothes by position on the body.
4. `python3 bake4.py UNIT /tmp/full/NAME_ROW.png PX ROWS COLS SAMPLES`, for example `sarcher /tmp/full/a_0.png 5 0,1,2 0,1,...,15 28`. One row a frame, 16 bearings clockwise from away.
5. `pack.py` lifts brightness, lightens the shadow, trims and packs, and writes the `.webp` and the `.json` of cells. It knows only `spear` and `eleph`: add each new unit's cell size, row names and file prefix.
