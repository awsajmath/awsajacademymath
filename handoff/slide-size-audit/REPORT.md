# Slide size audit (report only)

Tim, 4 Dec: *"Many of the problems are small and don't take up the full space. Make them large and centered using the full space as a rule, unless we need to work things out, then give room for that."* Rule: DESIGN_RULES.md, "Slides: problems fill the space". **Nothing was changed**: this is the list for Tim to look at first.

## How it was measured

- Checker: `lessons/_kit/handoff/team/tests/slide_fill_audit.js` (Playwright). Every slide of every lesson (935 lessons, 17853 slides, title slides left out), in the player at 1366 x 768.
- Usable area: under the bar, inside the slide margins (1500 x about 770 of the 1600 x 900 slide).
- Problem content: text lines, pictures, answer boxes, table cells (not the bar, badges, box labels, hidden answers, the "Then tick" line).
- **small**: the content's box covers under 45% of the usable width or height. **small in its box**: on grid slides (warm-up, check, exit), the median problem fills under 45% of its own box (the grid fills the slide, the problems inside do not). **off-center**: the content's center is more than 12% of the width or 15% of the height from the area's center (nearly always: sits high, empty space below).
- **tiny text**: under 28 px on the slide shown 1366 wide (32.8 px of the 1600 slide). **tiny answer box**: under 40 px tall or 50 px wide on the 1366 slide.
- **room to work**: a large empty bordered or shaded box (8% or more of the usable area). Those slides are not counted as small.
- All numbers per slide: `handoff/slide-size-audit/slides.csv`. Screenshots: blue dashed = usable area, pink = the content's box (drawn by the checker, not on the real slide).

## Summary

- 6860 of 17853 slides (38%) are too small or off-center: 3621 small, 921 small inside their box, 5518 off-center.
- 3029 slides have text under 28 px; 6491 have answer boxes under 40 px tall.
- 0 slides have a room-to-work area.
- The size is set by a handful of renderer functions, so a fix per kind (below) fixes every lesson at once after a re-render.

## By grade

| Grade | slides | too small or off-center | small (slide) | small in its box | off-center | tiny text | tiny answer box | room to work |
|---|---|---|---|---|---|---|---|---|
| pk | 1724 | 800 | 470 | 24 | 751 | 330 | 145 | 0 |
| k | 2536 | 926 | 582 | 71 | 805 | 398 | 1014 | 0 |
| g1 | 2560 | 945 | 566 | 105 | 746 | 434 | 1123 | 0 |
| g2 | 2945 | 1162 | 605 | 188 | 909 | 487 | 1188 | 0 |
| g3 | 2777 | 1037 | 469 | 169 | 829 | 466 | 1095 | 0 |
| g4 | 2805 | 1064 | 507 | 201 | 788 | 474 | 1002 | 0 |
| g5 | 2506 | 926 | 422 | 163 | 690 | 440 | 924 | 0 |

## By part

| Part | slides | too small or off-center | small (slide) | small in its box | off-center | tiny text | tiny answer box | room to work |
|---|---|---|---|---|---|---|---|---|
| Warm-up | 1870 | 299 | 0 | 299 | 0 | 0 | 1340 | 0 |
| Check | 1870 | 837 | 302 | 606 | 417 | 0 | 458 | 0 |
| Learn | 935 | 1 | 0 | 0 | 1 | 935 | 900 | 0 |
| I Do | 2343 | 570 | 272 | 0 | 382 | 0 | 1245 | 0 |
| We Do | 3620 | 1173 | 617 | 0 | 933 | 1 | 1136 | 0 |
| You Do | 1870 | 1648 | 972 | 0 | 1648 | 1870 | 19 | 0 |
| Exit | 935 | 757 | 646 | 16 | 757 | 223 | 219 | 0 |
| Extra Practice | 4410 | 1575 | 812 | 0 | 1380 | 0 | 1174 | 0 |

## By problem type (slide kind)

| Kind | slides | too small or off-center | small (slide) | small in its box | off-center | tiny text | tiny answer box | room to work |
|---|---|---|---|---|---|---|---|---|
| problem-picture+lines | 5375 | 796 | 348 | 0 | 485 | 1 | 3555 | 0 |
| problem-picture | 2722 | 864 | 444 | 0 | 635 | 0 | 0 | 0 |
| problem-lines | 2135 | 1517 | 770 | 0 | 1434 | 0 | 0 | 0 |
| warmup-grid | 935 | 299 | 0 | 299 | 0 | 0 | 529 | 0 |
| warmup-answers | 935 | 0 | 0 | 0 | 0 | 0 | 811 | 0 |
| check-grid | 935 | 727 | 302 | 606 | 307 | 0 | 229 | 0 |
| check-answers | 935 | 110 | 0 | 0 | 110 | 0 | 229 | 0 |
| learn | 935 | 1 | 0 | 0 | 1 | 935 | 900 | 0 |
| youdo-list | 935 | 842 | 486 | 0 | 842 | 935 | 9 | 0 |
| youdo-answers-list | 935 | 806 | 486 | 0 | 806 | 935 | 10 | 0 |
| exit-grid | 935 | 757 | 646 | 16 | 757 | 223 | 219 | 0 |
| problem-prompt-only | 139 | 139 | 139 | 0 | 139 | 0 | 0 | 0 |
| problem-bignum | 2 | 2 | 0 | 0 | 2 | 0 | 0 | 0 |

By what is on the slide (a slide can have more than one):

| Has | slides | too small or off-center | small (slide) | small in its box | off-center | tiny text | tiny answer box | room to work |
|---|---|---|---|---|---|---|---|---|
| answer-box + picture | 6596 | 1202 | 513 | 393 | 738 | 1046 | 5981 | 0 |
| answer-box | 2502 | 1402 | 748 | 416 | 917 | 22 | 510 | 0 |
| picture | 5699 | 1649 | 838 | 88 | 1289 | 110 | 0 | 0 |
| text only | 3056 | 2607 | 1522 | 24 | 2574 | 1851 | 0 | 0 |

## Which code makes each kind, and the proposed fix

All in `lessons/_kit/render_html.py` `build()` (slides) and `lessons/player/player.css`. Proposed only, not done. Most kinds share one cause: the content is placed with fixed font sizes and fixed top margins, so it sits at the top at its set size whatever the free space; the player only ever scales **down** (fitSlide/fitBox), never up.

**One fix for most kinds (proposal):** in the player, after fitSlide, scale the slide's content block **up** to the usable area (keep the margins, cap at about 2x, and center it), the mirror of today's shrink-to-fit; slides with a room-to-work area keep that area and grow the rest. Then the per-kind CSS below is only polish.

### problem-picture+lines (5375 slides; 796 too small or off-center; 1 tiny text)
- Made by: build(): prob() -> pbody() with a picture and work lines (render_html.py 357-368): .prompt 50 px, .pvis max 1250 x 470, .frame 40 px
- Proposed fix: Center the prompt + picture + lines as one block in the usable area (flex column, justify-content:center); let the picture grow to the free height; .frame at 56 px.

### problem-picture (2722 slides; 864 too small or off-center; 0 tiny text)
- Made by: build(): prob() -> pbody() picture only (.pvis max-height 470 px)
- Proposed fix: Center the block vertically; picture max-height = usable height minus the prompt (about 600 px).

### problem-lines (2135 slides; 1517 too small or off-center; 0 tiny text)
- Made by: build(): prob() -> pbody() with no picture: .frame.huge (66 px, fixed 150 px top margin)
- Proposed fix: The work text ('153 ☐ 160', '489 498 849 839') scales up to fill: font-size from the line length (about 100-140 px for a short line), centered in the space under the prompt; the answer boxes grow with it (1.5em x 1em).

### warmup-grid (935 slides; 299 too small or off-center; 0 tiny text)
- Made by: build(): warm-up cells + W4_CSS (render_html.py lines 187-194, 318-327); text sizes in player.css .wcell
- Proposed fix: Size the warm-up text from the cell: .wtxt to about 64-72 px (as .wcalc already is) and the picture max-height to the cell's free height; shrink only when the text is long (the player's fitBox already scales down overflow).

### warmup-answers (935 slides; 0 too small or off-center; 0 tiny text)
- Made by: build(): warm-up answer cells .acell (render_html.py 329-333, W4_CSS .w4ans)
- Proposed fix: Same as the warm-up grid: .atxt and .aval at 56-64 px, picture max-height 170 px; the answer boxes grow with the text (1.5em x 1em).

### check-grid (935 slides; 727 too small or off-center; 0 tiny text)
- Made by: build(): check_cells() (render_html.py 335-345); player.css .ccell .ctxt (34 px, or .huge 60 px with a 200 px top margin)
- Proposed fix: Center the problem vertically in each 700 px cell (flex column, justify-content:center) instead of the fixed 200 px top margin; .ctxt 44-50 px; pictures max-height about 380 px.

### check-answers (935 slides; 110 too small or off-center; 0 tiny text)
- Made by: build(): check_cells(show=True) (render_html.py 345)
- Proposed fix: As the check grid.

### learn (935 slides; 1 too small or off-center; 935 tiny text)
- Made by: build(): Learn slide (render_html.py 346-356): .learn chips + picture, .rule, .say
- Proposed fix: Mostly fills the slide; raise the Arabic gloss (.chip .arw i, 24 px) to 30 px; picture keeps its fit.

### youdo-list (935 slides; 842 too small or off-center; 935 tiny text)
- Made by: build(): You Do list .ylist (render_html.py 369-380): rows 86 px tall, 32 px text, at the top
- Proposed fix: Rows share the usable height (flex column, each row 1/n of it); text 40-48 px; the list is centered; the pop-up (template.ypop) already shows each problem big.

### youdo-answers-list (935 slides; 806 too small or off-center; 935 tiny text)
- Made by: build(): You Do answers .ylist.ans (render_html.py 381-382): 26 px question, 32 px answer
- Proposed fix: As the You Do list: rows share the height, question 36-40 px, answer 44 px; or 2 columns when there are more than 6 problems.

### exit-grid (935 slides; 757 too small or off-center; 223 tiny text)
- Made by: build(): exit cells .egrid/.ecell (render_html.py 383-394): 560 px cells, .etxt 38 px, .frame 48 px with a 120 px top margin
- Proposed fix: Center the problem in each cell (flex column, justify-content:center); .etxt 44 px and .frame 64-80 px; with one exit problem, one cell across the full width.

### problem-prompt-only (139 slides; 139 too small or off-center; 0 tiny text)
- Made by: build(): prob() with no work and no picture: only the 50 px prompt
- Proposed fix: Many are 'Draw ...' or 'Explain ...' tasks, where the empty slide is in effect room to work but nothing marks it. Proposal: prompt at 64-72 px, and a marked room-to-work box under it (dashed, labeled) so the space reads as on purpose; a non-drawing prompt-only problem gets its prompt large and centered.

### problem-bignum (2 slides; 2 too small or off-center; 0 tiny text)
- Made by: build(): prob() -> pbody() .bignum (100 px, 170 px top margin)
- Proposed fix: Center vertically; 120-160 px for a short number line.

## Worked example: G2 Compare numbers to 1,000 (`lessons/g2-compare-numbers-to-1000`)

Tim named this lesson. Every slide (title left out):

| Slide | Part | Kind | Prompt | Measured | Flags | Screenshot |
|---|---|---|---|---|---|---|
| 2 | Warm-up | warmup-grid | 45 + 30 = | content 83% wide x 63% tall; in its box 40%; 3 small answer box(es) 54x36 | small-in-box, tiny-box | [s2](examples/g2/g2-compare-numbers-to-1000-s2.png) |
| 3 | Warm-up | warmup-answers |  | content 92% wide x 86% tall; in its box 89%; 4 small answer box(es) 46x31 | tiny-box | [s3](examples/g2/g2-compare-numbers-to-1000-s3.png) |
| 4 | Check | check-grid | Which is greater: 46 or 64? | content 93% wide x 54% tall; in its box 44%; center off by 1% / 17% (sits high) | off-center, small-in-box | [s4](examples/g2/g2-compare-numbers-to-1000-s4.png) |
| 5 | Check | check-answers | Which is greater: 46 or 64? | content 93% wide x 82% tall; in its box 96% | ok | [s5](examples/g2/g2-compare-numbers-to-1000-s5.png) |
| 6 | Learn | learn |  | content 99% wide x 81% tall; text 20 px; 3 small answer box(es) 46x31 | tiny-text, tiny-box | [s6](examples/g2/g2-compare-numbers-to-1000-s6.png) |
| 7 | I Do | problem-picture+lines | Which number is greater? Circle A or B. | content 83% wide x 84% tall | ok | [s7](examples/g2/g2-compare-numbers-to-1000-s7.png) |
| 8 | I Do | problem-picture | Write <, > or =. | content 83% wide x 47% tall; center off by 0% / 23% (sits high) | off-center | [s8](examples/g2/g2-compare-numbers-to-1000-s8.png) |
| 9 | We Do | problem-picture | Write <, > or =. | content 83% wide x 47% tall; center off by 0% / 23% (sits high) | off-center | [s9](examples/g2/g2-compare-numbers-to-1000-s9.png) |
| 10 | We Do | problem-picture | Circle all the numbers greater than 350. | content 83% wide x 74% tall | ok | [s10](examples/g2/g2-compare-numbers-to-1000-s10.png) |
| 11 | We Do | problem-lines | Circle the missing words. | content 72% wide x 44% tall; center off by 0% / 25% (sits high) | small, off-center | [s11](examples/g2/g2-compare-numbers-to-1000-s11.png) |
| 12 | We Do | problem-lines | Write <, > or =. | content 26% wide x 44% tall; center off by 0% / 25% (sits high) | small, off-center | [s12](examples/g2/g2-compare-numbers-to-1000-s12.png) |
| 13 | You Do | youdo-list | 1★Write <, > or =. | content 100% wide x 76% tall; text 26 px | tiny-text | [s13](examples/g2/g2-compare-numbers-to-1000-s13.png) |
| 14 | You Do | youdo-answers-list | 1★Write <, > or =.295 &lt; 372 | content 92% wide x 75% tall; text 21 px | tiny-text | [s14](examples/g2/g2-compare-numbers-to-1000-s14.png) |
| 15 | Exit | exit-grid | Write <, > or =. | content 90% wide x 33% tall; in its box 50%; center off by 2% / 27% (sits high) | small, off-center | [s15](examples/g2/g2-compare-numbers-to-1000-s15.png) |
| 16 | Extra Practice | problem-lines | ★★ Which number is the greatest? Circle. | content 69% wide x 44% tall; center off by 0% / 25% (sits high) | small, off-center | [s16](examples/g2/g2-compare-numbers-to-1000-s16.png) |
| 17 | Extra Practice | problem-lines | ★★★ Write a digit to make it true. | content 58% wide x 44% tall; center off by 0% / 25% (sits high) | small, off-center | [s17](examples/g2/g2-compare-numbers-to-1000-s17.png) |

What it shows: the problem slides put a 50 px prompt and a 66 px work line at the top ("153 ☐ 160" is 26% of the width, 44% of the height, its center 25% above the middle); the exit ticket fills a third of the height; the You Do list and answers are 26 px and 22 px text; the warm-up's "3 × 5 = ☐" is 36 px text in a 340 px box with a 54 x 36 answer box. With the proposed scale-up, "153 ☐ 160" would show at about 2x (the cap), centered.

## Worst 30 (other lessons, at most 2 per lesson)

Ranked by the smaller side of the content box (or of the median problem box on grid slides).

| # | Lesson | Slide | Part | Kind | Prompt | Measured | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | g4-multiply-a-4-digit-number-by-a-2-digit-number | 16 | Exit | exit-grid |  | content 19% wide x 10% tall; in its box 15%; center off by 26% / 23% (sits high) | [png](examples/01-g4-multiply-a-4-digit-number-by-a-2-digit-number-s16.png) |
| 2 | g5-add-and-subtract-decimals | 14 | Exit | exit-grid |  | content 22% wide x 10% tall; in its box 15%; center off by 26% / 23% (sits high) | [png](examples/02-g5-add-and-subtract-decimals-s14.png) |
| 3 | g5-add-and-subtract-integers | 16 | Exit | exit-grid |  | content 27% wide x 10% tall; in its box 15%; center off by 26% / 23% (sits high) | [png](examples/03-g5-add-and-subtract-integers-s16.png) |
| 4 | g1-recognise-tens-and-ones | 20 | Extra Practice | problem-prompt-only | ★★ Draw tens and ones to show 42. | content 59% wide x 10% tall; center off by 0% / 41% (sits high) | [png](examples/04-g1-recognise-tens-and-ones-s20.png) |
| 5 | g1-write-numbers-to-100-in-words | 18 | Extra Practice | problem-prompt-only | ★★ Write 87 in words. | content 38% wide x 10% tall; center off by 0% / 41% (sits high) | [png](examples/05-g1-write-numbers-to-100-in-words-s18.png) |
| 6 | g2-measure-and-draw-accurately | 11 | We Do | problem-prompt-only | Use your ruler. Draw a line 6 cm long. | content 61% wide x 10% tall; center off by 0% / 41% (sits high) | [png](examples/06-g2-measure-and-draw-accurately-s11.png) |
| 7 | g2-measure-and-draw-accurately | 12 | We Do | problem-prompt-only | Use your ruler. Draw a line 40 mm long. | content 64% wide x 10% tall; center off by 0% / 41% (sits high) | [png](examples/07-g2-measure-and-draw-accurately-s12.png) |
| 8 | g2-measure-in-centimetres-and-millimetres | 12 | We Do | problem-prompt-only | Use a real ruler. Draw a line 5 cm and 6 mm long. | content 80% wide x 10% tall; center off by 0% / 41% (sits high) | [png](examples/08-g2-measure-in-centimetres-and-millimetres-s12.png) |
| 9 | g2-measure-in-centimetres-and-millimetres | 17 | Extra Practice | problem-prompt-only | Use a real ruler. Draw a line 5 cm and 6 mm long. | content 80% wide x 10% tall; center off by 0% / 41% (sits high) | [png](examples/09-g2-measure-in-centimetres-and-millimetres-s17.png) |
| 10 | g3-add-up-to-two-4-digit-numbers-no-exchange | 18 | Extra Practice | problem-prompt-only | ★★ 3,007 + 560 = | content 36% wide x 10% tall; center off by 0% / 41% (sits high) | [png](examples/10-g3-add-up-to-two-4-digit-numbers-no-exchange-s18.png) |
| 11 | g3-subtract-two-4-digit-numbers-more-than-one-exchange | 17 | Extra Practice | problem-prompt-only | ★★ 910 − 456 = | content 33% wide x 10% tall; center off by 0% / 41% (sits high) | [png](examples/11-g3-subtract-two-4-digit-numbers-more-than-one-exchange-s17.png) |
| 12 | g3-triangles | 13 | We Do | problem-prompt-only | Draw a right-angled triangle on the grid. | content 66% wide x 10% tall; center off by 0% / 41% (sits high) | [png](examples/12-g3-triangles-s13.png) |
| 13 | g3-write-money-using-decimals | 19 | Extra Practice | problem-prompt-only | ★★ Draw notes and coins to show QR 6.46. | content 71% wide x 10% tall; center off by 0% / 41% (sits high) | [png](examples/13-g3-write-money-using-decimals-s19.png) |
| 14 | g4-multiples | 11 | We Do | problem-prompt-only | Write the multiples of 2 up to 20. | content 54% wide x 10% tall; center off by 0% / 41% (sits high) | [png](examples/14-g4-multiples-s11.png) |
| 15 | g4-multiply-a-2-digit-number-by-a-2-digit-number | 18 | Extra Practice | problem-prompt-only | ★★★ Use the column method. | content 50% wide x 10% tall; center off by 0% / 41% (sits high) | [png](examples/15-g4-multiply-a-2-digit-number-by-a-2-digit-number-s18.png) |
| 16 | g4-read-and-write-numbers-to-1000000 | 16 | Extra Practice | problem-prompt-only | ★★ Write 608,030 in words. | content 47% wide x 10% tall; center off by 0% / 41% (sits high) | [png](examples/16-g4-read-and-write-numbers-to-1000000-s16.png) |
| 17 | g5-draw-shapes-accurately | 7 | I Do | problem-prompt-only | Draw a rectangle 6 squares long and 4 squares wide | content 86% wide x 10% tall; center off by 0% / 41% (sits high) | [png](examples/17-g5-draw-shapes-accurately-s7.png) |
| 18 | g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 22 | Extra Practice | problem-prompt-only | ★★ Write 4.09 in words. | content 41% wide x 10% tall; center off by 0% / 41% (sits high) | [png](examples/18-g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form-s22.png) |
| 19 | g5-the-mean | 8 | I Do | problem-prompt-only | Find the mean of 3, 9, 6 and 10. | content 51% wide x 10% tall; center off by 0% / 41% (sits high) | [png](examples/19-g5-the-mean-s8.png) |
| 20 | g5-the-mean | 10 | We Do | problem-prompt-only | Find the mean of 12, 15 and 9. | content 49% wide x 10% tall; center off by 0% / 41% (sits high) | [png](examples/20-g5-the-mean-s10.png) |
| 21 | g1-add-by-making-10 | 4 | Check | check-grid | 6 + = 10 | content 89% wide x 12% tall; in its box 15% | [png](examples/21-g1-add-by-making-10-s4.png) |
| 22 | g1-find-change-us-dollars-cents | 4 | Check | check-grid | QR 1 = dh | content 95% wide x 12% tall; in its box 15% | [png](examples/22-g1-find-change-us-dollars-cents-s4.png) |
| 23 | g1-subtract-two-2-digit-numbers-not-across-a-10 | 4 | Check | check-grid | 8 − 7 = | content 90% wide x 12% tall; in its box 15% | [png](examples/23-g1-subtract-two-2-digit-numbers-not-across-a-10-s4.png) |
| 24 | g2-add-1s-across-a-10 | 4 | Check | check-grid | 27 + = 30 | content 92% wide x 12% tall; in its box 15% | [png](examples/24-g2-add-1s-across-a-10-s4.png) |
| 25 | g2-add-lengths | 4 | Check | check-grid | 1 cm = mm | content 94% wide x 12% tall; in its box 15% | [png](examples/25-g2-add-lengths-s4.png) |
| 26 | g2-complements-to-100 | 4 | Check | check-grid | 4 + = 10 | content 92% wide x 12% tall; in its box 15% | [png](examples/26-g2-complements-to-100-s4.png) |
| 27 | g2-divide-by-8 | 4 | Check | check-grid | 3 × 8 = | content 88% wide x 12% tall; in its box 15% | [png](examples/27-g2-divide-by-8-s4.png) |
| 28 | g2-multiply-a-2-digit-number-by-a-1-digit-number-with-exchange | 4 | Check | check-grid | 4 × 3 = | content 89% wide x 12% tall; in its box 15% | [png](examples/28-g2-multiply-a-2-digit-number-by-a-1-digit-number-with-exchange-s4.png) |
| 29 | g2-multiply-by-8 | 4 | Check | check-grid | Double 4 = | content 92% wide x 12% tall; in its box 15% | [png](examples/29-g2-multiply-by-8-s4.png) |
| 30 | g2-related-calculations | 4 | Check | check-grid | 6 tens = | content 90% wide x 12% tall; in its box 15% | [png](examples/30-g2-related-calculations-s4.png) |

## Slides with a room-to-work area (0)

None found: no slide has a blank work area today. Students work on the sheet. If Tim wants room on the slide for some problems (for example the column method), that is a new look: 3 mockups first.

<!-- content-start -->
## Content problems (report only)

Found by `lessons/_kit/handoff/team/tests/slide_content_audit.py` (reads the slide HTML of all 935 lessons, 17853 slides). Counts are slides (a slide is counted once per problem kind). Every hit: `handoff/slide-size-audit/content.json`. Screenshots show the slide as it opens in the player (answers not revealed).

| # | Problem | Slides | Lessons |
|---|---|---|---|
| 1 | Answer slides that show no answers | 2805 | 935 |
| 2 | You Do rows with only the instruction | 1870 | 935 |
| 3 | Inline choices run together as text | 811 | 404 |
| 4 | Stray choice letters ("A B") with no box | 191 | 96 |
| 5 | Broken prompts (box, then ": write ...") | 13 | 8 |
| 6 | "Which ...?" with no way to answer | 455 | 208 |
| 7 | HTML codes shown as text (&lt;) | 144 | 45 |

### By grade

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| pk | 330 | 220 | 0 | 0 | 0 | 32 | 0 |
| k | 357 | 238 | 61 | 63 | 0 | 136 | 35 |
| g1 | 384 | 256 | 104 | 50 | 4 | 78 | 2 |
| g2 | 447 | 298 | 146 | 20 | 5 | 59 | 10 |
| g3 | 432 | 288 | 143 | 29 | 1 | 51 | 21 |
| g4 | 450 | 300 | 168 | 18 | 2 | 55 | 41 |
| g5 | 405 | 270 | 189 | 11 | 1 | 44 | 35 |

### By part

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Warm-up | 935 | 0 | 0 | 0 | 3 | 89 | 19 |
| Check | 935 | 0 | 0 | 0 | 10 | 334 | 10 |
| Learn | 0 | 0 | 0 | 0 | 0 | 0 | 10 |
| I Do | 0 | 0 | 17 | 21 | 0 | 8 | 21 |
| We Do | 0 | 0 | 263 | 64 | 0 | 24 | 32 |
| You Do | 935 | 1870 | 0 | 0 | 0 | 0 | 16 |
| Exit | 0 | 0 | 78 | 12 | 0 | 0 | 12 |
| Extra Practice | 0 | 0 | 453 | 94 | 0 | 0 | 24 |

### 1. Answer slides that show no answers (2805 slides)

Every answer slide (Warm-up answers, Check answers, You Do answers) opens with all answers hidden: the player hides `.aval` and the You Do `.a` (`player.js` STEP_SEL / stephide) until each is clicked or stepped with the arrows. That is by design (reveal one at a time), but it looks like answers are missing. On top of that the question keeps its empty answer box and the answer shows beside it ("45 + 30 = ☐ ... = 75"): render_html.py writes the question unchanged (`atxt`, `ctxt`, `q`) and adds the answer in `aval`. Proposed: write the answer into the box on answer slides (and keep step-reveal as an option).

- g2-compare-numbers-to-1000 slide 3 (Warm-up): Warm-up answers: all 4 answers hidden until clicked; 4 questions keep an empty answer box beside the answer (screenshot not taken yet)
- g4-roman-numerals-to-1000 slide 3 (Warm-up): Warm-up answers: all 4 answers hidden until clicked; 3 questions keep an empty answer box beside the answer (screenshot not taken yet)

### 2. You Do rows with only the instruction (1870 slides)

render_html.py `build()` writes each You Do row from the prompt only (`plain(p['prompt'])`); the numbers are in the problem's picture or work line, which only the pop-up (`template.ypop`, `pbody()`) shows. The You Do answers rows repeat the same instruction. Proposed: add the work line (or a small copy of the picture) to the row, e.g. "Write <, > or =.  295 ☐ 372".

- g2-compare-numbers-to-1000 slide 13 (You Do): 6 of 6 rows, e.g. "1  Write <, > or =." (screenshot not taken yet)
- g4-roman-numerals-to-1000 slide 13 (You Do): 6 of 6 rows, e.g. "1  Write the numbers." (screenshot not taken yet)

### 3. Inline choices run together as text (811 slides)

The def gives the choices as one text line in the work (`frame`), so the slide shows plain words or numbers with nothing to circle. Proposed: render choice lines as separate tappable chips (spaced, boxed), from a choices list in the def.

- g2-compare-numbers-to-1000 slide 11 (We Do): Circle the missing words. / 328 is less than is greater than 344 (screenshot not taken yet)
- g4-kilograms-and-kilometres slide 13 (We Do): Tiny says: “To change grams to kilograms, multiply by 1,000.” Circle True or False. / True False (screenshot not taken yet)

### 4. Stray choice letters ("A B") with no box (191 slides)

The def's work line is just the choice letters ("A B") under a picture with A and B in it. Proposed: drop the line (the letters are in the picture) or show them as large circle-able chips.

- g2-compare-numbers-to-1000 slide 7 (I Do): Which number is greater? Circle A or B. / A B (under a picture) (screenshot not taken yet)
- g4-compare-volume slide 19 (Extra Practice): ★★ Write or = to compare the volumes. / A B (under a picture) (screenshot not taken yet)

### 5. Broken prompts (box, then ": write ...") (13 slides)

The check/warm-up `slide` text puts the instruction after the problem ("38 ☐ 83: write < or >"), and the answer box lands before the colon. Proposed: split into a prompt ("Write < or >.") and the problem ("38 ☐ 83"), like the I Do / We Do slides.

- g2-compare-numbers-to-1000 slide 4 (Check): 38 83: write < or > (screenshot not taken yet)
- g3-divide-a-3-digit-number-by-a-1-digit-number slide 2 (Warm-up): 435 453: write > or < (screenshot not taken yet)

### 6. "Which ...?" with no way to answer (455 slides)

The question asks "Which ...?" but the slide gives no instruction (circle, write) and no answer box; on Check A the picture shows the two numbers with nothing to circle. Proposed: add "Circle the greater number." (or a box) in the def's slide text.

- g2-compare-numbers-to-1000 slide 4 (Check): Which is greater: 46 or 64? (picture only) (screenshot not taken yet)
- g5-divide-by-a-decimal slide 2 (Warm-up): Which is larger: 0.38 or 0.4? (screenshot not taken yet)

### 7. HTML codes shown as text (&lt;) (144 slides)

Answers with < or > are escaped twice (`esc()` on text that the def already escaped), so the slide shows "401 &lt; 426". Mostly in the hidden Answer and the You Do answers. Proposed: unescape before `esc()` in render_html.py (or stop pre-escaping in the defs).

- g2-compare-numbers-to-1000 slide 6 (Learn): 2 x &gt; e.g. "" (screenshot not taken yet)
- g5-compare-and-order-any-integers slide 8 (I Do): 1 x &gt; e.g. "Answer: &gt;" (screenshot not taken yet)

<!-- content-end -->

## Questions for Tim

1. Fix approach: one player-side scale-up (content grows to fill the usable area, capped at about 2x, centered) for every lesson at once, or per-kind CSS in render_html.py? **Recommendation: the player scale-up**, plus the You Do list and exit-ticket layout changes; it needs 3 mockups first (new look).
2. You Do list (26-32 px text): grow rows to share the height, or 2 columns when there are many problems? **Recommendation: share the height**, 2 columns over 6 problems.
3. Exit ticket with 2 cells: center each problem in its cell and make it larger? **Recommendation: yes.**
4. Prompt-only slides (for example "Draw tens and ones to show 42."): the space under the prompt is where the teacher works it out. Mark it as a room-to-work box, or leave it? **Recommendation: a marked box** (needs 3 mockups).
