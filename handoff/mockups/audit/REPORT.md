# Accuracy audit: lesson assessments and No-writing support cards

Date: 4 Dec 2026. Report only; no repo files were changed. Scripts and their output were left in the auditing session's scratchpad, which is temporary. They are not in the repo.

**Scope:**
- 142 assessment forms with 3,974 items under `lessons/tests/` (unit, rung and strand);
- 506 `lessons/*/cards.html` files, plus `lessons/cards/master*.html` and `nopencil_guide.html`;
- 10,989 unique No-writing specs (`data-np` in `lessons/*/index.html`).

**Method:** scripted checks (Python) on `items.json`, the key and student HTML, and the specs. Then 54 rendered `paper/*.png` cut-outs were viewed by eye.

**Severity:**
- **wrong answer:** a correct answer is marked wrong, or the key is false;
- **misleading:** confusing, or the item can't be answered as printed;
- **cosmetic:** looks wrong but doesn't change marking.

## Summary

| Area | Checked | Problems |
|---|---|---|
| 1. Math in answer keys (answer_full, key paper, equations) | 3,974 items; every equation evaluated | 0 arithmetic errors |
| 1b. Google Form keys (items.json answer/accept) | 3,974 items | 61 problem groups (about 150 items with standard, priority, essential and rung copies) |
| 2. Key paper vs items.json | 142 key and 142 student papers | 0 missing items; 0 answer leaks; about 12 choice items with no circled option (cosmetic) |
| 3. Multiple choice: one correct option, and the key points to it | all choice items | 9 groups where the key is not one of the choices |
| 4. Prompt numbers vs picture | 3,974 items; 65 clocks; 54 PNGs viewed | 3 groups (old answer line, old bar label, missing blanks) |
| 5. Grade fit | 3,974 items | 0 above grade; 196 items with only below-grade codes; 1 casing slip |
| 6. Wording | all HTML and items.json | "test" about 15,600 times in 1,219 files; 0 em dashes; 0 "TA"; UK words in 5 places; 3 grammar slips |
| 7. No-writing cards | 10,989 specs; 1,459 step answers recomputed; 299 card clocks; 421 spec clocks | 3 wrong math card answers; about 30 wrong, meaningless or half-right position answers in PK |
| 8. Cut-outs viewed | 54 PNGs | 1 serious (no blanks, 12 items); 5 cosmetic |

## A. Google Form keys (items.json answer and accept)

The key papers and answer_full are correct for every item here. The auto-marked Form key is what would mark a right answer wrong. A `*` in an id means the same item in the standard, priority and essential versions, where they exist.

**Fix for the whole section:** regenerate `answer` and `accept` from `paper_answer` and `answer_full`, keeping decimals and choice words. Then re-run the check.

### A1. Digits split, answer garbled or cut off (wrong answer)

| Item(s) | Keyed now | Should be |
|---|---|---|
| G2_OA_1-*-pre-6 | "6; 3; 1; 8 (or…" | the products and totals from answer_full |
| G2_OA_1-*-pre-7, RUNG_mdo_G2-rung-pre-6 | "4; 5; 2; 0, 5; 4; 20" | 4; 5; 20; 5; 4; 20 |
| G2_OA_1-*-3 | "5 columns of 2. 5; 2; 10" | 5; 2; 10 |
| G3_OA_2 priority and essential pre-6 and post-6, RUNG_mdo_G3 pre-6 and post-6 | "2; 0. 20; 14" and "2; 8. 28; 7" | 20; 14 and 28; 7 |
| G4_NBT_1-*-5, RUNG_cpv_G4 pre-4 and post-4 | "5; 530; 80" | the full ordered list |
| RUNG_mdo_G2-rung pre-4 and post-4 | "…6; 0 and 10…" | 60 and 10 |
| K_OA_1-*-post-2 | "7; 6; 1; and 7; 1; 6" | two separate accepted answers |
| G1_MD_2-*-pre-4, RUNG_measurement_G1-rung-post-2 | "C; ,; A" | C; A; B |
| G2_MD_1-*-pre-6 and post-6 | "2; · about 5" | 2; 5 |
| RUNG_geometry_G2-rung-pre-4 | "6; , 12; , 8" | 6; 12; 8 |
| RUNG_measurement_G5-rung-post-2 | "150; . 1.5 m" | 150; 1.5 |
| G5_OA_3-standard pre-1 and post-1 | "(2 + 4) × 4, 48 ÷", cut off | add the missing 30 − 3 × 2 |

Also:
- **Empty parts to remove:**
  - RUNG_geometry_G2 pre-5 and post-5;
  - RUNG_geometry_G4-rung-post-6;
  - G1_G_3-priority pre-6 and post-6 ("5; ; 3").
- **Stray periods:**
  - G4_OA_1-*-7 and its RUNG_mdo_G4 copy ("7.; 7");
  - G3_OA_2-essential-post-6 ("24.; 24; 16");
  - K_OA_3-standard-pre-4 ("10.; 10").

### A2. Money decimals cut off (wrong answer)
- G5_OA_3-standard pre-2, pre-3, post-2 and post-3: keyed 27 and similar. Should be 27.50, accepting 27.5.
- RUNG_mdo_G5 pre-8 and post-8: keyed 32 and 47. Should be 32.50 and 47.50.

### A3. Wrong value (wrong answer)

| Item(s) | Keyed now | Should be |
|---|---|---|
| G2_MD_1-*-pre-4, RUNG_measurement_G2-rung-pre-4 | "200" | `<` |
| G4_NBT_1-*-pre-4 and post-4 | "12,000" or "13,000" | `>` |
| G1_NBT_1-standard pre-6 and post-6, RUNG_cpv_G1 pre-5 and post-5 | "17" | the symbol (see C2) |
| G4_NBT_2-*-pre-4 and post-4 | estimate 8,066 | 8,000 |
| G3_MD_2-essential-pre-2 | 4 | 12 (a 3 × 4 grid) |
| G3_OA_2-standard-post-8 (probably also priority-post-7) | second blank 7 | 70 |
| G5_OA_2-*-2 | "4" or "6" | the expression |
| G1_G_3-standard-pre-6 | "2" | quarter |
| G4_NF_1-essential-post-5 | "1" | (check) |
| G4_MD_3-standard-pre-1, RUNG_measurement_G4-rung-pre-1 (line plot) | "1" | the real value, or set the item to paper |

### A4. Key not one of the choices (wrong answer)

| Item(s) | Problem | Fix |
|---|---|---|
| G2_OA_2-*-4 | keyed 5 or 4 | "plate" |
| G4_OA_1-*-pre-5 | keyed "11, 14" | "Alternate" |
| K_G_1-*-pre-3, pre-5 and pre-6, RUNG_geometry_K-rung-pre-5 | keyed "4 sides" or "4 sticks" | "square" |
| G1_G_1-standard-post-6, RUNG_geometry_G1-rung-post-5 | keyed a whole sentence | "fewer" |
| K_MD_2-essential post-1 and post-2 | keyed "the book" | "book" |
| G2_MD_4 priority-pre-6 and essential-pre-6 | "8:15 p.m" | add the final period |
| RUNG_geometry_G5-rung-post-3 | key missing the word "angles" | add it |
| G1_MD_4-standard-post-3 | accepts a partial "a" | fix the multi-answer key |
| G4_NF_3-*-4 | choices lost /10 and /100, so "6" appears twice | restore 6/10 and 6/100 |

### A5. Rephrased PK and K items (wrong answer or misleading)

These items now read "Which one? Type left/middle/right" or "How many do you …?", and the key doesn't answer the task. **Fix:** set the item to `form: "paper"`, or rewrite it with a correct key.

| Item(s) | Problem |
|---|---|
| PK_CC_2, PK_CC_5, PK_CC_6 "Cross out 1 balloon" | keyed left |
| PK_G_3-standard-pre-6, RUNG_geometry_PK-rung-pre-1 | keyed "first" |
| PK_CC_6-*-pre-4, RUNG_cpv_PK-rung-pre-6 | keyed 10; should be 2 |
| PK_CC_5-*-pre-2 | keyed "top"; should be 5 |
| PK_G_6-priority-post-3 and its rung copy | keyed "bottom" |
| PK_CC_8-essential-post-3 | keyed left |
| PK_MD_1-*-6 | keyed right |
| PK_MD_1-priority-post-4 | keyed top |
| PK_G_2-priority-post-6 | keyed top |
| K_G_3-standard-post-5 | keyed "last", which isn't one of the offered words |
| K_G_3-standard-post-2 | keyed right |
| PK_G_5-*-pre-5 | accepts only 2; 3 and 4 are also right |
| PK_CC_2-*-post-2 | accepts only "first"; first and third are both right |
| PK_CC_5-standard-pre-3, RUNG_cpv_PK-rung-pre-3 | keyed 6 |
| PK_CC_4-standard-pre-1 | "How many do you put? 4" |
| PK_G_4-standard-pre-5 and its rung copy | keyed 2 |
| G3_NBT_1-standard-post-3 and its rung copy | number line key has only one of the two values |
| G2 and G3 column addition, RUNG add/sub G3 | "How many do you complete?" should read "What is the total?" |

### A6. The Form leaves out part of the question (misleading)
- G2_OA_1-*-8: the odd or even part.
- G5_NBT_2-*-pre-7 and post-7: the "Yes / prime" part.

## B. Key paper vs items.json

All items are on both papers, and no answers leak onto student papers.

**Cosmetic:** some choice items have no option circled on the key; the answer is only in the note. **Fix:** add `kc` to the correct option. Affected:
- G1_G_1-*-5 and -7;
- G3_NF_1-*-pre-2;
- G5_NBT_1-*-6;
- G5_G_1-*-5 and -6;
- about 4 more.

## C. Prompt numbers vs pictures

**C1. G3 "Complete the equivalent fractions" (misleading).**
- **Items:** G3_NF_1 standard, priority and essential pre-5, pre-6 and post-5; RUNG_fractions-decimals-percentages_G3 pre-3 and post-3.
- **What is wrong:**
  - the paper shows only a double number line, with no fractions to complete;
  - on pre-5, red boxes mark the answers;
  - on post-5, every value is already printed;
  - the key expects answers like "4/5 = 8/10 and 2/5 = 4/10".
- **Fix:** add answer lines such as "4/5 = [ ]/10" and remove the red boxes. Use G4_NF_1-standard-pre-1 as the model.
- The RUNG G3 post-3 cut-out is also drawn very small.

**C2. G1_NBT_1 compare (misleading, and wrong on the Form).**
- **Items:** G1_NBT_1-standard pre-6 and post-6; RUNG_cpv_G1 pre-5 and post-5.
- **What is wrong:** the picture shows 23 vs 17, but the answer line says "5 tens 3 ones [ ] 4 tens 7 ones" (confirmed in the PNG).
- **Fix:** make the line match the picture, then key the symbol.

**C3. RUNG_mdo_G4-rung pre-6 and post-6 (misleading).**
- **What is wrong:** an old "20" label is left at the end of the bar model.
- **Fix:** change it to 30 (pre) and 21 (post).

**C4. Clocks:** all 65 clocks on the papers match their keys.

## D. Grade fit

- No codes are above grade.
- 196 items carry only codes from an earlier grade: G5 82, G1 64, G3 28, G4 18, G2 4. Examples:
  - G4_G_1 faces and edges coded 1.G.A.1;
  - G5_MD_3 pictograms coded 3.MD.B.3;
  - G5_NF_1 coded 4.NF;
  - area by counting squares coded 3.MD.C.6.

  **Fix:** add the on-grade code, or mark the item as review.
- G4_NF_1-essential pre-5 and post-5 use "4.NF.B.3.b" in lowercase; everywhere else it's "4.NF.B.3.B".
- PK uses K codes, which is expected.
- PK_CC_3 counting items are coded K.OA.A.3. K.CC.B.5 fits better.

## E. Wording

1. **"test":** about 15,600 times in 1,219 files.
   - **Where:** "Unit test", "Rung test", "Pre-test" and "Post-test" headers; teacher notes ("every standard they teach is on the test", "The test samples them"); form names in items.json.
   - **Fix:** change all visible text to "assessment". Leave file names and code identifiers alone.
2. **UK words:**

   | Now | Where | Use |
   |---|---|---|
   | "sweets" | K_OA_1, G3_NBT_1, the K rung item | candies |
   | "biscuit(s)" | PK_CC_8 | cookies |
   | "stripy", "spotty" | PK_G_1 | striped, spotted |
   | "gates" for tally marks | G1_MD_5 | groups of 5 |
   | "maths" | old pilot pre, post and key files in the g3 to g5 place-value folders | math |

3. **Grammar:**
   - "Draw a 80° angle" and "A 8 cm line with a 80° angle": use "an".
   - "Finish the subtract facts": use "subtraction facts".
   - "Point to the one you would cross out 1 balloon": reword.
4. **Dashes:** there are no em dashes. En dashes appear only in 9 lesson titles. The timetable "no stop" dash is a correct use.
5. **"TA":** none found.

## F. No-writing support cards

**F1. `g1-the-5-and-10-times-tables/index.html`, specs wedo-3 and exit-1 (wrong answer).**
- **What is wrong:** the card says "Show the answer to 3 × 10" and keys 6 (choices 5, 6, 7). Exit-1 does the same with "4 × 10", keyed 8. The source problem is "3 × 10 = ___ × 5".
- **Fix:** restore "= ___ × 5" to both prompts.

**F2. `g1-fact-families-addition-and-subtraction-bonds-within-20/index.html`, spec exit-0 (wrong answer).**
- **What is wrong:** step 1 "9 + ___ = 17" is keyed 9 instead of 8. Step 2 then shows "9 + 9 = 17", and "8 + ___ = 17" is keyed 8 instead of 9.
- **Fix:** swap the two step answers and the filled-in text.

**F3. PK position answers.** The left/middle/right answer was taken from words in `correct_when`, not from the picture. All items are in `lessons/<lesson>/index.html`.
- **Wrong answer:**
  - pk-find-a-balance ido-1: keyed left; the second scale is the balanced one;
  - pk-take-away youdo-3: keyed left; correct_when says middle;
  - pk-my-day-and-night exit-0: keyed left; youdo-0 shows the pajamas on the right.
- **No position answer makes sense:**
  - pk-1-less youdo-0;
  - pk-sharing wedo-1 and wedo-2;
  - pk-grouping wedo-2;
  - pk-explore-grouping wedo-1 and youdo-3;
  - pk-even-and-odd-sharing exit-0;
  - pk-explore-even-and-odd exit-0;
  - pk-continue-patterns-beyond-10-14-20 wedo-2;
  - pk-create-own-maps-from-familiar-places wedo-0 and exit-0;
  - pk-order-and-sequence-time exit-0;
  - pk-3-d-shapes-in-the-environment wedo-3;
  - pk-visualise-from-different-positions ido-0;
  - pk-identify-and-name-circles-and-triangles wedo-2;
  - pk-use-3-d-shapes-for-tasks wedo-2 and youdo-3;
  - pk-select-shapes-for-a-purpose wedo-3;
  - pk-manipulate-shapes wedo-0;
  - pk-rotate-shapes wedo-3;
  - pk-explore-capacity exit-0.
- **Half right** (only one of two correct positions is keyed):
  - pk-compare-length youdo-2;
  - pk-patterns-and-relationships pre-1;
  - pk-conceptual-subitising-to-10 youdo-2;
  - pk-subitise-1-2-and-3 youdo-0 and youdo-2;
  - pk-make-pairs-odd-and-even pre-1;
  - pk-play-with-and-build-doubles pre-0;
  - pk-replicate-and-build-scenes pre-1.
- **Fix:**
  - set each answer by hand from the picture;
  - use `answers` for the two-answer items;
  - make the "no position answer" items teacher-observed with no key.

**F4. Lower severity.**
- 332 cards ask for "fingers or number cards" but have answers above 10. Say "number cards" for those.
- 40 specs store one answer while `correct_when` lists several. They also have an `answers` list, so this is probably fine; check the page reads it.
- The seconds, minutes and hours icon clocks are symbols, not real times. This is fine.

**F5. Checked OK.**
- Of the 1,459 step answers recomputed, all are correct apart from F1 and F2. The script flagged 11 others; each was a parsing mistake, checked by hand.
- Every answer is among its choices.
- All 299 card clocks and 421 spec clocks are correct.

## G. Cut-outs viewed (54 PNGs)

Every count checked was right. Examples:
- crayons 7, counters 8, frogs 3, beanbags outside 1;
- balls 8 vs 9, apples 20, marker 8 cubes;
- 5 tens + 4 tens;
- vertices 5 and 3; triangle 6 full and 4 half squares;
- 8:45 clock; arrow on 73.

| Item | Problem | Severity |
|---|---|---|
| G3_NF_1 equivalent fractions (12 items) | No blanks (C1) | Misleading |
| G1_NBT_1-standard-pre-6 and copies | Picture and answer line disagree (C2) | Misleading |
| G2_MD_4-priority-pre-3 | The minute hand covers the numeral 9 | Cosmetic |
| G2_MD_5-standard-pre-4 | Y-axis labels 0 to 8 are crowded and tiny | Cosmetic |
| K_CC_1-standard-pre-6 | Two balls touch in box A | Cosmetic |
| K_OA_3-priority-pre-3 | The answer sentence wraps mid-sentence ("There / are [ ] altogether") | Cosmetic |
| G4_MD_1-priority-post-3 and RUNG_fdp_G3-rung-post-3 | The cut-out is drawn very small, so the answer boxes are small | Cosmetic |

Nothing was cut off, nothing overlapped, and no arrowheads were off the line ends in this sample.

## H. Not checked

- **lessons/tests/diagnostic/place-value:** no items.json, so there was no key data to check.
- **PDFs:** only the HTML the PDFs are made from was checked. An out-of-date PDF would be missed.
- **Most cut-outs:** only 54 of about 3,900 were viewed. The rest were checked only through the item data, so a wrong drawing with correct data would be missed. The by-eye pass in `PICTURE_AUDIT_PLAN.md` covers this.
- **No-writing pictures other than clocks:** fraction shading and coin totals were not compared with their labels.
- **Free-text "explain" items and teacher-marked paper items:** the key text was read, but there is no single answer to verify.
- **Old pilot pre.html and post.html in the g1 to g5 place-value folders:** wording only; they appear unused.
