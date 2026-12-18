# L6 status (job: one pass per problem type, L6 + L5 together)

Started 14 Dec 2026 by the L6 + L5 thread. Branch claude/project-thread-5j7oc5 (draft PR 87). Main merged in at 078afde514, then c7417fb829.

## Done
| type | problems | lessons | notes |
|---|---|---|---|
| make-10-to-add | 66 | 3 | earlier job |
| number-bonds | | | earlier job |
| times-table-array | | | earlier job |
| count-sequence | 314 | 123 | count on, count back, count in 2s to 1,000s. Make it: a counter on a track (1s), cube towers when the lesson teaches towers (1s within 10), towers/rods/flats/big cubes/bundles of the step. See it: number track, given numbers plain, gaps filled in blue, gold jumps. Numbers come from the problem, else the guide lines. List: types/count-sequence.md |
| shapes-2d | 421 | 190 | Make it: straws or geostrips (one color per side), counters on vertices, a geoboard, a folded paper right angle corner, sorting hoops. See it: the shape with sides numbered, vertices dotted, right angles boxed, parallel sides arrowed. A choice between names shows no answer: it tests the clues. List: types/shapes-2d.md |
| fraction-of-shape | 275 | 60 | Kinds: name, parts, shade, split, whole, check. Make it: fold a paper copy (halves, fourths, eighths) or a paper strip marked in N equal parts; cut and stack parts to check equal. See it: the shape in N equal parts; name cards show empty rings to number the parts as you count, then a check on each shaded part (no answer shown). G3+ adds numerator and denominator lines. Fraction words in an answer list are never used as the fraction. List: types/fraction-of-shape.md |
| add-sub-one-place | 278 | 40 | 1, 10, 100 ... 100,000 more or less; add or take away in one place. Make it: a cube train (K, to 20), base ten (K-G1, and G2 when the card says base 10), else place value counters at any size: make the start number, then add or take away in one column, exchanging when a column goes past 9 or runs out. See it: a number line with the jumps (start in red, end box empty; split at the hundred in the across-a-100 lessons), K a number track; then the place value chart with the one column shaded and +n/−n under it (columns that change by exchange dashed). List: types/add-sub-one-place.md |
| quick-fact | 403 | 280 | One + or − fact in a Warm-up or Check box (mode quick: See it + Write it, no Make it, Tim). Facts within 20 and tens facts (40 + 30, 100 − 70, 3,000 + 1,000). See it: K points to counters on ten frames; G1+ sees ten frames with the start in red and the rest in blue (no ten crossed), a number line that makes 10 or goes back to 10 (a ten crossed, end box empty), or counters of 10, 100, 1,000 with "Think 4 + 3". Times and division facts stay times-table-array (skip count, Q2). List: types/quick-fact.md |
| rounding | 187 | 17 | Round to the nearest 10 ... 1,000,000, whole number (and riyal), tenth, hundredth, or 1 decimal place; also "Estimate A + B. Round to the nearest 1,000". Follows the Write it engine (probsteps.js roundModel: circle, decider, Rounding mountain, number line with halfway as the check). Make it: a paper strip number line between the two multiples, folded in half (the fold is halfway), a counter on the number; "Is it before or after the fold?" See it: "86 is between 80 and 90. Draw a number line. Mark halfway: 85.", then the number marked: "Is it before or after halfway? Is it nearer 80 or 90?" ("closer to" when the card says closer). No arrow and no step says the rounded number. More numbers or places: "Do the same for ...". List: types/rounding.md |

## Next
(rounding done 18 Dec.) time-durations, fraction-of-set, count-money, then the rest of CATALOG.md. Then the D M S B strip above G4-G5 written division.

## Browser tests
Chromium and Playwright now run here (17 Dec): serve the repo root and run the tests in lessons/_kit/handoff/team/tests/ (see the add-sub-one-place note below).

## How the checks were made
cpa.js now passes the card's guide lines to the type templates (ctx.card.tp, make, see) and the grade. Every K-G5 lesson was loaded in jsdom and run through cpa_types.js; pictures were drawn with resvg for before/after mockups (project files: wrm-l6-l5/mockups/<type>/).

## count-sequence design check (Fable, medium, 14 Dec)
Fixed after the check: "Start at A ... to B" builds its own track (only A given); the counter starts on the last given number before the first gap; "Say" lists end on the last number; ten rods show 10 cubes, hundreds a flat, thousands a cube, with an "each = N" label for other steps; take-away is a full gold X and all units go when the count reaches 0; the count is named ("Use 7 bundles of 50"); K says "Jump back 1" / "Jump on 2", "box" not "square", "Write the missing numbers"; "Look at the number track" when the problem has one.
Left: ten frames for K count-in-2s (the card teaches a ten frame; the template uses towers), and answer numbers from guide-line runs print black (the template can't see the answer key).

## fraction-of-shape design check (Fable, 14 Dec)
Fixed after the check: name pictures gave the answer (now empty rings, no checks); "How many equal parts make 1 whole" now typed as parts; answer-choice lists no longer set the fraction; "Circle" as a verb no longer sets the shape; cards with unequal parts are left out of split and check; "Split into fourths? Yes/No" is a check; all-shaded cards give N/N; not-shaded cards get their own wording; fold lines only for halves, fourths and eighths (other denominators use a marked strip); small rings when there are 7 or more parts.
Other changes in this pass: words() reads .sfrac fractions as "n/d"; times-table-array skips any text with a fraction (1632 to 1509 typed); window.LESSON.id is "G2_Title_words", so ids are normalized before lesson-name tests (this fixed "g3-" matching 3-d). shapes-2d now types 350 (g2-right-angles gained 6 problems). Untyped but fine: g1-find-a-half wedo-3, g1-recognise-a-third wedo-2, g2-understand-the-whole youdo-0.
Full dump after this pass: times-table-array 1509, shapes-2d 350, count-sequence 278, fraction-of-shape 275, number-bonds 121, make-10-to-add 45 (2578 of 19723 problems typed).

## add-sub-one-place design check (Opus self-check, 17 Dec; no Fable pass yet)
Looked at 23 before/after mockups (wrm-l6-l5/mockups/add-sub-one-place/). Fixed: "2 more"/"take 7" labels sat on the counters (now their own row); the start box was cut off at the left of the number line; cascades (199,950 + 100) now name every column that changes and dash each in the chart; across-a-100 jumps split like the cards (583 + 50: +20 past 600, then +30; 247 − 70: −40, then −30 past 200; exact hundreds are named: "Jump +30 to 300"); K uses a number track with the end box empty (both ways for "1 more and 1 less"); "Use the counters" never gets base ten; run-together numbers (a list printed with no gaps) are skipped. No step or picture says the answer; when the problem asks which digits change, the chart step asks "Which other digits change?" instead of telling.
Browser tests (17 Dec, Chromium here): cpa 32/32, probsteps 279/279, guidefit 140/140, fractions 9/9 pass. probsteps2 72/74 (g2-compare-numbers-to-1000 Back/Next), probsteps3 65/66 (g2-add-and-subtract-10s 44 px targets), inverse 89/100 (G3 homework papers), rounding 304/311 (G3 paper, G4 key) and menus 76/85 fail the same way with the old cpa_types.js: not from this type.
Left: about 260 core problems stay untyped (tables, pictures with no numbers in the words, missing numbers, word stories with no sum); Fable check still to do.
Full dump after this pass: times-table-array 1514 (1514 before this type too; the 1509 above predates the main merge 6eaae5d27), shapes-2d 350, count-sequence 278, add-sub-one-place 278, fraction-of-shape 275, number-bonds 121, make-10-to-add 45 (2861 of 19798 problems typed). No problem changed type.

## quick-fact design check (Opus self-check, 18 Dec; no Fable pass yet)
Looked at 24 before/after mockups (wrm-l6-l5/mockups/quick-fact/, K to G4, + and −, within 10, across 10, teen facts, + 0, tens to ten thousands). Fixed: the pictures filled a third of the space (now the given numbers sit in red and blue boxes at the left, take away in gold, and the 10/100/1,000 counters are bigger); wide labels (+10,000) ran off the left edge; K says "counters" ("Point to the 2 red counters"); "Take away the full ten" crosses out the full frame, not the last 10; the start number of a count on is the bigger one, drawn red. No step or picture shows the answer: number lines end in an empty box, ten frames show the counters only.
Scope: mode quick only, tried last, so it never takes a problem from another template. The Warm-up strand tag (span .wtag, e.g. "Number bonds to 10") is cut off the text first, so "Number bonds to 106 + 4" reads as 6 + 4. Left for other types: 2-digit sums (34 + 25), tens and ones (40 + 6, 46 − 20), 3 numbers (3 + 5 + 7), fractions, decimals, column method. The catalog's 973 included the 766 quick times and division facts that times-table-array already types.
Full dump after this pass: times-table-array 1514, quick-fact 403, shapes-2d 350, count-sequence 278, add-sub-one-place 278, fraction-of-shape 275, number-bonds 121, make-10-to-add 45 (3264 of 19798 problems typed). No problem changed type (403 went from untyped to quick-fact).
Browser tests (18 Dec, Chromium here): cpa 32/32, probsteps 279/279, guidefit 140/140, fractions 9/9 pass.

## add-sub-one-place: Fable design check (18 Dec), all 13 points fixed
1. Make it: one step per action, each with its own picture: add, then "Now there are 10 hundreds or more. Exchange 10 hundreds for 1 thousand." (ring), one step per further exchange (199,950 + 100 has 3); take away: "There are not enough tens. Exchange 1 hundred for 10 tens." (1 exchanged), one step per exchange, then "Take 7 ten rods away".
2. Two-way See it is two steps: "On a number line, start at 32. Draw a jump of −10." (first leg), then "Go back to 32. Draw a jump of +10." (both legs). In quick mode it stays one step.
3. The chart step names both operations: "Add 1 thousand or take away 1 thousand there." (±1); 742 + 30, 742 − 20 prints "+3, −2" with "Then take away 2 tens there."
4. A 0 digit says "There are no ones" (Make it and chart), and "no ones and no tens" when the exchange skips a 0 column.
5. Base ten names the pieces: "Exchange 1 hundred flat for 10 ten rods", "1 ten rod for 10 cubes".
6. 5- and 6-column charts use bigger counters (50 px) with 12 px labels ("10,000") and 10 px for "100,000"; the player already scales the svg to the panel width (cpa.css .cpa-own svg width 100%).
7. "Complete for 64,309. 10,000 more is . 10,000 less is ." is now typed (64,309 ± 10,000).
8. Chained sums are skipped (400 + 70 + 3 =, 5,830 = 5,000 + 800 +).
9. K has no digit chart step. K cards with a track (in the problem, or in the card when the problem names no cubes or counters) make it as a counter on the number track that moves on or back.
10. A problem that says "number line" gets "Look at the number line." (K too: a number line, not the track).
11. K past 10: "Make 14 cubes: a row of 10 and 4 more."
12. Bigger pictures: digit chart cells 110 px, K track boxes 80 px with 22 px jump labels.
13. Mixed sets (5,378 + 20, + 2,000, − 60, − 300) say "Do the other three the same way."; "Do the same in each of the other columns" stays for "1,000, 100, 10 and 1 more and less".
Count: 277 (−2 chained sums, +1 the 64,309 card). Full dump (run by grade): times-table-array 1514, quick-fact 403, shapes-2d 350, count-sequence 278, add-sub-one-place 277, fraction-of-shape 275, number-bonds 121, make-10-to-add 45; no other problem changed type. Mockups redrawn in wrm-l6-l5/mockups/add-sub-one-place/.
Note: port 8977 may be the L5 worktree's server; serve this worktree on its own port (8988 here) before running the browser tests.

## rounding (Opus self-check, 18 Dec; no Fable pass yet)
Looked at 23 mockups (wrm-l6-l5/mockups/rounding/: nearest 10, 100, 1,000, 10,000, 100,000, 1,000,000, whole number, riyal, tenth, hundredth, 1 decimal place, halfway, one number to several places, several numbers, estimate a sum and a difference, quick). Fixed: "hundredth" was read as "hundred" (22.745 drew 0 to 100); end labels sat on the strip's edge; long end labels (547,700) ran to the edge (the line now leaves room); money halfway prints QR 3.50; a number right on halfway says "It is right on the fold" / "Which way does halfway go?" instead of before or after; the estimate step read as a fragment.
Count: 187 in 17 lessons (catalog estimate 520 counted every estimate, number line estimate and measure-to-the-nearest problem; those belong to number-line-position, measure-length and other types, or are claims and reverse questions left untyped). G4-G5 also get the strip (not place value counters): it is the same model as the Write it number line.
Full dump (by grade): times-table-array 1514, quick-fact 403, shapes-2d 350, count-sequence 278, add-sub-one-place 277, fraction-of-shape 275, rounding 187, number-bonds 121, make-10-to-add 45; every rounding problem was untyped before, no other problem changed type.

## quick-fact design check fixes (18 Dec, after the check: PASS with fixes)
1. Counters with a 5+ character label (1,000, 10,000) are bigger: r 34, gap 78, label font 14 ("10,000" was 11).
2. 18 − 12 names the landing point: "Start at 18. Jump back 10 to 8. Then jump back 2 more."
3. A card that leads in with "Count on" ("Count on 1,000: 3,000 + 1,000 =") says "3,000 is 3 thousands. Count on 1 thousand." ("Count back" the same way for −).
4. One ten frame and short counter rows are drawn 1.4x bigger (pictures under 460 wide, capped at 640).
5. Start number: the bigger number by default (Tim, 6 Dec), but when the card's own lines name the start ("Start at 3", "Make 10: 7 + 3", "Move 5 to fill the first frame", "8 needs 2 to make 10", "Show 3 in a ten frame") the step follows the card. ", the bigger number" is said only when the start is the bigger number and it comes second. 8 problems now start where the card starts (e.g. g1-add-two-2-digit-numbers-across-a-10 pre-0 5 + 6: "Start at 5. Jump 5 to make 10."; g4-find-the-difference pre-2 3 + 4: "Start at 3").
Count unchanged: quick-fact 403; full dump by grade, every other count the same and no problem changed type (25 quick-fact steps changed wording). Mockups redrawn in wrm-l6-l5/mockups/quick-fact/.
