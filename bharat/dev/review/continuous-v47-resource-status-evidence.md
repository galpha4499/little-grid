# Cycle 5 resource detail, exact v46
Baseline git blob 8b855d74eb7669d445a6297ec209347108d293da. The existing selected resource-building headline uses `workers(b)*perWorker`, which counts assigned workers even when approaching or when the link is absent. Real economy only credits arrived workers at a completed, operational, linked site, capped by slots. Candidate is presentation-only: campaign own permitted JOB sites, local contribution per30s, on-site and en-route states, no-link/offline/assimilation/no-workers reason. Legacy and coal-specific displays remain unchanged. Actual income still posts on the next normal 1-second engine update. No simulation/RNG/state/production/cost changes.

Actual Normal seed1337: first village secured 62.1s, continued reading until92.1s, zero well/mine while pending. Mine assignment 112.4s and well124.8s: old headline misleadingly shows +15/+38, actual income zero. Candidate shows 0 on site, 1 en route, 0 metal/oil and no link until connected. Mine arrives117.7s, well127.3s, actual milestone128.1s. Map2 seed2027 actual orders: initial +38 oil; move worker away, rate0 after2s; return en route0, arrive and output38 at5.6s; simulated link loss (remove existing belt, delay auto reconnect) actual rate0 at7.6s, restore same belt actual38 at9.6s. Focused test additionally offline and assimilating conditions, sandbox/enemy ignored. No gameplay tuning.

## Complete baseline vs candidate actual replay (Normal/Hard × seeds1337/2027)
All 16 cases per build complete; all printed simulation result records are identical before/after (including resource stocks, army count, timings, village HP, production and helicopter cap).
- Map1 automated mode3: 126.1s / 187.1s / 156.1s / 166.1s, 4/4.
- Map1 manual: 148.1s / 148.1s / 165.1s / 124.1s, 4/4.
- Map2 automated mode3: 228s / 241s / 260s / 254s, all Sindh victory, 4/4, zero auto cities, max helicopter count 2–3.
- Map2 manual economy: 244s / 230s / 288s / 281s, all Sindh victory, 4/4.
Replays used the previous isolated Cycle4 actual_playtest.cjs plus Cycle2 Map1 manual harness. All runs invoked real send/order/tick without forcing deaths; scenario flags were not modified. Focused status test synthetic outage/assimilation/link-loss conditions only; actual gameplay pledge and worker departure/return used live orders.
