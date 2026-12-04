# D15 prerequisite review: Tim's answers (29 Nov)

Branch `prereq-review`, 3 commits on top of `rel2` (bundle: results/d15.bundle). Review details: lessons/_kit/handoff/PREREQ_REVIEW_D15.md.

## 1. The 15 skipped steps: done, full chain only

G4 and G5 percentages (11 steps) and G4/G5 Common factors and Common multiples (4) stay on the Intervention pathway in the full chain. None is a critical step or a connection (checked after the rebuild).

`build_prereq.py` now keeps them (new list `FULL_CHAIN_KEEP`): when the builder does not find them as published steps, it copies them from the previous prereq.json at their old place. A rerun of the builder now gives exactly the committed prereq.json.

Side effects of the rerun, all small: 4 links next to these steps now point at the neighbor step the builder can see (G4 Factors builds on G4 Multiples, G4 Prime numbers on G4 Factors, G5 Multiplication as scaling on G4 Thousandths as fractions, G5 Mental calculations and estimation also on G5 Divide by 10, 100 and 1,000). Some step titles take the lessons' US spelling. No connection changed: still 77.

## 2. Pacing-guide moves: approved, but NOT applied. Please make them in the pacing Sheet

I did not change the pacing. The calendar is the site's published pacing (the PACING data embedded in index.html, which the pacing Sheet feeds). Editing it here would change every teacher's calendar on the site, it would be overwritten by the next import from the Sheet, and it is outside this task (links only). These are the moves. Each one can be done, or undone, on its own:

| # | Step | Now | Move to | Undo |
|---|---|---|---|---|
| 1 | G4 Angles are additive: find an unknown angle in a decomposed angle | G4 Statistics unit (G4.MD.2), week 27 | G4 Shape unit (G4.G.1, weeks 21 to 23), just before Lengths and angles in shapes | Put it back in G4.MD.2, week 27 |
| 2 | G5 The first quadrant | week 29 | before G5 Line graphs (week 25), for example week 24 or 25 | Put it back in week 29 |

Until the Sheet changes, the pathway already links these the right way (Angles are additive feeds Lengths and angles in shapes; The first quadrant feeds Line graphs). On the current calendar those two links point forward in the year.

## Checks

No cycles; builder rerun reproduces prereq.json; pathway rebuilt; CRITICAL_CONNECTIONS.md regenerated (77 connections); lessons/index.json not committed.
