# Job 4: Teacher wording audit, PK4 to G5 (final)

For: handoff/teacher-wording/AUDIT.md. Report only; nothing on the site was changed. This replaces the K-G3 draft (/tmp/w/out/j4.md) and keeps its best parts, with every kept number checked again across all 935 lessons.

## Tim's decisions, 8 Dec 2026

1. **Which option:** "Yes, light touch." Option B (fix the faults, keep the structure) in every grade, PK4 to G5. Option C (one problem script) only for the K-3 Steps, inside L6. Option A (leave alone) for the guide card lines, More help and No writing access.
2. **Tier 2-3:** "redo Tier 2-3 to change task/work on prerequisite needs to access." Tier 2-3 always changes the task (smaller numbers, fewer items, one-action tool, "do the first one with me") or works on the prerequisite the student needs to get in. It never repeats the concrete steps.
3. **House word for place value:** "Exchange." It replaces swap, regroup and trade in every source and grade.
4. **Quarter or fourth:** "they need both." Both words are taught as the same thing. Which word leads is still open (see below).
5. **K-3 concrete and visual wording:** the Concrete/visual card text is lifted into the new steps and the card retires; "if they turn it off it will go back to the support tab/pill."

## Still open for Tim (Job 4)

1. **Which fraction word leads:** quarter (the site's word today, used most) or fourth (the CCSS word)? Suggested: quarter leads, with "quarter (fourth)" on first use in every G2-G5 fractions lesson.
2. **ELL frames in PK4 and K:** keep the full-sentence echo, or move to frames with a blank as in G2-G5?
3. **Teacher notes box (key N):** after the WATCH FOR bug is fixed, keep the yellow box or retire it?
4. **Is "minus" allowed** beside "take away" and "subtract"?

The "Open questions for Tim" list at the end is the original list; items 1, 2 (exchange) and 3 are answered above.

## Result in brief

- The teacher wording is built the same way in every grade, PK4 to G5: three data sources feed the same six places on screen and on paper.
- The Steps and the Guide card do different jobs. The Steps show the method; the card frames, checks and names the mistake. Keep both.
- Most grade differences are on purpose and sensible (shorter card lines in PK4 and K, the Concrete/visual card open in PK4 to G2, No writing access in PK4 to G2).
- The real faults are few and the same in every grade: mixed words for one idea, ELL lines with no usable frame, a Teacher notes box that shows concrete steps under "WATCH FOR" on 44% of slides, and Tier 2-3 lines that repeat the concrete idea instead of changing the task.
- So the structure is mostly fine as it is. Fix the faults (light touch) in every grade now.
- Merge into one problem script only where Job 1 forces new writing anyway: the K-G3 Steps, when the concrete and visual steps go in.
- Give each support one job and one sentence pattern. The five support types already exist in every grade; they just overlap.

## 1. The map: three sources, six places (all grades)

| # | Source (file) | Where the teacher sees it | Job |
|---|---|---|---|
| 1 | **Steps notes**: lessons/player/probsteps.js reads the engine, a paper's steps, else the Guide D "How to do it" list in `LESSON.guideProblems` (lessons/&lt;slug&gt;/index.html) | On the problem (projected), one step per Next | HOW: the model, step by step. Students see it. |
| 2 | **Guide card**: lessons/guide3/&lt;slug&gt;.json (SAY, ASK, LOOK FOR ✓ and ✗), drawn by guide3.js. While Steps are open, probsteps.js `stepGuide` swaps in the step's note as SAY and a made ASK ("What do we do first?") | Top of the Guide panel, always on | FRAME: launch, one check question, the answer and the likely mistake |
| 3 | **Supports under the card** (guide3.js `supports()`): the first ELL line and first Tier 2-3 line of the Guide D note; in PK4 to G2 also the Concrete/visual card, open | Under the card | CHANGE the lesson for a group |
| 4 | **More help**: the whole Guide D note, shaped by nav.js (Point, Teacher words, Students say, Do, Watch for, then "Additional supports": No writing access, ELL, Tier 2-3, Concrete/visual, If stuck) | Folded under the card | Background |
| 5 | **Teacher notes** (`LESSON.notes`, player.js; More menu, key N) | Yellow box on the slide | Old one-box summary |
| 6 | **Printed Teacher wording** (nav.js `teacherParts`) | Paper | Do / Say / Watch for / ELL and Tier 2-3 / Concrete/visual, from the Guide D note. **It never prints the Guide card lines.** |

So there are really three data sources: the Guide D note per problem, the hand-written card lines, and the old slide notes (which are built from the Guide D note by lessons/_kit/render_html.py). This is identical in PK4, K, G1, G2, G3, G4 and G5. Every lesson in every grade has a guide3 file and a Guide D note (935 of 935).

Tim asked whether the Steps wording and the guide wording do different things. They do:
- the **Steps note** is the student-facing model on the board;
- the **card while stepping** repeats that note so the teacher can talk without turning to the board (repetition by design);
- the **card's own lines** launch (SAY), check (ASK) and diagnose (LOOK ✓ / ✗);
- the **supports** change the problem for a group.

The trouble is not overlapping jobs. It is that the sources were written separately, so their words drift apart.

## 2. What exists and what shows by default, per grade

### Which sources exist (share of problems, all 21,511 problem notes)

| Source | PK4 | K | G1 | G2 | G3 | G4 | G5 |
|---|---|---|---|---|---|---|---|
| Problem notes (Guide D) | 2,002 | 2,773 | 3,013 | 3,510 | 3,416 | 3,585 | 3,212 |
| Steps list ("How to do it") | 100% | 95% | 95% | 92% | 95% | 89% | 92% |
| Guide card slides with SAY, ASK, ✓ and ✗ | 2,108 (100%) | 2,898 (100%) | 3,005 (100%) | 3,583 (100%) | 3,399 (100%) | 3,555 (100%) | 2,804 (100%) |
| ELL access | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| Tier 2-3 access | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| Watch for (+ Response) | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| Concrete (hands-on) and Visual (support card) | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| No writing access (no-pencil way) | 100% | 100% | 100% | 100% | 0% | 0% | 0% |
| If stuck | 41% | 32% | 16% | 13% | 7% | 13% | 8% |
| Teacher words (own heading) | 48% | 30% | 23% | 20% | 18% | 21% | 16% |
| Students say | 35% | 12% | 13% | 13% | 14% | 10% | 7% |
| "More ideas" in the support card | 0% | 7% | 4% | 1% | 68% | 0% | 0% |
| Teacher notes slides (key N) | 2,108 | 2,898 | 3,005 | 3,583 | 3,399 | 3,555 | 2,804 |

Where the Steps words come from (handoff/steps-audit/hits.csv, "before" pass, problems in the 161-lesson sample): the Guide D list for PK4 96%, K 91%, G1 96%, G2 86%, G3 90%, G4 86%, G5 88%. So in every grade the Steps and the Guide D "Do" list are the same words.

### What shows by default (from guide3.js, lines 342-349 and 393-411)

| Place | PK4 | K | G1 | G2 | G3 | G4 | G5 |
|---|---|---|---|---|---|---|---|
| Guide card (SAY, ASK, LOOK) | on | on | on | on | on | on | on |
| First ELL line + first Tier 2-3 line | on | on | on | on | on | on | on |
| Concrete/visual card (Concrete and Visual lines; "Full card" adds tools and Teacher words) | **open** | **open** | **open** | **open** | More help | More help | More help |
| No writing access | More help (pin to show) | same | same | same | none | none | none |
| If stuck, Watch for, Point, Teacher words | More help | same | same | same | same | same | same |
| "Say it" stem strip on the slide (stems.js) | on when the class has an ELL group | same | same | same | same | same | same |
| Print | same layout in every grade | | | | | | |

The PK4 to G2 rule is `EARLY = /^(PK|PK4|K|G1|G2)$/` in guide3.js (Tim, 5 Dec). The No writing switch defaults to off (`awsajPlayer:npSwitch`), so it sits under More help in every grade until a teacher pins it.

**Words on the panel before More help** (averages; an equation counts as one word): PK4 about 72, K 75, G1 76, G2 75, G3 40, G4 42, G5 41. The jump between G2 and G3 is the open Concrete/visual card (about 33 to 38 words). That was Tim's choice; it also means the youngest students' teachers carry the heaviest panel.

## 3. Counts per grade: length of each line

Average words per line, with the share over 8 words (the house limit for instructions) in brackets.

| Line | PK4 | K | G1 | G2 | G3 | G4 | G5 |
|---|---|---|---|---|---|---|---|
| Steps step | 4.8 (4%) | 4.3 (4%) | 4.3 (4%) | 4.4 (5%) | 4.8 (8%) | 4.5 (8%) | 4.2 (7%) |
| Steps steps per problem | 3.3 | 3.0 | 2.9 | 2.9 | 2.8 | 2.6 | 2.6 |
| Card SAY | 6.1 (7%) | 6.2 (8%) | 7.4 (30%) | 8.4 (43%) | 7.5 (30%) | 8.5 (40%) | 7.8 (31%) |
| Card ASK | 4.6 (0%) | 4.9 (0%) | 5.5 (5%) | 5.6 (9%) | 5.5 (7%) | 6.0 (10%) | 5.4 (10%) |
| Card LOOK ✓ | 7.5 (38%) | 4.8 (16%) | 5.6 (19%) | 4.9 (14%) | 5.1 (18%) | 5.3 (18%) | 6.2 (21%) |
| Card LOOK ✗ | 6.9 (18%) | 7.3 (29%) | 7.7 (35%) | 8.4 (50%) | 7.8 (41%) | 8.3 (43%) | 8.5 (47%) |
| ELL | 6.6 (18%) | 7.0 (22%) | 6.6 (19%) | 7.2 (28%) | 6.9 (25%) | 7.2 (25%) | 7.2 (27%) |
| Tier 2-3 | 7.5 (31%) | 6.9 (24%) | 6.2 (17%) | 6.6 (23%) | 6.8 (25%) | 6.6 (22%) | 6.2 (18%) |
| Concrete line | 7.8 (37%) | 8.2 (41%) | 7.6 (33%) | 8.3 (43%) | 8.1 (39%) | 8.6 (47%) | 9.2 (52%) |
| Visual line | 6.7 (19%) | 7.1 (29%) | 7.0 (25%) | 7.5 (35%) | 6.7 (24%) | 8.0 (41%) | 7.8 (41%) |
| Watch for + Response | 13.8 (96%) | 9.9 (63%) | 9.9 (62%) | 10.1 (65%) | 10.6 (71%) | 9.9 (64%) | 9.7 (60%) |
| If stuck | 19.3 | 18.1 | 18.5 | 15.5 | 16.7 | 16.9 | 15.9 |
| Teaching point (Point) | 13.4 | 10.1 | 9.9 | 10.7 | 10.8 | 11.2 | 11.1 |

What this shows:
- **Steps are short in every grade** (about 4.5 words). They already meet the 8-word rule (92% to 96% of lines).
- **The card is short in PK4 and K and longer from G1.** That matches the banded limits in lessons/guide3/check_guide3.py (PK/K: SAY 10, ASK 8; G1-G2: 14, 12; G3-G5: 18, 15). This band rule is sensible.
- **The supports have no band at all.** ELL and Tier 2-3 lines are about 7 words in PK4 and in G5 alike. Concrete lines get longer with the grade (7.8 to 9.2), the opposite of what a busy teacher needs when the numbers get bigger.
- **PK4 Watch for is the longest line in the program** (13.8 words, 96% over 8) because the Response is a full spoken script. For PK4 that may be fine (the teacher says it), but it sits in More help, not on the card.

## 4. Vocabulary drift per grade

Counted per problem note (Guide D: Steps list, supports, Watch for, Teacher words, Concrete/visual card). The slide-level check (card + note + Teacher notes together) shows the same pattern.

| Words | PK4 | K | G1 | G2 | G3 | G4 | G5 | Total |
|---|---|---|---|---|---|---|---|---|
| "hop" (house word is "jump") | 0 | 209 | 45 | **0** | 61 | 66 | 11 | 392 |
| "lots of" (house word is "groups of") | 0 | 1 | 8 | **0** | 40 | 82 | 99 | 230 |
| "swap" at all | 5 | 54 | 145 | 284 | 204 | 224 | 113 | 1,029 |
| "swap" and "exchange" in the same note | 0 | 0 | 29 | 115 | 82 | 111 | 27 | 364 |
| "regroup" | 0 | 0 | 2 | 2 | 13 | 12 | 13 | 42 |
| "minus" | 0 | 18 | 8 | 80 | 14 | 41 | 52 | 213 |
| "quarter" / "fourth" uses (Guide D) | 1 / 1 | 384 / 0 | 1,055 / 0 | 553 / 35 | 1,144 / 135 | 774 / 17 | 731 / 60 | |
| "quarter" / "fourth" uses (card SAY and ASK) | 0 / 0 | 72 / 0 | 128 / 0 | 64 / 25 | 90 / 7 | 24 / 13 | 31 / 9 | |

Patterns:
- **The program's word is "quarter"** (from White Rose). "Fourth" (the CCSS word) creeps in from G2, more in the card than in the note. Tim has not picked one yet.
- **G2 has no "hop" and no "lots of" anywhere.** It looks like G2 already had a sweep (unsure which job). That is good evidence a scripted sweep works.
- **"Swap" and "exchange" is the biggest real clash**: 364 notes use both, mostly G2 to G4. For an Arabic-speaking student, two verbs for one action is two things to learn.
- The Steps fix "hop" and "lots of" on screen only (probsteps.js line 2007, `house()`). The Guide, the supports, Teacher notes and the print still show the old words.
- **"Take away" and "subtract" together is not drift.** Tim kept vocabulary lines such as "Less means take away." (6 Dec). Do not "fix" these.

## 5. Patterns across grades

### What stays the same in every grade (good)
- The same three sources, the same six places and the same section headings (Introduce, Teaching point, How to do it, ELL access, Tier 2-3 access, Watch for, Concrete (hands-on), Visual, Teacher words).
- One ELL line and one Tier 2-3 line per problem, 100% coverage.
- A card for every slide (21,352 slides), all four lines present.
- Steps around 3 short steps per problem.
- The card ASK is a "what is / how many" question about half the time and almost never asks why (0% to 3% in every grade). The reasoning question lives in the Steps' last "Why?" step, as Tim decided (6 Dec). That is consistent and fine.
- The card SAY almost never gives the answer away (1% to 6% of slides whose answer is a number).

### What changes by grade band, for a good reason (leave alone)
- **PK4 and K**: shorter card lines (banded limits), more Teacher words and Students say, more If stuck, gestures in ELL (18%), "echo the whole sentence" ELL frames. Right for 4- and 5-year-olds.
- **PK4 to G2**: the Concrete/visual card open and the No writing access way on every problem. Right for children who cannot yet write fluently.
- **G3 to G5**: Concrete/visual under More help; fractions and decimals drawn stacked. Right, as concrete gets less useful with bigger numbers.

### Where the grades disagree for no clear reason (fix or decide)
| Difference | Numbers | Comment |
|---|---|---|
| ELL frames with a blank (the only kind the "Say it" strip shows, stems.js line 64) | PK4 22%, K 12%, G1 30%, G2 49%, G3 50%, G4 44%, G5 46% | In K the strip has a problem stem on only 1 problem in 8. PK4-K quote full sentences to echo (good for them), but the strip skips them. |
| If stuck | 41% PK4 down to 7% in G3 | G3 has the fewest, though G3 students are 2-3 years behind too. Most If stuck lines are one prerequisite repeated per lesson (1.5 to 3.6 different lines per lesson). |
| "More ideas" in the support card | 68% of G3, almost none elsewhere | One writing batch's habit. |
| Steps lines that start with their own number ("1. Count the parts: 4.") | 0 in PK4; 40 K, 146 G1, 303 G2, 233 G3, 244 G4, 236 G5 problems | Double numbering on screen (unsure how it looks; read from probsteps.js `guideSteps`, which uses each list item as it is). |
| Watch for form | "Response:" 94% PK4, 79% G5; G4-G5 also use bare quotes (8%) and "Say:" | Small, but a teacher scanning for "Response" should always find it. |
| Card ✗ vs Watch for naming the mistake | a different mistake on roughly 1 slide in 5 in every grade (unsure: word match flagged 34% to 59%; half of a 12-slide hand sample were real differences) | Example: Compare and order unit fractions (lessons/g2-compare-and-order-unit-fractions, slide 10): card ✗ "compares the denominators", Watch for "Shading the whole bar". |
| Generic card ✗ "Guesses without looking at the picture." | PK4 251 slides, K 279, other grades almost 0 | A filler line on warm-up and check slides; it diagnoses nothing. |

### Tone
The tone is the same in every grade: imperative, short, "students" or "partners" (PK4 sometimes "children"). The house labels drift slightly: the screen says "No writing access", the code and the print switch say "No-pencil", the Teacher notes say "Tier 2" where every other place says "Tier 2-3", and More help says "Additional supports" where the panel says "Supports". These are label fixes, not content fixes.

## 6. The supports

### Are they structured the same in every grade?
Yes, in structure: one ELL line, one Tier 2-3 line, a Concrete/visual card (Concrete, Visual, Teacher words), an optional If stuck, and No writing access in PK4 to G2. The differences are in content.

### Is each one doing a distinct job?

| Support | Intended job | What it actually does (all grades) |
|---|---|---|
| **ELL access** | The words to say | 79% to 88% quote words. But only 12% to 50% give a frame with a blank; 34% to 68% quote a full sentence, often the answer ("Frame: “It is obtuse.”", G4). 251 lines (about 1%) say "the stem" or "the frame" with no words at all (K 40, G1 38, G2 53, G3 61). Gesture cues: 18% in PK4 and K, 8% to 10% from G1. |
| **Tier 2-3 access** | Change the problem for students who need more support | It almost never changes the problem: only 0% to 2% give smaller numbers, fewer items or one step at a time. It mostly **names a manipulative** (74% PK4 down to 38% G5) and **repeats the Concrete lines**: half its words or more come from them in 51% (PK4), 47% (K), 48% (G1), 40% (G2), 37% (G3), 35% (G4), 35% (G5). 8% (PK4) to 32% (G1) are a bare label of 4 words or fewer ("Ten frames.", "Use the table.", "Place value table."). |
| **Concrete/visual** | Show it with objects, then a picture | Good in PK4 to G1, mixed from G2. In G4-G5 the Concrete lines are the longest in the program (8.6 to 9.2 words), 8% to 10% ask for 100 or more loose counters or cubes, and 5% to 8% of "Visual" parts are really the written method (G4, Multiply a 2-digit number by a 2-digit number, lessons/g4-multiply-a-2-digit-number-by-a-2-digit-number, slide 9: Visual is "Column method: 35 × 3 = 105"). |
| **No writing access** | How a student answers without a pencil | Distinct and clear (point, hold up, tap, build, say). PK4 is mostly "point"; K-G2 mostly "hold up". No overlap with the others. |
| **If stuck** | The prerequisite to reteach | Mostly "Reteach the prerequisite: ..." (49% to 87%), one per lesson repeated on each problem. 12% to 22% repeat the Tier 2-3 or Concrete words. |

So the overlap is mainly **Tier 2-3 repeating Concrete**. In K-G3 this gets worse once Job 1 puts concrete steps into the normal flow: Tier 2-3 would then repeat the main lesson.

### A unified support pattern (proposed, every grade)

| Support | One job | One pattern | Example |
|---|---|---|---|
| ELL | Give the words | PK4-K: "Echo: “full sentence.”" + one gesture. G1-G5: "Frame: “... ___ ...”" (a blank, never the answer) + one cue (point, gesture or picture). | "Frame: “I write ___ and exchange ___.”" (already in g4-multiply-a-2-digit-number-by-a-2-digit-number, slide 9) |
| Tier 2-3 | Change the task, not the method | One of: smaller numbers, fewer items, a tool **with one action**, or "do the first one with me". Never restate the Concrete steps. | "Use 2 ten frames. Move 1 counter at a time." |
| Concrete/visual | The objects and the picture | K-G3: becomes the concrete and visual Steps (Job 1). PK4: stays open (it is the lesson). G4-G5: stays a support; drop concrete when the numbers are too big. | "Draw 4 bars. Write 60 in each." |
| No writing | How students answer | Keep as is (mode + prompt + "correct when"). | "Show each answer with your fingers or number cards, one at a time." |
| If stuck | The prerequisite | One line per lesson part, not per problem. | "Reteach: count a group to 8, touching each one once." |

Where the current pattern is already fine: No writing access (all grades), ELL in PK4-K (echo plus gesture), and the Concrete/visual card in PK4 and K.

## 7. How the wording fits concrete, visual, abstract

### K to G3 (from the draft, checked)
- Today the abstract (written) step is the Steps run. The concrete and visual steps exist as text for every K-3 problem, but only inside the Concrete/visual card (and, by a bug, under WATCH FOR in the Teacher notes; see section 10).
- On I Do and We Do slides, few card lines or Steps name a model or manipulative: card 18% in K, 10% to 12% in G1-G3; Steps 15% in K, 9% to 13% in G1-G3.
- When Job 1 adds the concrete and visual steps, put them in the Steps list as phases (Concrete · Visual · Written), seeded from the card's Concrete and Visual lines trimmed to one action and 8 words. The card's "Teacher words" becomes the bridge line at the end of a phase ("7 needs 3 to make 10. 3 are left. 10 + 3 = 13."). The slide-level SAY / ASK / LOOK stay as they are. Each phase gets one hand-written ASK instead of the made "What do we do first?".
- The Concrete/visual card then retires in K-G3, except as the "Concrete" support button when the class switch is off.

### PK4: concrete always
- The PK4 problems are already concrete: real objects, songs, fingers, five frames ("Sing 'Five currant buns'... take 1 bun off the five frame", lessons/pk-1-less, slide 7).
- PK4 Steps are concrete actions too ("Count the yellow shells: 2. Count the pink shells: 3. Count all: 5.", lessons/pk-combine-2-groups, slide 8).
- The Visual lines (dots in a ten frame, a number track) are the bridge. The "abstract" step for PK4 is saying the sentence or holding up a numeral card, which is exactly what No writing access gives.
- So PK4 needs no Concrete switch and no new phases. Keep the card open as now. Fix only the faults below (for example Steps that say "Say the stem." without the stem).

### G4 and G5: visual, then abstract; concrete as a support
- The slides and Steps are written methods (fractions, column multiplication, decimals). Only 5% to 6% of card lines and Steps name a model.
- The Visual lines (bar models, number lines, area models) are the right "first look" for these grades. The Concrete lines are a support for a small group, and often not practical ("Make every counter 10 times bigger", lessons/g5-divide-by-a-decimal, slide 9).
- So for G4-G5: keep the Concrete/visual card under More help (as now). Trim the worst Concrete lines; relabel "Visual" parts that are really the written method; drop concrete where the numbers are too big. No new phases unless Tim later wants a "visual first" Steps run for G4-G5 (a later decision, not needed now).

## 8. Side by side: one problem per grade (hand read)

| Problem | Steps (board) | Guide card | Supports | What we see |
|---|---|---|---|---|
| **PK4** Combine 2 groups (lessons/pk-combine-2-groups, slide 8): 2 + 3 shells | Count the yellow shells: 2. / Count the pink shells: 3. / Count all: 5. / Say the stem. | SAY "I count the shells in each group." ASK "How many shells in all?" ✓ "2 here and 3 here: 5 in all." ✗ "Counts a shell twice and says 6." | ELL "Frame: “There are ___ here.”" Tier "Use real shells on 2 mats." Concrete "Put 2 mats on the table..." | Good roles and words. But the Steps tell students to "Say the stem" without showing it, and Tier 2-3 repeats the Concrete mats. |
| **K** Subtract ones using number bonds (lessons/k-subtract-ones-using-number-bonds, slide 9): 7 − 2, 17 − 2 | 7 − 2 = 5. / 17 has a full ten. / 17 − 2 = 15. | SAY "Let's find 7 − 2, then 17 − 2." ✗ "Writes 5 for 17 − 2: forgets the ten." | ELL "Partner talk: “I know 7 − 2 = 5, so 17 − 2 = 15.”" Tier "Cover the full ten first." | Well aligned. Teacher notes: the real Watch for ("Writing 5 twice") is lost; WATCH FOR shows 4 concrete steps instead. |
| **G1** Add two 2-digit numbers across a 10 (lessons/g1-add-two-2-digit-numbers-across-a-10, slide 9): 38 + 24 | Ones: 8 + 4 = 12. / Exchange: 1 ten and 2 ones. / ... | SAY "Ask yourself if you need to swap." | Tier "...swap it for a rod." Concrete "Swap 10 cubes for 1 rod." Teacher words "Do I need to make an exchange?" | **Conflict**: the lesson's key word is "exchange"; the card and supports say "swap". Three different SAY lines for one problem (card, Teacher words, card's Teacher words). |
| **G2** Compare and order unit fractions (lessons/g2-compare-and-order-unit-fractions, slide 10): 1/2 vs 1/4 | ... / 1 half is bigger. / Write >. | ASK "Which is greater, 1 half or 1 fourth?" ✗ "compares the denominators" | ELL "Frame: “1 half is greater than 1 quarter.”" (no blank) Watch for "Shading the whole bar." | Fourth vs quarter; bigger vs greater; card ✗ and Watch for name different mistakes; the ELL frame is the answer, so the "Say it" strip skips it. |
| **G3** Perimeter of polygons (lessons/g3-perimeter-of-polygons, slide 9): missing side | Add the 5 known sides: 34 cm. / 38 − 34 = 4 cm. / Check: ... | SAY "I add the sides I know, then take that from 38." | ELL "Frame: “The missing side is the perimeter minus the sides I know.”" Tier "Use a part-whole bar..." Visual "Draw a bar of 38." | Tier 2-3 repeats the Visual line. The ELL "frame" is an 11-word sentence with no blank and a third word for the action (minus). |
| **G4** Multiply a 2-digit number by a 2-digit number (lessons/g4-multiply-a-2-digit-number-by-a-2-digit-number, slide 9): 35 × 23 | (no "How to do it" for this problem) | SAY "5 × 3 is 15: write 5 and exchange 1." ✗ "Forgets to exchange: writes 75 for 35 × 3." | ELL "Frame: “I write ___ and exchange ___.”" Tier "Write the small exchanged digit." Watch for "Writing 95 for 35 × 3." Visual "Column method: ..." | Good ELL frame. But the card ✗ has a wrong number (forgetting the exchange gives 95, as Watch for says, not 75). The Teaching point says "Exchange across zero.", which does not fit 35 × 23. "Visual" is the written method. |
| **G5** 1-step function machines (lessons/g5-1-step-function-machines, slide 9): output 46, rule − 3 | (no "How to do it"; Teacher notes DO has a spoken script) | SAY "We know the output is 46, so we work backwards with the inverse." ✗ "Doing − 3 again: 46 − 3 = 43." | ELL "Pre-teach “backwards” and “inverse” with a gesture..." Tier "Trace the red arrow with a finger..." Watch for "46 − 3 = 43 (the same operation). Check: 43 − 3 is not 46." | Strong card and ELL. Tier is a real change (trace). Watch for uses "Check:" instead of "Response:". Teacher notes WATCH FOR again shows the concrete steps. |
| **G5** Divide by a decimal (lessons/g5-divide-by-a-decimal, slide 9): 3.6 ÷ 0.4 | 1. 3.6 × 10 = 36. / 2. 0.4 × 10 = 4. / ... | ASK "What is 36 ÷ 4?" | ELL "Gesture both hands moving up together." Tier "Place value chart: slide both numbers." Concrete "Make every counter 10 times bigger: 36." | Steps lines carry their own "1." (double numbering). ELL has no words. The Concrete line cannot be done with real counters; the Visual (9 jumps of 0.4, then 9 jumps of 4) is the right model here. |

The other hand-read slides (listed in Method) show the same patterns: the card is the best-written source in every grade, the supports drift, and Teacher notes show concrete steps under WATCH FOR whenever Watch for is the last heading before the support card.

## 9. Three options

### A. Keep everything as it is
- **Pros:** no cost and no risk. The structure is already unified across all seven grades. Teachers are still learning the new panel (4-5 Dec changes); more change now adds load.
- **Cons:** the faults stay. ELL students hear "swap" and "exchange" for one action (364 notes); the "Say it" strip has a problem stem for only 12% to 50% of problems; the yellow Teacher notes box shows the wrong content under "WATCH FOR" on 9,330 slides (44%); the print shows other SAY words than the screen; Tier 2-3 repeats the concrete idea.
- **Cost:** none. **Risk:** low today, but Job 1 will copy the drift into the new concrete and visual steps.

### B. Light touch: keep the structure, fix the faults
- **What:** (1) one house word list applied by script to every source (exchange, jump, groups of, and Tim's pick for quarter or fourth), with a checker; (2) fix the Teacher notes bug (one parser fix, then rebuild); (3) give a real frame to the 251 ELL lines that name a stem with no words, and to Steps lines that say "Say the stem."; (4) strip the own "1." from the Steps lines of 1,202 problems; (5) trim only the worst lines (for example Concrete lines over 15 words in G4-G5, PK4 Watch for Responses on the card if Tim wants them there); (6) print the card lines so paper matches screen; (7) unify labels (Tier 2-3, No writing access).
- **Pros:** fixes what teachers and students actually notice; mostly scripted; easy to check; nothing moves on screen.
- **Cons:** the three sources stay separate, so drift can come back unless the checker runs on every change; Tier 2-3's job is not fixed by script.
- **Cost:** small to medium. Items 1, 2, 4, 6 and 7 are scripts or small code fixes (about 1 to 2 work sessions plus Tim's word list). Items 3 and 5 need hand rewriting in batches (a few hundred lines). **Risk:** low: text only, and check_guide3.py-style checks can prove each batch.

### C. Partly merge into one problem script (the draft's recommendation)
- **What:** one script per problem (concrete, visual and written steps, each with its SAY) as the single source; Steps, the card while stepping, Teacher notes and print are built from it; slide-level SAY / ASK / LOOK and the group supports stay as separate layers.
- **Pros:** drift can no longer happen between Steps, card and print; it is the natural home for Job 1's new steps in K-G3; one place to edit.
- **Cons:** a large build (a new data format, probsteps.js, guide3.js, the nav.js print, the notes builder) across 21,511 problems; teachers must relearn where things are; for PK4 and G4-G5 there is no new writing that needs it.
- **Cost:** high if done for all grades; medium if limited to K-G3 Steps as part of Job 1. **Risk:** medium to high for all grades (player code that works today); low to medium inside Job 1, where the Steps data changes anyway.

### Verdict
B is the better call for most of the program. C pays off only where Job 1 is already rewriting the Steps (K-G3). A is right for the parts that already work well: the Guide card lines, More help and No writing access.

## 10. Recommendation per source

| Source | Recommendation | Why |
|---|---|---|
| **Steps notes** | **B in every grade now** (house words, no own "1.", place words on column steps, no "Say the stem" without the stem). **C for K-G3 only, inside Job 1**: add the Concrete and Visual phases to the same Steps list, seeded from the support card. PK4: B only. G4-G5: B only. | The Steps are short and clear already; only K-G3 needs new content. |
| **Guide card (guide3)** | **A, plus the house words.** Keep as is in every grade. Fix the few wrong lines found (for example the 75 in g4-multiply-a-2-digit-number-by-a-2-digit-number, slide 9). Replace the 530 generic "Guesses without looking at the picture." lines in PK4 and K when those lessons are next touched. | It is the best-written source: 100% coverage, banded word limits, a checker. |
| **Supports** | **B, with the unified pattern in section 6.** ELL: a real frame or echo line in every grade. Tier 2-3: change the task, never repeat Concrete; rewrite in batches, starting with K-G3 because Job 1 makes the overlap worse there. Concrete/visual: K-G3 goes into Steps (Job 1); PK4 stays open; G4-G5 stays under More help with the worst lines trimmed. No writing: A. If stuck: one per lesson part (low priority). | The five types are right; their jobs overlap. |
| **Teacher notes (key N)** | **B: fix the bug, then decide whether to keep the box.** In lessons/_kit/render_html.py, `guide_parts()` reads a heading's section up to the next `<h4>` or the end. When "Watch for" is the last heading, its section runs into the Concrete/visual card, finds that card's list items and uses them instead of the Watch for text. That is why 541 (PK4), 991 (K), 1,282 (G1), 1,701 (G2), 1,779 (G3), 1,739 (G4) and 1,297 (G5) slides show concrete steps under "WATCH FOR" (most of them cut off with "..."). Stopping the section at `<details` should fix all 9,330 at once (unsure until rebuilt and checked). | A one-line cause for the biggest single fault in the program. |
| **Print** | **B: print the card's SAY / ASK / LOOK lines** (today the print's "Say" is the Guide D Teacher words, so paper and screen say different things), and use the same labels as the screen. | Teachers prepare from paper; it should match what they see in class. |
| **More help** | **A.** | It is background, folded away, and complete. |

**One shared word list** (for B): exchange (not swap, regroup or trade); jump; groups of; greater than / less than for numbers, more / fewer for counting objects in PK4-K; "take away" as the action and "subtract" in the written step, linked by a vocabulary line; ones, tens, hundreds in the words (not stick, rod, dot); quarter or fourth (Tim to pick). A checker in the style of check_guide3.py should flag a second word for the same idea in any source of one problem, in every grade.

## 11. Before and after rewrites (real lines)

| # | Where | Before | After | Why |
|---|---|---|---|---|
| 1 | g1-add-two-2-digit-numbers-across-a-10, slide 9, card SAY | "Ask yourself if you need to swap." | "Add the ones first. Then check: 10 or more?" | One house word (exchange comes in the Steps); a goal, not a hidden question |
| 2 | pk-combine-2-groups, slide 8, Steps 4 | "Say the stem." | "Say: “2 here, 3 here. 5 in all.”" | Students see the words they are asked to say |
| 3 | g2-compare-and-order-unit-fractions, slide 10, Steps 3 | "1 half is bigger." | "1 half is greater than 1 quarter." | Same words as the stem and the card (quarter or fourth: Tim to pick) |
| 4 | g3-perimeter-of-polygons, slide 9, ELL | "Frame: “The missing side is the perimeter minus the sides I know.”" | "Frame: “38 take away ___ is ___ cm.”" | A blank, so the "Say it" strip can show it; the lesson's own action word |
| 5 | g3-perimeter-of-polygons, slide 9, Tier 2-3 | "Use a part-whole bar: 38 at the top, 34 and ? below." | "Add the sides 2 at a time. Write each total." | Changes the task instead of repeating the Visual line |
| 6 | g4-multiply-a-2-digit-number-by-a-2-digit-number, slide 9, card ✗ | "Forgets to exchange: writes 75 for 35 × 3." | "Forgets the exchanged ten: writes 95 for 35 × 3." | The number was wrong; now it matches Watch for |
| 7 | same problem, Visual | "Column method: 35 × 3 = 105 (ones row). ..." | "Draw a rectangle split 30 + 5 by 20 + 3." / "Write the 4 parts. Add them." | Visual means a picture; the column method is the written step |
| 8 | g5-divide-by-a-decimal, slide 9, ELL | "Gesture both hands moving up together." | "Gesture: both hands up together. Frame: “3.6 ÷ 0.4 is the same as ___ ÷ ___.”" | Adds the words; keeps the gesture |
| 9 | same problem, Concrete | "Put 3.6 on a place value chart with counters. Make every counter 10 times bigger: 36." | (drop; Visual only) "Draw 9 jumps of 0.4 to 3.6, then 9 jumps of 4 to 36." | Not doable with real counters; G4-G5 go visual first |
| 10 | g3-hours-minutes-and-seconds, slide 10, Watch for | "4 lots of 60." | "4 groups of 60. Count in 60s." | House word |

## Open questions for Tim

1. **Which option?** I recommend B (light touch) in every grade now, and C (one problem script) only for the K-G3 Steps, inside Job 1. Do you agree, or would you rather leave more of it as it is?
2. **House words.** Exchange or regroup (swap goes either way)? Quarter (the site's word today) or fourth (the CCSS word)? Is "minus" allowed beside "take away" and "subtract"? Once picked, a script applies them to every source in every grade.
3. **Tier 2-3's job.** Should Tier 2-3 always change the task (smaller numbers, fewer items, a tool with one action, "do the first one with me") and never repeat the concrete steps? This matters most in K-G3 once concrete is part of the normal flow.
4. **ELL frames in PK4 and K.** Keep the full-sentence echo (63% to 68% of PK4-K lines today) and let the "Say it" strip show it, or move to frames with a blank as in G2-G5?
5. **Teacher notes box (key N).** After the WATCH FOR bug is fixed, keep the yellow box, or retire it since the Guide panel and print now cover it?

## Method

- **Read (code):** lessons/player/guide3.js (default display and grade rule, lines 342-411), probsteps.js (sources, `guideSteps` lines 1953-1966, house words line 2007, `stepGuide` lines 2759-2785), nav.js (More help supports lines 533-560, print lines 640-793), nopencil.js header, stems.js (the "Say it" strip picks only frames with a blank, line 64), player.js (notes render as HTML, line 243), lessons/_kit/render_html.py (`guide_parts`, `notes_text`, lines 470-500), lessons/guide3/check_guide3.py (banded word limits).
- **Read (decisions):** handoff/SPED_ELL_DECISIONS.md (Teaching audit answers and house words, 6 Dec; house style for step wording; Concrete and visual in every K-3 problem, 7 Dec), handoff/steps-audit/AUDIT.md and hits.csv, /tmp/w/out/j4.md (the K-G3 draft) and /tmp/w/out/j1-support.md.
- **Script counts (python3 -I) over all 935 lessons:** `LESSON.guideProblems` (21,511 problem notes, excluding the lesson-level "warm" and "learn" notes), `LESSON.guideSlides` and `LESSON.notes` (21,352 slides, mapped to the guide3 files by slide number; all 935 lessons align), lessons/guide3/*.json (21,352 card slides). Word counts treat an equation as one word. The K-G3 figures from the draft were recomputed: problem counts, Steps coverage and the 5,753 K-G3 WATCH FOR slides match exactly; the vocabulary counts differ by a few (for example "swap and exchange" 226 here vs 211 in the draft) because the word patterns differ slightly. The card-to-Steps match percentages in the draft used a different word match, so I did not keep them.
- **Hand read:** 17 slides in 14 lessons: PK4 (pk-1-less 7 and 9; pk-combine-2-groups 8 and 10), K (k-fewer-more-same 7; k-subtract-ones-using-number-bonds 9), G1 (g1-add-by-making-10 9; g1-add-two-2-digit-numbers-across-a-10 9), G2 (g2-subtract-two-numbers-no-exchange 9; g2-compare-and-order-unit-fractions 10), G3 (g3-perimeter-of-polygons 9; g3-12-times-table-and-division-facts 9), G4 (g4-add-fractions-with-total-greater-than-1 8 and 10; g4-multiply-a-2-digit-number-by-a-2-digit-number 9), G5 (g5-1-step-function-machines 8 and 9; g5-divide-by-a-decimal 9). Plus a 12-slide sample to judge the card ✗ vs Watch for match, and samples of G4-G5 Tier 2-3 and ELL lines.
- **Unsure:**
  - No browser was available, so the default display, the Steps-mode card and the double numbering on screen come from reading the code, not from the screen.
  - Steps source shares come from the steps-audit sample (161 lessons), not all lessons.
  - "Tier 2-3 repeats Concrete" and "card ✗ differs from Watch for" are word-overlap measures; treat them as rough.
  - The Teacher notes root cause is from reading render_html.py and matching it to the data (every hand-read case fits); it has not been rebuilt here.
  - Why G2 has no "hop" or "lots of" (an earlier sweep is likely).
