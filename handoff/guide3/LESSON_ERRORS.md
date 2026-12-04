# Lesson errors found by the guide3 agents (for the lesson-errors session)

These are errors or odd wording **on the lesson slides themselves** (lessons/<slug>/index.html and their defs in lessons/_kit/defs/), found while writing and reading the 3-line Guide. No lesson was changed by guide3; the Guide lines follow the correct math. Slide n = the n-th `<section>` of the built page (the player's `#slide=n`). Some may already be fixed on main; check the built page first.

## Wrong or confusing answers and pictures
| lesson | slide(s) | problem |
|---|---|---|
| g4-decimals-up-to-2-decimal-places | 12 | Key said b) 5.3; right is c) 0.53. (Fixed on main: the checker now passes.) |
| g1-find-three-quarters | 12 and its Extra copy | Choices lettered A to D, answer says "b) 6". |
| g1-recognise-tens-and-ones | Extra 7 | "Tiny says the number is 14" but the answer is 86. |
| g2-fractions-and-scales | 14 | Problem 3 answer ends with a stray "Choose liter." |
| g2-number-line-to-100 | 22 | Says 27 is "a little before halfway" between 20 and 30; it is past halfway. |
| g2-read-time-on-a-digital-clock | 3 (box 2) | Answer is just "20" for "What time does the clock show?" |
| g2-tell-the-time-to-the-minute | 3 (box 2) | Same: answer "20" for a time. |
| g2-use-arrays | 21 | Answer says "2 rows of 5 is 10, 3 rows of 5 is 15"; for 5 equal rows it should be "5 rows of 2", "5 rows of 3". |
| g2-understand-the-numerators-of-non-unit-fractions | 12, 21 | "Complete the sentence." but the sentence frame is missing (only the bar). |
| g3-understand-the-numerators-of-non-unit-fractions | 8, 12, 16 (Exit card 2) | Same missing sentence frame. |
| g3-translate-on-a-grid | 13, 22 | Answer text ends with a stray "3" (the fill for the "move __ squares" blank). |
| g3-hours-minutes-and-seconds | 18 | Guide teaching point cut after "and 240": the "<" in "240 < 250" eats the rest. |
| g3-patterns-on-the-multiplication-table | 12, 19 | Charts are cut short (rows 1 to 4 / 3 to 6, columns 1 to 8), so "circle every 12/24" finds 3, not 4. Answers are right for the chart shown; check the intent. |
| g4-powers-of-10 | 12 | Asks "one-tenth the size of 430" but the grid shows only 2 to 5, 20 to 50, 200 to 500, 2,000 to 5,000. |
| k-measure-length-in-centimetres | 12, 22, 24 | Answers name lengths not among the choices ("8 or 9 cm" with choices 6, 8, 11; "6, 7 or 8 cm" with choices 4, 7, 10). |
| k-understand-11-12-and-13 | first We Do | Built page shows 12 (answer 2); the def has 13. Rebuild, then recheck the guide lines. |
| k-the-number-line-to-50 | 9 | 37 and 40 already filled in; only 43 is blank, but the answer lists all three. |
| pk-sharing | 14 | Answer 2 says "2 buttons on each plate", but the problem shares between 4 teddies. |
| pk-talk-about-time | 1, 9, 15 | Slide 1 says "in one minute"; slides 9 and 15 say "in 30 seconds". |
| pk-manipulate-shapes | 10, 15 | The triangle already fits as drawn, but the answer says "turn it to fit". |
| pk-represent-1-2-and-3 | 15 (You Do answers) | Item 1 (apples) shows almost nothing: no apples, no number cards. |
| pk-create-own-maps-from-familiar-places | 12 | The shop's dashed box is above the road by the school; "next to the park" (below the road) is loose. |
| g5-similar-shapes | 18 | Key is just "Yes. same". |

### Added by the PK4 full read (picture checks)
| lesson | slide(s) | problem |
|---|---|---|
| pk-1-more | 13 | Answer says "4 strawberries" (from the book); the picture shows an apple, pears, plums and empty circles. |
| pk-introduce-zero | 10 | Answer key and notes talk about monkeys; the slide shows counters in five frames. |
| pk-explore-sorting-techniques | 9 | Answer says "in the red hoop"; every hoop on the slide is green. |
| pk-how-many-did-i-take-away | 8 | Says "8 pieces of fruit" but shows red counters. |
| pk-verbal-counting-patterns | 11 | Says "hundred square"; the grid goes 1 to 30. |
| pk-give-instructions-to-build | 11, 16 | "The cow is next to the tree" (it is by the hay); "Draw a hen on top of the hay" but the picture shows a sheep. |
| pk-composition-of-4-and-5 | 15 | You Do answers: the frog pictures are missing. |
| pk-composition-of-1-5 | 14, 15 | You Do 1 picture is tiny on 14 and missing on 15. |
| pk-talk-about-time | 14 | You Do answers item 2 ("toast in the longest") shows no toast. |
| pk-order-and-sequence-time | 14, 15 | You Do answers omit the 3, 1, 2 tower numbers; Exit answer adds a "day after Tuesday" question not on the card. |
| pk-double-to-8-find-a-double, pk-how-many-did-i-add, pk-continue-patterns-beyond-10-14-20, pk-represent-9-and-10, pk-explore-grouping | Exit (15 or 16) | The exit answer adds a part that is not on the card. |
| pk-continue-patterns-beyond-10-10-13 (8), pk-subitise-0-to-5 (7) | | The slide's own text prints the answer. |
| pk-my-day-and-night | 11 | The picture shows "3 sleeps". |
| pk-explore-mapping (13, 14), pk-how-many-did-i-take-away (13, 14), pk-make-pairs-odd-and-even (14), pk-find-a-balance (12, 13), pk-represent-maps-with-models (13, 14), pk-copy-2-d-shape-pictures (14) | You Do | Pictures draw tiny, hard to read. |
| pk-compare-mass-spring | 11 | "Big or heavy? Test it." |
| pk-create-own-maps-and-plans-from-story-situations | 14 | Built page says "Draw the way to Grandma's house"; the def says "Circle where the map leads" (stale page?). |
| all PK4 | You Do answers, Warm-up answers | In screenshots the answers slides show no circled answers (may be revealed on click; check). |

### Added by the G1 full read (picture checks)
**Build bug, checked in the built HTML (13 lessons):** a raw "<" in the prompt is lost when the page is built, so the slide says "Compare. Circle or =." (or "Write or =.") and the choices miss "<". Example: g1-the-5-and-10-times-tables slide 11 shows "&gt; =" only, though the answer is "<" (the def has `choices(["<", ">", "="])`). Lessons whose built page has "Write/Circle/Use or =": g1-the-5-and-10-times-tables, g1-the-5-times-table, g3-compare-amounts-of-money, g3-divide-a-2-digit-number-by-a-1-digit-number-1, g3-divide-a-number-by-1-and-itself, g3-flexible-partitioning-of-numbers-to-10000, g3-hours-minutes-and-seconds, g4-compare-calculations, g4-compare-volume, g4-cube-numbers, g4-percentages-as-decimals, g4-percentages-as-fractions, g5-convert-metric-measures. Fix: escape "<" as &lt; in those prompts and choices. (Not a bug: the G2 "Write or =." and fractions shown as "1 4" were only the guide checker's text extraction; those slides render "<" and stacked fractions correctly.)

| lesson | slide(s) | problem |
|---|---|---|
| g1-shape-patterns-with-turns | 19 | Answer "flag turned to 270 (pointing left)" is wrong: at 270 the flag points up; the 3rd flag points left. |
| g1-block-diagrams | 12, 16 | "Use the table" / "Use the tally chart" but no table or tally chart is on the slide (data only in the notes); not doable as shown. |
| g1-interpret-pictograms-2-5-and-10 | 17 to 19 | Half symbols drawn as full circles with a line; they read as whole (golf 20, not 15). |
| g1-add-two-2-digit-numbers-not-across-a-10 | 12, 20 | Khalid's bar shows 10 + 3 (the 13 more), not his 25; label cut off "Khalid: 13 mo". |
| g1-introduction-to-parts-and-whole | 10 | "Find the whole" already prints 15 in the whole circle. |
| g1-describe-movement | 13, 14 (You Do 5) | Answer "c) both" but no a/b/c choices. |
| g1-measure-in-litres | Warm-up 3, Check B | Answers "b) 20", "b) 8" but no lettered choices. |
| g1-hours-in-a-day | 14, 15; Check C | You Do item 2 has no question text; Check C answer reads "moon up". |
| g1-the-2-times-table | 13, 14 | You Do item 2 has no instruction text. |
| g1-count-vertices-on-3d-shapes (9), g1-write-numbers-to-100-in-expanded-form (11, 24), g1-tell-the-time-to-5-minutes (Warm-up 3, Check C) | | The answer is printed on the slide. |
| g1-tell-time-to-the-hour | all | Title says "to the hour" but the lesson teaches "minutes to" the hour. |
| g1-measure-in-kilograms | 11, 19 | "Complete the number line" but shows a sequence, not a line. |
| g1-subtract-two-2-digit-numbers-across-a-10 | 22 | "33 − 17 =" with no answer box. |
| g1-use-a-place-value-chart | You Do answers | "7 tens and 1 ones". |
| g1-non-unit-fractions | You Do item 3 | Opening quote mark on its own line. |
| several G1 | answers | Answer stems cut off: "Both sides are the", "The dots do not", "When I fold it, the sides do not". |
| many G1 | You Do | Slides show only instructions, no numbers or pictures (work is on the printed sheet). |
| all grades | Check answers, Exit | Slides and guide say "tick". Tim (4 Dec): keep "tick"; no change. |

### Added by the G2 full read (picture checks)
| lesson | slide(s) | problem |
|---|---|---|
| g2-add-two-numbers-across-a-100 | 16 (Exit) | Answer says "13 tens: exchange" for 284 + 135; it is 11 tens. |
| g2-understand-the-numerators-of-non-unit-fractions | 18 | One blank ("4/5 is [] lots of 1/5") but the answer reads "4 and 3". |
| g2-scaling | 10 | The ribbons have no numbers, but the answer cites "16 = 4 × 4". |
| g2-read-time-on-a-digital-clock | 9, 19 | The clock for 5:55 has the hour hand straight at 6, not just before it. |
| g2-recognise-and-describe-2d-shapes | 18 | Choice words run together: "A triangle has 3 straight curved sides." |
| g2-number-line-to-100 | 15, 16 | You Do problem 3 shows no number line. |
| g2-make-3d-shapes | 10 | We Do 1 repeats the I Do answer (12 straws, 8 clay balls), but the picture is a rectangular prism. |
| g2-find-change-us-dollars-cents | You Do 6 | Depends on a breakfast menu that is not on the slide. |
| g2-solve-problems-with-time (Warm-up 3, Check B), g2-units-of-time (Warm-up 2) | | The answer is printed on the question slide ("(clock shows 4:35)"). |
| g2-hundreds-tens-and-ones | 2, 4 | Answers show on the question slides. |
| g2-understand-the-numerators-of-non-unit-fractions | 3 | Warm-up boxes 3 and 4 render very small. |

### Added by the G5 full read (picture checks)
| lesson | slide(s) | problem |
|---|---|---|
| g5-numbers-to-10000000 | 23 | Asks why 5,020,000 "needs 2 zeros between the 5 and the 2" (it has one); the answer fits 5,002,000. |
| g5-negative-numbers | 5 | Check answer box shows "2"; it should be −2. |
| g5-multiply-fractions-by-integers | 7, 8 | I Do slides show only fraction bars; the problems (2/5 × 4, 2 1/5 × 3) are not written. |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 16, 18 | 1/1,000 renders as "1 over 1" with ",000" outside the bar (question and answer). |
| g5-decimal-and-fraction-equivalents | 9 to 12, Exit | Working-line fractions lack a bar ("2 5 = [] 100"); answer text "125/1 ,000". |
| g5-fractions-to-percentages | 10 | "[] 100" fraction has no bar. |
| g5-proportion-problems | 6 | QR labels run together ("0.501.001.502.00"). |
| g5-calculate-with-metric-measures | 6 | Bar label cut to "200 m"; should be "200 mL". |
| g5-area-of-any-triangle | 21 | The "6 cm" height label sits on the slanted side, so it reads as a side length. |
| g5-add-mixed-numbers | 22 | Bracketed working in the answer is garbled; the answer 3 1/10 is right. |
| g5-add-and-subtract-decimals | 13 | You Do item 5 has no question text (23.42 − 1.06). |
| g5-reason-from-known-facts | 6, Exit | The Learn picture (85 × 5 = 425, find 85 × 6) is the same problem as Exit card 2. |
| g5-solve-1-step-equations | 5 | Stored answer is "3a", not "3a = 15". |
| several G5 (multiplication-as-scaling 5, percentage-of-an-amount-one-step 5, the-first-quadrant 5, solve-1-step-equations 5, round-any-integer 3, numbers-to-1000000 15, area-of-a-parallelogram 13 and 14) | answers slides | Some answer boxes look blank in headless screenshots. Check in the player: may be a real gap or only revealed on click. |
| g5-order-of-operations, g5-mixed-questions-with-fractions | | Slides say "brackets". Tim (4 Dec): keep "brackets"; no change. |

### Added by the G3 full read (picture checks)
| lesson | slide(s) | problem |
|---|---|---|
| g3-11-times-table-and-division-facts | 12 | Answer says "110 and 121 do not repeat the digits", but both have two 1s. |
| g3-multiply-by-100 | 18 | Second comparison (30 × 10 vs 3 × 100) does not render, but the answer still reads "= and =". |
| g3-multiples-of-3 | 13, 14 | You Do problem 1 is blank (def has prompt="" and its calc does not show). |
| g3-hours-minutes-and-seconds | 23 | The box for the word "shorter" is a 3-digit number box; hidden answer "1 2 0". |
| g3-compare-decimals | 6 | Vocabulary shows "= &gt; means more" / "= &lt; means fewer" as literal text. |
| g3-comparison-sum-and-difference | 5 | Box 7 answer ">" is in the HTML but does not show. |
| g3-triangles | 13, 20 | "Draw on the grid", but no grid shows on the slide. |
| g3-describe-translation-on-a-grid | 9, 19 | The two shapes have no A/B labels. |
| g3-tenths-on-a-place-value-chart | 3 | Warm-up boxes 2 and 4 drawn tiny, no answer shown. |
| g3-understand-the-numerators-of-non-unit-fractions | 20 | You Do answers pictures for problems 2 and 3 are tiny. |
| k-addition-add-more | 13, 14, 17, 19 | First answer box shows the total, not the start ("6 + 4 = 6" for 2 + 4 = 6); hidden answers are right. |
| k-number-bonds-within-10 | 11 | "Find 2 ways to make 4" shows "3 + 1 = 4" in both boxes. |

Checker fix (4 Dec): check_guide3.py now reads answers marked `class="answer inbox"` (143 slides in 30 re-rendered lessons were unchecked); the 108 guide lines this exposed are fixed.

### Added by the G4 full read (picture checks)
| lesson | slide(s) | problem |
|---|---|---|
| 31 lessons K to G5 (list: `git grep -l -e '&amp;lt;' -e '&amp;gt;' -- 'lessons/*/index.html'`) | various | Comparison signs escaped twice: the slide shows literal "&lt;" / "&gt;" (e.g. g4-compare-fractions-less-than-1 6, g4-roman-numerals-to-1000 16 answer "&lt; (240 &lt; 260)", g3-compare-decimals 6). |
| g4-multiply-a-2-digit-number-by-a-2-digit-number | 18 | Extra Practice shows only "Use the column method." with no problem; the answer is 356 × 47 (3-digit by 2-digit). |
| g4-decimals-up-to-2-decimal-places | 13 | You Do problem 1's chart is not shown. |
| g4-recognise-equivalent-fractions | 4 | Box A "1/2 = []/6" is drawn twice. |
| g4-compare-and-order-numbers-to-100000 | 15, You Do 3 | Overview shows "Write <, > or =." three times with no numbers; problem 3 (726,189 vs 725,189) is 6-digit in a "to 100,000" lesson. |
| g4-percentages-as-decimals | 16 | Sign answer boxes are drawn as decimal-digit boxes (dashed dividers, point circles). |
| g4-area-of-compound-shapes | 6 to 9, 21, Exit | Side labels overlap ("3 cm" on "6 cm"); slide 21's four calculations run together with no spacing. |
| g4-multiply-a-mixed-number-by-an-integer (14), g4-subtract-fractions (14) | You Do | Item text wraps badly ("A / ribbon / is"). |
| g4-subtract-from-a-mixed-number-breaking-the-whole (6), g4-compare-and-order-fractions-greater-than-1 (6), g4-draw-line-graphs (6, Exit 2), g4-line-plots-with-fractions (Exit) | | Pictures render very small. |
| g4-numbers-to-100000, g4-decimals-up-to-2-decimal-places, g4-solve-problems-with-multiplication-and-division, g4-compare-and-order-numbers-to-100000, g4-measure-angles-up-to-180, g4-recognise-equivalent-fractions, g4-find-fractions-equivalent-to-a-non-unit-fraction, g4-draw-line-graphs | 4, 5 | Check boxes still labeled A, B, C (not renumbered to 5, 6, 7); the guide matches the slides. |

### Added by the sweep (G1 to G5)
| lesson | slide(s) | problem |
|---|---|---|
| g2-add-1s-across-a-10 | 14 | Number line labeled 348, 352, 353, but the jumps go through 350 to 355. |
| g2-days-and-hours | 5, 19 | Watch-for says "Writing 44" for 24 + 24; no real error gives 44. |
| g1-sort-3d-shapes | 12, 21 | Watch-for says "a point at the top"; the slide's rule is "has a curved surface". |
| g5-compare-and-order-denominator (6), g5-divide-a-fraction-by-an-integer (7), g5-divide-any-fraction-by-an-integer (8) | | Garbled Watch-for text ("say 3/4 3", "3 thirds.5"). |
| g5-divide-a-fraction-by-an-integer | 20 | Hands-on notes ("Pour 8 tenths") belong to another problem. |
| g5-convert-customary-units | 7, 10, 11 | Notes say "Each feet is 12 inches", "36 36". |
| g5-decimal-and-fraction-equivalents | 12, 15, Exit | Answer text "125/1 ,000" (stray space). |
| g5-multiplication-as-scaling, g5-subtract-mixed-numbers | teaching points | Guide-notes text shows fractions without a slash ("34 × 8" for 3/4 × 8); check whether this is the notes text or only extraction. |

## House-rule wording on slides
| lesson | slide(s) | problem |
|---|---|---|
| g5-rules-of-divisibility | 8, 9, 14 to 16 | "Test 513 ..." on the slide ("check"). |
| g4-measure-angles-up-to-180 | 13 (notes) | "(test question)". |
| g4-subtract-two-mixed-numbers | 21 (Watch for) | "(test: ...)". |
| g5-formulae | We Do 3 | "Test it with 1 spider." |
| pk-explore-grouping | 6, 7, 9, 10, 11, 15 | "altogether" (PK4/K rule: "in all"). |
| pk-sharing | 6 to 9, 12, 15 | "altogether". |
| pk-verbal-counting-beyond-20 | 6 | "altogether". |
| k-fact-families-the-eight-facts | 4 (Check) | "How many altogether?" |
| k-make-arrays | 6 to 19 | "altogether". |
| k-find-a-part | Check B | "altogether". |
| k-count-in-5s | Learn | "altogether". |
| k-add-equal-groups | Learn, 21, 22 | "altogether"; the def already says "in all", so the built page is stale. |
| k-make-doubles | Learn | "altogether"; def already says "in all" (stale page). |
| k-heavier-and-lighter | 1, 7 | "sweet" (UK); the def notes say "candies". |
| k-addition-add-together | 11 | "1 green sweet". |
| k-sort-3-d-shapes | 21 | "Draw a ring round all the spheres" (UK; "Circle all the spheres"). |
| g3-halves-and-quarters-as-decimals | 2, 3, 14 | "36 100ths", "25 100ths" (say "hundredths"). |
| g3-hundredths-as-fractions | 14, 19 | "7 100ths", "30 100ths". |
| pk-find-1-2-and-3, pk-find-6-7-and-8, pk-play-with-and-build-doubles, pk-find-4-and-5 | various | "dice" for one die (say "dot cube"). |
| g5-solve-1-step-equations, g5-square-and-cube-numbers, k-recognise-coins | You Do | "Turn to page 3" where most lessons say page 4 (check). |

## Titles, slugs and files
- k-add-by-counting-on-within-20 is titled "within 10".
- k-subtraction-take-away-how-many-left title has a stray space: "(How many left )".
- Slugs say us-dollars-cents, pounds or pence, but the slides use QR and dh (g1, g2-pounds-and-pence-us-dollars-cents, g3-estimate-with-money-us-dollars-cents, g3-pounds-tens-ones-and-pence-us-dollars-cents, k-recognise-notes-us-dollars-cents). g1-measure-in-centimetres measures with cubes.
- g3-add-two-4-digit-numbers-* and g3-subtract-two-4-digit-numbers-one-exchange / -more-than-one-exchange are taught as 3-digit.
- Two defs for one lesson: lessons/_kit/defs/k_sort_3_d_shapes.py and k_sort_3d_shapes.py.
- k-find-a-half-of-an-object-or-a-shape: answers give coordinates ("the corner at (6.5, 6)"), not K wording.
- Some exit tickets show only 1 card (g5-number-line-to-10000000, g5-ratio-and-fractions, g5-primes-to-100, g5-read-and-interpret-pie-charts; several K lessons show card 2 later as Extra Practice).
- Many slides use names that are not Qatar names (Jack, Max, Ron, Teddy, Annie, Rosie, Kim, Sam, Eva, Dora, Whitney, Dexter, Huan, ...). Tim: Qatar names. The guide lines use the slide's names, so rename both together.
- lessons/index.json slide counts are stale for 55 K lessons and some G5 lessons.

## Checker note (guide3, not a lesson error)
- An answer written as `<span class="sfrac">` HTML (g3-two-step-word-problems-with-the-four-operations slide 3, box 3) is read as raw HTML by check_guide3.py.
