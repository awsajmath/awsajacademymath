# Restart prompt: L6 + L5 type passes (Awsaj Academy K-5 math)

Paste everything below the line into a new Claude Code session.

---

You are continuing L6 and L5 on the Awsaj Academy K-5 math site (GitHub awsajmath/awsajacademymath). The last session stopped on 14 Dec 2026 after 3 of the 75 types were done, to save usage. Nothing is lost: all work is pushed.

## Where things are
- L6: draft PR 87, branch `claude/project-thread-5j7oc5`. Last work commit f3fff4ed45 (fraction-of-shape).
- L5: draft PR 88, branch `claude/project-thread-ut1dxd`. Last work commit 9373842417 (fraction-of-shape).
- Both branch heads also hold this file as `handoff/L6-L5/RESTART_PROMPT.md`. A copy is in the project files at wrm-l6-l5/RESTART_PROMPT.md.
- See also draft PR 69, and PR 97 (branch `claude/project-thread-cv974n`, handoff/transfer-14dec/INVENTORY.md).
- Main was at 5826cecf4f and is merged into both branches. PR 96 is on main.

## Read first
1. This file.
2. `lessons/_kit/handoff/l6/STATUS.md` (L6 branch): types done, design check notes, what each template does.
3. `handoff/L5/STATUS.md` and `handoff/L5/NEXT.md` (L5 branch): types done, card faults found, next steps.
4. `handoff/STYLE_GUIDE.md`, `lessons/_kit/handoff/l6/HANDOFF.md`, `handoff/L5/DECISIONS.md`, and INVENTORY.md on PR 97.
5. `lessons/_kit/handoff/l6/types/CATALOG.md` (78 types with problem counts) and `lessons/_kit/handoff/l6/scripts/tools/README.md` (the tools).

## Do first
1. Fetch, then merge the latest main into both branches. Stop and report if a merge conflicts in a way you can't settle safely.
2. Run `python3 lessons/_kit/publish.py --check`. If lesson data changed, run `--write` and commit lessons/bundles/.
3. Install the tools: `cd lessons/_kit/handoff/l6/scripts/tools && npm install`.
4. Run the tests you can. The browser tests (cpa_test and the others) need Chromium; the last environment couldn't run them, so Tim runs `npm test` locally.
5. Post a short plan.

## DECIDED (do not reopen)
- Steps stages: Make it > See it > Write it > Know it. Know it is the 4th, gold, last step; L5 writes it, L6 shows it.
- The L6 template look is make-10-to-add.
- L5 Q1: one verdict per item, then one So line. Q2: times facts by number line skip count, with split array only where it was taught. Q3: division follows the story's words.
- Big blue circled problem numbers.
- Keep it student-friendly for ELL/SPED and mathematically correct.

## RULES
- For any question to Tim or Ana, show before/after mockups side by side, ask one question at a time, and give options with a recommendation.
- Never push to or merge into main without Tim's yes.
- US spelling, no em dashes. Say "exchange", not swap/regroup/trade.
- Never commit lessons/index.json. Never touch lessons/tests/strand-measurement. Never merge steps-guide-guard.
- PR 96 is on main, so run `python3 lessons/_kit/publish.py --write` after changing lesson data and commit lessons/bundles/.
- Keep a STATUS.md for each job (L6 and L5 above).
- Push each type as soon as it is checked. In every report give both branch head commits and say whether anything is unpushed.
- Tim asked for an update about every 10 minutes while working.

## Done (one pass per type, L6 + L5 text together)
| type | L6 | L5 |
|---|---|---|
| make-10-to-add, number-bonds, times-table-array | earlier jobs | earlier jobs |
| count-sequence | 9c916d6ddd, 278 typed in the last full dump | fdfc324989, 409 entries |
| shapes-2d | ff8de40017, 350 typed in the last full dump | 05a67dd3cb, 531 entries |
| fraction-of-shape | f3fff4ed45, 275 typed in 60 lessons | 9373842417, 556 entries |

Also fixed, on Tim's yes: the k-count-from-20-to-50 I Do 2 key ("Before 30" is 29), commit 675048d7f6. The PDF was not rebuilt.

## Method for one type (about 40-50 minutes each)
L6 (the player template):
1. Add a template to `lessons/player/cpa_types.js`: `T.push({id, match(t, ctx)})`, placed before "/* ---- API */". Match on the problem's own text first, then the card picture (ctx.el) and the guide lines (ctx.card). Leave out problems that belong to other CATALOG types. Note: window.LESSON.id looks like "G2_Fractions_on_a_number_line", so normalize it before testing lesson names (see the fraction-of-shape block).
2. Run `dump.js` on all K-G5 lessons. Check the new count and that no other type lost problems (last counts: times-table-array 1509, shapes-2d 350, count-sequence 278, fraction-of-shape 275, number-bonds 121, make-10-to-add 45).
3. Run `dump.js --pics` on the type's lessons, then `render.js` for about 20 mockups into /mnt/project-files/wrm-l6-l5/mockups/<type>/.
4. Design check: a reviewer (Fable) looks at the mockups and wording for math, ELL/SPED wording, and answers given away. Fix, rerender, and note the fixes in L6 STATUS.md.
5. Write `lessons/_kit/handoff/l6/types/<type>.md` (the problem list) and the STATUS row. Commit and push.

L5 (Write it text in `lessons/steps-write/<slug>.json`):
1. Problem list: the L6 template's problems, plus the non-quick problems of the type's core lessons.
2. Batches of about 70 to Opus drafters, using a brief modeled on `handoff/L5/briefs/<type>-BRIEF.md` and handoff/L5/BRIEF-nb.md. Drafters write files only, never post messages.
3. Run `handoff/L5/check_write.py`, `scripts/tools/cw.py` and `scripts/tools/chain.py`. Then Fable QC (brief like `handoff/L5/briefs/<type>-QC.md`). Apply the fixes.
4. Merge into lessons/steps-write without key clashes. Keep any card or key fault as a "note" on the entry and list it in L5 STATUS "Found along the way".
5. Run `node lessons/tests/steps_write_test.js` and publish.py --check. Update L5 STATUS.md, commit and push.

## Card faults found (not fixed; for the card sweep)
- About 40 Exit tickets have empty answer keys in the lesson data (drafts use the Exit slide answers).
- Some garbled G1 keys and a G2 "3 up" key. See L5 STATUS "Found along the way" and handoff/L5/CARD-NOTES.txt for the full list.

## Next
1. add-sub-one-place, then rounding, time-durations, fraction-of-set, count-money.
2. Then the rest of CATALOG in its order, skipping the done types: quick-fact, powers-of-10, number-line-position, count-objects, factors-multiples-primes, convert-units, compare-measures, tens-ones, fraction-decimal-percent, compare-multi-digit, place-value-3-4-digit, divide-by-1-digit, perimeter, area-rectangles, decimal-place-value, tell-time, money-calculation, coordinates, add-sub-fractions, read-scales, bar-model-word-problem, missing-angles, measure-length, shapes-3d, pictogram-tally, identify-angles, compare-small, equal-groups, add-sub-2-digit-no-exchange, measure-calculation, equivalent-fractions, column-subtract, add-2-digit-exchange, multiply-by-1-digit, subtract-2-digit-exchange, position-direction, compare-fractions, add-sub-mixed, ratio-proportion, column-add, place-value-large, doubles-halves, teen-numbers, add-sub-decimals, share-group-divide, equation-balance, mixed-improper, expressions-order-ops, add-within-20, shape-patterns, fraction-number-line, function-machine-rule, negative-numbers, fraction-times-whole, volume, multiply-by-2-digit, subtract-within-20, mult-div-decimals, symmetry, tables-data, bar-chart, line-graph, times-as-many, divide-fractions, roman-numerals, pie-chart, measure-angles.
3. After that, build the D M S B strip (Divide, Multiply, Subtract, Bring down) above written division for G4-G5. Not on area model division.

Start by merging main, running the checks, and posting a short plan.
