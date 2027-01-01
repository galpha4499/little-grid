# The large land: what the painting needs

The map is 3200 x 2800 map units. Paint it at 2.2 px per unit, the same sharpness as today's `base/land.webp`: **7040 x 6160 px** in all. The game never loads it whole. `cut_land.py` makes the files that the game loads.

## Pieces to deliver

| Item | Value |
|---|---|
| Files | 56, eight across and seven down: `land_c0_r0.png` (top left) to `land_c7_r6.png` (bottom right) |
| Size | 1024 x 1024 px each, no transparency |
| Inside each | A core of 880 x 880 px (400 units) with 72 px of the neighbour's land on every side |
| Overlap | The same land as the neighbour shows. The cutter blends it, so small differences of tone are hidden, but a tree or a bank that is in another place is not |
| Edge of the map | Keep painting into the 72 px beyond it. That strip is thrown away |
| Or | One file, `land.png`, 7040 x 6160 px |

Start with one small picture of the whole map, 1600 x 1400 px, and paint the pieces over it, so that colour and light agree from end to end. Then `c0_r2` to `c2_r3`, or whichever six hold Sindh, before the rest.

## What must line up

The rules use a grid of 10-unit cells, 22 px each. Paint over the layout picture and keep to it within half a cell (11 px):

- **Coast and rivers.** Water on the grid must look like water, and land like land. Ships and soldiers go by the grid, not by the painting.
- **Crossings.** Where a river has a gap in the grid, paint a ford or a shallow. Troops walk over it.
- **Thick forest and steep rock.** These cells cannot be walked on or built on. Paint a dense wood or a clear outcrop that fills them, and nothing that looks as solid anywhere else. Loose trees, scrub and stones are fine on open ground.
- **Oil.** Leave a flat, clear patch about 130 px wide at each marked spot. The game draws the oil.
- **Room for a city.** Open ground at each marked site, about 730 px across at the least.

## Look

- Camera and light as in `docs/ART.md`: seen from above at the game's tilt, sun from the right, shadows falling to the left.
- Match the detail and the forests, rocks, shore and water of today's `base/land.webp`. Different regions should look different at a glance, since a plainer map was turned down: desert, river plain, black-soil plateau, wet green coast, high snow, delta.
- Paint in natural colour. The code lays the ochre grade (`#c4b69c`, multiplied) over the land, so do not darken it.
- Paint the surf and shallows at the coast. The code only adds glints on water.
- **Leave out** names, borders, roads, bridges, towns, buildings, people, animals, clouds, fog and any frame.

## Sizes in the painting

| Thing | Pixels |
|---|---|
| City or fort in the middle of a town | about 300 x 220 |
| House | about 50 wide |
| Soldier | about 40 tall |
| Full-grown tree in today's land | about 25 to 35 across |
| Small wood | 250 x 125 up to 400 x 200 |

## Weight

The game's own files come to 281: one whole picture (1600 x 1400), 56 middle and 224 sharp pieces of 440 x 440 px. Today's land, cut the same way at this size, weighs 8.7 MB. Stay under **12 MB** for all of them. A player fetches only what they look at.

Check before delivery: `python3 bharat/dev/bigmap/cut_land.py <folder of pieces> <empty folder>`. It stops if a piece is missing or the wrong size.
