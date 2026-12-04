# Warm-up and homework: audit and design (4 Dec)

> **Update, 4 Dec (after Tim's decisions):** the Counting and Place Value pilot is built. See section 11, "Pilot build", at the end. Tim's answers to the 10 decisions are in `handoff/SPED_ELL_DECISIONS.md` on main. The G4 and G5 fluency columns in C3b were replaced by the from-the-beginning sequences in `lessons/_kit/warmup/fluency.py`.

Report and mockups only. No lesson file was changed. The mockups follow `handoff/DESIGN_RULES.md`.

This version includes Tim's decisions from 4 Dec (now in `handoff/SPED_ELL_DECISIONS.md` on main):
- Every **lesson** has a **Warm-up** button and a **Homework** button, on the lesson page and the lesson row. The paper is the same whatever the pacing.
- Each paper has **two levels**:
  - **Support:** more pictures, smaller numbers, fewer words;
  - **Core.**

  The teacher chooses the level per student. Both levels have keys.
- The content mixes recent learning, earlier this year, and the year or years before.
- **Homework has 3 parts:**
  1. Fluency;
  2. Long-term recall across domains;
  3. Shorter-term learning from this year (prerequisites and recent lessons).
- **Warm-up layout:**
  - a **fluency block of 4 to 8 quick problems in one row** across the top, following a fluency scope and sequence;
  - then **3 or 4 larger review cards**.
- **Fluency** is grounded in research and adapted for SPED students and beginning English learners.
- **Teacher wording** uses the lessons' format.
- **Every problem has the same option buttons as the lesson problems.** The lesson code is reused.

**Folder contents:**
- `mockups/`: HTML and PNG for each page, plus `build.py` and `shoot_pages.js`.
- `current/`: screenshots of today's sheets.
- `scripts/`: the read-only audit scripts.

**Sources.** The site is private, so WRM and Corbett material may be used and adapted. No Corbett or WRM PDF or slide is committed; we point to them by Drive id (section 9).

---

## Summary

1. **Every lesson already has a 4-box warm-up, but its spacing is hand-labeled, not scheduled.**
   - 164 boxes carry a label that their lesson's pacing week makes impossible, for example "last term" in week 1.
   - Only 2.4% of boxes review an earlier grade.
   - The spacing engine `lessons/_kit/spaced.py` is off, crashes, and would skip every lesson even if it were on.
   - The layout breaks several DESIGN_RULES:
     - one wide answer box;
     - Check lettered A, B, C;
     - PK picture choices without letters;
     - mixed font sizes.
2. **The warm-up has no fluency plan.** Fluency lives in the Fluency Bee (WRM, a separate 10 to 15 minute routine). The warm-up's single "fluency" box is not tied to it. G4 and G5 have no fluency sequence of their own: they run the Year 4 Bee.
3. **Recommendation: per-lesson papers, built automatically, on two levels.**
   - **Warm-up:**
     - a **fluency row** of 4 to 8 facts, taken from the Fluency Bee scope and sequence for the current school week (mostly this week's step, plus spaced review);
     - then **4 review cards**: a recent lesson, today's prerequisite, earlier this year, and an earlier year in another domain.
     - The Check ("what do I already know?") becomes the prerequisite card.
   - **Homework:** the same 3 parts, fuller, in labeled sections:
     - Core: 8 facts, 3 this-year problems and 3 long-term problems;
     - Support: 6 facts, 3 this-year problems and 2 long-term problems.
   - **On the site:** each problem has the lesson's option buttons and teacher wording.
4. **No separate daily mixed review** (the warm-up is it), and **no separate weekly review paper** (the Weekly quiz has spaced review).
5. **Size and pilot:** about 15 to 18 days for the Counting and Place Value pilot, then about 1 day per strand.

---

## (a) Our current warm-ups

### What a lesson has today
Page 1 of every lesson sheet (`current/g2-compare-numbers-to-1000.png`) has:
- an orange **Warm-up** band, "Do 1 and 2. Then try 3 and 4.";
- 4 boxes in a 2 × 2 grid, each with a small strand tag;
- calculation boxes on grid paper;
- then the purple **Check: what do I already know?** band with 2 or 3 prerequisite problems, lettered A, B, C.

The slides show the same boxes, with a teacher guide per box.

Where it comes from:
- `warm4` in each `lessons/_kit/defs/*.py`, through `finish_warm(L, WARM4, ...)`;
- `prereq` for the Check.

### Numbers (all 934 lessons; `scripts/warmstats.py`, `scripts/when.py`)

| Grade | Lessons | Words per prompt (avg) | Longest prompt (words) | Prompts with a picture | Most common box topics |
|---|---|---|---|---|---|
| PK4 | 110 | 4.2 | 11 | 100% | Number, Mass, Capacity |
| K | 119 | 3.8 | 12 | 75% | Counting, Shape, Compare |
| G1 | 127 | 3.0 | 23 | 38% | Place value, Add, Subtract |
| G2 | 149 | 2.2 | 19 | 27% | Money (70 boxes), Time, Multiply |
| G3 | 144 | 2.5 | 15 | 23% | Multiply, Money, Time |
| G4 | 150 | 2.8 | 18 | 10% | Multiply, Rounding, Fractions |
| G5 | 135 | 2.7 | 20 | 6% | Multiply, Fractions, Decimals |

- **Spacing labels on the 3,736 boxes:**

  | Label | Boxes |
  |---|---|
  | last term | 1,036 |
  | fluency | 911 |
  | last month | 902 |
  | last week | 791 |
  | earlier grade | 81 |
  | last year | 10 |

- **Labels against the lesson's Standard pacing week** (632 lessons matched; 302 lesson titles are not in the pacing data, so the real count is higher):
  - 134 "last term" boxes sit in weeks 1 to 5;
  - 17 "last month" boxes sit in weeks 1 and 2;
  - 13 "last week" boxes sit in week 1.

### Strengths
- **The routine is on every lesson:** 4 boxes in the same place, slides that match, teacher guides per box, and No-writing cards.
- **Short language:** command verbs and big numbers. PK and K are picture-led (75 to 100%), like WRM Flashback 4 for Year 1.
- **A fluency box every day.**
- **Real reach-back in G5:** for example `g5-area-of-a-right-angled-triangle` asks ½ of 18 and 3,748 + 2,563.
- **Mixed strands:** the 4 boxes rarely share a strand.

### Problems
1. **Labels are not real spacing.**
   - `g2-compare-numbers-to-1000` (week 3) labels "3 × 5" *last week*, but G2 multiplication comes in week 9.
   - `G1_Bonds_to_10` (week 1) labels Fractions *last week*.
   - `G2_Partition_numbers_to_1000` labels 3 of its 4 boxes *last term* in the autumn.
2. **The spacing engine doesn't run.** `spaced.py` is:
   - off (`SPACED=0`);
   - broken (`--report` crashes with a TypeError in `as_warm`);
   - bypassed (`apply()` skips any lesson with `warm4`, which is all 934);
   - Standard-only (`build_schedule` reads only the Standard track).
3. **Earlier grades are rare.** Only 2.4% of boxes are labeled "earlier grade" or "last year". No box comes from the prerequisite chains (`strands/prereq.json`) or from the coming unit's Preskills.
4. **Topic balance is off.** G2 has 70 Money boxes but 42 Place value boxes. There are many exact repeats inside a grade (PK 284 boxes, K 331, G1 299).
5. **Fluency is not planned.** The "fluency" box is one hand-picked fact, not tied to the Fluency Bee step the class is on, and there is no G4 or G5 fluency sequence.
6. **Too much at once:** 4 warm-up boxes plus 3 Check problems in the 5-minute launch. The warm-up ("review") and the Check ("what do I know") look alike to students.
7. **Layout against DESIGN_RULES** (screenshots in `current/`):
   - Rule 1: one wide answer box, not one per digit, and its place moves.
   - Rule 2:
     - Check lettered A, B, C instead of continuing the numbers;
     - PK picture choices with no letter circles (`pk-compare-numbers-to-10`);
     - "a) g b) kg" choices (`G4_Numbers_to_100000`).
   - Rule 3: text size jumps between boxes, and there is dead space (G2 box 2). "square cm" is oversized (G5).
   - Rule 5: an English strand tag on the student paper. "Do 1 and 2. Then try 3 and 4." is too much reading for PK and K.
8. **Language spots:** some boxes are 2-sentence word problems of 17 to 20 words (`G3_Round_to_the_nearest_100`, `G5_Substitution`).
9. **The logic differs by grade:** PK has 1 or 2 hand rows; G1 and G4 still have the old ★/★★ warm-up in `lessons.py`.
10. **No homework exists.** HANDOFF_STREAMS: homework "is not guaranteed, so nothing core may depend on it".
11. **WRM slides overlap.** The lessons don't embed WRM warm-up slides, but the home page says "Every lesson opens with Flashback 4" and "every review opens with Flashback 4". A class may do Flashback 4 *and* our warm-up: about 8 unplanned review questions.

---

## (b) What WRM, our fluency curriculum and Corbett do well or badly for our students

### WRM Flashback 4
Sampled: the Year 1 and Year 6 "00 Flashback 4" decks, Drive `1tG7WBOHGL3Oe0jT291FXY3gI5aSfyTa3` and `1igcoupo4rhkFuKz_34fHAPOAgdSmfnF-`.
- **Format:** 4 questions a day (Week n, Day n), a question slide and then an answer slide. The 4 questions cover last lesson, last week, last unit and last term.
- **Good:**
  - fixed and quick;
  - Year 1 is picture-led with the same verbs every day ("How many pears?", "Which is heavier?").
- **Bad for us:**
  - slides only: no paper, digit boxes, read-aloud or keys;
  - Year 3+ wording grows ("one-hundredth the size of half a million", "ascending order"), with UK spelling and units;
  - it follows the WRM calendar, not our pacings or rungs;
  - it never reaches back a year.

### Our fluency curriculum: Fluency Up! (Fluency Bee + Fluency Boost)
Calendars read: "Fluency Bee Calendar & Tracker" PDFs for KG, G1, G2 and G3, Drive folder `1WbKKIWXVWir9g29u11TSQKV_IeiKk2Ss`.
- **Format:**
  - daily, 10 to 15 minutes, **one step a day** in order (Stage, Block, Step). For example, G2 runs the Year 3 Bee, 147 steps;
  - the routine is: step slides, 5 minutes oral or choral practice, a 5-minute worksheet, 2 minutes talking about the pattern;
  - after the last step comes a **revisit circuit** ("re-run the steps pupils found trickiest"): G2 weeks 33 to 39, G3 weeks 28 to 39;
  - a class below level runs a lower year's Bee.
- **The levels run by grade:**

  | Grade | Bee year | Steps |
  |---|---|---|
  | KG | Year 1 | 171 |
  | G1 | Year 2 | 170 |
  | G2 | Year 3 | 147 |
  | G3, G4 and G5 | Year 4 | 125 (G4 and G5 have no sequence of their own) |
  | PK4 | none | WRM has none for Reception |

- **Fluency Boost:** a WRM deck per block, practicing the facts that block leans on. Autumn only so far.
- **Good:**
  - a strategy-based order, very close to the research order (section C3);
  - daily practice;
  - oral and gesture-friendly;
  - "start where facts break down".
- **Bad for us:**
  - **spacing only at the end** (the revisit circuit). Within the year, a block is rarely revisited once it is done;
  - no paper retrieval in our format;
  - nothing tells the site which step a class is on;
  - no PK, G4 or G5 sequence.

### Corbett Maths Primary 5-a-day
Sampled:
- Ruby, Diamond and Gold January (the "Math Practice" folder `1HyatuAjCsJoUATswZIBsUrAPp2uV1cnR`);
- Bronze September with answers (`10HM9rROovl9BcNWGtZPVgnsNCkvM2yqP`).

The layout was inferred from the PDF text.
- **Levels:**

  | Level | Grades |
  |---|---|
  | Ruby | K to 1 |
  | Emerald | 1 to 2 |
  | Diamond | 2 to 3 |
  | Bronze | 3 |
  | Silver | 4 |
  | Gold | 5 |

  Corbett also sells Platinum, which is not in the Drive.
- **Format:**
  - one dated page per calendar day, **5 questions**: 2 bare calculations first, then 3 mixed problems;
  - Ruby packs 4 quick facts into the first boxes;
  - a separate PDF has worked answers.
- **Good:**
  - the same shape every day;
  - calculation first (a quick win);
  - a wide mix of domains;
  - levels that cross grades;
  - worked answers.
- **Bad for us:**
  - not tied to any teaching order (a calendar month);
  - heavy English: 2 to 4 sentence word problems ("Lorcan has twice as many boxes as Imogen", "Five-sevenths of the crowd were male");
  - UK money and contexts;
  - Gold goes past US G5 (negatives, percentages, mean);
  - few pictures above Ruby;
  - "Tick the box".

### Take and leave

| From | Take | Leave |
|---|---|---|
| Corbett | the same layout daily; facts first; a domain mix; worked keys; question types (missing number, number line gap, next number, order, coins, clocks) | the calendar; long word problems; UK contexts; content past G5 |
| WRM Flashback 4 | the spacing windows; picture + one short question with a fixed verb (Year 1 style); answer slides | upper-year wording; one calendar for all |
| Fluency Bee and Boost | the step order and the daily step; strategy talk; the revisit circuit | blocks that disappear until the circuit (we add spaced review in the warm-up) |
| Our lessons | our pictures, read-aloud lines, guides, the option buttons, No-writing cards, exit tickets and You Do ★ as items | hand-written `when` labels |

---

## (c) Recommended design

### C1. Buttons: where the papers live
- **Lesson row** (home page unit list): the lesson picker that today shows *Presentation*, *Student sheet*, *Extra Practice* and *Print…* gets two more tiles:
  - **Warm-up** (orange, "PDF: Core, Support, keys");
  - **Homework** (green, "PDF: Core, Support, keys").

  Each opens a small chooser:
  - **Core** / **Support** / **Key (Core)** / **Key (Support)** / **Teacher wording**;
  - a **Fluency week** dropdown (default: this school week), see C3;
  - "Print for a class": Core and Support counts, for example 12 Core + 4 Support.
- **Lesson page** (player):
  - The Contents panel keeps **Warm-up** as the first part, as now. The slides become the new warm-up: one slide for the fluency row, then one slide per review card, each with an answer slide.
  - The Print menu (Shift+P) adds **Warm-up (Core / Support / keys)** and **Homework (Core / Support / keys)**.
  - A **Homework** item appears at the end of the Contents panel, after the Exit ticket.
- **Same paper whatever the pacing:** the review cards come from the lesson. The fluency row comes from the school week (C3), which is the same for all pacings because the Bee runs off the pacing calendar.

### C2. The daily warm-up (Tim's layout)

| Part | What | Core | Support |
|---|---|---|---|
| **Quick facts row** (top, one row, labeled "Quick facts" with a ✓ __ / n self-score box) | small fact cards with joined digit boxes, from the fluency scope and sequence (C3) | 6 cards in G2. The digit spaces are shrunk from 1.5 cm to 1.2 cm so 6 cards fit on one line (DESIGN_RULES 1: shrink only to stay on one line). **Decision for Tim:** 6 cards at 1.2 cm, or 5 at 1.35 cm. 6 to 8 in G3 to G5 at 1.2 cm. | 4 cards at full 1.5 cm, each with a picture that shows the numbers (rods and cubes, two-color ten frame) |
| **Review cards** (underneath, 2 × 2, each sized to its content) | 1. **recent lesson** (1 to 3 lessons back in this unit); 2. **earlier this year** (a unit at least 4 weeks back); 3. **earlier years, another domain**; 4. **today's prerequisite** (from `prereq.json`) | numbers at grade level. The focus picture is centered and the largest thing on the card (a clock at least half the card width). An A, B, C list only for worked-out answers (a time). When the choices *are* the question ("Circle the greater number"), they are big, centered and side by side, to circle in place with no letters (DESIGN_RULES, 4 Dec). | the same skills with smaller numbers and bigger pictures; things to circle in place (two clocks, two base-10 pictures) |

- **Numbering** runs straight through: facts 1 to 6, cards 7 to 10 (rule 2).
- **Answer boxes:** Tim's joined box (DESIGN_RULES 1, Option 2): the digit spaces of one number touch inside one box with a thick border and gray dashed dividers. Keys use the same box with red digits.
- **No title band.** The orange bar is the "Quick facts" label, not a second "Warm-up" title.
- **No strand tags or sources on the student paper.** They are on the key and the teacher page.
- **The Check is merged into card 4** (today's prerequisite). This saves 2 to 3 problems in the 5-minute launch and removes the "two warm-ups" look.
  - **Decision for Tim:** merge the Check, or keep it.
- **Is this the same three-part mix as homework?** Yes, a **lighter version**: fluency (the row) + shorter-term (recent lesson and prerequisite) + long-term (earlier this year and earlier years). The homework has more of each and adds today's lesson.
- **Timing:** fluency row 2 minutes (to "Pencils down"), cards 2 minutes, go over 1 minute.
- **Early in the year,** when there is no "earlier this year" yet, card 2 comes from the previous grade's last units, so the warm-up is all review of last year. The mockup shows this: G2 week 3.

### C3. The fluency block

#### C3a. Research basis

| Research | What it says | What we do |
|---|---|---|
| IES practice guide *Assisting Students Struggling with Mathematics: Intervention in the Elementary Grades* (WWC 2021006, Fuchs et al., 2021), Recommendation 6: Timed activities | Timed activities are brief (1 to 5 minutes) and on **previously learned content**. Start with easier items (n + 1, doubles), then harder. Students need an **efficient strategy** first. Students **chart their progress** and "meet or beat" their own score (a group goal reduces pressure). Give **immediate feedback** and correct with the strategy. Fluency is also for subtasks (place value, fraction benchmarks). Recommendation 1 asks for systematic instruction with **cumulative review**. | The fluency row only uses facts the Bee has **already taught** (this week's earlier days, or older steps). 2 minutes. Students tick and write their own score: "beat your own score", no ranking. Wrong facts are fixed with the strategy (teacher wording). Grades 4 and 5 include place value and fraction "subtask" facts. |
| Strategy-based fact fluency (Baroody's three phases: counting, reasoning strategies, mastery; Van de Walle; Boaler, *Fluency Without Fear*, youcubed 2015) | Facts are learned through **reasoning strategies** in an order: subitizing and counting; bonds within 5 and 10; +1/−1, +2; doubles and near doubles; make 10; within 20; ×10, ×5, ×2; ×4 (double double), ×3, ×9; derived facts and the related ÷. Boaler warns that timed drills cause anxiety. | The Bee already follows this order (C3b). We keep its order. "Timed" means a short work window with a self-score, **never a ranked race**. Support never shows a clock. |
| Incremental rehearsal and interspersal (Burns and colleagues; for example Burns, 2005, and the 2019 incremental rehearsal versus drill comparison) | Practice a **small set of new items mixed with many known items** (about 90% known). Set size should match how fast the student learns. Spacing helps retention. | Each row has **at most 2 to 3 new-step facts**; the rest are known (spaced review). Support has 1 to 2 new facts among 4. |
| Common Core fluency targets | K: + and − within 5 (K.OA.A.5). G1: within 10 (1.OA.C.6). G2: within 20 from memory (2.OA.B.2) and within 100 (2.NBT.B.5). G3: × and ÷ within 100 (3.OA.C.7), ± within 1,000 (3.NBT.A.2). G4: multi-digit ± (4.NBT.B.4). G5: multi-digit × (5.NBT.B.5). | The year-end target of each grade is the scope's last stage, and the revisit circuit reviews it. G4 and G5 rows add the "subtask" facts their algorithms need. |

**What is different for SPED students and beginning English learners:**
- **fewer new facts at once:** 2 to 3 in Core, 1 to 2 in Support;
- **accuracy before speed:** the score is correct answers, not time;
- **pictures:** the Support level has rods, ten frames and number lines that show the numbers;
- **no words** on the fluency row: only numbers and signs. The teacher says "Ready, go";
- **self-graphing:** a small "my score" box on the paper and a chart in the student's folder;
- **the same strategy language every time** (teacher wording): "Make 10", "Double", "Count on 2";
- **No-writing access:** answer with fingers, number cards or pointing (the existing No-writing cards).

#### C3b. Scope and sequence by grade (school weeks W01 to W39)
We use the **Fluency Bee calendars** for K to G3 as they are, and propose PK4, G4 and G5. After the last step, the revisit circuit continues.

| Weeks | PK4 (proposed: WRM Reception style) | K (Bee Year 1) | G1 (Bee Year 2) | G2 (Bee Year 3) |
|---|---|---|---|---|
| W01 to W04 | subitize 1, 2, 3; count to 5 | perceptual and conceptual subitizing; composition to 5 | 6 and 7; 8 and 9; 10; comparison to 10 | how many; 100; comparison to 100 (W04) |
| W05 to W08 | 1 more and 1 less within 5; fingers to 5 | comparison to 5; 1 more and 1 less within 5; composition of 6 and 7 (W08) | addition and subtraction; 10 and a bit | comparison to 100; ± 1s; ± 10s; add through 10s (W08) |
| W09 to W14 | composition of 4 and 5; count to 10 | composition of 6 and 7, 8 and 9, and 10 | comparison to 20; 1 more and 1 less within 20; make connections; odd and even; doubles to 20 (W14) | add and subtract through 10s; bonds to 100; complements to 100; doubles to 100 |
| W15 to W20 | subitize to 5 on dice and frames; 1 more within 10 | comparison to 10; intro + and −; 1 more and 1 less within 10 | near doubles; add 2; subtract 2; add through 10 (make 10, W19 to W20) | ×2; ×10; ×5 (W19 to W20) |
| W21 to W27 | doubles to 10 (with pictures); 10 in a frame | 1 less; ±0; odd and even; doubles to 10; add 2 | subtract through 10; bonds to 20; how many (to 100); comparison to 100 | ×5; 2s, 5s and 10s; ×3; ×4 |
| W28 to W33 | bonds to 5 and to 10 | subtract 2; final facts; 10 and a bit (11 to 20) | intro × and ÷; ×2; ×10 | ×4; ×8; 3s, 4s and 8s; revisit circuit from W33 |
| W34 to W39 | revisit | comparison to 20; count in 10s, 5s, 2s; revisit circuit from W37 | ×10; ×5; revisit circuit from W37 | **revisit circuit** |

| Weeks | G3 (Bee Year 4) | G4 (proposed) | G5 (proposed) |
|---|---|---|---|
| W01 to W06 | ×5 and ×10; ×2, ×4 and ×8; 2s, 5s, 10s, 4s and 8s games | **G3 tables, consolidated:** all tables mixed (the Bee Year 4 "Consolidate facts" and games) | **tables maintenance:** all ×/÷ facts mixed; square numbers |
| W07 to W13 | ×3; ×6; ×9 | ×/÷ by 10 and 100; related facts (3 × 4 → 30 × 4, 300 × 4) | ×/÷ by 10, 100 and 1,000, including decimals |
| W14 to W20 | games for all tables so far; ×7; ×11; ×12 | ± multiples of 10, 100 and 1,000 (to support 4.NBT.B.4); bonds to 100 and to 1,000 | decimal bonds to 1 and to 10 (0.3 + 0.7; 6.4 + 3.6) |
| W21 to W27 | ×12; all-tables games; 1 and 0; make links; consolidate facts | factor pairs; multiples; ×/÷ facts to 12 × 12 with ÷ | fraction, decimal and percent benchmarks (½ = 0.5, ¼ = 0.25); equivalent fractions |
| W28 to W33 | **revisit circuit** | fraction benchmarks (½, ¼, equal to 1); rounding to estimate | mental ×: 2-digit × 1-digit by partitioning; doubling and halving (to support 5.NBT.B.5) |
| W34 to W39 | revisit circuit | revisit circuit | revisit circuit |

- A class below level runs a lower grade's sequence (as with the Bee). The teacher sets **"our fluency level"** once per class or Intervention group.
- **Decision for Tim:** the PK4, G4 and G5 columns are proposals. WRM Fluency Boost decks for the G4 and G5 blocks can supply the items.

#### C3c. How the 4 to 8 problems are chosen each day
For a fluency week W (the class's current week) and the class's level:

| Share of the row | From | Rule |
|---|---|---|
| about half ("mostly the current step") | **this week's Bee steps already taught** (days before today; Monday uses last week's last step) | never today's new step: the Bee teaches it first |
| about a quarter | **the last 1 to 2 weeks' steps** | interleaved, not blocked |
| about a quarter | **spaced older steps**: 2, 4 and 8 weeks back, plus last year's year-end target facts | expanding gaps: each block comes back at about 2, 4 and 8 weeks |

- **Core G2:** 6 facts: 3 current step, 3 spaced (last year's facts to 20). **Core G3 to G5:** 6 to 8 facts in the same proportions.
- **Support:** 4 facts: 2 current step (smaller numbers, with a picture), 2 known spaced facts.
- **New facts per row:** never more than 3 (Core) or 2 (Support).
- **The tension with incremental rehearsal:** IR works with about 90% known items. Tim's "mostly the current step" puts about 50% current-step facts in the row. These are facts the Bee has *already taught* that week, not unknown ones, so the row is mostly known facts. But for a SPED student who has not yet got the current step, 3 of 6 could be unknown. **Recommendation:** Support keeps 2 current facts in 4, and the teacher can move a student to Support until the current step is secure. Decision for Tim.
- **Mockup caveat:** the G2 week-3 current step is Bee Year 3 S1·B2 "100" (W02 to W04). I could not open the step decks, so its items (tens and ones to 100: 40 + 7, 80 + 3) are an assumption to check against the deck before the build.
- **Revisit-circuit weeks:** all review, weighted toward the steps the teacher marked "tricky" (one tick box on the site, no student data).
- **Generated:** facts are generated (not hand-written) from each step's fact family, so homework can use different facts of the same steps. The same input always gives the same row.

#### C3d. Support and Core in the fluency block
- **Core:** numbers only, 5 to 8 cards, grade box size.
- **Support:** 4 cards; smaller numbers inside the same step (30 + 20 instead of 60 + 30); a picture that shows the numbers (rods, a ten frame, crossed-out counters for subtraction); boxes at full grade size; no time pressure ("finish the row").

#### C3e. After the fluency block
Four review cards (C2): recent lesson, earlier this year, earlier years in another domain, and today's prerequisite.

### C4. Homework (three parts, labeled)
One page per lesson (send it home any day; Tim's buttons make it per lesson). Three labeled sections: **1 Facts** (orange), **2 This year** (green), **3 Before** (purple). There is a "Look" worked example at the top and a family strip at the bottom.

| Part | Core (G2) | Support (G2) | G3 to G5 Core | PK and K |
|---|---|---|---|---|
| **1 Facts** (fluency) | 8 facts | 6 facts | 8 to 10 | 4 facts with pictures |
| **2 This year:** today's lesson, a recent lesson, a prerequisite | 3 (1 + 1 + 1) | 3 (with pictures) | 3 or 4 | 2 |
| **3 Before** (long-term, different domains) | 3 (3 domains) | 2 | 3 or 4 | 2 |
| **Total** | 14 | 11 | 14 to 18 | 8 |

How the questions are chosen:
- **Part 1:** the same rule as C3c, with **different facts** from the warm-up of that day (sister facts of the same steps).
- **Part 2:**
  - a sister item of **today's lesson**, of the exit-ticket type, so it is practice of what was just taught;
  - a sister item of **one of the 1 to 3 lessons before** in the unit;
  - a **direct prerequisite** of today's lesson (`prereq.json` `requires`).
- **Part 3:**
  - items from **domains other than the lesson's**, from units **at least 4 weeks earlier on Essential pacing** (the slowest), so every class has done them;
  - and from **earlier grades**.
  - Domains rotate through the unit's lessons, so every domain comes back about every 2 to 3 weeks of homework. Power standards are preferred.
- **Never** an item reserved for the Weekly quiz, an assessment or Preskills.

**For families who don't read English:**
- every problem is countable from its picture;
- the instructions are icons (👀 look, ✏️ write, 👨‍👧 together);
- the answers are printed **upside down** at the bottom (fold under);
- a QR code to the read-aloud page appears **only if the high-quality voice exists**.
- **Decision for Tim:** an Arabic one-line note.

Homework is optional; nothing core depends on it (HANDOFF_STREAMS).

### C5. Levels, pacings and Intervention
- **Two levels per paper (Tim): Support and Core.** The teacher picks per student. Both have keys. They practice the **same skills**; Support has more pictures, smaller numbers, fewer words, fewer choices and fewer items.
- **Pacing is not a level.** The paper belongs to the lesson, so every pacing gets the same paper when it reaches that lesson. To make "recent" and "earlier this year" true for every pacing, items are taken only from lessons that come **before this lesson in all three pacings**. I checked `pacing.json`: Priority and Essential are subsets of Standard (G2: 125 and 85 of 158 steps), but **not in the same order** (G2: 19 and 5 order changes). So "before on Essential" alone is not enough; the rule is "before in every pacing that has this lesson". Lessons that are not on Essential use Standard and Priority only.
- **Intervention rungs:** a rung lesson is a lesson, so it uses **its own** Warm-up and Homework buttons (the mockup is the K lesson *Compare numbers to 20* in the K rung of G2.NBT.1).
  - The paper prints **no grade**, only the lesson title and the level.
  - The fluency row follows the group's fluency level.
  - **Decision for Tim:** answer-box size for older students on low rungs (the rung grade's size, or 1.2 cm for students in G3 to G5).

### C6. How it is built automatically
Revive `lessons/_kit/spaced.py` as `warmup.py`.

**Inputs:**
- the lesson order per pacing (`handoff/scripts/pacing.json`, all 3 tracks) and per rung (`strands/intervention_units.json`);
- `strands/prereq.json`;
- the **fluency scope and sequence** (a new `fluency_ss.json`: grade → week → Bee steps → a fact family per step);
- items from:
  1. the lesson's own exit ticket, You Do ★ and Check problems (pictures, read-aloud and guides already exist);
  2. `tests/strand_items.json` and `tests/banks/`;
  3. the Regenerate generators, for sister items;
  4. new bank items, adapted from WRM Flashback 4 and Corbett types and checked by a person.

**Tags:** `step`, `ccss`, `domain`, `grade`, `level_ok` (Support or Core), `has_picture`, `source`, `reserved`.

**Fixes while reviving it:**
- the `as_warm` crash;
- the `warm4` skip;
- the Standard-only schedule;
- match lessons by slug, not by title.

**Output per lesson** (Core, Support and keys for each): the warm-up, the homework, the slides and the teacher wording.

**Checks:**
- DESIGN_RULES (digit boxes per grade, option 5 choices, nothing clipped: the mockups use the same overflow check, `mockups/shoot_pages.js`);
- no reserved items;
- picture counts.

### C7. The same options as the lesson problems
On the site, every warm-up and homework problem shows the **same buttons as lesson problems**:
- Additional supports;
- ELL access;
- Tier 2-3 access;
- Concrete / visual access;
- No-writing access;
- Show steps;
- Show answer.

These come from the **existing lesson code**:
- `lessons/player/player.js`, `nav.js` and `aplus.js` hold "Additional supports", "ELL access", "Tier 2-3 access" and "Concrete / visual access";
- `nopencil.js` holds "No writing access" (spelled that way in the code);
- "Show answer" is in the tool files;
- **"Show steps" is not in the player on main yet.** It is on the tools-frame branch (SPED_ELL_DECISIONS, item 14), and the papers will use it once it lands;
- the guide fields `intro, steps, tools, point, ell, tier2, watch, support(concrete, visual, say)` are built by `_gd(...)`.

No new versions.
- Items taken from lesson problems keep their guides.
- New bank items get guides written in the same `_gd` format.
- Fluency facts share one guide per Bee step (strategy, tool, "say").

### C8. Teacher wording
In the lessons' format: labeled lines **STUDENTS / SAY / DO / WATCH FOR / ELL / TIER 2** (the same labels as the lesson notes, for example in `g2-compare-numbers-to-1000/index.html`), with short sentences. There is also a per-problem table: SAY, then "WATCH FOR: if stuck, say or show … (reteach)". Each mockup has a teacher page (`*-5.png`) and a "Sources and mistakes" page (`*-6.png`):
- **Launch:** "Warm-up time. Pencils ready." / "Top row: fast facts. Then the big boxes."
- **Fluency routine:**
  - "Ready, go!", 2 minutes, "Pencils down";
  - read the answers; students tick and write their score;
  - "Beat your own score" (no ranking);
  - fix errors with the strategy;
  - note facts a student counts on fingers.
- **Each review card:** a one-line SAY, then "If stuck, say or show …" with the prerequisite lesson to reteach.
- **Go over:** answer slides, Show steps for anyone who missed it. If 3 or more miss the prerequisite card, reteach it before the new lesson. Nothing is recorded (the Weekly quiz is the assessment).
- **Homework:** how to send it, the family strip (picture-based, no English), and how to check it on return.

### C9. Links with the Weekly quiz and Preskills (no duplication)

| | Warm-up | Homework | Weekly quiz | Preskills and review lessons |
|---|---|---|---|---|
| Job | retrieval practice, daily | practice at home, optional | **assessment** and review | find and fix missing earlier skills before a unit |
| Recorded | no | no | yes | yes |
| Items | not reserved | not reserved | reserved | reserved |

- The prerequisite card often hits a unit's **Preskills**. In the 2 weeks before a unit, the "earlier years" card rotates through the coming unit's preskills, which warms them up before the pre-assessment.
- **Quiz day:** the fluency row still runs; the review cards are skipped, because the quiz has its own spaced items.
  - **Decision for Tim:** skip the whole warm-up, or keep the fluency row.
- **Flashback 4** becomes optional: the home page should stop saying "every review opens with Flashback 4" and "Every lesson opens with Flashback 4" (its exact wording) (decision for Tim).

### C10. Answer keys
- The same paper with red digits in the same boxes. The right letter circle is red.
- The teacher page lists, per problem:
  - the source and when it was taught;
  - the mistake behind each wrong choice;
  - what to reteach.

---

## (d) Add a daily mixed review and a weekly review?
- **Daily mixed review: yes, and it is the new warm-up,** for both pathways. Adding another paper would cost teaching time: the launch is 5 minutes and the Bee already takes 10 to 15 minutes a day.
  - **Suggestion:** on days the warm-up runs, the Bee's 5-minute worksheet can be skipped, because the fluency row does that retrieval (decision for Tim).
- **Weekly review: no new paper.** The Weekly quiz (Tim's decisions 4 and 5) is already "assessment AND review", with 2 or 3 spaced items. The homework covers home review. The quiz key can say "if missed, mark this step tricky", which feeds the fluency revisit and the long-term cards.
- **Intervention:** the same papers through the rung lessons, run by the instructional assistant in the Group view.

---

## (e) Build size and pilot

| Piece | Estimate |
|---|---|
| Calendars for all 3 pacings and the rungs; match by slug | 1 day |
| `warmup.py` (revive `spaced.py`): slots, Essential-safe "recent", the prerequisite walk, reserved flags | 2 days |
| Fluency: `fluency_ss.json` for 7 grades (K to G3 from the Bee calendars, PK, G4 and G5 new), fact generators, the selection rule | 2 to 3 days |
| Item tagging for Counting and Place Value, plus new bank items (Support versions) | 2 days |
| Renderer: paper, keys, slides, Core and Support (digit boxes, option 5; shares the digit-box paper pilot) | 2 to 3 days |
| Homework page (3 parts, Look strip, family strip) | 1 to 2 days |
| Teacher wording and guides for new items (the `_gd` format) | 2 days |
| Site buttons (lesson row tiles, the player Contents and Print menu, the fluency week and level setting) | 1 to 2 days |
| Checks (DESIGN_RULES, overflow, no reserved items, menus_test) | 1 day |
| **Pilot total** | **about 15 to 18 days** |
| The other 6 strands | about 1 to 2 days each (tagging, Support items, guides) |

### Pilot: Counting and Place Value, both pathways
**Scope:**
- every lesson in the 17 CPV grade-level units (149 Standard days: PK 49, K 38, G1 17, G2 15, G3 6, G4 17, G5 7);
- every lesson in the 21 CPV rung sequences (248 rung days).

The review cards may still use other domains (that is the point of part 3).

**Order:**
1. **G2.NBT.1** and its PK, K and G1 rungs. Show Tim one week of papers with keys and teacher pages, against these mockups.
2. The rest of CPV, together with the Weekly quiz and Preskills pilots (shared reserved flags and the prerequisite walk).
3. A 2-week classroom try (one G2 class, one Intervention group). Measure:
   - the minutes taken;
   - fluency self-scores over time (on paper, not stored);
   - whether families used the homework.
4. Then the other strands.

---

## 7. The mockups (`mockups/`)

| File | Pages |
|---|---|
| `g2-warmup.html` | 1 Core, 2 Support, 3 Core key, 4 Support key, 5 teacher wording, 6 sources and mistakes |
| `g2-homework.html` | 1 Core, 2 Support, 3 Core key, 4 Support key, 5 teacher wording and family note, 6 sources and mistakes |
| `rung-warmup.html` | 1 Core (K lesson *Compare numbers to 20*, K rung of G2.NBT.1, no grade printed), 2 key, 3 teacher wording, 4 sources |

The PNGs are `<file>-<page>.png`. To rebuild: `python3 handoff/warmup-audit/mockups/build.py`, then `node shoot_pages.js <file>.html <file>` (it also reports any card that overflows). The pictures come from `lessons/_kit/svg.py`, so they match the lesson sheets.

### Where each G2 warm-up question comes from
Lesson *Compare numbers to 1,000*, G2 week 3. The full table is on page 6 of each file.

| # (Core) | Part | Question | Source |
|---|---|---|---|
| 1 to 3 | quick facts, current step | 40 + 7, 80 + 3, 60 + 5 | Fluency Bee Year 3 S1·B2 "100" (W02 to W04); the item type is assumed, check against the deck |
| 4 to 6 | quick facts, spaced | 8 + 7, 9 + 9, 14 − 6 | Bee Year 2 (G1): add through 10, doubles to 20, subtract through 10 |
| 7 | recent lesson | Find 10 more than 352 (base 10) | our lesson bank (*Find 1, 10 or 100 more or less*), new numbers |
| 8 | earlier this year | How many? (base-10 picture of 243) | our bank; WRM Flashback 4 "What number is shown?" type |
| 9 | earlier years, another domain | What time is it? (a big clock at 7:30; A 7:30, B 8:30, C 7:00) | adapted from Corbett Ruby "What time does the clock show?"; G1 Time |
| 10 | today's prerequisite | Circle the greater number: 58 and 85, big, circled in place | Corbett Ruby "Circle the largest number" type; G1 *Compare numbers* (`prereq.json`) |

**Support** (8 problems) has the same parts:
- facts with pictures: 30 + 4 and 20 + 5 with rods and cubes, 6 + 4 and 4 + 4 with two-color ten frames;
- 10 more than 35;
- 124 in base 10;
- two clocks to circle (3:00);
- 26 and 62 with base-10 pictures, to circle.

### Homework sources (page 6 of `g2-homework.html`)
- **Part 1:** Bee Year 3 S1·B1 to S1·B2, plus Year 2 facts to 20, spaced.
- **Part 2:**
  - today's lesson (532 ◯ 523: write <, > or = in the circle);
  - the recent lesson (100 more than 417);
  - the prerequisite (*Hundreds, tens and ones*: write 306 from a chart).
- **Part 3:**
  - G1 Time (4:30);
  - G1 Fractions (circle one half; WRM and Corbett type);
  - G1 Length (cubes long; WRM Flashback 4 Year 1 type).

---

## 8. Research sources
- IES What Works Clearinghouse (2021). *Assisting Students Struggling with Mathematics: Intervention in the Elementary Grades* (WWC 2021006); panel chaired by Lynn Fuchs (authorship from memory, not checked). **Read:** the summary PDF, Recommendation 6 (quoted in C3a) and Recommendation 1 ("systematic review of content by including a mix of previously and newly learned material within and across lessons"). https://ies.ed.gov/ncee/WWC/Docs/PracticeGuide/WWC2021006-Math-PG.pdf. Summary, including Recommendation 6 (timed activities) and Recommendation 1 (systematic instruction, cumulative review): https://ies.ed.gov/ncee/WWC/Docs/PracticeGuide/WWC-PraxGuide-Elementary-Math-Summary-508c.pdf
- Baroody, A. J., Bajwa, N. P., and Eiland, M. (2009). "Why can't Johnny remember the basic facts?" *Developmental Disabilities Research Reviews* 15(1), 69 to 79 (cited in the IES guide's references; not opened). The three phases (counting, reasoning strategies, mastery) are summarized in Manitoba Education, *Numeracy Counts*: https://www.edu.gov.mb.ca/k12/cur/math/numeracy_counts/pdf/may16.pdf, and in the Everyday Mathematics facts-strand review: https://www.mheducation.com/unitas/school/explore/research/em-review-literature-for-facts-strand.pdf
- Van de Walle, J. A., Karp, K. S., and Bay-Williams, J. M. *Elementary and Middle School Mathematics: Teaching Developmentally*, the chapter on basic fact fluency (from memory; the strategy order in C3a is Tim's list, which matches the Bee).
- Boaler, J. (2015). *Fluency Without Fear*. youcubed, Stanford: https://www.youcubed.org/evidence/fluency-without-fear/ (URL not opened).
- Incremental rehearsal for math facts: Burns, M. K. (2005), and later studies (a 2019 comparison with traditional drill found in a search, PubMed 31045406: https://pubmed.ncbi.nlm.nih.gov/31045406/; abstract not opened); Tucker and Burns, *Incremental Rehearsal*: https://nj.dyslexiaida.org/wp-content/uploads/sites/18/2025/10/Tucker-and-Burns-CQ_44_6.pdf
- Common Core State Standards, fluency: K.OA.A.5, 1.OA.C.6, 2.OA.B.2, 2.NBT.B.5, 3.OA.C.7, 3.NBT.A.2, 4.NBT.B.4, 5.NBT.B.5.

## 9. Drive locations used (read-only)
- **Corbett Primary 5-a-day:**
  - "Math Practice" `1HyatuAjCsJoUATswZIBsUrAPp2uV1cnR` (Ruby, Emerald, Diamond, Bronze, Silver, Gold, January);
  - "Corbett Math Daily 5 Primary" `10HM9rROovl9BcNWGtZPVgnsNCkvM2yqP`;
  - "Corbett Maths Primary Bronze" `1kOT_Ld9X0cq4IzSX0TDZoLQUW3rWS5Wr`.
- **WRM Flashback 4:** "00 Flashback 4.pptx" in each block folder, for example Year 1 `1tG7WBOHGL3Oe0jT291FXY3gI5aSfyTa3` and Year 6 `1igcoupo4rhkFuKz_34fHAPOAgdSmfnF-`.
- **Fluency Bee Calendar & Tracker** PDFs: folder `1WbKKIWXVWir9g29u11TSQKV_IeiKk2Ss` (KG `1B3vIcMp6UQa3N5yTf3OXagSg-5aIgycO`, G1 `1DXWVRX5PHzGyP5A8NH5uLcqXpwHDp4LE`, G2 `1nreq4gI_o9vsYcUSGBS_oEr4xf141wjw`, G3 `1m0mQ5v8MsoUIgX4leHJeAR8Pa3OCD2k7`).

## 10. Decisions for Tim
1. **Quick facts row: 6 cards at 1.2 cm, or 5 at 1.35 cm (G2 Core).**
2. **Fluency row by school week** (the same for all pacings, matching the Bee), with a "fluency level" setting per class or group. The alternative is by the lesson's Standard week.
3. **The PK4, G4 and G5 fluency sequences** proposed in C3b.
4. **Merge the Check** ("what do I already know?") into the warm-up's prerequisite card.
5. **Quiz day:** skip the whole warm-up, or keep the fluency row only.
6. **Skip the Bee's 5-minute worksheet** on warm-up days (the fluency row does that retrieval).
7. **Homework counts:** Core 8 + 3 + 3, Support 6 + 3 + 2. Answers upside down at the bottom; an Arabic family line or not.
8. **Rung papers:** no grade printed (recommended); box size for older students.
9. **Flashback 4:** optional; stop telling teachers to open every review with it.
10. **Pilot order:** G2.NBT.1 and its rungs first.
11. **Answer-box style:** the mockups use the joined box (Option 2) from DESIGN_RULES 1.
12. **Rule check:** "Which is longer?" with pencils side by side (DESIGN_RULES 2, circle in place). For lengths, pencils one above the other with their ends lined up compare better. The rung mockup follows the rule as written; Tim may want an exception for length.

---

## 11. Pilot build: Counting and Place Value (4 Dec, after Tim's decisions)

### What is built (branch `warmup-audit`; no lesson file changed)

**`lessons/_kit/warmup/`:** a new engine. It replaces `spaced.py`, which is left untouched and unused.
- **`fluency.py`** and **`fluency_ss.json`:** the fluency scope and sequence for PK4 to G5, by school week.
  - K to G3 follow the Bee calendars.
  - PK4, G4 and G5 are the approved drafts. **G4 and G5 start from the beginning:** bonds and addition, then subtraction, then × and ÷, then ×/÷ by 10 and 100. Division facts are written **three ways, mixed**: 12 ÷ 3, the fraction bar, and the long division bracket.
  - `quick_facts()` builds the row (Core 6, Support 4): about half the current step (already taught; on Monday that means last week's step), the rest spaced at 1, 2, 4, 8 and 16 weeks back plus last year's facts. At most 3 current-step facts on Core and 2 on Support. Revisit weeks are all review.
  - The teacher can set a lower fluency level (another grade's sequence).
  - Core shows numbers only. Support adds a picture that shows the numbers.
- **`data.py`:** the calendars for **all 3 pacings**.
  - `taught_before()` is a step taught before this lesson in **every** pacing that has it (the pacings reorder steps).
  - It covers the CPV unit steps and rung steps: 147 lessons, all matched to a pacing week.
- **`items.py`:** structured question generators (prompt, picture as SVG, answer, choices, read-aloud, mistakes, teacher SAY and "if stuck").
  - **11 CPV skills,** picked from the lesson title: how many, compose, 1/10/100 more or less, compare, order, number line, count on, partition, round, × powers of 10, odd one out.
  - **6 other domains** for long-term recall: time, shape, length, half, add and subtract, arrays.
  - "Which is longer?" is lined up on Support and the easier grades, and offset on Core (decision 10).
- **`scheduler.py`:** per lesson and level.
  - **Warm-up:** Quick facts, then recent lesson, earlier this year (another strand when possible, otherwise the end of last year), an earlier year in another domain, and today's prerequisite (the old Check, decision 4).
  - **Homework:** Facts (Core 8, Support 6), This year (today, recent, prerequisite) and Before (Core 3, Support 2, different domains).
  - Everything is seeded by slug, so the output is stable.
- **`render.py`:** for each lesson, `handoff/warmup-audit/pilot/papers/<slug>/` gets:
  - `warmup.html` and `homework.html`, each with 6 pages: Core, Support, Core key, Support key, teacher wording, sources and mistakes;
  - `warmup-core.json`, `warmup-support.json`, `homework-core.json` and `homework-support.json`: the items in the paper player's generic shape (`awsaj-paper/1`, `handoff/assessment-player/PAPER_ITEM_FORMAT.md`). Key-only fields: answer, paper_answer, mistakes.
  - It also writes `pilot/index.html`, the button mockup.
- **`pilot/check_pages.js`:** an overflow check on every paper. The final run: **294 papers, 0 problems.**

**Rules applied:**
- joined dashed digit boxes at the grade size, shrunk only to keep a fact row on one line;
- numbering runs straight through;
- circle-in-place for compared things, A/B/C only for times;
- the focus picture is big and centered;
- **no grade printed** on student pages (decision 8): the same paper serves the class and the rung, and the boxes follow the lesson's level;
- no strand tags on student pages;
- the full warm-up on quiz day (decision 5);
- no Arabic line, and answers upside down on the homework (decision 7).

### Run it
```
cd lessons/_kit
python3 -m warmup.fluency        # writes fluency_ss.json
python3 -m warmup.render         # all 147 CPV lessons (about 2 s), or: python3 -m warmup.render <slug> ...
cd ../../handoff/warmup-audit/pilot && NODE_PATH=$(npm root -g) node check_pages.js papers
```

### Screenshots (`pilot/screens/`)
For each sample, page 1 is Core, page 2 is Support and page 5 is the teacher page:
- `g2-compare-numbers-to-1000-warmup-*` and `-homework-*`;
- `k-compare-numbers-to-20-*` (a K rung step of G2.NBT.1);
- `pk-compare-numbers-to-10-*`;
- `g4-round-within-100000-*`;
- `g5-powers-of-10-*` (division three ways in the Quick facts row);
- `index.png` (the buttons).

### Limits and next steps
- **Item variety:** each CPV skill is one generator with number ranges by grade and level. They are correct and stable, but plainer than the lesson problems.
  - **Next:** pull the lesson's own exit-ticket and You Do items in as sister items (the existing guides and pictures come with them).
- **The `reserved` flag is not enforced yet,** because the Weekly quiz and Preskills items don't exist as data yet. Add it when they do.
- **The item JSON follows `PAPER_ITEM_FORMAT.md`** (awsaj-paper/1). Extra fields the player can ignore: `display` (fraction-bar or long-division-bracket for the G4 and G5 division facts), `fluency`, `part`, `layout`.
- **Answer boxes are drawn locally** in `render.py`, Option 2 style. Swap in the shared component from `answer-boxes-joined` once it's merged.
- **PK and K homework:** 6 (Core) or 4 (Support) facts in one row, not 8 or 6. With 2 cm boxes and pictures, 8 + 3 + 3 doesn't fit one page. **Tim to confirm.**
- **Fluency week:** the static papers use the lesson's Standard week. Once wired to the site, the row follows the school week of the print date (decision 2).
- **Fluency step contents** come from the Bee calendar block names; the step decks weren't opened. Check a few against the decks.
- **Teacher wording** is template-based per skill, in the lesson labels (STUDENTS / SAY / DO / WATCH FOR / ELL / TIER 2).
- **Site wiring** (lesson row tiles, player Contents and Print entries) is left for later, as asked. `pilot/index.html` shows where the buttons go.

### Update after review (4 Dec)
- **Quick facts rows are one coherent step.** Each row now shows:
  - mostly the class's current step (Core 4 of 6, Support 3 of 4; homework 6 of 8 and 4 of 6);
  - plus spaced review from at most 2 earlier steps of the same sequence.

  The rows never repeat a fact or show a turn-around pair (6 + 4 and 4 + 6), and never reach a step the class hasn't got to. G4 and G5 never borrow G3's tables. Division facts cycle through the three forms in order.
  - A check over every grade, week, day and level found 0 repeats and 0 short rows.
- **Even rows:** every fact in a row shares one box size and one font size. Fact cards are sized to their content.
- **Commas** sit on the divider line inside the joined box.
- **No dead space:** the 4 warm-up cards fill the page, and the focus picture grows to fill its card.
- **Show steps** in the player data: each item has `steps` (one short line per press, in order, with the number change beside it; the last step states the answer) and `steps_detail` (`{text, change}`), from `lessons/_kit/warmup/steps.py` (DESIGN_RULES 4b).
- **Division in three forms:** the sample pages show the ÷ sign, the fraction bar and the long division bracket in one row. They are in `pilot/samples/g4-round-within-100000-week25/` and `pilot/samples/g5-powers-of-10-week10/` (printed for a division week), with screenshots `screens/sample-*`.
- **Tim's answers:**
  - PK and K homework at 6 + 3 + 3 (Core) and 4 + 3 + 2 (Support) is approved.
  - The lesson row is Option A: a 4-part switch (Warm-up | Lesson | Exit ticket | Homework, Lesson selected by default). Tapping a part pops up PDF, Slides and Print. `pilot/index.html` now shows this; screenshot `screens/index.png`.
- **Overflow check:** 294 lesson papers, 0 problems. The G4 week-25 homework sample still pushes its family strip down by a few millimeters; that is a known item.
