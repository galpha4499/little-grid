# Sindh 711 demo: state of the code

A separate copy of `earth-lite/` (from commit 9a8d65b, before the lighter worker pictures). Not published, not merged, and paused on the owner's word.

- `engine.js` is the scenario itself: units, damage tables, numbers, lines, chapters. `draw.js` holds the plain stand-in figures. `patch.py` applies both to `earth-lite/index.html` and writes `bharat/index.html`. Run everything from the repository root.
- `node bharat/dev/sim.cjs <seed> <0|1|2> <seconds>` plays a computer match. `node bharat/dev/rescue.cjs` tests the rescue and single fights.
- Works in Node: all units fight, the rescue, waves, oil use, win and loss, and saves.
- Not done: never opened in a browser, so the stand-ins, panels and touch are unseen. Balance is too easy for an early all-out attack: in 8 computer matches the camp fell in 7, after about 4.5 to 8.6 minutes, and Dahir was lost in one.

## Dot visual demo pass
- `theme.css` and `theme.py` apply a weathered bronze/charcoal UI and terrain-only ochre grading. Units and their scale are untouched.
- The scenario restores all previously developed non-plague modern and historical stand-in units to the test-ground roster. The optional plague remains a separate test action. Aircraft remain stationed in the airbase. This is a demo, not a claim that #84's finished sprite sheets exist.
- `patch.py` regenerates the original scenario and applies the theme. `node bharat/dev/smoke.cjs` checks both scripts, roster, save namespace and restore; the original rescue and simulation tests remain available.
- Approved main-branch worker WebPs from #83 are reused at half source resolution; drawing code detects the compact atlas by aspect ratio, retaining on-screen size.
