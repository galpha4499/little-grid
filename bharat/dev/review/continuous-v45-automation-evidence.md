# Cycle 3 opted-in campaign automation — v44 baseline versus candidate
Actual engine deterministic seeds 1337 and 2027, Normal and Hard; both use automation option 3 (economy/army/defense), ordinary game orders, no forced combat deaths. Map 1 uses existing acknowledgment gate, moves army to village one and two after resource milestone. Map 2 issues objective orders every 5 seconds, no manual recruitment/building, lets opted-in automation replenish and develop. 900-second limit. Differences in auto-economy make downstream RNG/route outcomes different.

|Map|Difficulty|Seed|Baseline|Candidate|
|---|---|---:|---|---|
|1|Normal|1337|Win 229.1 s|Win 117.1 s|
|1|Normal|2027|Win 109.1 s|Win 122.1 s|
|1|Hard|1337|Win 124.1 s|Win 168.1 s|
|1|Hard|2027|Win 130.1 s|Win 132.1 s|
|2|Normal|1337|Still fighting at 900 s, 0 Paras trained|Win 294 s, 1 Para trained|
|2|Normal|2027|Win 297 s, 0 Paras trained|Win 269 s, 1 Para trained|
|2|Hard|1337|Lost Dahir 717 s, 0 Paras trained|Still fighting at 900 s, 27 Paras trained|
|2|Hard|2027|Lost Dahir 718 s, 0 Paras trained|Win 368 s, 3 Paras trained|

Map2 candidate max active+queued helicopters2 on all four, existing cap3 unchanged (baseline max3). Candidate adds no stats, new unit types, resource income, attack commands, or player setting changes. It uses the existing production queue, existing legal building locations including scout/truck production at HQ, costs and cap. Existing automatic defence respects explicit fortified Paras/royals only in campaign; free groups still respond. Automated construction passes a real building type to worker selection so local ore crew can be selected. Focused regression passed: Army mode legally queues Paras, pre-alliance mix legal, post-alliance historical options present, no helicopter cap bypass, economy-only doesn't queue armed units, royal and hold position respected.

## Combined v45 after movement, QA and art integration
Actual manual order-driven harness: all 8 Normal/Hard ×2 seeds ×2 map runs completed; Map1 148.1/148.1/165.1/124.1s with 1875/1875 HP both; Map2 259/229/252/313s both strongholds captured. Dedicated checkpoint harness completed Normal 132.1/258.1s and Hard 148.1/230.1s, all villages/royals full HP; pursuit and first capture saves roundtrip.
The same opt-in automation test on combined candidate: all four Map1 successes 126.1/211.1/218.1/147.1s. Map2 Normal seeds 1337/2027 won 291/263s; both Hard seeds remained alive, with 1 and 2 bases remaining at 900s (not wins). Baseline v44 had one win, one timeout and two defeats on these four Map2 scenarios. Candidate-only test above had three wins, but combined collision refinement changes deterministic battle trajectories; claim only final verified combined 2/4 wins, both Hard stalemates rather than defeat. No helicopter capacity violation; 1/1/30/30 Paras trained versus zero baseline. This is opt-in aid, not guaranteed automated victory; Hard still benefits from active player management. No arbitrary rebalance.
