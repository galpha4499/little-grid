# Original Umayyad camp and field outpost

Original geometry made in Blender from scratch (not based on any external game model or image). Uses the Singularity common world camera from the existing repository's Little Front art/render.py helper, staged locally in /tmp/umayyad-round2/w/lf.py. Camera angle 35 degrees; light from right. Same native scale. No extra weapons, no copied art. Fabric seams, wood poles, canvas openings and command pavilion physically modeled. Open entrance and central approach; tent placements are nonoverlapping in world geometry.

Main enclosure has ground radius 84 by 48.2 projected world units, compatible with current 86 by 50 camp. Outpost radius 43 by 24.7. Transparent WebP files are packed with 3 pixels per game world unit and exact foot anchors in corresponding JSON. To draw at world point (x,y), use x-anchorX/px, y-anchorY/px, width/px, height/px. Preserve original HP, occupation/collision, and dynamic smoke/fire effects. If damaged art is unavailable, retain existing procedural damaged-camp branch. No changes were made to approved v32 files.

Reproduce in the staged temporary directory with the common helper:
    blender -b --factory-startup --python-exit-code 1 -P camp.py -- camp
    blender -b --factory-startup --python-exit-code 1 -P camp.py -- outpost
    blender -b --factory-startup --python-exit-code 1 -P camp.py -- burned
    python pack.py
    python make_preview.py | node

The before/after preview uses the existing frozen v32 drawCamp in Canvas, and the original 3D camp WebP at precisely the same world location and viewport scale on the actual terrain. No browser screenshot or gameplay claim.
