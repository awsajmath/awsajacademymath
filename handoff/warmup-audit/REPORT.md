# Warm-up and homework audit and design (4 Dec)

Report and mockups only. No lesson file was changed. Everything here follows `handoff/DESIGN_RULES.md`.

- **Mockups:** `mockups/` (HTML + PNG): a Grade 2 daily warm-up, a Grade 2 homework paper, and an Intervention rung warm-up.
- **Evidence:** `current/` holds screenshots of today's sheets. `scripts/` holds the read-only scripts used for the numbers below:
  - `warmstats.py`: warm-up rows, words and pictures per grade;
  - `when.py`: spacing labels against the pacing weeks;
  - `shoot.js`: screenshots.

**Sources and copyright (Tim, 4 Dec: the site is private).** We may use and adapt White Rose (WRM) and Corbett Maths Primary 5-a-day material: their question types, structure, levels and, where they fit, their questions, rewritten to DESIGN_RULES and to beginning English. We still commit **no** Corbett or WRM PDFs or slides; we point to them by Drive location (section 8). Every mockup question names its source (section 7).

---

## Summary

1. **We already have a spaced warm-up on every lesson, but it isn't really spaced.**
   - All 934 lessons have the same 4-box warm-up (`warm4`), and every box carries a `when` label: last week, last month, last term, or fluency.
   - The labels were written by hand, lesson by lesson. They are not computed from the pacing.
   - **164 boxes** carry a label the lesson's own pacing week makes impossible, for example "last term" in week 1. That count covers only the 632 lessons whose title matched the pacing; 302 lessons did not match, so the true number is higher.
   - Priority and Essential pacing and the Intervention rungs all get the Standard-pacing warm-up, so "last week" is often wrong for them.
2. **The automatic spacing engine (`lessons/_kit/spaced.py`) is switched off, broken and bypassed.**
   - It is off by default (`SPACED=0`).
   - `python3 spaced.py --report` crashes with a TypeError in `as_warm`.
   - Even when switched on, `apply()` skips every lesson that has `warm4`, and all 934 do. So it changes nothing.
   - It is a good base to revive: it already pools every lesson problem, filters wordy ones, and picks by week window and strand.
3. **Little review of earlier grades.**
   - Only 91 of 3,736 boxes (2.4%) are labeled "earlier grade" or "last year".
   - Some boxes are below grade without saying so (for example `g5-area-of-a-right-angled-triangle` asks 3,748 + 2,563).
   - Nothing links a box to the prerequisite chains (`strands/prereq.json`) or to the coming unit's Preskills.
4. **Layout breaks several DESIGN_RULES:**
   - one wide answer box instead of one box per digit;
   - Check questions lettered A, B, C instead of continuing the numbers;
   - PK picture choices without letter circles;
   - mixed font sizes from box to box;
   - dead space;
   - an English strand tag on the student paper.
5. **Language load is already low:** 2 to 4 words per prompt on average. The longest prompts (17 to 20 words) are the word problems and "Circle the best unit" items.
6. **Recommendation: one daily "5-a-day" warm-up and one optional weekly homework page, chosen automatically.**
   - The 5 slots are fixed: fluency fact, this week, last week, earlier this year, last year (from the prerequisite chain).
   - The questions are drawn from the taught-lesson list of the student's own pacing or rung.
   - Levels are set by the grade of the content, never by pacing.
   - No separate daily mixed review: this warm-up *is* the daily mixed review. No separate weekly review paper: the Weekly quiz already has spaced review.
   - Pilot on Counting and Place Value.

---

## (a) Our current warm-ups

### What a lesson has today
Every lesson sheet, page 1 (see `current/g2-compare-numbers-to-1000.png`):
- an orange **Warm-up** band, "Do 1 and 2. Then try 3 and 4.";
- 4 boxes in a 2 × 2 grid. Boxes 1 and 2 are easier; 3 and 4 are harder;
- a small strand tag in the top-right corner;
- calculation boxes on grid paper;
- then a purple **Check: what do I already know?** band with 2 or 3 prerequisite problems lettered A, B, C.

The slides show the same boxes, with a guide per box (steps, tools, No-writing cards).

Where it comes from:
- `warm4` in each `lessons/_kit/defs/*.py`, through `finish_warm(L, WARM4, ...)` (`defs/_yb19.py`);
- `prereq` for the Check;
- the older two-sided `warm` (★ Try this / ★★ Challenge) still exists in `lessons.py` (G1 and G4 samples) and as `warm_hand` in `spaced.py`. The renderer uses `warm4`.

### Numbers (all 934 lessons, `scripts/warmstats.py`, `scripts/when.py`)

| Grade | Lessons | Words per prompt (avg) | Longest prompt (words) | Prompts with a picture | Most common box topics |
|---|---|---|---|---|---|
| PK4 | 110 | 4.2 | 11 | 100% | Number, Mass, Capacity |
| K | 119 | 3.8 | 12 | 75% | Counting, Shape, Compare |
| G1 | 127 | 3.0 | 23 | 38% | Place value, Add, Subtract |
| G2 | 149 | 2.2 | 19 | 27% | Money (70 boxes), Time, Multiply |
| G3 | 144 | 2.5 | 15 | 23% | Multiply, Money, Time |
| G4 | 150 | 2.8 | 18 | 10% | Multiply, Rounding, Fractions |
| G5 | 135 | 2.7 | 20 | 6% | Multiply, Fractions, Decimals |

**Spacing labels on the 3,736 boxes:**

| Label | Boxes |
|---|---|
| last term | 1,036 |
| fluency | 911 |
| last month | 902 |
| last week | 791 |
| earlier grade | 81 |
| last year | 10 |
| other | 5 |

**Labels against the lesson's Standard pacing week** (632 lessons matched; 302 lesson titles not in the pacing data):
- 134 "last term" boxes sit in weeks 1 to 5;
- 17 "last month" boxes sit in weeks 1 and 2;
- 13 "last week" boxes sit in week 1.

### Strengths
- **The habit is in place on every lesson:** 4 boxes, the same spot on page 1, slides that match, per-box teaching guides, and No-writing cards.
- **Short language:** command verbs ("Circle", "Count", "Write") and big numbers.
- **Picture-led in PK and K** (75 to 100% of prompts), like WRM Flashback 4 for Year 1.
- **A fluency box every day,** which keeps facts alive.
- **Some real reach-back:** G5 boxes often review G3 and G4 work, for example `g5-area-of-a-right-angled-triangle` (½ of 18, 3,748 + 2,563).
- **Mixed strands:** the 4 boxes rarely share a strand.

### Problems
1. **Spacing is hand-labeled, not scheduled.**
   - `g2-compare-numbers-to-1000` (G2 week 3) has "3 × 5" labeled *last week*, but G2 multiplication comes much later. It is really a G1 count-in-5s fact.
   - `G1_Bonds_to_10` (week 1) has last week = Fractions, last month = Place value and last term = Number line, none of them taught yet.
   - `G2_Partition_numbers_to_1000` labels 3 of its 4 boxes *last term* in the autumn.
2. **Pacing and pathway blind.**
   - A warm-up belongs to the lesson, not to the class's calendar. Priority and Essential classes reach a lesson in a different week, so "last week" points to something they did not do last week.
   - Intervention rungs reuse lower-grade lessons. A G2 student on the PK rung of G2.NBT.1 (`pk-find-9-and-10`) gets the PK classroom's warm-up (capacity, mass, shapes), not a review of what *that* student learned last week.
3. **Earlier grades are rare and unplanned.**
   - Only 2.4% of boxes are labeled "earlier grade" or "last year".
   - No box is chosen from `prereq.json` or from the coming unit's Preskills, so the warm-up does not "activate prior knowledge" for what is next.
4. **Topic balance is off.** G2 has 70 Money boxes but only 42 Place value boxes, although Place value is the first and biggest G2 unit.
5. **Many exact repeats inside a grade:** PK 284 boxes, K 331, G1 299. The same few items (count the fingers, circle the circle, count the money) come back again and again, while other strands never appear.
6. **The Warm-up and Check are 7 problems plus a page header,** all in the 5-minute launch of a 45-minute lesson (HANDOFF_STREAMS section 1). That is long for SPED students. The Check is "what do I already know?" and the warm-up is "review", but students can't see the difference.
7. **Layout against DESIGN_RULES** (screenshots in `current/`):
   - Rule 1: one wide answer box, not one box per digit, and the box moves around (beside the sum in box 2, under the words in box 3, missing on the grid-paper calculation boxes).
   - Rule 2:
     - Check problems are lettered **A, B, C**, but should continue the numbers (5, 6, 7);
     - `pk-compare-numbers-to-10` warm-up picture choices have no letter circles;
     - some boxes use "a) g b) kg c) L" choices (`G4_Numbers_to_100000`).
   - Rule 3:
     - text size jumps between boxes ("10 more than 46" is about 3 times the size of "45 + 30");
     - box 2 of the G2 page is mostly empty;
     - "square cm" on the G5 Check is oversized.
   - Rule 5: the English strand tag ("Multiplication", "Place value") is teacher information printed on the student paper. "Do 1 and 2. Then try 3 and 4." is too much reading for PK and K.
8. **Language spots.** Most prompts are short, but some boxes carry full word problems with two sentences and a question (17 to 20 words):
   - `G3_Round_to_the_nearest_100`: "A desk is 76 cm long. A mat is 48 cm long. Find how much longer the desk is.";
   - `G2_Right_angles`: "quarter turn clockwise";
   - `G5_Substitution`: "For every 1 red bead there are 4 blue beads."

   Word problems belong in lessons and quizzes, where the teacher reads them aloud, not in a 1-minute warm-up box.
9. **Consistency across grades.** PK has 1 or 2 hand rows (55 lessons) under the 4-box layout, and 58 lessons have no hand rows at all. G1 and G4 still carry the old ★/★★ two-sided warm-up in `lessons.py`. The look matches, but the logic behind each grade's boxes differs.
10. **No homework exists anywhere.** `extra.html` (Extra Practice) is lesson practice, not review. HANDOFF_STREAMS says homework "is not guaranteed, so nothing core may depend on it".

### The WRM warm-up slides in our lessons
The lessons don't embed WRM warm-up slides. The WRM **Flashback 4** decks (and Fluency Boost decks) are linked from the home page (Power Up! and Fluency Up!) and sit in each block's Drive folder. The home page tells teachers to "open every review with Flashback 4". So a class may do **both** Flashback 4 and our 4-box warm-up: two warm-ups, about 8 review questions, not planned together. See (b).

---

## (b) What WRM, our fluency curriculum and Corbett 5-a-day do well or badly for our students

### WRM Flashback 4 (sampled: Year 1 and Year 6 "00 Flashback 4" decks, Drive ids `1tG7WBOHGL3Oe0jT291FXY3gI5aSfyTa3` and `1igcoupo4rhkFuKz_34fHAPOAgdSmfnF-`)
- **Format:**
  - 4 questions a day, labeled "Week n Day n";
  - a question slide, then an answer slide;
  - by design: last lesson, last week, last unit (block) and last term.
- **Good:**
  - fixed, short and quick;
  - the Year 1 deck is almost all picture questions with the same verbs every day ("How many pears?", "Which is heavier?", "What comes next?"), ideal for beginning English learners;
  - the spacing follows the WRM order, which matches our pacing because we teach WRM small steps.
- **Bad for us:**
  - **slides only:** no student paper, no digit boxes, no read-aloud lines, no keys in our format;
  - from Year 3 up the language grows ("one-hundredth the size of half a million", "ascending order", "Write the number 8,520,650 in words"), and UK units and spelling appear (colour, rubber, £);
  - it follows the WRM calendar, not our Priority or Essential pacing, and knows nothing of the Intervention rungs;
  - it never reaches back to the year before;
  - it adds Roman numerals as an extra.

### Our fluency curriculum: Fluency Up! (Fluency Bee + Fluency Boost)
- **Format:**
  - **Fluency Bee:** daily, 10 to 15 minutes, built on WRM fluency for Years 1 to 4 (K to G3). It has slides, oral practice, a mini worksheet and pattern talk, one scheme step a day, then a revisit circuit. A class below level runs a lower year's Bee. It sits off the pacing calendar.
  - **Fluency Boost** (WRM, July 2026): one deck per block, practicing the facts that block leans on. Autumn only so far, and none for Reception.
- **Good:**
  - real number-fact automaticity, daily;
  - "start where the class's facts break down" is exactly right for SPED;
  - oral and gesture-friendly.
- **Bad for us:**
  - it runs on its own spine, so a warm-up fluency box can clash with it or repeat it;
  - there is no G4 or G5 Bee; those classes run a lower year;
  - nothing records which Bee step a class is on, so the site can't pick a matching fact.
- **Lesson for the design:** the warm-up's fluency slot should **retrieve facts the Bee has already taught** (a step or two behind the class's Bee step), not teach new facts. One teacher setting, "our Bee step", is enough.

### Corbett Maths Primary 5-a-day (sampled: Ruby, Diamond, Gold January 2026, `Math Practice` folder `1HyatuAjCsJoUATswZIBsUrAPp2uV1cnR`; Bronze September and answers, `Corbett Math Daily 5 Primary` `10HM9rROovl9BcNWGtZPVgnsNCkvM2yqP`)
Layout was inferred from the PDF text (the PDFs are scanned images), not seen as pictures.

- **Levels** (Tim's Drive labels):

  | Level | Grades |
  |---|---|
  | Ruby | K to 1 |
  | Emerald | 1 to 2 |
  | Diamond | 2 to 3 |
  | Bronze | 3 |
  | Silver | 4 |
  | Gold | 5 |

  Corbett also sells a Platinum level, not in the Drive.
- **Format:**
  - one page per calendar day (1 to 31 January), each with name, date and level;
  - **5 questions:**
    - the top row is 2 bare calculations (Diamond: "14 of 8", "53 − 17"; Gold: "35 × 21", "50% of 180");
    - then 3 mixed problems: money, time, shape, measure, data, fractions or reasoning;
  - Ruby packs 4 quick facts into the first boxes;
  - a separate answer PDF has worked answers ("14 − 6 = 8, 8 − 2 = 6").
- **Good:**
  - the same 5-box shape every day: students know the routine;
  - calculation first (a quick win), then mixed problems;
  - a wide strand mix;
  - levels that cross grades (so a G4 child can do Diamond without seeing "Grade 2");
  - worked answers.
- **Bad for us:**
  - **Not tied to any teaching order:** it is a calendar month, with no "this week" or "last week". It can't support our pacings or rungs.
  - **Heavy English:** 2 to 4 sentence word problems with many names ("Lorcan has twice as many boxes as Imogen", "Five-sevenths of the crowd were male").
  - UK money and contexts (p, £, football clubs, flapjacks).
  - Gold reaches past US G5 (negative numbers, percentages, mean, Roman numerals).
  - Few pictures above Ruby, single wide answer boxes, "Tick the box".
  - No read-aloud.

### What we take and what we leave

| From | Take | Leave |
|---|---|---|
| Corbett | 5 questions a day, the same layout daily; calculation boxes first; neutral level names that cross grades; dated pages; worked-answer key; many question *types* (missing number, number line with a gap, "write the next number", order numbers, coins) | the calendar (it is not tied to teaching); multi-sentence word problems; UK money and contexts; Gold content past G5; "Tick" |
| WRM Flashback 4 | the spacing windows (last lesson, last week, last unit, last term); the Year 1 style: picture plus one short question with a fixed verb; question-then-answer slides | Upper-year wording; Roman numerals; UK units; one calendar for every class |
| Fluency Bee and Boost | daily fact retrieval at the class's real fact level | teaching new facts in the warm-up (that is the Bee's job) |
| Our lessons | our pictures (ten frames, base-ten blocks, place value colors, hands, QR and dh money); read-aloud lines; slide guides; No-writing cards; exit tickets and You Do ★ as the item source | hand-written `when` labels |

---

## (c) Recommended design

### C1. The daily warm-up ("5-a-day")
**One paper a day, 5 numbered questions, the same 5 slots in the same places every day.** It takes about 4 minutes in the 5-minute launch.

| # | Slot | Chosen from | Why |
|---|---|---|---|
| 1 | **Fluency fact** | facts the class's Fluency Bee step has already passed (G4 and G5: the Bee year they run). A bare calculation, digit boxes, no words. | quick win; keeps facts automatic |
| 2 | **This week** | a lesson taught 1 to 4 days ago in *this class's* pacing or rung | retrieval the next day is the strongest spacing |
| 3 | **Last week or the week before** | a lesson taught 5 to 15 school days ago | the WRM "last week, last unit" window |
| 4 | **Earlier this year** | a lesson taught 4 or more weeks ago, **from a different strand** to slots 2 and 3 | long-gap spacing; mixing strands |
| 5 | **Last year or before** | an earlier-grade step from `prereq.json`: the chain of the **unit coming up next** (in the 2 weeks before it starts), otherwise the chain of the current unit | activates prior knowledge for what is next, and keeps the Preskills fresh |

Rules:
- **Early in the year** (no "last week" yet), slots 2 to 4 come from the end of the previous grade. In week 1, the warm-up is all review of last year.
- **One question per box.** No ★/★★ sides: one paper for the class. Differentiate by **level** (C3), not inside the paper.
- **Picture first where the step has one** (PK to G2 nearly always). Word problems never go in slots 1 to 3. Slot 4 or 5 may hold a one-sentence story with a picture that shows the numbers.
- **Strand tag, source and spacing are printed only on the key and the slides,** never on the student paper.
- **Check: what do I already know?** stays as today's prerequisite check, but **2 problems, numbered 6 and 7** (rule 2). The warm-up looks back; the Check looks at today. Together they still fit 5 minutes because the warm-up loses the 4th box's word problem and the instruction line.
- **Instruction bar:** "Warm-up", then icons only (pencil = write, circle = circle). No sentence.
- **Slides:** one slide per question with the read-aloud line, then an answer slide (WRM style), drawn in paper style. **Show steps** reuses the step engine.
- **Friday:** it's Weekly quiz day, so **no warm-up**. The quiz's 2 or 3 spaced questions do that job (see (d)).

### C2. Homework (optional; weekly)
HANDOFF_STREAMS says homework is not guaranteed, so **nothing core depends on it.**

- **One page a week,** sent home Monday and back Thursday.
- **6 questions:**
  - 2 from this week;
  - 1 from last week;
  - 1 from earlier this year;
  - 1 from last year;
  - 1 fluency row of 4 quick facts.
- The items are **sister items** (same type, new numbers) of things the student has already done **at least 2 days earlier** in class. Homework is practice the child can do alone, never new learning. Aim for 90% success.

**Built for beginning English learners and families who may not read English:**
- **Every question has a picture or model that can be counted** (ten frames, base-ten blocks, a number line, coins, hands). A parent can help by pointing and counting with the child, in any language.
- **The same 4 command icons** as the warm-up (write, circle, count, draw). At most one short sentence per question, from the same verb list as the lessons ("How many?", "Write the number.", "Circle the bigger number.").
- **A "Look" example strip at the top:** one worked example of this week's skill, all picture and numbers.
- **A family box with no English:**
  - a picture of a child and adult counting together;
  - a QR code to the on-site version with read-aloud, shown **only if the high-quality voice exists** (rule 6);
  - a fold-under answer strip, so a family can check without reading.
  - **Decision for Tim:** an Arabic one-line family note. The Arabic glossary is "skip for now", so this design leaves Arabic out.
- **Answer key:** the same paper, digits in red in the same boxes, plus the source and the common mistake per question.

### C3. Levels
Pacing is **not** a level. Standard, Priority and Essential are the same grade-level content at different speeds (HANDOFF_STREAMS 4.6; Essential is never "reteach"). So:
- **Level = the grade of the content**, one level per grade PK to G5 (7 levels).
- **Pacing = which lessons count as taught.** It filters the item pool, so slots 2 to 4 always come from what *this* class has actually done.
  - **Essential pacing** has fewer lessons (G2: 85 steps against 158 on Standard), so the same steps come back more often. That is good for SPED.
- **Level names:** use **neutral names that don't print a grade** on the paper, so a G5 student working at G1 level is never shown "Grade 1". Corbett does this with gem names; we could use our own (for example "Level 1" to "Level 7", or the grade colors).
  - **Decision for Tim:** the names. The mockups print "Level 3" for G2.

| Who | Level printed | Pool (slots 2 to 4) | Slot 5 (last year) | Fluency (slot 1) |
|---|---|---|---|---|
| Grade level, Standard | the student's grade | Standard steps taught so far | `prereq.json` chain of the next or current unit | the class's Bee step |
| Grade level, Priority | the student's grade | Priority steps taught so far | same | the class's Bee step |
| Grade level, Essential | the student's grade | Essential steps taught so far | same | the class's Bee step |
| Intervention rung | **the rung's grade** (for example PK rung = Level 1) | the rung's steps taught so far, in rung order at 2 days a step (`intervention_units.json`), plus earlier rungs on that pathway | the rung below, or the rung's own prerequisite chain | the Bee year the group runs |

- **Intervention paper style:** the content is the rung's grade, but the student is older.
  - Recommended: the rung's **pictures and numbers**, with **G3 to G5 answer-box size (1.2 cm) for students in G3 to G5**, and no baby art.
  - **Decision for Tim:** box size by rung grade or by student grade.
- **Within-level differentiation** is a teacher choice: give a student the level below. The selector can print any level for any day.

### C4. How the questions are chosen automatically
Revive and extend `lessons/_kit/spaced.py`. It already builds a pool of every lesson problem, removes wordy or layout-bound ones (`BAD_WORDS`, `BAD_HTML`) and picks by week window and strand.

**Steps:**
1. **Calendar per class type.** Build from `handoff/scripts/pacing.json` **for all 3 pacings** (today `build_schedule` reads Standard only), and from `strands/intervention_units.json` for each rung (2 days a step). Output: for each (grade or rung, pacing, school day), the list of steps taught so far, with dates.
2. **Item bank per step.** Pull items from these sources, in this order:
   1. that lesson's own exit ticket, You Do ★ and Check problems (our pictures and read-aloud already exist);
   2. `lessons/_kit/tests/strand_items.json` and the strand question banks (`tests/banks/*_NBT_*.py`) for Counting and Place Value;
   3. the **Regenerate** generators (decision 7) for number, picture and model types, so homework can use sister items;
   4. WRM Flashback 4 or Corbett types adapted to our style, written into the bank once and checked by a person (12 to 15 versions per type, as Tim set for word problems).

   Each item is tagged: `step`, `ccss`, `strand`, `grade`, `slot_ok` (1 to 5), `has_picture`, `source` (WRM, Corbett, Fluency, our bank, new), `reserved` (true if used on a Weekly quiz, unit or rung assessment, or Preskills).
3. **Selection:** for slot k, filter by its window, then:
   - `reserved = false`;
   - not a step used in the last 10 school days;
   - a strand not already on the paper;
   - a picture item preferred.

   The choice is seeded by (class type, date), so the same input always gives the same paper (as `spaced.py` does). Slot 5 walks `prereq.json` `requires` edges back from the next unit's first steps, preferring the steps named as that unit's **Preskills** (`preskills_cpv.json`).
4. **Fit check.** Re-use `spaced.fit` and `est_height`. Add the DESIGN_RULES checks: digit boxes for the grade, choices in option 5, nothing clipped.
5. **Output for each day:** paper, key, slides and the read-aloud lines. For each week: the homework paper and key. The key lists the source step, the slot reason ("From week 3: Partition numbers to 100") and the common mistake behind each wrong choice.
6. **Teacher controls** (on the site, no student data):
   - pick the pacing or rung;
   - set "our Fluency Bee step";
   - optionally pin a strand the class finds hard for slot 4. This is the only adaptive part, done by the teacher, never from records.

Fix while reviving `spaced.py`:
- the `as_warm` TypeError;
- the `apply()` skip on `warm4`;
- the Standard-only schedule;
- the 302 lesson titles that don't match the pacing (match by slug, not title).

### C5. How it links with the Weekly quiz and Preskills (no duplication)

| | Warm-up (daily) | Homework (weekly, optional) | Weekly quiz | Preskills (pre-assessment) and review lessons |
|---|---|---|---|---|
| Job | retrieval practice | independent practice at home | **assessment** and review, recorded | find missing earlier-grade skills before a unit, and teach them |
| Content | 5 slots (C1) | sister items of the week | 6 to 8: mostly this week, plus 2 or 3 spaced | 2 per preskill, earlier grades |
| Recorded? | no | no | yes (TEST record) | yes |
| Items | not `reserved` | not `reserved` | reserved | reserved |

- **The warm-up never reuses a quiz, assessment or Preskills item.** It may use a sister item of the same type. So when a question shows up on the quiz it is still a real check, not a remembered answer.
- **Preskills feed slot 5:**
  - in the 2 weeks before a unit, slot 5 rotates through that unit's preskills, which warms them up before the pre-assessment;
  - after the pre-assessment, slot 5 keeps the review lessons' skills alive for 2 more weeks.
- **The Weekly quiz replaces Friday's warm-up,** so there are never two spaced reviews in one day.
- **Flashback 4 becomes optional.** The 5-a-day does its job in our format. Teachers who like the WRM slides can still show them, but the home page should stop saying "open every review with Flashback 4" once the 5-a-day is live (decision for Tim).

### C6. Answer keys
- The same paper with the answer digits in **red in the same boxes** (rule 1).
- Under each question, in small teacher text:
  - the source step and when it was taught;
  - for choices, the mistake each wrong choice shows ("43 = tens and ones swapped");
  - the "if missed" move: the prerequisite lesson to reteach, from `prereq.json`, as the Check decision points already do.
- The note "Students may point, say or write" belongs on assessment keys. It is optional on warm-ups.

---

## (d) Add a daily mixed review and a weekly review?

- **Daily mixed review: yes, but it is the warm-up.** Don't add a second daily paper. Turn the 4-box warm-up into the 5-a-day above, for **both pathways**, with the calendar of the student's own pacing or rung. Time is the limit: the launch is 5 minutes of 45, and the Fluency Bee already takes 10 to 15 minutes a day. A second review would push out teaching.
- **Weekly review: no new paper.** The Weekly quiz (Tim's decision 4 and 5) is already "assessment AND review", with 2 or 3 spaced items. What we add:
  1. On quiz day the warm-up is skipped (C5).
  2. The optional weekly homework page is the review that goes home.
  3. The quiz key's spaced items say "if missed, pin this strand in slot 4 next week". That is the teacher's control in C4, which closes the loop without storing student data on the site.
- **Intervention pathway:** the same papers, built from the rung calendar.
  - The rung's Weekly quiz replaces Friday's warm-up there too.
  - The instructional assistant can run the warm-up with the Group view in a small group.

---

## (e) Build size and pilot plan

### Size (one person, the Claude build sessions)

| Piece | Work | Estimate |
|---|---|---|
| 1. Calendars | all 3 pacings plus rungs from `pacing.json` and `intervention_units.json`; match by slug | 1 day |
| 2. Revive `spaced.py` as `warmup.py` | fix the crash and the `warm4` skip; add 5 slots, the `reserved` flag and the prereq walk for slot 5 | 2 days |
| 3. Item tagging | `source` and `reserved` on lesson, bank and assessment items; CPV first | 1 to 2 days (CPV) |
| 4. Renderer | warm-up paper, key and slides (one per question plus answer) in the sheet CSS, with digit boxes and option 5 choices | 2 to 3 days (shares the digit-box paper pilot) |
| 5. Homework | weekly paper, key, "Look" strip and family box | 1 to 2 days |
| 6. Site | a "Warm-ups" tab per unit and rung: pick the pacing, Bee step and date; print the day or the week | 1 to 2 days |
| 7. Checks | DESIGN_RULES checks, layout check, menus_test, a no-reserved-items check | 1 day |
| **Pilot total** | | **about 10 to 13 days** |
| Rollout to the other 6 strands | mostly tagging and checking items | about 1 day per strand |

### Pilot: Counting and Place Value, both pathways
**Scope:**
- the 17 CPV grade-level units (149 school days on Standard: PK 49, K 38, G1 17, G2 15, G3 6, G4 17, G5 7) on all 3 pacings;
- the 21 CPV rung sequences (248 rung days).

Slots 2 to 4 may still draw from other strands already taught; the pilot limits which *papers* we build, not the item mix.

**Order:**
1. **G2.NBT.1 Place Value** (weeks 1 to 3) on Standard and Essential, plus its PK, K and G1 rungs. Show Tim 1 week of papers per track, with the mockups as the target.
2. Fix the issues Tim raises. Then the rest of CPV, together with the Weekly quiz and Preskills pilots (they share the `reserved` flag and the prereq walk).
3. A 2-week classroom try in one G2 class and one Intervention group. Measure:
   - how long the warm-up takes;
   - success per slot (from the teacher's quick count, not stored);
   - whether families used the homework.
4. Then the other strands.

---

## 7. The mockups
`mockups/`:
- `g2-warmup.html` and `.png`;
- `g2-homework.html` and `.png`;
- `rung-warmup.html` and `.png`;
- answer keys inside the same files.

Built by `mockups/build.py`, with the sheet fonts, colors and drawing rules. Boxes are 1.5 cm for G2, one per digit; choices follow option 5.

### Where each mockup question comes from
See the source table printed under each mockup's answer key (`mockups/*.html`, key section). In short:

**G2 daily warm-up.** G2 Standard pacing, week 3, Tuesday (the class taught Partition numbers to 1,000 last week and is on Compare numbers to 1,000).

| # | Slot | Question | Taught | Source |
|---|---|---|---|---|
| 1 | Fluency | 8 + 7 = | Fluency Bee Year 2 (add within 20) | Fluency curriculum (fact type); numbers new |
| 2 | This week | Find 10 more than 236 (picture: base-ten blocks) | week 3, Find 1, 10 or 100 more or less | our lesson bank (`g2-find-1-10-or-100-more-or-less` You Do type); numbers new |
| 3 | Last week | How many? Write the number (base-ten picture of 342) | week 2, Represent numbers to 1,000 | our lesson bank, Flashback 4 "What number is shown?" style |
| 4 | Earlier this year | Count in 10s: 40, 50, 60, __ (number track) | week 1, Partition numbers to 100 (G1 count in 10s, revisited) | WRM Flashback 4 Year 1 "What comes next?" type, adapted |
| 5 | Last year | Circle the bigger number: 47 or 74 (choices A, B) | G1 Compare numbers within 100 (`prereq.json` chain of Compare numbers to 1,000) | Corbett Ruby "Circle the largest number" type, adapted to option 5 with common-mistake choices |
| 6, 7 | Check | today's prerequisites (unchanged from the lesson's Check, renumbered) | | our lesson |

**G2 homework (week 3).** Six questions: Compare (×2, this week), Find 10 more (last week), Count in 10s on a number line (earlier), Bonds to 10 with a ten frame (last year), and a fluency row. Sources are listed on the key in the file.

**Intervention rung warm-up.** A G2 student on the **K rung** of G2.NBT.1, day 6. Level 2, printed with 1.2 cm boxes for an older student, as an example; box size is a decision for Tim. The sources are in the key.

---

## 8. Drive locations used (read-only)
- **Corbett Primary 5-a-day, by level:**
  - "Math Practice" folder `1HyatuAjCsJoUATswZIBsUrAPp2uV1cnR`, which holds Ruby, Emerald, Diamond, Bronze, Silver and Gold, January;
  - "Corbett Math Daily 5 Primary" `10HM9rROovl9BcNWGtZPVgnsNCkvM2yqP`;
  - "Corbett Maths Primary Bronze" `1kOT_Ld9X0cq4IzSX0TDZoLQUW3rWS5Wr`.
- **WRM Flashback 4 decks:** "00 Flashback 4.pptx" in each block folder of the shared WRM drive, for example Year 1 `1tG7WBOHGL3Oe0jT291FXY3gI5aSfyTa3` and Year 6 `1igcoupo4rhkFuKz_34fHAPOAgdSmfnF-`.

## 9. Decisions for Tim
1. The 5 slots (fluency, this week, last week, earlier this year, last year from the prerequisite chain), and **dropping ★/★★** for one paper per level.
2. Check shrinks to 2 problems, numbered 6 and 7.
3. **No warm-up on Weekly quiz day.**
4. **Level names** (neutral, no grade printed?) and **answer-box size on rung papers** (by rung grade or by student grade).
5. **Homework:** weekly one page (recommended) or daily; a fold-under answer strip; an Arabic family line or not.
6. **Flashback 4:** keep it optional and stop telling teachers to use it daily, once the 5-a-day is live.
7. **A "Fluency Bee step" setting per class,** so slot 1 matches the Bee.
8. Pilot order: G2.NBT.1 and its rungs first.
