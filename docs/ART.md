# Art guide for The Singularity: Earth

Every asset must look as if one person made it. The reference is the existing building sheet, `little-front-v7/art/build.webp`. Astra may raise the quality of anything here. Claude checks each delivery against this guide and in the running game before it goes live.

## Fixed for every asset

| Item | Rule |
|---|---|
| Camera | Orthographic, tilted 35 degrees, as in `camera()` in `little-front-v7/art/render.py` |
| Buildings | Turned -32 degrees, standing on a concrete slab with cut corners |
| Light | Sun from the right, shadows falling to the left, using the sun and sky set in `render_slate.py` |
| Scale | One building per 112-unit cell, its ground point at x 56, y 74. Most slabs are 46 to 56 units wide |
| Walls | Red-brown brick, pale concrete, weathered timber |
| Roofs | Blue-grey slate with lighter edges |
| Metal | Muted grey, with gold or yellow only for small working parts |
| Glow | Small and purposeful: warm windows, cyan servers, green circuits |
| Team colour | Trim, bands and flags only. Blue `1189ff` and red `ff4829` |
| Detail | Fine and realistic. No thick outlines, toy proportions, large flat colours or neon |

Ground, forests, cities, units and buildings share this look. New work must match the weakest and the strongest of them alike, so improve a whole family together rather than one piece.

The game is now `earth-lite/`: new sheets and art scripts go there. Paths below that name `earth-next/` describe the old full version, kept as a backup, whose files match.

## Sheets in `earth-next/`

Sizes, cell order and transparency are fixed, so artwork can be replaced without changing the game.

- **`works.webp`**, 2016 x 672, cells of 336. Columns: power station, coal mine, pylon, circuit factory, server factory, storehouse. Rows: blue, red.
- **`belts.webp`**, 2688 x 336, cells of 112, 32 units wide.
  - Row 1: conveyor, 24 pieces, each turned 7.5 degrees further clockwise on screen.
  - Row 2: pipe, the same 24 angles.
  - Row 3: belt bend, pipe joint, grain, logs, ore, coal, circuits, servers.
- **`town.webp`**, 1980 x 180, cells of 132 x 180. Three homes for each of four heights, then shop, park and clock tower. No team colour.

Sources are `earth-next/art/render_works.py` and `pack_works.py`. They build on the parts in `render_slate.py`. Run `python earth-next/art/check_art.py` before delivering.

The original pictures of land, cities, buildings and units are in `earth-next/base/`. Improve them there. `little-front-v7/art/` belongs to the shared game: read its scripts, and copy one into `earth-next/art/` to change it, but never edit that folder.

## Finalised artwork

Approved versions are kept in `library/` with their source and cells. Match them, and leave them as they are unless the owner asks for a change.

## Handing over

1. Change art files and their render scripts only. Leave the game code alone.
2. Put new sheets on a branch named `astra/art-...` and open a PR.
3. Include one in-game image at 390 x 844 showing new and old buildings side by side.

## Sheets added since

- `earth-next/belts.webp`, third row, cells 9 to 12: loading hatches for the four sides of a works yard.
- `earth-next/walls.webp`, 2304 x 784, cells of 96 x 112. Rows: timber run, stone run, worn timber, worn stone (24 angles each), timber gate, stone gate (12 angles shut, then 12 open), then two posts and two pennants. Each piece stands on a point 88 pixels down its cell.
- `earth-next/people1.webp` to `people5.webp`, 2304 x 1408, cells of 72 x 64, blue on the left and red on the right. Rows: 4 idle, 8 walking, 10 working. Made by `render_people.py` and `pack_people.cjs` from the original citizen. The people differ in build, skin, hair, headgear and pack. Their waistcoats always carry the nation's colour.
- `earth-next/works2.webp`, 1008 x 672, laid out like `works.webp`. Columns: nuclear plant, underwater data centre, AI data centre. The data centre in `base/build.webp` is no longer used.
- `earth-next/carts.webp`, 1536 x 960, cells of 96. Sixteen bearings clockwise from away. Rows: hay, logs, crates, sealed container, empty, in blue and then in red.
- `earth-next/robot0.webp` (blue) and `robot1.webp` (red), 3840 x 2016, cells of 240 x 252 with the ground 180 pixels down. Sixteen bearings clockwise from away. Rows: standing, six walking, firing. No shadow is painted, because the game casts one from the same picture. The look: hunched and heavy, worn, chamfered plates over dark joints, never plain boxes or soft plastic shapes, a siege cannon on its right arm, a rotary gun on its left, two amber missile pods and a glowing visor.
- `earth-lite/space.webp`, 2496 x 1344, blue above and red 672 pixels below. Cells: launch complex with its rocket, the same pad empty, space elevator (672 each), then tracking station above control centre (336 each), then a 144-wide column with the flying rocket (96 x 336), the climber car (from 336) and the satellite (from 432). Packed from `library/future/` by `earth-lite/art/pack_space.py`, with nothing redrawn or resized.
