# M1: answer keys re-printed (11 Dec 2026), branch m1-keys

- `assessment_space.py --pdf` on 632 keys (every key under lessons/tests except strand-measurement, which is never touched, and diagnostic/place-value/cover-key, which has no page layout the script reads).
- Code change: `match_student` now also says when the key is on its student page's plan; then `space()` does not share room between blocks, so the key's blocks keep the student heights (before, the shared room put 208 keys off plan again after the title fix).
- key_plan_scan: taller title 303 -> 0, blocks off plan 172 -> 0 (the 2 left are strand-measurement), " · ANSWER KEY" title 640 -> 0 (2 strand-measurement).
- Page counts unchanged on every key; S10 top-right "Page n of N" kept.
- Margin: g4-decimals-tenths-and-hundredths post keys (3) were already over on main (an empty spacer, 53 px, now 70 px; nothing visible crosses). g4-fractions-b standard-pre-key page 3 is 9 px over (fraction "3" at the bottom of item 7; looks fine in print).
- Tests: pagenum 272/0, papers_land 8156/0, paper_player 189/0. Full test list still to run on the merge.
