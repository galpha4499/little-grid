# Cycle 4 v45 corner route QA (isolated)
Baseline blob 2293928c9e44c86b9bbd22faf4863e858454599e. Candidate only changes existing dry-water fallback to keep an optional current-cell hint, force a fine direct-line check and single-cell lookahead at that encountered corner, then clear when leaving the cell or completing/cancelling the go order.

Actual full engine tick, seeded 1337, Map1 initial 4 Paras + 2 scouts, no hostile wave: target (500,675), baseline 1 Para stuck at t150s, candidate all six arrive at 22.3s (max arrival error 2.02). Native 390x844 Canvas and actual pointerdown/up touch handlers confirm same result; DOM mocked, no real Chromium. Six off-axis targets (500,675), (100,755), (180,755), (260,755), (340,755), (820,755) all complete 15.0–26.8s across saved corner state, no wet/boat. Changed order and old save without hint pass.

414 direct route trials (69 dry taps × six opening units, original position reset each trial, no collisions, up to150 simulated seconds) baseline 44 stalled, candidate17, zero new stalls, 27 cleared. One forest-cell abandonment pre-existing and deliberately not changed: target (660,915), fourth Para (index3) ends (600.08,958.45) terrain cell ground2, error93.10; shared and individual distance fields OUT.

## Residual cases for next cycle
Unit index: 0–3 Paras, 4–5 scouts. These are **also present in baseline**; do not treat as new regressions.
| Group target x,y | Unit indexes still ordered at150s |
|---|---|
|500,835|3|
|580,835|2|
|580,915|0,4|
|820,915|1,3|
|180,995|2,3|
|260,995|4,5|
|660,995|4,5|
|820,995|4,5|
|900,1075|2,4,5|

Likely independent shared-target / individual slot threshold oscillation and terrain corner issues, requiring separate measurement. No changes to that logic in this pass.

Current shared royal escort test retains max 24.3 separation; pursuit, all 12 bidirectional bridge runs, idle lane yield and prior Para slot tests pass. Existing full engine scripted playtest seeds 1337/2027 Normal/Hard: Map1 148.1/148.1/165.1/124.1s all villages full HP; Map2 244/230/288/281s all wins with both strongholds captured. No actual-browser claim.
