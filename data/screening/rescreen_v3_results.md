# T1.4b results: blind human screen of the remaining AI-included records

Computed by `scripts/rescreen_results.py --v3` (Claude Code, 2026-11-07) after all 306 author decisions were saved.

## Author decisions on the 306

include 205, maybe 71, exclude 30.

## AI false-inclusion rate (AI sent on, you exclude)

- On this sheet: **30/306 = 9.8%** (Wilson 95% CI 7.0%–13.7%). Not blind to the AI's route: every row was an AI include/maybe.
- Blind estimate from the 60 v2 decoys: 6/60. Both sets together: 36/366 = 9.8% (CI 7.2%–13.3%).
- Three-category agreement with the AI on the 306: po = 0.735, κ = 0.293. Route κ is undefined here, because the AI routed every row to full text.

## Where the 30 you excluded stand now

| full-text status | n |
|---|---|
| included | 2 |
| not retrieved (EC6) | 28 |

**R decides** what an exclusion at title/abstract means for a record that was already *included* at full text (see the list in `rescreen_v3_excluded.csv`). Under the protocol a title/abstract exclusion ends the record, but these were judged on the full paper.

## All 784 screened records now carry a human title/abstract decision

- v2 sheet 476 + v3 sheet 306 = 782; plus R0499 (decided in T1.3) and R0697 (duplicate, removed) = 784.
- You route **407** to full text (268 include, 139 maybe), plus R0499.
- The original AI screen sought 367. Applied in T1.8.
