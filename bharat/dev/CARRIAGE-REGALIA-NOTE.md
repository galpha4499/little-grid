# Royal wagon roof material refinement

This original visual derivative of the existing authorized v51 royal carriage atlas adds weathered red-brown lacquer to the original roof-board interiors. The mask is derived from the exact existing wagon.py roof geometry, source K=4.3 and 35° orthographic camera, with the existing packed per-frame anchors. It uses no external images or models. Original ribbing, highlights, wood/brass edges, lattice, wheels, both CC BY-SA horses and harnesses, ground shadows, alpha/silhouette, 80 frame cells, anchor positions and animation are unchanged. No claim of a specific historical reconstruction is made.

The original combined atlas and this material derivative remain CC BY-SA 3.0 under the identical Wildfire Games and original carriage author attribution in past/CARRIAGE-CREDITS.md. No separate external assets are added.

Reproduce from exact v51 source (commit 97e70b66d66d372ef8be5bf138cdc44ed59175b2; do not feed the refined output back into the generator):

    git show 97e70b66d66d372ef8be5bf138cdc44ed59175b2:bharat/past/carriage.webp > /tmp/carriage-v51-original.webp
    python bharat/dev/carriage_roof_refine.py /tmp/carriage-v51-original.webp bharat/past/carriage.json /tmp/carriage-refined.webp
    python bharat/dev/carriage_roof_refine.test.py /tmp/carriage-v51-original.webp bharat/past/carriage.json /tmp/carriage-refined.webp

Lossless WebP preserves every other visible decoded pixel exactly. Decoded dimensions and memory remain 1344×1139; packaged size is 1,203,270 bytes.
