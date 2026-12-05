# Regenerate and Practice, round 4: status (branch `regen-practice-4`)

Head: see `git log -1 origin/regen-practice-4` (the last commit is this file). origin/main is merged in.
Tim's answers used: SPED_ELL_DECISIONS.md "Answers (Tim, 5 Dec, evening)", Practice (strands) and Practice wording.

## 1. Strand problems follow the lesson problem's own size (commit 5d7061a4d)
- **How:** `coverage_strands.py` now has `params_for` / `tiers_for`, like `coverage.py`:
  - The wording's parameters: an op (+ or −, × or ÷), 1 / 10 / 100 more or less, greatest first, × or ÷ by 10 / 100 / 1,000, mixed numbers and same / related / any denominators, Yes / No (item 2), the check kind (item 3).
  - The lesson problem's **size key**: band of its biggest number (1 to 5, 6 to 10, 11 to 20, 21 to 99, then by digits) and its most decimal places.
  - `regen.js Regen.tierForSize` picks the tier whose problems have that size key (8 codes), only among tiers of the lesson's own kind (a wording parameter that is also a tier field), nearest the grade's usual tier among equals.
- `build_regen_matches.py` gives every strand match its tier. Same is near the lesson's numbers; Easier / Harder step one tier from there (the player already passes the tier).
- **Example** ("1 less than 17", G1 Check 7): before, Easier 1 more than 90, Same 10 more than 82, Harder 10 more than 96. Now Easier 1 less than 10, Same 1 less than 18, Harder 1 less than 70. Screenshots `strand-level-before.png`, `strand-level-after.png`.
- **New audit** `lessons/regen/audit_strands.py` ("Same is within the lesson's tier"): Same is in tier when the lesson problem fits Same's tier (some problem of that tier has the lesson's size key); "exact" when all 3 Same codes have that very key.

| Strand matches (2,202, 308 with no numbers in the text) | Before (grade only) | After |
|---|---|---|
| Same within the lesson's tier | 1,169 (exact size 589) | **1,718** (exact size 1,158) |
| Miss (another tier of the kind would fit) | 546 | **2** |
| Exception (no tier of the type is that size) | 171 | 174 |
| Easier / Harder one tier from Same | all | all |

- **The 2 misses:** G4 Multiples of 10, 100 and 1,000, "12 × 20" and "7 × 20": the lesson's numbers are under 21, so the size says "1-digit × tens", but the lesson's kind is "2-digit × tens" (17 × 70), which is the tier chosen. Left as is (the kind is the better match).
- **The 174 exceptions** are lesson problems no tier of their type makes at that size. Biggest groups: `addsub_tens` 27 (G1 fact families and bonds within 20 matched to tens-and-ones sums), `fractions_dec_addsub` 27 (thousandths partitions, "I know 34 + 15 = 49" whole numbers in the text), `fractions_addsub` 14 (3/10 + 4/100: hundredths), `fractions_dec_round` 10 (reasoning: "It rounds to 32. Write 2 numbers"), `fractions_dec_digit` 9, `fractions_dec_muldiv` 9, `fractions_equiv` 8, `fractions_dec_shaded` 8, `multdiv_compare` 7, `multdiv_fact` 6 (G2 "27 × 10"). They get the nearest size. Full list: `python3 lessons/regen/audit_strands.py --list 400`.
- **CPV match audit** (`audit.py`): 1,192 matched, **wrong type 0, range off 0** (picture differs 244, choose 132, two asks 177, object 48).

## 2. Regenerated check problems follow the lesson's wording (commit 6fdb9b49f)
- `check_*` types take `params.ask: 'yesno'`: "Noor says: 697 − 400 = 657. Is Noor right?" with A Yes, B No. Otherwise "True or False?" with A True, B False.
- `coverage_strands.params_for` sets it when the lesson asks "Is Tiny right?" and not "True or False": 41 of the 71 check matches.
- The solver accepts both forms and checks the question names the speaker; `regen_test` runs both. Screenshot `yes-no-check.png` (lesson slide, then Same).

## 3. "Circle True or False for each one" (commit fc2cc9b9b)
- New `checkall_addsub`, `checkall_multdiv`, `checkall_decimal`, `checkall_fraction` (in `types/check.js`).
  - 3 different sentences of one kind on one card, true and false both present.
  - `choices.style: 'rows'` in `regen.js`: each line has its own True and False. The answer is "1 True, 2 False, 3 True".
  - The key circles each line's answer in red and names the mistake in every false line ("2: False. 32 = took the smaller digit from the bigger one. 54 − 26 = 28.").
- `regenview.js` draws the lines as one table. On screen you tap one item per line; on paper students circle with a pencil. Practice pages and keys look the same.
- The check tiers also follow the lesson's kind: `k` is place, or an exchange with D digits, or a fraction × a whole number.
- **Coverage, 8 lesson problems:** only the problems whose sentences are all `a op b = c` of one kind. Of the 30 "for each one" problems in the strands (1 more in CPV), the other 23 are statements, not sums: 0.09 > 0.1, 3 tenths = 0.03, 1/3 of 33 = 11, 2/5 ÷ 4 = 2/20, 5.82 × 10² = 582, "If 1/5 is 4, the whole is 20", 10 × 3 + 2 × 3 = 36.
- Screenshots: `true-false-3-sentences.png` (lesson slide, then Same) and `true-false-3-sentences-practice-key.png` (practice page and its key).

## 4. Coverage: "Complete the part-whole model" (commit 34e308d57)
- New strand type `addsub_pwmodel` (K to G2). The whole is on top and the parts below. Each part to find is an answer box inside its circle (`meta.slots`).
  - Kinds: 16 is 10 and []; 48 is [] and [] (tens and ones); 46 is 30 and [] (another split); 365 is [] and []; 365 is 200 and [].
  - The solver checks each box sits inside its part circle.
- A family rule (`types/partwhole_rules.json`) matches **14 CPV lesson problems**.
  - `coverage.py` family rules can now also read the lesson's answer ("40 · 8").
  - `params.k` keeps the lesson's own kind (`Regen.tierFor` `kindParam`).
- Screenshot `part-whole-model.png` (G1 We Do 2 "48"; Easier 15, Same 96, Harder 36 = 20 + []).
- **Not done:**
  - "Write N in words": the answer is words, and the engine only has digit boxes and choices. It needs a word-writing line first.
  - Part-whole problems that ask for the whole, three parts (257 = 200 + 50 + 7), or the hundreds flex split ("150") are not matched yet.

## Coverage (lesson problems that match a generator)
| | Before (origin/main) | After |
|---|---|---|
| CPV | 1,178 / 2,836 | **1,192** |
| Addition and subtraction | 637 / 1,493 | **639** |
| Fractions, decimals, percentages | 1,175 / 2,274 | **1,178** |
| Multiplication and division | 478 / 1,357 | **481** |
| All four | 3,468 / 7,960 | **3,490** (+22) |
| Player: problems with buttons | 3,466 | **3,488** |

## Tests (origin/main merged, `python3 -m http.server 8811`)
All on this branch after merging origin/main:
- Player tests (`NODE_PATH=$(npm root -g) node lessons/_kit/handoff/team/tests/<name>_test.js 8811`), all 0 failed: menus 110, lessonlist 3,057, paper_player 134, papers_land 7,880, home 167, guide_tabs 660, probsteps 206, fullscreen_link 77, station_timer 87, regen_buttons 110.
- `regen_test.js 20`: 34,595 problems, 667,594 checks, 0 failed.
- `strands_test.js 20`: 22,325 problems, 400,932 checks, 0 failed.
- `lessons/regen/pictures/drawing_audit.js`: 16,487 pictures (20 seeds), 0 with problems, 0 generate errors.
- Strand drawing audit (`lessons/regen/drawing_audit.js 8811 --types addsub_pwmodel,addsub_bond`, report kept out of the repo): 0 drawing problems.
- `check_guide3.py`: 935 lessons, 20,867 slides, 0 failures.
- `escape_scan_test.py`: 4,228 pages, 0 failed.
- `publish.py --check`: OK (0.873 of 1.000 GB).
- `audit.py` (CPV match audit): 1,192 matched, wrong type 0, range off 0. `audit_strands.py`: see item 1.
- `build_regen_matches.py`: 3,488 problems with buttons on screen (engine failed 1: the G2 story bank, as before).

## Screenshots (Chromium, 1366 x 768, deviceScaleFactor 2), all here
- `strand-level-before.png` (from regen-practice-3) and `strand-level-after.png`: "1 less than 17", lesson slide, then Easier, Same, Harder.
- `yes-no-check.png`: "Is Tiny right?" lesson slide and its Same ("Is Noor right?", A Yes, B No).
- `true-false-3-sentences.png`: the 3-sentence card in the big view; `true-false-3-sentences-practice-key.png`: practice page and key.
- `part-whole-model.png`: the part-whole model, lesson slide, Easier, Same, Harder.

## Not done / notes
- The 11 new counting objects are not wired in.
- No edits to probsteps.js, player.js, aplus.js, nav.js, lesson defs, rendered lessons, warm-up/homework code or assessments.
- The size key counts only numbers, so a strand type whose tiers differ by kind and not by size (same versus related denominators) leans on the wording parameters; types without them keep the grade's usual kind at the lesson's size.
- The demo pages (`demo.html`, `demo_strands.html`) do not draw the new 3-sentence card; the player does.

## Questions for Tim
1. "Circle True or False for each one" with statements (0.09 > 0.1, 3 tenths = 0.03, 1/3 of 33 = 11): make these too, as the same 3-line card with checked statement kinds? Recommendation: yes, one kind per card (compare, place value words, fraction of an amount); about 20 problems.
2. The 3-sentence card mixes + and − in a subtraction lesson (the check tier makes both). Keep the lesson's one operation instead? Recommendation: follow the lesson (all − when the lesson's sentences are all −).
3. "Write N in words": add a write-on-the-line answer (the key shows the words), checked by the engine's own number words? Recommendation: yes, it is the biggest group left in CPV (about 19 problems).
