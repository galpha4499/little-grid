# Sindh 711 demo: state of the code

A separate copy of `earth-lite/` (from commit 9a8d65b, before the lighter worker pictures). Not published, not merged, and paused on the owner's word.

- `engine.js` is the scenario itself: units, damage tables, numbers, lines, chapters. `draw.js` holds the plain stand-in figures. `patch.py` applies both to `earth-lite/index.html` and writes `bharat/index.html`. Run everything from the repository root.
- `node bharat/dev/sim.cjs <seed> <0|1|2> <seconds>` plays a computer match. `node bharat/dev/rescue.cjs` tests the rescue and single fights.
- Works in Node: all units fight, the rescue, waves, oil use, win and loss, and saves.
- Not done: never opened in a browser, so the stand-ins, panels and touch are unseen. Balance is too easy for an early all-out attack: in 8 computer matches the camp fell in 7, after about 4.5 to 8.6 minutes, and Dahir was lost in one.
