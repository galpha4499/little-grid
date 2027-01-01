# Large map of Akhand Bharat: groundwork

Nothing here is merged or published, and `bharat/index.html` is not edited. Each part is a script that changes a copy of the page and stops if the text it expects is missing.

`python3 -I bharat/dev/bigmap/build.py bharat/index.html /tmp/out.html --world bharat/dev/bigmap/akhand.json` (from the repository root) builds a large-map page. Without `--world` it is today's map with faster paths. `--old-paths` leaves paths alone. `--rules-only` skips drawing, for match tests on `earth-lite`.

| File | What it is |
|---|---|
| `path.py` | Routes grow only until they reach whoever asked. Works on today's map too |
| `world.py` | Puts map data into the rules: size, starts, city spots, sea test, sliding along river banks |
| `tiles.py` | Land drawn from a small whole picture plus pieces near the view, 80 MB cap |
| `akhand.json` | The map: 3200 x 2800 units, ground, biomes, 35 regions, 43 city spots, rivers, fords, passes, oil, sources, liberties taken |
| `layout.py`, `layout_picture.py`, `akhand-layout.png` | Make the data and its picture from Natural Earth and height tiles |
| `LAND-ART.md`, `cut_land.py`, `placeholder_land.py` | What the painted land needs, the cutter, and a plain stand-in |
| `match.cjs`, `systems.cjs`, `syntax.cjs` | Tests in Node |

## Timings (Node on a cloud machine, one tick is a tenth of a second)
| | Average | Slowest 1 in 100 |
|---|---|---|
| Today's map, before, 3 matches | 2.2 to 3.0 ms | 30 to 32 ms |
| Today's map, after | 2.1 to 3.3 ms | 9 to 16 ms |
| Large map, before, 2 matches of 10 min | 4.1 to 4.2 ms | 106 to 107 ms |
| Large map, after | 2.0 to 2.1 ms | 11 to 12 ms |

In those matches the game played out the same before and after: saves compared every two minutes gave the same fingerprints, on both maps, and in 3 more matches on `earth-lite`'s today's map.

Land pictures: one picture at this size would take 165 MB open. Pieces peak at 80 MB plus 9 MB.

## Works, in Node
All 43 spots take a city, farms, barracks, camp, mine and coal mine; 42 have oil inside the first border; 20 reach the sea. Squads walk Nerun to Tiz in 39 s, Kabul 63 s, Madurai 130 s, Kabul to Thaton 197 s. Fog, borders, satellites and saving work.

## Not proven or not done
- Changed after those matches, so matches must be run again: unit lists reused in `rehash` (`path.py`), the cap of 60,000 cells a tick (was 112,000), and sliding along banks (`world.py`). Only `systems.cjs` has run since.
- Never opened in a real browser: frame time, Safari, touch, zoom and the small map's layout.
- `sw.js`: list `land/whole.webp`, cache pieces when viewed, in a cache of its own.
- No land painting. No stages.
- The starts are 624 units apart, about half today's distance, so first contact comes early.
- No room for a university at Nasika, Madurai and Anuradhapura. Lanka is reached only by sea. Multan sits west of the Indus; the real town is east.
- 16 regions carry an `unsure` note, and five rulers were not checked in a source.
- Credit Mapzen and its height sources if the map is published.
