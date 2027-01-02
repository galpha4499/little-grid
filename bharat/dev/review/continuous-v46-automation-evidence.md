# Cycle 4 — preserve voluntary settlement founding in royal chapter
Exact v45 engine verified blob 2293928c9e44c86b9bbd22faf4863e858454599e. Candidate: one guarded line in the opt-in economy plan skips new-city founding only with campaignActive and royalIntro. All manual build/placement/crew/costs/queues, Map1, old default nonroyal demo, existing towns and army automation remain unchanged. No combat balance edits.

Actual Map2 automation mode3, scripted objective/army orders every 5s, two Normal/Hard seeds, no manual recruiting and no forced kills, 900s cutoff:

|Difficulty/seed|v45 baseline|Exact narrowed candidate|New player cities before→after|
|---|---:|---:|---:|
|Normal 1337|Win 291s|Win 240s|2→0|
|Normal 2027|Win 263s|Win 245s|1→0|
|Hard 1337|Ongoing 900s, one enemy base left|Win 765s|2→0|
|Hard 2027|Ongoing 900s, two enemy bases left|Win 249s|5→0|

All candidate cases respect existing helicopter cap (max 3 active+queued). Base health, wave settings, roster and resources unchanged. The removed automatic expansion itself frees resources and reduces simultaneous construction commitments. Actual no-auto Map2 baseline and candidate identical: wins 259/229/252/313s, army survivors 21/28/19/16 and same remaining resource stocks (Normal 1337/2027, Hard 1337/2027). Actual Map1 opt-in mode3 identical baseline and narrowed candidate: wins126.1/211.1/218.1/147.1s, same resource milestones, second wave, village health and survivor counts. No general faster-play claim: narrower Map2-only change chosen precisely to preserve Map1 pacing.

Focused test: all three opt-in modes still build non-city sites, no auto city; player manually founds city using existing actual cost and worker order, save/load preserves site, subsequent automation leaves it in place. Legacy default nonroyal demo auto-city plan still builds a city when earlier needs fulfilled. All tests PASS.

## Combined integration, before the Map 1-only helicopter reward guard
Actual same harness with corner recovery + royal manual-expansion + UI/art layers: all four Map 2 automated runs won (Normal 228/241s, Hard 260/254s) with no automatic new city and max helicopter count <=3; manual Map 2 won 244/230/288/281s. All four Map 1 opted-in runs completed (126.1/187.1/156.1/166.1s). Final integrated run including the Map 1 helicopter guard reproduced those exact results.
