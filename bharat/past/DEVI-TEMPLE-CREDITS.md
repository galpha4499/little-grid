# Devi temple refinement

Original period-inspired fictional temple complex, developed from our original grand temple Blender geometry in dev/grand-architecture/grand_temple.py. Same native Singularity camera and light helper from the user's existing little-front-v7/art/render.py (blob f517125f47fe2c396b175cca8dca89500cceea89). No external pixels, models, textures or assets were used. Bronze/gilt crown, sandstone frieze relief and shallow court pedestals are original design cues; not a reconstruction or claim of an attested monument in 711.

Reproduce with Blender and Pillow/NumPy:
    SINGULARITY_CAMERA_HELPER=/path/to/little-front-v7/art/render.py TEMPLE_OUTPUT_DIR=/path/to/output blender -b --factory-startup --python-exit-code 1 -P bharat/dev/devi-temple/devi_temple.py
    TEMPLE_OUTPUT_DIR=/path/to/output python bharat/dev/devi-temple/pack_devi_temple.py

The 132×180 WebP retains ground anchor y158 and original world draw rect, existing temple site/city hit, tower silhouette and footprint. Original grandTemple.webp remains as optional fallback. No other art or gameplay changed.
