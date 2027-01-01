# Cycle 2 gameplay QA (v43 baseline vs in-memory candidate)
Read-only verified v43 source. Actual engine runs with deterministic seeds 1337 and 2027, Normal and Hard. Ordinary player orders, no forced combat kills. Map1 acknowledges first dialogue immediately; Map2 establishes initial inherited supply, trains Paras, actions every5s.

|Map|Difficulty|Seed|Baseline completion s|Candidate completion s|Outcome|
|---|---|---:|---:|---:|---|
|1|Normal|1337|162.1|148.1|Both villages full 1875HP|
|1|Normal|2027|164.1|148.1|Both villages full 1875HP|
|1|Hard|1337|181.1|166.1|Both villages full 1875HP|
|1|Hard|2027|137.1|120.1|Both villages full 1875HP|
|2|Normal|1337|243|243|Both captures, 24 armed survivors|
|2|Normal|2027|268|268|Both captures, 19 armed survivors|
|2|Hard|1337|241|241|Both captures, 22 armed survivors|
|2|Hard|2027|261|261|Both captures, 17 armed survivors|

Map1 staffing: all baseline mine local crews0, candidate local crews1; well local crews0 throughout. Output milestone 16s earlier from closer historical crew, not boosted yields. 35s second-wave delay retained. Focused interrupted production: baseline wave1 at due100, candidate wave2 at due100 on Normal/Hard. Cap stress: Normal 113→161 unchanged with3 siege; Hard 121→174 baseline, candidate121→170 retaining3 siege; both 166→175 baseline, candidate166→170 with1 siege; 169→170 regrowth unchanged. Scripted pursuit untouched.

## Combined v44 gameplay/formation/UX (actual engine, single art pass does not change engine)
Run from repository root: `node bharat/dev/continuous_playtest.cjs` and `node bharat/dev/continuous_checkpoint_playtest.cjs 1337 1` / `... 1337 2`.
- Two seeds × Normal/Hard × both maps completed in the combined candidate. All Map 1 village HP: 1875/1875. Map 1 completion 147.1,147.1,166.1,126.1 seconds; Map 2 completion 242,263,255,265 seconds. Local mine crew present, well crew historical count zero; 35-second wave delay preserved (36s observation tick granularity).
- Independent checkpoint harness Normal Map1 125.1s, Map2 221.1s; Hard Map1 119.1s, Map2 237.1s. Both villages and all royals at full health; pursuit/first-capture save and reload verified, both enemy strongholds captured. These are scripted order-driven simulations, not physical-device playthroughs.
