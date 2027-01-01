"""Builds a test page. Run from the repository root:
python3 -I bharat/dev/bigmap/build.py bharat/index.html /tmp/out.html [--world bharat/dev/bigmap/akhand.json] [--old-paths]
Without --world it is today's map with the faster paths. The source page is only read.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import path, tiles, world

a = sys.argv[1:]
w = json.load(open(a[a.index('--world') + 1])) if '--world' in a else None
s = open(a[0], encoding='utf-8').read()
if '--old-paths' not in a:
    s = path.apply(s)
s = world.apply(s, w)
if '--rules-only' not in a:   # for match tests on a page whose drawing differs from bharat's
    s = tiles.apply(s, w)
open(a[1], 'w', encoding='utf-8').write(s)
