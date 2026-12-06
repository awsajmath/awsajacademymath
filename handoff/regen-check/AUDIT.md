# Regenerate: made and checked, every covered problem

Tim, 5 Dec: "Regenerate: made and checked for each problem" and "Easier / Harder: a full ladder for every problem".

The audit is `lessons/regen/audit_ladder.js`. It makes every problem the player can show and checks each one:

```
node lessons/regen/audit_ladder.js [regen_matches.json] --out DIR [--deep] [--limit N]
```

- It writes `DIR/AUDIT-data.json` (the counts and one row per problem) and `DIR/hits.csv` (one row per hit).
- `--deep` also makes and checks a practice page at every level of every ladder.
- Without ladder data (the player before this round) it audits the old Easier, Harder and Practice.

## What is checked

For every covered problem (each lesson problem, warm-up box and Check box that has the buttons), the audit makes every ladder level (versions v1, and v2 next to the lesson's level). It also makes the practice pages at the lesson's level and the levels next to it, or at every level with `--deep`.

| Check | What it means |
|---|---|
| ANSWER | The key is right. An independent solver works out each problem (the same solvers as `regen_test.js` and `strands_test.js`). |
| TYPE, MODEL | Same, Easier and Harder inside the problem's own levels keep its type and model: blocks stay blocks, a number line stays a number line, and the way it is answered stays the same. |
| RANGE | Every level stays in the number range for its grade (CCSS: G2 and G3 to 1,000, G4 to 1,000,000, decimals from G4). A lesson that goes further keeps its own size (WRM Year 4 rounds 4-digit numbers in Grade 3). A core level past the range must be labelled "Enrichment: Grade N numbers". A Prerequisite or Enrichment level must fit the grade it names. |
| STEP | Easier and Harder are exactly one level from the level shown. No level is skipped and no two levels next to each other are the same. |
| PICTURE | A picture prints full size: 90% or more of its drawn size. A practice-page cell is about 300 px wide. A page with a picture over 330 px wide (a number line, a long track) has one column, 3 problems to a page, so its cell is about 684 px wide and the picture can be up to 760 px. It must also never be a thin strip (over 10 times as wide as tall). (Tim, 6 Dec: the rule was 45% before; number lines printed at about half size.) |
| MISTAKE | Every common mistake in the key makes sense. It is never the right answer. "Places swapped" really swaps 2 digits. "Missed one" is one less. It is not 1,000 times off unless the mistake is about moving places, zeros or the point. |
| PRACTICE | The printed Practice page from a shown problem is centred on that problem's level. At least half of its problems are at the level shown, every one is within one level, and all are the same type. |
| LADDER | Every problem has at least 2 levels below and 2 above. Each Prerequisite and Enrichment level has a label, and every level can be made. |

## Counts

**Before** (origin/main 9b40cac57, the old player, judged by the same rules): 3,531 covered problems, 32 clean, 3,499 with hits. (These "before" counts use the 45% PICTURE rule of the first round.)

| Check | Problems | Hits |
|---|---|---|
| PRACTICE | 3,484 | 11,264 |
| STEP | 1,255 | 3,152 |
| MODEL | 781 | 1,666 |
| RANGE | 409 | 839 |
| MISTAKE | 171 | 895 |
| PICTURE | 168 | 485 |
| ANSWER | 0 | 0 |

The hits are listed by type in `hits-before-by-type.csv`.

**After** (this branch): 5,548 covered problems, which adds 2,017 warm-up boxes. 5,548 are clean and 0 have hits, both in the normal audit and with `--deep`. `hits.csv` has only its header row.

## Causes, biggest first, and the fixes

1. **Practice was the wrong page (11,264 hits). This was Tim's example 2.**
   - Cause: the player printed a "Mixed" page from the lesson problem's own settings, whatever problem was shown.
   - Fix: Practice now uses `Regen.ladder.page(levels, j)`, a page centred on the level shown. It has 2 problems from the level below, 4 at the level and 2 from the level above. It only uses a neighbouring level when that level is the same type and model.
   - A level with only a few different problems (count to 5, a half of a shape) may repeat a problem. It never falls back to another level.
   - The page header says "Level n of N" and the level's name.

2. **Easier and Harder skipped levels or changed the model (3,152 STEP and 1,666 MODEL hits). This was Tim's example 1.**
   - Cause: Easier and Harder stepped through the engine's "simple" tiers. A G3 base ten problem went to a 5-digit place value counters problem because `numPicture` switches to counters above 999.
   - Fix: every problem has a ladder (`lessons/regen/ladder.js`). Its own levels are the type's tiers with the same kind (op, 1, 10 or 100 more) and the same model, sorted by size. Easier and Harder move exactly one level.
   - Two types mixed models inside one tier, and these were split:
     - `fractions_dec_units`: the tenths bar and the hundred square are now separate tiers.
     - `addsub_balance`: a tier is now all + (with its bars) or all − (no picture).

3. **Out of range (839 hits).**
   - Levels past the grade are now labelled "Enrichment: Grade N numbers" (1,623 problems have one).
   - A level below the lesson's own that is bigger than the grade is left out.
   - `addsub_tens` with 10s and 100s had no 2-digit (or 3-digit for 100s) starting levels, so a G1 "Add 10s" problem gave 311 + 80. It now starts from 42 − 20 and 434 + 200. Subtracting across a place starts one digit bigger.

4. **Common mistakes that made no sense (895 hits).**
   - `times10`: "40 = the digits did not move" was the right answer for 4 × 10. Whole numbers now say "moved 2 places, not 1". Decimals say "4.30 = wrote a 0 on the end; the digits did not move".
   - `tensones`: "places swapped" reversed all the digits and dropped zeros (820 gave 28, Tim's example). It now swaps 2 different digits with no leading 0. Numbers like 100 say "10 = left out a 0 that holds a place".
   - `numberline`: "counted jumps as 1s" was the right answer on a line in 1s. That line now says "counted the marks, not the jumps".
   - `multdiv_double`: for 2, "added 2" was the right answer. It now says "added 1".

5. **Squashed pictures (485 hits).**
   - Base ten blocks with 3 or more flats were one long strip up to 1,307 px wide (Tim's 8 flats). They now wrap into a grid 3 flats across, with the rods and cubes under them.
   - Number tracks wider than 600 px wrap onto 2 rows.
   - The decimal rule line closes its gaps for 5-character terms.
   - Practice pages with a number line (or any picture over 330 px wide) now print it at full size: one column, 3 problems to a page, so 8 problems take 3 pages and the key 3 more (Tim, 6 Dec). Measured on "Number line to 100": every number line prints at 110% of its drawn size (it was 53%).

6. **Harder levels that were not harder (Tim, 6 Dec).**
   - A next-lesson problem such as "219 − 8" came after "857 − 9". Above the lesson's level the order is now: the same model with bigger numbers or more steps (the core levels), then reasoning (true or false, find the mistake, missing number), then the next lessons only where truly harder, then Grade 6 CCSS.
   - "Truly harder" means: not the problem's own type, the same grade or later, numbers at least as big as the top core level, and never fewer steps (after a reasoning problem only reasoning; after a missing number, a missing number or reasoning).
   - "219 − 8" was in 223 ladders above the lesson's level. It is now in 27, all of them where it is bigger than every level below it (for example after "1 more than 37"), or as a core level of its own type.

## Ladder counts

- 5,548 problems have a ladder, with 59,367 levels in all. Ladders have 5 to 51 levels (mean 10.7).
- Every problem has at least 2 levels below and 2 above.
- Every problem has at least one Prerequisite level and one Enrichment level.
- Grade 6 CCSS levels: 3,093 problems have them, including all 704 Grade 5 problems (more than before, because next-lesson levels that were not harder are gone and Grade 6 fills their place). There are 11 Grade 6 types in `lessons/regen/strands/grade6.js`:
  - 6.NS.A.1, 6.NS.B.2, 6.NS.B.3, 6.NS.B.4
  - 6.RP.A.3a, 6.RP.A.3c
  - 6.EE.A.1, 6.EE.A.2c, 6.EE.B.7
  - 6.G.A.1
  - 6.SP.B.5c
- Each Grade 6 type has its own solver in `grade6_test.js`.
- Problems with ladders, by part: warm-up 2,017; Check 510; I Do 574; We Do 707; You Do 1,359; Exit 381.

## Also run

- `regen_test.js`: 110,985 problems, 0 failed.
- `strands_test.js`, including grade6: 72,795 problems, 0 failed.
- `audit.py`: unchanged from main.
- `audit_strands.py`: problems in their tier went from 1,749 to 1,768, and the "no tier that size" exceptions went from 186 to 167 (`addsub_tens` 27 to 8). Easier and Harder are one tier from Same: 2,245 ok, 0 bad.
