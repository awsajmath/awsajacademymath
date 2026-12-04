# SPED and ELL audits, 4 Dec 2026: summary

Branch `audit-reports-4dec`. Report only: no lesson or assessment files were changed. Decisions are in `handoff/SPED_ELL_DECISIONS.md`.

**Scope:** 934 lessons from `lessons/_kit/lessons.py` and `lessons/_kit/defs/*.py` (674 core, 260 enrichment; 29 core lessons are not mapped to a strand). One def file does not load: `defs/g1_the_5_and_10_times_tables.py` fails its no-pencil check (We Do 4), so its live page cannot be rebuilt until it is fixed. Assessments: all `lessons/tests/*/items.json` (3,974 items, 395 multiple choice, 210 unique). Counts come from the sources, with no renders; each report says what was measured and what was estimated.

| # | Report | Decision | Main totals |
|---|---|---|---|
| 1 | [01-routine.md](01-routine.md) | 6, same routine | Slide order is the same in all 935 rendered lessons. Step **names** differ from `DESIGN_RULES.md` (Warm-up, Learn, Practice together, On your own, Check) everywhere: "Check" is step 2 today (for Tim to decide); "Exit" vs "Exit ticket"; Extra Practice tagged You Do after Exit. **No step strip** yet. 22 lessons have no Extra Practice; 7 sheets have no I Do; 166 non-PK4 lessons have short or long sections; PK4 (110) is a separate, shorter template. |
| 2 | [02-one-idea-faded-examples.md](02-one-idea-faded-examples.md) (+ `02-problem-types.csv`) | 7, one idea, faded examples | **Nearly all** lessons (927 of 934 by the detector, confirmed by hand on 10 CPV lessons) have no partly worked step. You Do averages **6.0 problem types in 7.5 problems**; 481 lessons have too little practice of one type; 516 never practice the I Do 1 type in the ★ problems. 38 strong and 21 weaker "two new ideas" candidates for Tim. |
| 3 | [03-concrete-pictures-numbers.md](03-concrete-pictures-numbers.md) | 8, concrete, pictures, numbers | 135 lessons jump to numbers (no concrete step, no picture in Learn or I Do); 63 have no picture option at all; 142 tell the teacher to use objects with no picture on that slide; 284 start I Do 1 with numbers only. |
| 4 | [04-plain-english-word-problems.md](04-plain-english-word-problems.md) | 12, plain English | 2,177 unique word problems (1,555 story problems, 622 "someone says" prompts); 1,062 have at least one flag: 367 long sentences, 152 past tense, 46 conditionals, 551 unfamiliar names, 144 hard phrases. Question verbs vary (How many / Find how many / Work out / altogether / in total). 40 rewrites with the math unchanged; the rewrites pass the same checks with 0 flags. |
| 5 | [05-answer-choices.md](05-answer-choices.md) | 15, mistake-based choices | **0 of 210** unique choice questions name the mistake in the key. **24 have no right option on the Google Form** (no `accept` value is a choice): 9 longer key wording, 8 "circle all", 5 with 2 or 3 questions in one item, 2 cut-off G5 keys that also leave out a right answer. 15 have random or missing common-mistake choices. 40 fixes with mistake names. |

## Recommended fix order

Start with **Counting and Place Value** (the pilot strand) for every content fix, then the other strands.

1. **Assessment keys before the Google Forms are built** (Audit 5): fix the 24 items with no right option (set `accept` to the exact choice, split 2-in-1 items, make "circle all" items checkbox questions, fix the cut-off G5 key). As built, these score every student wrong.
2. **Template changes, once for all lessons** (Audits 1 and 2): the DESIGN_RULES step names (Tim decides what happens to today's step-2 "Check"), the "you are here" step strip, a `given` field for partly worked We Do lines, and a `mistakes` field on choice questions printed on the key. Fix `g1_the_5_and_10_times_tables` so it builds.
3. **Counting and Place Value content** (all audits):
   - add partly worked We Do 1 and 2 and regroup You Do into blocks of one type (Audit 2);
   - add a picture to I Do 1 in the number line, rounding and large-number lessons, and pictures where notes ask for objects (Audit 3);
   - the 14 CPV word problem rewrites and the name swap table (Audit 4);
   - mistake names on every CPV choice question and new PK counting choices (Audit 5);
   - Tim decides on the CPV two-idea candidates.
4. **Lesson checker rules** so new work stays fixed: I Do 1 has a picture; We Do 1 is partly worked; ★ You Do repeats the I Do type 3 or more times; word problems pass a sentence-length, tense and name check; every choice has a mistake name.
5. **Other strands**, in this order: Addition and Subtraction; Multiplication, Division, Operations; Fractions, Decimals and Percentages; Measurement; Geometry; Statistics and Data; then Enrichment.

## Also on this branch
`handoff/weekly-quiz-pilot/`: the Week 1 weekly quiz pilot (Grade 2 Place Value, G2.NBT.1, Standard pacing) built at the coordinator's request: paper, key, items JSON and screenshots `walkthrough-week1-quiz.png` and `walkthrough-week1-key.png`.
