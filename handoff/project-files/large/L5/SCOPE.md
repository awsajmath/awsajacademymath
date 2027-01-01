# L5 scope: the full Steps pass, what is really left (12 Dec 2026)

Report and mockups only. Nothing on the site was changed. No commits, no pushes.

Read from: origin/main d49ccf320c; PR 31 branch `claude/project-thread-j52j5e` at 3f7a6c1050 (new Steps look, number line strict check, hidden-Steps split, plus the picture thread's bars from PR 64); handoff/PLAN.md (L5, L6, M10, M11, D0); handoff/NEXT_SESSION.md job 4; handoff/steps-audit/; duet-reports steps-style/COVERAGE.md; /mnt/project-files/steps/ (HIDDEN_STEPS_TO_FIX.md, look2); guide-lines/pictures/PICTURE_PLAN.md and scores; large/L6/ (SCOPE.md, G45_SCOPE.md, types/CATALOG.md, batch samples).

## The short answer

- **Almost every problem that the engine can see now has Steps.** On PR 31, 18,271 of the 18,273 tagged problems on K-5 slides open Steps. Hidden Steps went from 73 to **2** (both engine cases). The 71 "guide" cases in HIDDEN_STEPS_TO_FIX.md are fixed on the branch.
- **But 1,236 problems on slides are not tagged at all**, so they have no Steps (and no Regenerate or Practice) button. They sit in 227 lessons (K 96, G1 127, G2 224, G3 199, G4 335, G5 255). This is the real "no Steps" number.
- **The biggest open job is the Write it text, not the engine.** On PR 31 about 1 run in 5 (about 3,400) still ends in a last line the "So ..." builder cannot handle, about half of all runs have a generic Why ("Point to the part of the picture that shows it"), and some So lines are wrong ("So I drew 20 more counters" when the answer is 5).
- **The pictures are owned by two other threads.** The Steps thread (PR 31) owns number lines, column methods and objects; the picture thread owns bars, part-whole, arrays, shapes, clocks, rulers, place value and fractions. About 1 run in 3 still has no picture of its own (words, chips, equation or choice), but that is their work, not L5's.
- **L6 now covers K-5** (78 types) and adds Make it and See it in front of the Write it steps. L6 keeps Write it "word for word". So L5 = the Write it steps, the last line, the goal and Why, the untagged problems, and four Write it models (times facts, division facts, written division with DMSB, and the Write it lines of word problems).
- **M10 (3D shapes) is done on main** (shape Steps from the shared tools3d.js solids, commits 7dc9f5a6fc and decc6f0bbb), though PLAN.md still shows it open. **M11 (Steps layout) is mostly done**: steps sit beside the picture (`layoutSide`), and PR 31 gives the owner's clean look. Not found in probsteps.js on main or PR 31: the A- and A+ step text buttons.

## 1. Fresh counts

### How I counted
- `scan.js` (copy in `tools/`) loads each lesson headless in Playwright Chromium at 1366 x 768, waits for `AwsajSteps.ready`, then reads the engine's own lists: `list()`, `hidden()`, `words()`, `picBad()`, `bars()` (PR 31 works every problem out in the background; the scan waits for `AwsajSteps.pruned`).
- Pass 1, all 825 K-5 lessons, both trees: which problems have Steps, are hidden, or run in words only.
- `dataq.js` lists the `[data-q]` problems really on the slides. A guide problem with no `data-q` on any slide is "untagged".
- Pass 2, a sample (every 4th lesson on PR 31, 207 lessons, 4,594 runs; every 6th on main, 138 lessons, 3,120 runs): each problem opened with `AwsajSteps.open(q)`, `state()` read (source, picture kind, goal, steps, Why). `analyze.py` then checks the last line, goal, Why, sums, picture kind against the card's, and the model per problem kind (prompt patterns). Sample counts are scaled up (x4 PR 31, x6 main) and rounded: read them as plus or minus 15%.
- Raw output: `tools/counts-pr31.txt` and `tools/counts-main.txt`.

### All lessons (exact)
| Grade | Tagged problems on slides | Untagged (no button) | Hidden, PR 31 | Steps in words only, card picture kept (PR 31) |
|---|---|---|---|---|
| K | 2,677 | 96 | 0 | 609 |
| G1 | 2,886 | 127 | 0 | 927 |
| G2 | 3,286 | 224 | 1 | 895 |
| G3 | 3,217 | 199 | 0 | 721 |
| G4 | 3,250 | 335 | 1 | 945 |
| G5 | 2,957 | 255 | 0 | 781 |
| **All** | **18,273** | **1,236** | **2** | **4,878** |

Main has no hidden list (it shows Steps from another problem's numbers instead; PR 31 stops that). The picture safety fallback on PR 31 (a picture that showed a number not on the card) catches 123 problems, most in G4 and G5.

### Sample, scaled up (PR 31 first, main in brackets)
| Check | K | G1 | G2 | G3 | G4 | G5 | All (est.) |
|---|---|---|---|---|---|---|---|
| Last line the "So" builder cannot handle | 25% | 21% | 15% | 12% | 22% | 18% | **3,400 (3,500)** |
| of which: last step's words give no answer (the answer is put beside it) | | | | | | | 2,850 (3,000) |
| of which: ends on an instruction ("Circle B.", "Write the number.") | | | | | | | 400 (200) |
| of which: So line word order or a choice letter ("So 102 does each student pay", "So b) 7 groups ...") | | | | | | | 130 (170) |
| of which: one "So it is true" for several True/False items | | | | | | | 0 (35) |
| of which: remainder broken ("212 r, 2") | | | | | | | 0 (105) |
| Generic Why ("the part of the picture that shows it", "the step that found the answer") | 76% | 51% | 39% | 40% | 46% | 49% | **9,000 (6,400)** |
| Generic goal ("We find the answer.", "We find the missing number.") | 7% | 6% | 12% | 12% | 13% | 13% | **2,000 (2,400)** |
| No picture of its own (words, chips, equation, choice) | 27% | 35% | 35% | 28% | 41% | 39% | **6,250 (2,300)** |
| Steps draw another kind of picture than the card (column or plane on a number line card, and so on) | | | | | | | **about 320 (560)** |
| Worked example only (another problem's numbers) | | | | | | | **370 (350)** |
| Answer-key steps ("Box 1.", "The answer.") | | | | | | | 12 (175) |
| Wrong So line, wrong answer named | found by hand, not counted | | | | | | e.g. "So I drew 20 more counters" (answer 5), "So 12 ÷ 2 = 6, 12 ÷ 2 = 6, 12 ÷ 2 = 6" |

Note on "no picture": PR 31 counts more because its strict check now refuses a wrong drawing and keeps the card's own picture with the steps in words. Main draws something, often the wrong thing.

### Missing models (sample, scaled up, PR 31)
| Problem kind (found by prompt pattern) | Est. problems | What the Steps draw today |
|---|---|---|
| Times table facts 0 to 12 ("7 × 8 =") | 860 | equal groups 67%, card picture 15%, words 12%, number line 4%. Groups past 6 wrap and lose their ring (Q2 mockup). |
| Division facts ("24 ÷ 4") | 520 | groups 48%, card picture 31%, words 13%, bar 7%. Grouping and sharing are not told apart. |
| Share or group stories ("shared equally", "groups of") | 450 | the card's own picture 63% (all the counters already on the plates, nothing is dealt), words 12%. |
| Written division (3 to 5 digits ÷ 1 or 2 digits) | 90 by the narrow pattern; L6 counts 331 short division plus the G5 long division lessons | words, equation or the card's worked layout (the whole answer shows at step 1). DMSB letters with no word or sign. |
| Fraction or percent of an amount | 130 by pattern; L6 counts 468 | bar 56%, words 31%. |
| Word problems (add, subtract, multi-step) | 810 | words 47%, card picture 16%, column 12%, groups 11%; the new bar model (PR 64) on 3%. |

## 2. Who covers what, and what is left only for L5

| Work | Owner | State |
|---|---|---|
| Steps engine, look (the owner's clean look, look2), number lines, column methods, objects, strict check, hidden split, picture safety | Steps thread, PR 31 (draft) | Built on the branch; 2 hidden left; not merged |
| Bars, part-whole, arrays, shapes, clocks, rulers, place value, fractions: drawn from the lesson's Visual line, each step changes the picture, color rule | Picture thread (PICTURE_PLAN.md) | Bars started (PR 64, merged into PR 31); 26 of 105 sampled pass; plan steps 0 to 5 |
| Make it and See it in front of Write it, the Concrete switch, 78 problem types K-5 | L6 | Scoped, samples built; Write it kept word for word |
| 3D and 2D shape counting Steps | M10 | Done on main |
| Steps beside the picture, no scrolling | M11 | Done except A- and A+ (and check the question badge) |
| Missing-number inverse, money columns, rounding | M12, M16, M14 | M14 merged; M16 on PR 31; M12 open (its own job) |

**Left only for L5 (nobody else owns it):**
1. **Tag the 1,236 untagged problems** (227 lessons) so they get a `data-q` and Steps, Regenerate and Practice. Then write their How to do it where it is missing.
2. **Write it text on every run:** the last line answers in words in the last step (no chip put beside), one verdict per item on multi-answer problems, no instruction-only last step, no wrong or garbled So line, no answer-key steps. Most of it is the guide's How to do it list (4,379 of 4,594 runs come from the guide), so it is a content pass plus a few So-builder fixes.
3. **Goal and Why** in the problem's own words: about 2,000 goals and 9,000 Why lines. One Why template per L6 type, filled with the problem's numbers, then checked by hand.
4. **Write it models:** times facts by skip counting (Q2), division facts by sharing or grouping (Q3), written division with short division and DMSB (Q4), and the Read, Circle, Draw, Write, Solve lines for word problems (the bar picture itself is the picture thread's).
5. **Worked-example-only runs (about 370):** give them their own steps.
6. **QC to the standard** (10 checks and 5 criteria; big types 40 of 40, small 20 of 20) on the Write it lines, then the checks go into `probsteps_test.js`.

**Recommended split, so nothing is done twice:**
- L5 does not draw. When a Write it model needs a new picture (skip-count line, DMSB strip, short division frame), L5 writes the steps and the picture spec, and the owner draws it: number lines and written methods go to the Steps thread, groups and plates for sharing go to the picture thread.
- L5 works **one L6 type at a time, in the same pass as L6** (Q5). L6 lifts Make it and See it from the card; L5 rewrites Write it, the goal and the Why for the same problems; one person checks the whole run once.
- L5 starts **after PR 31 merges**. Counting on main now would fix things PR 31 already fixed (the false "So it is true", broken remainders, answer-key steps).
- The 1,236 untagged problems are a separate small job that can start now (renderer and lesson data, no Steps engine work).

## 3. Plan, in order (G1 to G3 first)

| # | Job | Problems (G1-G3 / all) | Rough size |
|---|---|---|---|
| 0 | Wait for PR 31 to merge; re-run `scan.js` and `analyze.py` on main as the baseline | | 0.5 day |
| 1 | Tag the untagged problems G1-G3, then K, G4, G5; How to do it where missing | 550 / 1,236 | 2 to 3 days |
| 2 | So builder fixes in probsteps.js: one verdict per item (Q1), choice letters, word order, a last step that names the answer in words | engine | 1 day |
| 3 | Write it pass by L6 type, G1-G3, biggest types first (quick facts, times tables, count sequences, add and subtract, shapes), with L6 Make it and See it on the same problems | about 9,400 runs, of which about 1,500 last lines, 4,200 Why, 1,000 goals | 6 to 8 days |
| 4 | New Write it models G1-G3: times facts (Q2), division facts and share or group stories (Q3); picture specs handed to their owners | about 1,250 | 3 days |
| 5 | Worked-example-only runs G1-G3, then all | 60 / 370 | 1 day |
| 6 | QC per type to the standard (two fresh rounds), checks into the tests | | 2 days for G1-G3 |
| 7 | K, then G4 and G5, same order; adds written division with DMSB (Q4) and fraction of an amount Write it | about 8,900 runs | 6 to 8 days |

Total: about 22 to 27 working days, half of it G1-G3. Jobs 3 and 7 shrink if L6 runs in parallel and checks the same runs.

## 4. Questions for the owner

Each has a before/after picture: TODAY is the real Steps view on the site (main), AFTER is the owner's clean look from look2.

**Q1. How does the last line work when a problem has more than one answer?** (True/False lists, several boxes, choices)
- A. One check and one verdict per item, then one So line that lists each answer next to its sentence ("So: 24 ÷ 4 = 6 True, 18 ÷ 4 = 4 False, 48 ÷ 4 = 12 True"). The picture rings each answer.
- B. Keep PR 31's short form: one last step "True. False. True." with the items not worked out.
- C. Split such problems into part tabs, one short run per item.
- **Recommend A.** Today main says "So it is true" for all three, though 18 ÷ 4 = 4 is false; B is right but teaches nothing; C adds clicks for 3 small items.
- Mockup: `mockups/q1-last-line-several-answers.webp`

**Q2. Which model for times table facts 0 to 12?**
- A. Skip count on a number line: one numbered jump per group, the multiples written under the line.
- B. The array split into two facts we know (5 × 8 + 2 × 8).
- C. Keep equal groups (today), but only up to 5 groups.
- **Recommend A for Warm-up and Check facts, and B only in lessons that teach the split.** Groups past 6 wrap and lose their ring today (7 × 8 shows the 7th group loose under the row). Note: L6's quick-fact See it should use the same choice.
- Mockup: `mockups/q2-times-table-facts.webp`

**Q3. Division facts and stories: sharing or grouping?**
- A. Follow the story's words: "shared equally into n" deals one at a time onto n plates; "n in each" or "fit in" rings groups of n; a bare fact counts up in n on a number line ("how many 4s make 20?").
- B. Always jump back on a number line.
- C. Always a bar model split into equal parts.
- **Recommend A.** It matches how the lessons teach (G2 Sharing and grouping) and the house model list. Today the 20 muffins problem shows one jump back and nothing counts the boxes.
- Mockup: `mockups/q3-division-facts-share-or-group.webp`

**Q4. Written division: how do the Steps show D M S B?**
- A. A D M S B strip (letter, word, sign: Divide ÷, Multiply ×, Subtract −, Bring down ↓) above the written method; one move per step; the method is written as the steps go. Short division (G4) uses the same frame without B, with the exchange shown as a small red digit.
- B. Letters inside the step text only ("D: 58 ÷ 19 = 3"), as the lessons say today, with no strip.
- C. Place value counters shared into groups for every division, no written method in Steps.
- **Recommend A.** Today the card's whole worked answer (31, the 0) shows from step 1, the 1 of 19 is ringed instead of the 1 left over, and the run stops before the last Multiply and Subtract.
- Mockup: `mockups/q4-long-division-dmsb.webp`

**Q5. K to G3: does L5 rewrite Write it in the same pass as L6 adds Make it and See it?**
- A. One pass per L6 type: L6 adds Make it and See it, L5 rewrites the Write it lines, goal and Why for the same problems, one check of the whole run.
- B. L5 first (Write it only, now), L6 later in front of it.
- C. L6 first, L5 later (D0 order: L6 is step 4, L5 step 7; each problem touched twice).
- **Recommend A.** Each problem is opened and checked once, and the Write it lines can lean on what Make it and See it just showed. Today the G2 cakes problem shows all 12 cakes already on the plates while the step says "deal round and round", with no answer line.
- Mockup: `mockups/q5-k3-one-pass-with-L6.webp`

## Files
- `mockups/q1-*.png` to `q5-*.png`: before/after pairs (TODAY captured at 1366 x 768 from main; AFTER drawn with L6's base.js clean look).
- `tools/scan.js`, `tools/dataq.js`, `tools/analyze.py`: the counts. Run: serve the repo (`python3 -m http.server PORT`), then `node scan.js ROOT PORT out.jsonl 4` (add `NOOPEN=1` for the fast all-lessons pass, `SAMPLE=4` for every 4th lesson), `node dataq.js`, `python3 analyze.py cheap.jsonl open.jsonl dataq.json`.
- `tools/samples.js`, `tools/render.js`, `tools/today.js`: the mockups.
- `tools/counts-pr31.txt`, `tools/counts-main.txt`: raw counts with examples.
