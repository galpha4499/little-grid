# v63 Chrome performance gate (Jan 2, 2027)

Real local cloud Chrome/156.0.0.0 (Linux; desktop pointer, DPR 1), isolated sequential iframe browser QA generated from exact sources using `bharat/dev/build_browser_stress_qa.py`. Original v62 SHA256 `6a017ee73792963f18def08432741739ff6b6979de070e1260b23484f4e58ef5`; rejected row-readback candidate `51f7e86069d832766297c8c621a2b6467c01e44c0b15de7449b0f0c418066827`; final conservative candidate `6fd3d954d7314b1b4491917aa6dad6a9be253f84428a69c16f8ffe09c6cfaae1`. Native browser Canvas, actual starting worlds/route/pan, 48-group render-only crowd; packed world/save unchanged by rendering, exact native saved actor and dialogue restore, stable cache counts and raster cap pass throughout. The harness uses per-frame integrity checks, controlled simulation and real RAF, not a pure live-game FPS measurement. Cloud performance was highly variable, with native test workloads running; order rotated to look for coherent regressions. No physical device/high-DPR browser or actual touch claim. Native high-DPR model separately tested.

All values below are draw median milliseconds, baseline → candidate. The aggressive row-readback variant was rejected because of a broad slowdown signal (not pushed).

| Stage | Rejected 390×844 | Conservative 390×844 (candidate first) | Conservative 1366×768 (baseline first) | Conservative 1366×768 (candidate first) |
|---|---:|---:|---:|---:|
| Map1 move |61.1 → 33.6|63.3 → 25.5|60.2 → 139.8|92 → 71.5|
| Map2 move |48.6 → 91.5|64.3 → 66.6|117.2 → 88.0|118.8 → 66.3|
| Village pan |6.5 → 15.0|8.6 → 8.0|101.6 → 108.7|55 → 53.9|
| Royal pan |5.1 → 15.3|14.7 → 11.1|70.3 → 82.0|36.9 → 37.9|
| 48-group cold |39.1 → 89.0|62.6 → 89.5|157.9 → 248.4|89.6 → 86.0|
| 48-group warm |32.5 → 73.0|81.0 → 53.2|110.1 → 128.0|114.2 → 68.7|
| 48-group rotating |36.3 → 98.9|113.3 → 114.7|197.6 → 68.9|107.3 → 176.6|

The conservative version keeps the original default destination graphics context and same scratch/cache allocations, only changes the CPU color-loop/polygon test. All 832 source cells are exact in the native pixel gate. No coherent repeated broad (>65% and >18ms) median regression; individual cold/rotate/Map1 desktop variation warrants continued monitoring. Absolute cloud frame timing is not consumer-device FPS or a guarantee. Real Chrome structural pass across both sizes for each run. Current owner v62 playtest works on physical iPhone; v63 physical-device validation pending. No public deployment.

Separate real Chrome DOM/geometry benchmark (`mobile_topbar_iframe_audit.py`) forced only the candidate's coarse pointer CSS rules in an isolated iframe. Narrow 350/375/390, 15/15 opening/manual/Auto scenarios: 44px minima, no stock truncation or button overflow, reachable action centers, no overlap, 8–10px HUD gap. Desktop 4 manual/Auto strict gap checks remain same baseline versus candidate (2px vs QA threshold3, no overlap), desktop opening pass. Original exact simulated coarse media not claimed; Grok independent Playwright touch emulation still requested. Actual Chrome duplicate confirmation from existing campaign, both new Map1 and Map2 Hard, double-click safe and modal dismissed.

Native high-DPR companion `campaign_native_stress_audit.cjs`: an initial busy-host candidate run flagged 350/390 rotating medians, so the full baseline then candidate was repeated on the same host. Matched repeat all four viewport sizes, no material median regression entries; cache and save integrity, raster and repeat bounds pass. This provides higher-DPR structural coverage, not physical-device FPS.
