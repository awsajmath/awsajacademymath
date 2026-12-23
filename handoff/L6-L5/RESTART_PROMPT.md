# Restart prompt: L6 + L5 type passes (Awsaj Academy K-5 math)

Paste everything below the line into a new Claude Code session. Updated 19 Dec 2026 05:45 UTC by the Duet session, which has stopped. Tim moved all further work (testing, merging, new types, the D M S B strip) to his other Claude Code session.

---

You are continuing L6 and L5 on the Awsaj Academy K-5 math site (GitHub awsajmath/awsajacademymath, owner Tim; ELL and SPED students). Nothing is lost: all work is pushed and merged.

## Where things are (19 Dec 2026 05:45 UTC)
- Everything done so far is ON MAIN, including the times-table-array Write it (branch claude/l5-times-table-array) and the last Duet test commit 9e86265760 (PR 199: tell-time + the last 127 rounding Write it). The HOLD set in cpa_types.js is now empty.
- Main head 4c7732e543. Both work branches were fast-forwarded to it, so they equal main plus this handoff commit:
  - L6: branch `claude/project-thread-5j7oc5` (owns lessons/player/cpa_types.js, cpa.js, lessons/_kit/handoff/l6/**).
  - L5: branch `claude/project-thread-ut1dxd` (owns lessons/player/probsteps.js, lessons/steps-write/**, handoff/L5/**).
- A copy of this file is in the project files at wrm-l6-l5/RESTART_PROMPT.md.

## Read first
1. This file and `handoff/L6-L5/TEAM_RULES.md` (the rules every worker agent got; the old /tmp copy is gone).
2. `lessons/_kit/handoff/l6/STATUS.md` and `lessons/_kit/handoff/l6/types/<type>.md` (one per built type).
3. `handoff/L5/STATUS.md` (newest sections at the end) and `handoff/L5/NEXT.md`.
4. `handoff/STYLE_GUIDE.md`, `lessons/_kit/handoff/l6/HANDOFF.md`, `handoff/L5/DECISIONS.md`, `handoff/L6-L5/DUET_PROMPT.md` (Tim's full brief of 18 Dec).
5. `lessons/_kit/handoff/l6/types/CATALOG.md` (types, counts, next in order) and `lessons/_kit/handoff/l6/scripts/tools/README.md` (dump.js, render.js, chain.py).

## Types done (L6 template + L5 Write it, all live)
make-10-to-add, number-bonds, times-table-array, count-sequence, shapes-2d, fraction-of-shape, add-sub-one-place, rounding, time-durations, fraction-of-set, count-money, quick-fact, powers-of-10, number-line-position, count-objects, factors-multiples-primes, convert-units, compare-measures, tens-ones, fraction-decimal-percent, compare-multi-digit, place-value-3-4-digit, divide-by-1-digit, perimeter, area-rectangles, decimal-place-value, tell-time. Typed before times-table-array came back: 5,982 of 19,798; every typed problem has a Write it entry (checked 19 Dec by full dump).

## Next, in CATALOG order (approximate counts)
money-calculation (277), coordinates (276), add-sub-fractions (274), read-scales (266), bar-model-word-problem (261), missing-angles (234), measure-length (225), shapes-3d (224), pictogram-tally (223), identify-angles (214), compare-small (213), equal-groups (207), add-sub-2-digit-no-exchange (195), then the rest of CATALOG.md. After all types: the D M S B strip (Divide, Multiply, Subtract, Bring down) above G4-G5 written division, not on area model division.

## Pipeline per type (about 30-40 USD each with agent teams)
1. L6 builder (Opus, medium): new `T.push` block in cpa_types.js before "/* ---- API */"; claim only clean fits; never claim another type's problems. Dump every grade with dump.js (one grade at a time, `--max-old-space-size=7000`) and diff all 19,798 against a fresh "before" dump: only untyped problems may change. Render ~20 mockups to /mnt/project-files/wrm-l6-l5/mockups/<type>/. Write types/<type>.md and the STATUS row.
2. Fable design check (read-only report).
3. L6 fixes, re-dump, re-diff.
4. Merge L6 into L5. L5 writer (Opus): Write it ({goal, steps, why, say, answer}; 1-space JSON indent, UTF-8, no ASCII escapes) for every claimed problem, following the L6 steps and the card. Check with chain.py (4 known false positives in g1-fact-families-addition-and-subtraction-bonds-within-20), JSON parse, publish.py --check.
5. Fable spot-check, then fixes. Push each type as soon as it is checked.
6. Go-live: Tim runs the browser tests (below), then merge on his yes.

## Browser tests (Tim runs them; Chromium could not be downloaded in the Duet container)
```
git fetch origin
git checkout <test commit>
node handoff/L6-L5/run_browser_tests.js
```
Expected: cpa 32, fractions 9, guidefit 140, steps_write clean. Known fails: probsteps 3, probsteps2 2, probsteps3 1. rounding_steps changed on 19 Dec: the rhyme is gone, so the test now checks the plain rule card ("5 or more: round up." / "4 or less: it stays.") and that no rhyme shows; the 5 lesson problems that used the old engine are now WRITE cases. The old 10 known fails were in the 2,755 mountain case, the G3 paper and the G4 assessment key; any WRITE case failure is new.

## Merging to main (only on Tim's yes)
Merge the L5 branch (it holds L6) into main by PR or by merging the exact tested commit. Run `python3 lessons/_kit/publish.py --check`; if it says bundles are out of date, run `--write` and commit lessons/bundles/. Confirm the deploy (Cloudflare + Pages). Main moves fast (other sessions rename story characters and regenerate lessons): merge main into both branches before each job, and after each merge check that no Write it entry uses a story name that is no longer on its card.

## DECIDED (do not reopen)
- Stages: Make it > See it > Write it > Know it (Know it gold, last). L6 look = make-10-to-add.
- L5 Q1: one verdict per item, then one So line. Q2: times facts by number line skip count; split array only where taught. Q3: division follows the story's words.
- K-3 always get Make it. G4-G5 use place value counters at any size, and always get Make it for graphs, equations, conversions and angles. Quick facts get See it + Write it only, and start at the bigger number.
- Static only. Percents follow the cards. Rounding uses a paper strip folded at halfway. NO RHYME (Tim, 19 Dec: "No rhyming we decided"; removed from the rounding engine too).
- count-money includes conversions; powers-of-10 includes missing numbers; G5 exponents are untyped. number-line-position uses full mode in K-G3. Keep the two-scale picture in compare-measures mass.
- Short division is called "short division", never "bus stop".

## RULES (Tim's, verbatim where quoted)
- "Never push to or merge into main without Tim's yes." Work on the two branches from the latest main.
- Any question to Tim (or Ana): before/after mockups side by side in the site's style (handoff/STYLE_GUIDE.md), one question at a time, options with a recommendation.
- Student-friendly and uncluttered: large visuals, short plain words, one idea per step, mathematically correct. Big blue circled problem numbers.
- US spelling, no em dashes. Say "exchange", never swap, regroup, trade, borrow or carry.
- Class echo: plain, max 7 words a chunk, no rhymes or jingles.
- Currency is Qatari riyals: "riyals" in story text, "QR" only beside prices. Dirhams (dh) are hundredths. Grade placement follows CCSS.
- No student or class data on the site. No pig-related words. Never guess a pronoun from a name.
- Never give the answer before the last step. Only the last step starts with "So".
- Do not touch: tk.js, tk.css, aplus.js, tips, assessments, pacing, short.js, Class Progress, Number Fluency/Fast facts, lessons/tests/strand-measurement, and the steps-guide-guard branch (never merge it). Never commit lessons/index.json, node_modules, package-lock.json or QA screenshots.
- Push each type as soon as it is checked. In every report give both branch head commits and say whether anything is unpushed. Keep both STATUS.md files current.
- Budget: Tim gave 500 USD for this phase; the Duet session stopped at about 435 by its estimate (Tim's last real figure 386 at 18 Dec 20:35 UTC). Ask Tim for the budget before starting.

## Open questions for Tim (one at a time, with mockups and a pick)
1. (Settled: rounding rhyme goes.)
2. Calendar/timetable problems and 2-step fraction stories: their own pass, or bar-model-word-problem?
3. g4-round-to-check-answers wedo-1: card shows 30,000 + 7,000 but the entry rounds to 31,000 + 7,000. Change the card?
4. Missing-number wording: "Use the inverse: 140 ÷ 10" or "Undo × 10 with ÷ 10"?
5. About 115 untyped core number-line problems: leave them, or add a later kind?
- Possible extra: "hot dogs" in g5-common-multiples youdo-7.

## Card faults to tell Tim (lesson data, not fixed)
- Broken comma-chip cards: g3-divide-a-2-digit-number-by-10 warm-2, g3-order-numbers-to-10000 pre-0, g4-round-within-1000000 warm-2.
- "832 has _ tens" keys the digit 3 (g2-hundreds-tens-and-ones youdo-4, youdo-5). UK "and" in g3-represent-numbers-to-10000 wedo-0. "1 thousands" in g4-numbers-to-10000 youdo-2.
- g5-consolidation-of-arithmetic warm-2 teaching point is about 0.45 and 45%. g3-perimeter-of-rectilinear-shapes exit-0 labels overlap. g4-perimeter-of-polygons wedo-3 not to scale. g4-perimeter-of-rectilinear-shapes youdo-4 and youdo-2 teaching points disagree with the picture.
- tell-time: keys "20" for clocks at 2:20 and 8:20 (g1-tell-time-to-the-hour pre-0, g2-tell-the-time-to-the-minute warm-1); 3 keys say "just past" at more than 10 minutes (g1-quarter-past-and-quarter-to wedo-2, g1-tell-time-past-the-hour wedo-2, g2-tell-the-time-to-the-minute youdo-5); some card texts carry the answer (g2-solve-problems-with-time warm-2, pre-1; g2-units-of-time warm-1; g1-doubling-and-halving warm-3); the g2 roman clock uses other hand colors.
- About 40+ Exit tickets have empty answer keys (Write it entries carry a note).

## Small items left on the branches' types
- tell-time: a "pick the clock" kind (10 problems, listed in types/tell-time.md) was not built.
- area-rectangles notes for L6 in handoff/L5/STATUS.md (g5-shapes-same-area youdo-0/1 grid vs sides; g5-calculate-angles warm-2 order).
- decimal-place-value: a few "Possible" problems left (types/decimal-place-value.md).

Start by merging main, asking Tim for the budget, and posting a short plan.
