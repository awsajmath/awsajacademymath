# Operations and Algebra: back to the end of each grade, and an 8th Intervention strand

Phase 1 report (report only). Branch `ops-algebra-strand`, from main. **No data has been changed.** Phase 2 waits for Tim's OK.

Screenshot of the Grade 5 lesson list as it is now (Operations & Algebraic Thinking block, Standard pacing): `now-g5-oa-standard.png`.

## 1. What "before" was (the main finding)

I checked every version of the pacing data in the git history (full history fetched, 2,154 commits from 25 Sep):

| Version | Where operations and algebra sat |
|---|---|
| First site, 25 Sep (`b103dec89`), White Rose order. Same as the "view the old site" page (`old/index.html`) | Mid-year, inside the White Rose blocks. G2: W10, in Multiplication and division. G3: W11 to W12, at the end of Multiplication & division A. G4: W09, at the end of Multiplication and division A. G5: Order of operations and Solve multi-step problems at W07, at the end of Four operations; Ratio W16 to W18; Algebra W19 to W22. Only PK "Patterns and relationships" (W39) and G5 "Projects & Taskmaster" (W38 to W39) were at the very end. |
| CCSS preview, 5 Oct (`f10ac671f`), then the default site, 13 Oct (`d694389d9`) | Inside the Operations & Algebraic Thinking domain block, next to multiplication and division (G3 W01 to W07, G5 W09 to W14). |
| Domain order change, 16 Oct (`d8fd4314a`) up to now | The same: G1 W01 to W04, G2 W09 to W13, G3 W01 to W07, G4 W08 to W11, G5 W09 to W13. |
| Intervention pathway, 28 Nov (`8cab36113`) up to now | Tim's 7 strands. Operations and algebra sit in strand 3, "Multiplication, Division, Operations". |

**No earlier version put operations and algebra at the end of every grade.** The closest was the old White Rose site: there they came after the multiplication and division lessons (and in G5, Algebra came after Ratio, at W19 to W22). It never put them at the end of the year. In the CCSS resequence, Operations & Algebraic Thinking became one domain block, so these lessons ended up next to multiplication and division. That is the "move" Tim remembers.

The proposal below does what Tim asked: a new **Operations and Algebra** block at the end of each grade, after the last CCSS domain and before the Enrichment weeks. The lessons keep the order they had on the old site. Lessons that were not on the old site (CCSS builds) go where they sit now.

## 2. Sources checked

- Pacing (home page and grade-page lesson list): the `PACING` data in `index.html` (`__data`, gzip and base64). It holds the units (domain blocks) and, week by week, the lessons for Standard, Priority and Essential. **No builder in the repo makes it.** The CCSS resequence was built outside the repo, and later changes are made with `lessons/_kit/patch_site_*.py` scripts. Phase 2 needs a new patch script that can be run again safely (see section 6).
- The old site's sequence: `PACING` in `old/index.html`. `lessons/_kit/schedule.json` is a Standard-only copy of the site pacing, so it must be regenerated too.
- Strands: `lessons/_kit/strands/units.json` (the record template's Units tab, 95 Sheet units; the Sheet is the source of truth), `prereq.json`, `strand_map.json`, `coverage.md`, `build_intervention_units.py`.
- Intervention: `lessons/intervention/pathways.json` (built by `build_pathways.py`), `intervention_units.json`. The lesson list reads `lesson_unit` and `site_units` from it.

## 3. Which lessons are in, and how I decided

**Rule:** a lesson is in if its main standard is an "operations and algebraic thinking" idea that is not multiplication or division facts or methods. That means: properties and order of operations; expressions and equations; patterns, rules, input/output and function machines; and two-step or multi-step problems that need a choice of operation. Times tables, factors, multiples, primes, written methods and multiplicative comparison stay in Multiplication and Division.

Here are the decisions, grade by grade, for every lesson now on the "Multiplication, Division, Operations" ladder, plus the near misses from other strands:

| Grade | In (moves to Operations and Algebra) | Borderline (my recommendation) | Out (stays) |
|---|---|---|---|
| PK4 | Deepen understanding; Patterns and relationships (unit PK.G.7 "Consolidation: Patterns & Relationships"; already at W39, so there's no week change, only a strand change) | none | Sharing and grouping, doubles (unit PK.CC.8) |
| K | none | none | Count in 10s, Make doubles |
| Grade 1 | none | Compare number sentences (1.OA.D.7) and Missing number problems (1.OA.D.8) are in the **Addition and Subtraction** strand. **Recommend out:** they are part of addition and subtraction within 20. | Doubling and halving |
| Grade 2 | Solve two-step word problems identifying both operations (2.OA.A.1) | Solve one-step word problems using bar models (2.OA.A.1). **Recommend in:** it is the first half of the two-step lesson and is taught the same week. Note: 2.OA.A.1 is addition and subtraction only. | Equal groups, arrays, the 2, 3, 4, 5 and 10 times tables, odd and even, Reasoning about multiplication, Doubling and halving |
| Grade 3 | Properties of multiplication (3.OA.B.5); Find the rule in an input-output table (3.OA.D.9); Two-step word problems with the four operations (3.OA.D.8) | Patterns on the multiplication table (3.OA.D.9 and 3.OA.C.7): **recommend in**, because it is a pattern lesson. Multiply three numbers (3.OA.B.5, associative): **recommend out**. Correspondence problems (3.OA.A.3, D.8): **recommend out**, because they are multiplication counting problems. | Times tables 3 to 12, multiply by 1 and 0, factor pairs, efficient multiplication, multiply by 10, written division |
| Grade 4 | Extend growing shape patterns; Find emergent features; Follow a given rule to extend a number pattern (all 4.OA.C.5); Multi-step word problems: divide and interpret the remainder (4.OA.A.3) | Solve problems with multiplication, and Solve problems with multiplication and division (4.OA.A.3, White Rose M&D steps): **recommend out**. Multi-step addition and subtraction problems, and Find missing numbers (4.OA.A.3, Addition and Subtraction strand): **recommend out**. Square and cube numbers (6.EE) are not on the current pacing. | Multiply and divide by 10, 100 and 1,000; written methods; factors, multiples and primes; multiplicative comparison |
| Grade 5 | Solve multi-step problems (4.OA.A.3); Order of operations (5.OA.A.1); Evaluate expressions with parentheses, brackets and braces (5.OA.A.1); Write and interpret numerical expressions (5.OA.A.2); 1-step and 2-step function machines (5.OA.A.2); Form ordered pairs from corresponding terms, and Generate two sequences using two different rules (5.OA.B.3) | Ratio. Only "Add or multiply?" is on the current pacing (Standard only, W18, in the Fractions block). **Recommend in**, at the old place, just before function machines. Projects & Taskmaster (unit G5.OA.3, four lessons, already at W38): **recommend** keeping it as the year wrap, last of all, in the new strand. Mental calculations and estimation (5.OA.A.2 with 4.NBT.A.3): **recommend out**. | Written multiplication and division, multiply and divide by 10, 100 and 1,000, common factors and multiples, divisibility, primes |

Not on the current pacing at all: the old G5 Algebra lessons Form expressions, Substitution, Formulae, Form equations, Solve 1-step and 2-step equations, Find pairs of values, and Solve problems with two unknowns (6.EE, above Grade 5), and the old Ratio lessons after "Add or multiply?". **Recommend leaving them out** (they are above the Grade 5 CCSS). The lessons and enrichment can come back later if Tim wants them.

In total, 21 lessons move strand: PK 2, G2 2, G3 4, G4 4, G5 9. Projects & Taskmaster adds 4 more if Tim agrees.

## 4. Before, now and proposed, per grade

How the proposal works: in each pacing, the lessons in this strand come out of their current weeks (first time taught only). They go to the end of the grade's core weeks, before the Enrichment weeks, in the order shown. Everything in between moves up to fill the gap. Each week keeps the same number of lessons, so the year still ends in the same week.

- Review copies already in the Enrichment weeks stay where they are. Examples: G5 Order of operations, Standard W32; G3 Two-step word problems, W34.
- Domain assessments move with their domain.
- In the tables, "Before (old site)" uses the old site's Standard, Priority and Intervention tracks. Intervention is now called Essential.

PK4 (Patterns and relationships, W39), K and Grade 1: no week changes.

### G2: lessons that move

| Lesson | Pacing | Before (old site) | Now | Proposed |
|---|---|---|---|---|
| Solve one-step word problems using bar models | Standard | W10 | W10 | W29 |
| Solve one-step word problems using bar models | Priority | W10 | W09 | W29 |
| Solve one-step word problems using bar models | Essential | W10 | W09 | W29 |
| Solve two-step word problems identifying both operations | Standard | W10 | W10 | W29 |
| Solve two-step word problems identifying both operations | Priority | W10 | W09 | W29 |
| Solve two-step word problems identifying both operations | Essential | W10 | W09 | W29 |

### G2: week shift for the other blocks (now -> proposed)

| Pacing | Blocks |
|---|---|
| Standard | Number & Operations in Base Ten: W01-W09 -> W01-W09<br>Operations & Algebraic Thinking: W09-W13 -> W09-W12<br>Measurement & Data: W13-W25 -> W12-W25<br>Geometry (exam in W30): W26-W29 -> W25-W29<br>**New: Operations and Algebra**: W29-W29 |
| Priority | Number & Operations in Base Ten: W01-W09 -> W01-W09<br>Operations & Algebraic Thinking: W09-W13 -> W09-W13<br>Measurement & Data: W13-W25 -> W13-W25<br>Geometry (exam in W30): W26-W29 -> W25-W29<br>**New: Operations and Algebra**: W29-W29 |
| Essential | Number & Operations in Base Ten: W01-W09 -> W01-W09<br>Operations & Algebraic Thinking: W09-W13 -> W09-W13<br>Measurement & Data: W13-W25 -> W13-W25<br>Geometry (exam in W30): W26-W29 -> W25-W28<br>**New: Operations and Algebra**: W29-W29 |

### G3: lessons that move

| Lesson | Pacing | Before (old site) | Now | Proposed |
|---|---|---|---|---|
| Properties of multiplication: commutative, identity and distributive | Standard | not on it | W05 | W29 |
| Properties of multiplication: commutative, identity and distributive | Priority | not on it | W06 | W28 |
| Properties of multiplication: commutative, identity and distributive | Essential | not on it | W06 | W28 |
| Patterns on the multiplication table | Standard | W11 | W05 | W29 |
| Patterns on the multiplication table | Priority | W11 | W06 | W28 |
| Patterns on the multiplication table | Essential | W11 | W06 | W28 |
| Find the rule in an input-output table | Standard | not on it | W05 | W29 |
| Find the rule in an input-output table | Priority | not on it | W06 | W29 |
| Find the rule in an input-output table | Essential | not on it | W07 | W28 |
| Two-step word problems with the four operations | Standard | W12 | W06 | W29 |
| Two-step word problems with the four operations | Priority | W12 | W06 | W29 |
| Two-step word problems with the four operations | Essential | W12 | W07 | W29 |

### G3: week shift for the other blocks (now -> proposed)

| Pacing | Blocks |
|---|---|
| Standard | Operations & Algebraic Thinking: W01-W07 -> W01-W06<br>Number & Operations: Fractions: W07-W11 -> W06-W10<br>Number & Operations in Base Ten: W11-W19 -> W10-W18<br>Measurement & Data: W19-W28 -> W18-W27<br>Geometry (exam in W30): W28-W29 -> W27-W29<br>**New: Operations and Algebra**: W29-W29 |
| Priority | Operations & Algebraic Thinking: W01-W07 -> W01-W06<br>Number & Operations: Fractions: W07-W11 -> W07-W11<br>Number & Operations in Base Ten: W11-W19 -> W11-W18<br>Measurement & Data: W19-W28 -> W19-W27<br>Geometry (exam in W30): W28-W29 -> W27-W28<br>**New: Operations and Algebra**: W28-W29 |
| Essential | Operations & Algebraic Thinking: W01-W07 -> W01-W06<br>Number & Operations: Fractions: W07-W11 -> W07-W10<br>Number & Operations in Base Ten: W11-W19 -> W11-W18<br>Measurement & Data: W19-W28 -> W18-W26<br>Geometry (exam in W30): W28-W29 -> W27-W28<br>**New: Operations and Algebra**: W28-W29 |

### G4: lessons that move

| Lesson | Pacing | Before (old site) | Now | Proposed |
|---|---|---|---|---|
| Find emergent features (e.g., units digit cycle) | Standard | W09 | W09 | W31 |
| Find emergent features (e.g., units digit cycle) | Priority | W09 | W09 | W30 |
| Find emergent features (e.g., units digit cycle) | Essential | W09 | W09 | W30 |
| Follow a given rule to extend a number pattern | Standard | W09 | W09 | W31 |
| Follow a given rule to extend a number pattern | Priority | W09 | W09 | W31 |
| Follow a given rule to extend a number pattern | Essential | W09 | W09 | W30 |
| Extend growing shape patterns | Standard | not on it | W10 | W31 |
| Extend growing shape patterns | Priority | not on it | W10 | W31 |
| Extend growing shape patterns | Essential | not on it | W09 | W31 |
| Multi-step word problems: divide and interpret the remainder | Standard | not on it | W11 | W31 |
| Multi-step word problems: divide and interpret the remainder | Priority | not on it | W11 | W31 |
| Multi-step word problems: divide and interpret the remainder | Essential | not on it | W11 | W31 |

### G4: week shift for the other blocks (now -> proposed)

| Pacing | Blocks |
|---|---|
| Standard | Number & Operations in Base Ten: W01-W08 -> W01-W08<br>Operations & Algebraic Thinking: W08-W11 -> W08-W10<br>Number & Operations: Fractions: W11-W21 -> W10-W20<br>Geometry: W21-W25 -> W20-W24<br>Measurement & Data (exam in W32): W26-W31 -> W25-W31<br>**New: Operations and Algebra**: W31-W31 |
| Priority | Number & Operations in Base Ten: W01-W08 -> W01-W08<br>Operations & Algebraic Thinking: W08-W11 -> W08-W10<br>Number & Operations: Fractions: W11-W21 -> W11-W20<br>Geometry: W21-W25 -> W20-W23<br>Measurement & Data (exam in W32): W26-W31 -> W25-W30<br>**New: Operations and Algebra**: W30-W31 |
| Essential | Number & Operations in Base Ten: W01-W08 -> W01-W08<br>Operations & Algebraic Thinking: W08-W11 -> W08-W10<br>Number & Operations: Fractions: W11-W21 -> W11-W20<br>Geometry: W21-W25 -> W20-W23<br>Measurement & Data (exam in W32): W26-W31 -> W25-W29<br>**New: Operations and Algebra**: W30-W31 |

### G5: lessons that move

| Lesson | Pacing | Before (old site) | Now | Proposed |
|---|---|---|---|---|
| Solve multi-step problems | Standard | W07 | W11 | W28 |
| Solve multi-step problems | Priority | W07 | W10 | W28 |
| Solve multi-step problems | Essential | not on it | not on it | not on it |
| Order of operations | Standard | W07 | W11 | W28 |
| Order of operations | Priority | W08 | W11 | W28 |
| Order of operations | Essential | W08 | W10 | W28 |
| Evaluate expressions with parentheses, brackets and braces | Standard | not on it | W11 | W29 |
| Evaluate expressions with parentheses, brackets and braces | Priority | not on it | W11 | W29 |
| Evaluate expressions with parentheses, brackets and braces | Essential | not on it | W11 | W29 |
| Write and interpret numerical expressions (words to expressions, expressions to words) | Standard | not on it | W11 | W29 |
| Write and interpret numerical expressions (words to expressions, expressions to words) | Priority | not on it | W11 | W29 |
| Write and interpret numerical expressions (words to expressions, expressions to words) | Essential | not on it | W11 | W29 |
| Add or multiply? | Standard | W16 | W18 | W29 |
| Add or multiply? | Priority | not on it | not on it | not on it |
| Add or multiply? | Essential | not on it | not on it | not on it |
| 1-step function machines | Standard | W19 | W12 | W29 |
| 1-step function machines | Priority | W19 | W12 | W30 |
| 1-step function machines | Essential | W19 | W12 | W30 |
| 2-step function machines | Standard | W19 | W12 | W30 |
| 2-step function machines | Priority | not on it | not on it | not on it |
| 2-step function machines | Essential | not on it | not on it | not on it |
| Form ordered pairs from corresponding terms | Standard | W22 | W13 | W30 |
| Form ordered pairs from corresponding terms | Priority | W22 | W13 | W30 |
| Form ordered pairs from corresponding terms | Essential | W22 | W13 | W30 |
| Generate two sequences using two different rules | Standard | W22 | W13 | W30 |
| Generate two sequences using two different rules | Priority | W22 | W13 | W30 |
| Generate two sequences using two different rules | Essential | W22 | W13 | W30 |

### G5: week shift for the other blocks (now -> proposed)

| Pacing | Blocks |
|---|---|
| Standard | Number & Operations in Base Ten: W01-W09 -> W01-W09<br>Operations & Algebraic Thinking: W09-W13 -> W09-W11<br>Number & Operations: Fractions: W14-W19 -> W11-W17<br>Measurement & Data: W20-W28 -> W17-W25<br>Geometry: W28-W30 -> W25-W28<br>MAP Growth window (spring): W30-W30 -> W28-W28<br>**New: Operations and Algebra**: W28-W30 |
| Priority | Number & Operations in Base Ten: W01-W09 -> W01-W09<br>Operations & Algebraic Thinking: W09-W13 -> W09-W11<br>Number & Operations: Fractions: W14-W19 -> W11-W18<br>Measurement & Data: W20-W28 -> W18-W26<br>Geometry: W28-W30 -> W26-W28<br>MAP Growth window (spring): W30-W30 -> W28-W28<br>**New: Operations and Algebra**: W28-W30 |
| Essential | Number & Operations in Base Ten: W01-W09 -> W01-W09<br>Operations & Algebraic Thinking: W09-W13 -> W09-W11<br>Number & Operations: Fractions: W14-W19 -> W11-W18<br>Measurement & Data: W20-W28 -> W18-W26<br>Geometry: W28-W30 -> W26-W28<br>MAP Growth window (spring): W30-W30 -> W28-W28<br>**New: Operations and Algebra**: W28-W30 |

What this does to the lesson list (grade page):
- The Operations & Algebraic Thinking block gets shorter (G2: 2 lessons fewer; G3 and G4: 4 fewer; G5: 8 or 9 fewer). In G3 and G4 it then holds only multiplication and division. In G5 it holds only Factors, Reason from known facts and the last division lessons.
- Every later block starts 1 to 4 weeks earlier, and a new last block, "Operations and Algebra", fills the freed weeks.
- In G5 the "Four Operations" unit loses Order of operations and Solve multi-step problems.

Its post-assessment needs a new cut (see section 5).

## 4b. Jumbled order on the lesson list (added at the coordinator's request)

simplify-home found that Grade 3 W14 (Standard) shows "Round to the nearest 10, 100 or 1,000" before the reviews "Round to the nearest 10" and "Round to the nearest 100", with Multiply by 1 and 0 and Correspondence problems in the same place value weeks. I checked every grade and pacing by running the site's own lesson-list code (`maGradePlan`, between `/*LL_PLAN_START*/` and `/*LL_PLAN_END*/` in `index.html`) on the pacing data, outside the browser. Nothing was changed.

**Why it happens (Grade 3 W12 to W15, Standard).** There are three causes:
- **The rule treats review copies as unit lessons.** The pacing data has W15 "Round to the nearest 10" and "Round to the nearest 100" as review copies (`rv: 1`). The rule ("units never overlap") still counts them as lessons of Unit: Place Value. It queues them into the unit's run of lessons in data order, so they land in W14, right after "Round to the nearest 10, 100 or 1,000". 22 of the 33 Grade 3 Standard weeks come out in a different order from the data.
- **Review copies also make a unit "at home" in another block.** A unit is "at home" in a block where it has 3 or more lessons, and the rule counts review copies toward that. Multiplication and Division B has review copies and late lessons spread through the place value weeks (W12 to W19 in the data). These push it to "at home" in the Base Ten block too, so its lessons are gathered into a second run there.
- **The data itself.** Some review copies sit in the same week as, and after, the harder lesson that needs them. And other strands' review copies sit inside a unit's weeks.

**Counts per grade and pacing: now -> with the rule fix below.** These count core blocks only, not enrichment.
- "Easier review after a harder lesson" uses `prereq.json`.
- "Other-strand lessons inside a unit run" means a lesson from a different strand that sits between the first and last lesson of a unit in the same block.

| Grade | Pacing | Reviews pulled into a unit run | Easier review after a harder lesson, same week | Units gathered in 2+ blocks | Other-strand lessons inside a unit run | Weeks reordered by the rule |
|---|---|---|---|---|---|---|
| PK | Standard | 0 -> 0 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 0 -> 0 |
| PK | Priority | 0 -> 0 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 0 -> 0 |
| PK | Essential | 0 -> 0 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 0 -> 0 |
| K | Standard | 4 -> 0 | 2 -> 0 | 3 -> 2 | 3 -> 1 | 5 -> 2 |
| K | Priority | 4 -> 0 | 1 -> 0 | 3 -> 2 | 3 -> 1 | 5 -> 2 |
| K | Essential | 0 -> 0 | 0 -> 0 | 2 -> 2 | 1 -> 1 | 0 -> 0 |
| G1 | Standard | 6 -> 0 | 3 -> 1 | 1 -> 1 | 2 -> 6 | 8 -> 5 |
| G1 | Priority | 5 -> 0 | 3 -> 0 | 1 -> 1 | 2 -> 6 | 10 -> 5 |
| G1 | Essential | 3 -> 0 | 0 -> 0 | 1 -> 1 | 2 -> 5 | 10 -> 5 |
| G2 | Standard | 12 -> 0 | 7 -> 6 | 1 -> 1 | 3 -> 6 | 7 -> 0 |
| G2 | Priority | 6 -> 0 | 1 -> 0 | 1 -> 1 | 2 -> 5 | 9 -> 0 |
| G2 | Essential | 3 -> 0 | 0 -> 0 | 1 -> 0 | 2 -> 4 | 8 -> 0 |
| G3 | Standard | 33 -> 0 | 10 -> 4 | 3 -> 1 | 1 -> 15 | 22 -> 9 |
| G3 | Priority | 29 -> 0 | 5 -> 2 | 3 -> 1 | 2 -> 12 | 19 -> 5 |
| G3 | Essential | 15 -> 0 | 1 -> 0 | 1 -> 0 | 1 -> 5 | 10 -> 3 |
| G4 | Standard | 4 -> 0 | 2 -> 2 | 1 -> 1 | 7 -> 5 | 12 -> 12 |
| G4 | Priority | 2 -> 0 | 0 -> 0 | 0 -> 0 | 5 -> 5 | 8 -> 8 |
| G4 | Essential | 2 -> 0 | 0 -> 0 | 0 -> 0 | 4 -> 4 | 8 -> 8 |
| G5 | Standard | 12 -> 0 | 5 -> 1 | 1 -> 1 | 5 -> 2 | 14 -> 4 |
| G5 | Priority | 9 -> 0 | 3 -> 0 | 1 -> 1 | 3 -> 3 | 15 -> 4 |
| G5 | Essential | 8 -> 0 | 2 -> 0 | 1 -> 0 | 2 -> 2 | 12 -> 3 |
| **All** | | **157 -> 0** | **45 -> 16** | **25 -> 16** | **50 -> 88** | **182 -> 75** |

**Recommended fix: the rule first, then the data.**
1. **Rule (small, in `LL_PLAN`):** a review copy (`st.rv`) is never a unit lesson. It keeps its own slot, is labeled Review, and does not count toward a unit's home block. With this fix:
   - review copies pulled into unit runs go from 157 to 0;
   - same-week "harder before easier" goes from 45 to 16;
   - units gathered in 2 or more blocks go from 25 to 16;
   - weeks reordered by the rule go from 182 to 75.

   It is checked here on the data, not on the page yet. lessonlist_test must still pass, because a unit's own lessons keep the "never overlap" rule.
2. **Data, in the same Phase 2 patch.** The fix makes the reviews show where the data puts them, so "other-strand lessons inside a unit run" goes up from 50 to 88. These are review copies: for example, the Multiplication and Division B reviews in the Grade 3 place value weeks, now labeled Review instead of hidden in a unit run. The 16 same-week "harder before easier" left are also in the data. Two options:
   - (a) **Recommended:** move each core-week review copy to the last slot of its week, after that week's new lessons. Lesson counts per pacing do not change (`pacing_counts.py` stays the same).
   - (b) Take review copies out of the lesson slots and leave review to the warm-up spaced review (Tim's 4 Dec warm-up decision). This changes the pacing counts, so it needs Tim's OK.
3. **The operations and algebra move helps but does not solve it.** Properties, Patterns on the multiplication table, Find the rule and Two-step word problems leave the Grade 3 OA block. But Multiply by 1 and 0, Multiply three numbers, Correspondence problems and Efficient multiplication (Multiplication and Division B) still have review copies in the place value weeks. Only the rule fix and the data fix tidy those.

Scripts (read only, in this session's scratchpad, not committed): `jumble2.js` runs the site's rule, now and fixed, on the pacing data.

## 5. The 8th and final Intervention strand

**Name:** "Operations and Algebra" (slug `operations-algebra`). The existing strand becomes "Multiplication and Division". **I recommend keeping its slug `multiplication-division-operations`.** Then the strand page links, assessment folders, Forms manifest entries and Drive file names already made do not break. Only the name shown on screen changes.

**Grade N Intervention levels.** These are built from `prereq.json`; core first, then optional, in prerequisite order:

| Level | Core | Optional | Builds on (other strands) |
|---|---|---|---|
| PK4 Intervention | Deepen understanding; Patterns and relationships | | none |
| Kindergarten Intervention | none (no K lesson in this strand) | | |
| Grade 1 Intervention | none (unless Tim brings in the G1 equal sign lessons, see Q3) | | |
| Grade 2 Intervention | Solve one-step word problems using bar models; Solve two-step word problems identifying both operations | | G1 Solve one-step word problems within 20 using bar models (Addition and Subtraction) |
| Grade 3 Intervention | Find the rule in an input-output table; Properties of multiplication; Patterns on the multiplication table; Two-step word problems with the four operations | | G3 12 times table, G2 Reasoning about multiplication, G2 Odd and even (Multiplication and Division) |
| Grade 4 Intervention | Extend growing shape patterns; Find emergent features; Follow a given rule; Multi-step word problems: divide and interpret the remainder | | G4 Prime numbers, G4 Divide with remainders |
| Grade 5 Intervention | Order of operations; Evaluate expressions; Write and interpret numerical expressions; 1-step function machines; Form ordered pairs; Generate two sequences | Solve multi-step problems; 2-step function machines; Add or multiply?; (Projects & Taskmaster, if in) | G4 Solve problems with multiplication and division, G4 Multiplicative comparison, G5 Primes to 100 |

Critical path (power standards): PK both, G2 both, G3 Patterns on the multiplication table, G4 Multi-step word problems, and every G5 step except Solve multi-step problems and Add or multiply?.

The Multiplication and Division ladder keeps PK 6, K 2, G1 1, G2 12, G3 20, G4 19 and G5 21 steps (G5 17 if Projects & Taskmaster moves too).

**Assessments and keys that change:**
- **Strand placement assessment** (Forms A and B, 3 items per grade per form): the Multiplication, Division, Operations items come from the "Strand test items" Google Sheet, through `strand_items_build.py`. Only G3 A3 and B3 (Two-step word problems) come from a lesson that moves. Those 2 items move to the new strand, and Multiplication and Division needs 2 new G3 items. The new strand needs a new set of items: 3 per grade per form for PK, G2, G3, G4 and G5, so 30 items. These must be written (in the Sheet export `strand_items_sheet.json`, or as fixes) and then rendered: `strand-operations-algebra/A.pdf`, `B.pdf` and both keys. After that, 2 new Google Forms in the school Drive (Cowork Forms prompt), and an update to `forms-manifest.json`.
- **Grade N Intervention assessments** (pre and post, with keys): `rung-multiplication-division-operations-*`. These are built only from the critical steps, so they must be rebuilt for PK, G2, G3, G4 and G5 (the moved critical steps come out). The new strand gets new `rung-operations-algebra-pk`, `-g2`, `-g3`, `-g4` and `-g5`: 5 levels × pre and post × paper and key. The builder is `render_rung_test.py`.
- **Unit assessments** (pre and post, keys): the Sheet units need new entries. Recommended:
  - G2.OA.3 "Operations and Algebra"
  - G3.OA.3 "Operations and Algebra"
  - G4.OA.2 "Operations and Algebra"
  - G5.OA.2 "Algebra", renamed "Operations and Algebra" and given Order of operations and Solve multi-step problems
  - PK.G.7, G5.OA.1 Ratio and G5.OA.3 Projects change strand

  New unit assessments are needed for G2, G3 and G4. The G2 Multiplication and Division A, G3 Multiplication and Division B, G4 Multiplication and Division A, G5 Four Operations and G5 Algebra assessments must be re-cut. **`units.json` mirrors the record template Sheet, so the Sheet must change first** (Tim or Claude Duet), or the change will be overwritten.

**Strand pages:**
- A new static page `lessons/intervention/operations-algebra/`, written by `build_pathways.py`.
- The strand list page and the home page's Intervention pathway show 8 strands. The intro "7 strands" wording changes in `pathways.json` `about`, `index.html` and `menus_test.js`.
- A new strand icon (I suggest "x=" or a function machine) and an "about" line: "Properties, order of operations, expressions, patterns and rules, and multi-step problems".

**Drive layout:** `drive_export.py` numbers the strands from `pathways.json`.
- Under "Intervention pathway", 03 becomes "03 Multiplication and Division" and the new strand is "08 Operations and Algebra".
- Under Assessments 2026-27 / Strand placement, it is the same.
- `drive_blocks.json` (White Rose block to Drive folder) **does not change**: the lessons stay in their White Rose block folders.
- `handoff/drive-export/drive_manifest.csv` and `drive_export_test.py` are regenerated. Nothing has been uploaded yet, so nothing on Drive needs renaming.

**Regenerate coverage:**
- `lessons/regen/coverage.py` covers Counting and Place Value only, so main needs no change.
- The `regen-strands` branch (extending Regenerate to the other strands) must add the 8th strand and drop the moved steps from Multiplication and Division. Most Operations and Algebra problems (word problems, rules and patterns) are "not yet" types for the engine.

## 6. Files and generators that change, owners, and tests

| File | How it changes | Owner, or who must merge after |
|---|---|---|
| `index.html` (`PACING` in `__data`) | New script `lessons/_kit/patch_site_ops_algebra.py`, safe to run again: moves the lessons, adds the "Operations and Algebra" unit per grade, updates unit weeks. Plus app code if the block needs a new kind or label (lesson list, unit view, strand legend "Strand 3/7" -> "/8") | Many sessions edit `index.html`: coordinator, assessment-player, tools-frame, guide3, lesson-errors. They must merge main after this lands. |
| `lessons/_kit/schedule.json` | Regenerated from the site pacing | none |
| `lessons/_kit/strands/units.json` | New Sheet units, strand changes, 8th strand in `strands` (after the record template Sheet is updated) | Sheet: Tim and Claude Duet |
| `lessons/_kit/strands/build_prereq.py` -> `prereq.json`, `prereq_review.md`, `CRITICAL_CONNECTIONS.md` | Strand of the moved steps (STRAND_D15 overrides) | none |
| `build_strand_map.py` -> `strand_map.json`; `coverage_check.py` -> `coverage.md`, `coverage_exceptions.json`; `ccss_k5.json` (strand of each standard) | Rerun | none |
| `lessons/intervention/build_pathways.py` -> `pathways.json`, strand pages, new `operations-algebra/index.html` | 8th strand, rename strand 3 | strand rollout sessions (`strand-<slug>`) read it |
| `build_intervention_units.py` -> both `intervention_units.json` copies | Rerun (lesson_unit, site_units, strand_tests) | none |
| `lessons/_kit/tests/strand_items_build.py`, `strand_items_sheet.json`, `strand_render.py` -> `strand_items.json`, `lessons/tests/strand-*` | New strand items, MDO G3 items replaced | audit-assessments (merged), papers-in-player / assessment-player (paper JSON) |
| `render_rung_test.py` -> `lessons/tests/rung-*`, `layout-rung-*.json` | Rebuild MDO rungs, build 5 new ones | assessment-player |
| `render_unit_test.py` -> `lessons/tests/<unit>/`, `unit-tests.html`, `lessons/tests/index.json` | New and re-cut unit assessments | assessment-player, weekly-quiz-pilot (CPV only, no clash) |
| `lessons/tests/forms-manifest.json`, `FORM_REPHRASED.md` | New Forms | Cowork Forms prompt (school Drive) |
| `lessons/_kit/drive_export.py` (no logic change), `handoff/drive-export/drive_manifest.csv` | Regenerate | drive-export (merged; FINAL JOB upload) |
| `lessons/_kit/handoff/team/tests/menus_test.js`, `lessonlist_test.js` | 8 strands, new block | coordinator |
| `pd-mode.html` | Names the strand; check it | coordinator |
| Not touched | `old/index.html`, `lessons/index.json`, `lessons/tests/strand-measurement`, `drive_blocks.json` | |

Tests for Phase 2:
- `menus_test.js` (0 failed)
- `lessonlist_test.js` (0 failed: units never interleave, every lesson of each pacing in exactly one block, tab counts)
- home_test
- `pacing_counts.py` (lesson counts per pacing unchanged before and after)
- the pathway checks (`build_pathways.py` and `build_intervention_units.py` run clean, `coverage_check.py` 0 open leftovers)
- `strand_check.py` gate (0 FAIL) and the Grade N Intervention layout check (0 FAIL)
- `drive_export_test.py`
- before and after screenshots

Note: this session cannot start a local web server; the classifier refuses `python3 -m http.server`. The screenshot here was taken by serving the files from disk through Playwright routing. The two page tests expect a server on a port, so Phase 2 needs either permission for the server or a small change to the tests to use the same routing.

## 7. Questions for Tim (each with a recommendation)

1. **"Like they were before":** no earlier version had these lessons at the end of the grade. The old site had them right after multiplication and division (and G5 Algebra at W19 to W22). Is the end of the grade (after Geometry or Measurement, before the Enrichment weeks) what you want? *Recommend: yes, the end of the grade, as asked.*
2. **Which lessons:** OK with the in, borderline and out list in section 3 (21 lessons)? *Recommend: as listed. Patterns on the multiplication table and G2 one-step word problems in; Multiply three numbers, Correspondence problems, G4 "Solve problems with multiplication (and division)" and G5 Mental calculations out.*
3. **Grade 1 equal sign lessons** (Compare number sentences, Missing number problems): move them too, so the strand has a Grade 1 level? *Recommend: no, keep them in Addition and Subtraction; the new strand has no K or Grade 1 level.*
4. **Ratio and Projects & Taskmaster (G5):** in the new strand? *Recommend: "Add or multiply?" in, just before function machines; Projects & Taskmaster stays last in the year and joins the new strand; the old 6.EE algebra and ratio lessons stay off the pacing.*
5. **Domain assessment:** the CCSS assessment for Operations & Algebraic Thinking now comes after multiplication and division. Keep it there and add a short Operations and Algebra check at the end, or move the whole OA domain assessment to the end? *Recommend: keep the OA domain assessment where it is, and use the new unit post-assessment as the end check.*
6. **Record template Sheet:** the new units (G2.OA.3, G3.OA.3, G4.OA.2, G5 "Operations and Algebra") must go in the Sheet first, because `units.json` copies it. OK for Claude Duet to add them? *Recommend: yes.*
7. **New strand assessment items (30) and Forms:** write them in Phase 2 with the same item rules, for you to review before the Forms are made? *Recommend: yes, items and PDFs on this branch, Forms afterwards.*
8. **Lesson list order:** fix the rule so review copies stay in their own slot (recommended), and move each review copy to the end of its week in the data? Or take review copies out of lesson slots and leave review to the warm-ups? (*Recommend: fix the rule and move reviews to the end of the week; this keeps the lesson counts.*)


# Phase 2: done (4 Dec)

Tim approved the end-of-grade block and recommendations 2 to 7 (through the coordinator). **Question 8 (the lesson-list order fix, section 4b) was not in the approval, so it is not done.** Branch `ops-algebra-strand` (draft PR #21, not merged). Main was merged in first.

## What changed

**Pacing (home page and lesson lists).** `lessons/_kit/patch_site_ops_algebra.py` patches the pacing data in `index.html`. It can be run again safely.
- The operations and algebra lessons leave the Operations & Algebraic Thinking block and form a new last block, "Operations and Algebra", before the Enrichment weeks.
- The new block is a domain block with `dom: "OA"` and `part: 2`. All its lessons carry OA standards.
- Later domains move up whole weeks, so each domain assessment stays in the same week on Standard, Priority and Essential.
- Each moved lesson sits in the same week on all three pacings.
- Lesson counts per pacing are unchanged (`pacing_counts.py`). Every lesson is in exactly one lesson-list block.
- The same edits go to `handoff/scripts/pacing.json`, and `schedule.json` is rebuilt from it. The log is in `pacing_moves.json`.
- The site's Units tab (`CURRICULUM`) gets an "Operations and Algebra" unit in each grade's OA domain: G2.OA.4, G3.OA.4, G4.OA.3, and G5.OA.2 (renamed from "Algebra").
- The block order follows the hand-checked prerequisite chains. Grade 3: Patterns on the multiplication table, Find the rule, Properties, Two-step word problems. Grade 4: Extend growing shape patterns, Find emergent features, Follow a given rule, Multi-step word problems. Lessons that were on the old site keep their old order.

**G2** (later domains move up 1 week): Number & Operations in Base Ten: W01-W09; Operations & Algebraic Thinking: W09-W12; Measurement & Data: W12-W24; Geometry: W25-W29; Operations and Algebra: W29-W30; Enrichment lessons: W30-W38

| Lesson | Standard | Priority | Essential |
|---|---|---|---|
| Solve one-step word problems using bar models | W10 -> W29 | W09 -> W29 | W09 -> W29 |
| Solve two-step word problems identifying both operations | W10 -> W30 | W09 -> W30 | W09 -> W30 |

**G3** (later domains move up 1 week): Operations & Algebraic Thinking: W01-W06; Number & Operations: Fractions: W06-W10; Number & Operations in Base Ten: W10-W18; Measurement & Data: W18-W27; Geometry: W27-W29; Operations and Algebra: W29-W30; Enrichment lessons: W30-W38

| Lesson | Standard | Priority | Essential |
|---|---|---|---|
| Patterns on the multiplication table | W05 -> W29 | W06 -> W29 | W06 -> W29 |
| Find the rule in an input-output table | W05 -> W29 | W06 -> W29 | W07 -> W29 |
| Properties of multiplication: commutative, identity and distributive | W05 -> W30 | W06 -> W30 | W06 -> W30 |
| Two-step word problems with the four operations | W06 -> W30 | W06 -> W30 | W07 -> W30 |

**G4** (later domains move up 1 week): Number & Operations in Base Ten: W01-W08; Operations & Algebraic Thinking: W08-W10; Number & Operations: Fractions: W10-W20; Geometry: W20-W24; Measurement & Data: W25-W31; Operations and Algebra: W31-W32; Enrichment lessons: W32-W38

| Lesson | Standard | Priority | Essential |
|---|---|---|---|
| Extend growing shape patterns | W10 -> W31 | W10 -> W31 | W09 -> W31 |
| Find emergent features (e.g., units digit cycle) | W09 -> W31 | W09 -> W31 | W09 -> W31 |
| Follow a given rule to extend a number pattern | W09 -> W32 | W09 -> W32 | W09 -> W32 |
| Multi-step word problems: divide and interpret the remainder | W11 -> W32 | W11 -> W32 | W11 -> W32 |

**G5** (later domains move up 2 weeks): Number & Operations in Base Ten: W01-W09; Operations & Algebraic Thinking: W09-W11; Number & Operations: Fractions: W12-W17; Measurement & Data: W18-W26; Geometry: W26-W28; Operations and Algebra: W28-W30; Enrichment lessons: W31-W38

| Lesson | Standard | Priority | Essential |
|---|---|---|---|
| Solve multi-step problems | W11 -> W28 | W10 -> W28 | not on this pacing |
| Order of operations | W11 -> W28 | W11 -> W28 | W10 -> W28 |
| Evaluate expressions with parentheses, brackets and braces | W11 -> W28 | W11 -> W28 | W11 -> W28 |
| Write and interpret numerical expressions (words to expressions, expressions to words) | W11 -> W29 | W11 -> W29 | W11 -> W29 |
| Add or multiply? | W18 -> W29 | not on this pacing | not on this pacing |
| 1-step function machines | W12 -> W29 | W12 -> W29 | W12 -> W29 |
| 2-step function machines | W12 -> W30 | not on this pacing | not on this pacing |
| Form ordered pairs from corresponding terms | W13 -> W30 | W13 -> W30 | W13 -> W30 |
| Generate two sequences using two different rules | W13 -> W30 | W13 -> W30 | W13 -> W30 |


**Lesson list (`index.html` app).**
- The new block ends with a note instead of a STOP line. The note says its CCSS assessment comes at the end of the first OA block, and that the unit post-assessment checks its lessons. Before this fix, the block showed the Geometry assessment.
- The strand legend says "Strand N/8" and "one of 8".
- The Overview lists each CCSS domain once.

**Strand data.**
- `handoff/ops-algebra-strand/sheet_mirror.py` mirrors the record template Sheet changes into `units.json` and `strand_map.json`:
  - strand 3 renamed "Multiplication and Division" (slug `multiplication-division-operations` kept);
  - strand 8 "Operations and Algebra" (`operations-algebra`) added;
  - the new units added; PK.G.7 and G5.OA.1 to G5.OA.3 moved to the new strand;
  - week windows moved up with their domains.
- The same script homes the 8 operations and algebra standards in the new strand in `ccss_k5.json`.
- `build_strand_map.py` knows 8 strands. A cell with no unit is allowed only with a "No unit at this grade" note, because the new strand has no K or Grade 1 level. Result: 0 errors.
- `unit_map` was rebuilt by its builder.
- `build_prereq.py`:
  - `OPS_ALGEBRA_KEEP` keeps the pilot strand's hand-checked links for the moved steps. Without it, steps that share a week would be reordered by White Rose block.
  - Full-chain-only steps that it keeps take the renamed strand.
- `prereq.json`: 25 steps are in Operations and Algebra with their links unchanged. 8 Multiplication and Division links change, where a moved lesson used to be in the chain.
- `coverage.md` was rebuilt. It was already out of date on main (674 steps and 29 leftovers on both).

**Intervention pathway.**
- `build_pathways.py` has 8 strands; the icon is Lucide "variable", inlined.
- New page `lessons/intervention/operations-algebra/`.
- `pathways.json` and both `intervention_units.json` copies were rebuilt.
- Operations and Algebra: PK4, Grade 2, 3, 4 and 5 Intervention, 25 steps (21 critical).
- Multiplication and Division: 77 steps.

**Assessments.**
- **Grade N Intervention:**
  - Multiplication and Division levels rebuilt (PK, K, G2 to G5).
  - New Operations and Algebra levels for G2 to G5.
  - Gates: 0 FAIL (layout WARN only).
  - **PK has no Operations and Algebra level assessment**: its two lessons are point-and-show lessons with no problem the builder can make into an item.
- **Unit assessments:**
  - New: `g2-`, `g3-`, `g4-` and `g5-operations-and-algebra`. `g5-algebra` was removed, and the paper player test now uses the new folder.
  - Rebuilt: G2.OA.1, G3.OA.1, G3.OA.2, G4.OA.1, G5.NBT.2, G5.OA.1 and G5.OA.3.
  - Gates: 0 FAIL.
- **Form pictures:** cut again for all of these, 525 items, 0 problems.
- **Strand placement items:** `strand_items_review.json` holds the 30 new Operations and Algebra items (PK and G2 to G5, Forms A and B, 3 each), every answer checked. It also holds 2 replacement Multiplication and Division G3 items. These are in the Sheet's columns, for Tim's review. No Forms have been made.

**Drive.** The manifest was regenerated: "03 Multiplication and Division" and "08 Operations and Algebra". `drive_export_test` reports 16 OK. `drive_blocks.json` is unchanged.

**Two fixes to shared tools, needed for the builds:**
- `render_unit_test.py` `built()` skips weekly quiz folders. Their `kind: quiz` files reuse unit ids, and this made `--page` crash on main.
- `paper_cutouts.js` takes port `disk`, which serves the repo from disk with no server.

## Checks

| Check | Result |
|---|---|
| menus_test | 110 passed, 0 failed |
| lessonlist_test | 3066 passed, 0 failed |
| paper_player_test | 116 passed, 0 failed |
| home_test | not in the repo; menus_test covers the home page and the strand pages |
| build_strand_map.py | 0 errors (8 warnings, as before) |
| build_prereq.py | 0 cycles, 0 chains failing; exits 1 for the same 4 "bad HAND entries" as main (unpublished common factor and multiple steps) |
| build_pathways.py, build_intervention_units.py | rerun gives the same content |
| patch_site_ops_algebra.py, sheet_mirror.py | second run changes nothing |
| pacing_counts.py | lesson counts unchanged on every grade and pacing |
| drive_export_test | 16 OK |

The local web server is refused in this session. The page tests ran unchanged, with `handoff/ops-algebra-strand/disk_server.js` preloaded (`node -r ./handoff/ops-algebra-strand/disk_server.js <test> 8851`), which serves 127.0.0.1 from disk. The coordinator will rerun both tests with a real server.

Screenshots: `before/` and `after/`. Both hold the G2 to G5 lesson lists (OA block and last block, Standard pacing) and the Intervention pathway page; `after/` also has the new strand's page. `lesson-lists.txt` in each folder lists every row.

## Not done here, for others

1. **Record template Sheet** (no access from this session): make the changes in `SHEET_CHANGES.md`, or the next export overwrites `units.json` and `strand_map.json`.
2. **Tim's review of `strand_items_review.json`**. Then:
   - add the Operations and Algebra tab, and the 2 G3 replacements in Multiplication and Division, to `strand_items_sheet.json`;
   - run `strand_items_build.py`, map the old tab name to "Multiplication and Division", and run the gate;
   - run `render_strand_test.py operations-algebra multiplication-division-operations`.

   Until then, the new strand's placement assessment shows "coming". The Multiplication and Division placement PDFs keep the old name and their G3 items 3, Two-step word problems, which is now an Operations and Algebra lesson.
3. **Google Forms** (Cowork Forms prompt; `forms-manifest.json` is not built in the repo):
   - G5.OA.2 is renamed (folder `g5-operations-and-algebra`);
   - new unit Forms for G2.OA.4, G3.OA.4 and G4.OA.3;
   - new level Forms for Operations and Algebra G2 to G5;
   - the rebuilt Multiplication and Division unit and level Forms.
4. **PD guides** (guide sessions): "7 strands" in `lessons/pd/build_pd.py`, `lessons/pd/build_quick_guides.py` and `lessons/pd/streams.html`. Not rebuilt here.
5. **Wording ("Grade N Intervention", not "rung"), already on main:**
   - the strand pages' "Rung pre-assessment" buttons (`pathway.js`);
   - the Drive folder names "NN Grade N rung" (`drive_export.py`).
6. **Already on main:** `build_pathways.py` orders tied steps by Python's hash seed, so the order changes from run to run (stable with `PYTHONHASHSEED=0`).
7. **Question 8 (section 4b):** the lesson-list review order fix waits for Tim.
8. **Other sessions** must merge main after this lands. It touches `index.html`, the strand and intervention data, and `lessons/tests/`.

## Update after merging main (stopped here at the coordinator's request)

**Done.**
- Main is merged in. `index.html` was rebuilt from main's file with `patch_site_ops_algebra.py`, which now also holds the app edits (`APP`). The pacing and Units tab data are identical to before.
- The Multiplication and Division level assessments were rebuilt on the merged code, which keeps main's PK picture fixes, and their Form pictures were cut again.
- The weekly quizzes follow the move. The G3 place value quizzes are now W10, W11 and W13, and old week files were removed. G4's first-week review was rebuilt.
- `clip_test.py` checks that every lesson keeps its paperclip: same grade, block, step and flag as on main, and each moved lesson keeps its own.

**Checks after the merge.**
- menus_test: 106 passed, 0 failed.
- lessonlist_test: 3066 passed, 0 failed.
- clip_test: 1485 passed, 0 failed.
- **home_test (new on main): 105 passed, 10 failed.**
  - On main it passes, 126 passed. The failures come from its fixed dates: it expects Grade 3 Standard Week 14 to be the Place Value unit's post-assessment day, with the Week 14 lessons and quizzes.
  - Place Value moved up one week, so that day is now Week 13. Moving the fixture by one week should fix it.
  - home_test belongs to the simplify-home session. I did not change it, because the coordinator asked me to start nothing new.

**Not done.**
- **Question 8**, the review order fix for the lesson list. Tim approved it, but the stop request arrived first.
- The home_test fixture update described above.
- The items in "Not done here, for others" above.

**Next.**
1. Update home_test's dates by one week for G3.
2. Do question 8: in `LL_PLAN`, a review copy (`st.rv`) is never a unit lesson, and the patch puts each core-week review copy last in its week. Then add the before/after totals table and G3 W12 to W15 screenshots.
3. Rerun the page tests with a real server.

## Update: question 8, review sheet (after the coordinator's go-ahead)

**Done.**
- **Question 8: review lessons go last in the week, labeled Review.** `patch_site_ops_algebra.py` does both halves and can be run again safely:
  - `order_reviews`: every review copy goes after its week's new lessons. Each week is cut at its domain assessment first, so no lesson changes block.
  - The lesson list's `maGradePlan` (`APP`): a review keeps its own slot, doesn't count toward a unit's home block, and is labeled Review.
  - Lesson counts are unchanged. Reviews pulled into a unit's run went from 136 to 0; weeks reordered by the lesson list went from 170 to 69.
  - See `review-order/TOTALS.md` (all grades and pacings) and `review-order/g3-w12-w15-before.png` / `-after.png`.
- **Paperclips:** `clip_test.py`, 1485 passed, 0 failed, after question 8 too. The clip is drawn from the lesson entry's own grade, block and step, and those move with the lesson.
- **Review sheet for Tim:** `review/` holds `review.pdf`, `review.html` and `page-<level>.png`. There is one page per level (PK4, Grade 2 to 5, plus the 2 Multiplication and Division replacements). Each item is drawn with its lesson's own picture, with the answer in red and OK / Change boxes.
- **Screenshots for Tim:** `for-tim/`:
  1. the G3 Operations and Algebra block;
  2. G3 Weeks 12 to 15 with reviews last;
  3. the Operations and Algebra intervention page.
- Main merged again (clean merge).

**Checks.**
- menus_test: 106 passed, 0 failed.
- lessonlist_test: 3057 passed, 0 failed.
- clip_test: 1485 passed, 0 failed.
- home_test: 98 passed, 6 failed. Same cause as before: its fixtures pin Grade 3 Standard Week 14 (15 Dec) as the Place Value post-assessment day, and that is now Week 13 (8 Dec). Its owner, simplify-home, needs to move those fixtures back one week.

**Still open:** the home_test fixtures; the Sheet changes (`SHEET_CHANGES.md`); building the strand placement assessments after Tim reviews the items; the Google Forms; the "7 strands" wording in the PD guides.
