# Best-tool demonstrations: audit (M18, 11 Dec 2026)

Scope (the owner, 11 Dec): the audit, then the fraction compare fix. Scanned every lesson (10,238 problems with steps and a ★ best-tools row; 29,438 best-tool set-ups) by opening each lesson in Chromium and reading each problem's ★ set-ups against the problem's own words and answer. Script: /tmp/m18/audit.js and analyze.py (copied here as audit.js, analyze.py).

How to read the flags (machine checks, so some are false alarms; the counts show where to look first):
- **no problem demo (generic steps only)**: the set-up has no step list of its own; Show steps uses the tool's general steps (for example the fraction bar shades one part at a time to a hidden answer). Nothing written for THIS problem.
- **no demo / tool missing**: the ★ chip names a tool the player does not have (it does not open).
- **does not load the problem's numbers**: none of the problem's numbers is in the set-up (a false alarm when the tool loads them split, for example 12 as 10 + 2 in a ten frame).
- **answer not in the set-up**: the set-up does not hold the answer, so a demo cannot land on it.
- **loads 1 fraction of several**: a compare / add / subtract problem with 2 or more fractions loads one bar. FIXED for the fraction bar in this PR (see below); fraction strips still to do.
- **number tool on a problem with no numbers**: a counting tool on a word or picture problem (may not fit, like the Part-whole model on "A slice is a ___ of the pizza").

## Totals

| Flag | Set-ups |
|---|---|
| no problem demo (generic steps only) | 28,032 |
| no demo | 1,406 |
| tool missing | 1,406 |
| does not load the problem's numbers | 13,352 |
| answer not in the set-up (demo cannot land on it) | 4,496 |
| loads 1 fraction of several | 95 |
| number tool on a problem with no numbers (may not fit) | 595 |

## By grade

| Grade | no problem demo (generic steps only) | no demo | tool missing | does not load the problem's numbers | answer not in the set-up (demo cannot land on it) | loads 1 fraction of several | number tool on a problem with no numbers (may not fit) |
|---|---|---|---|---|---|---|---|
| g1 | 4,674 | 253 | 253 | 2,294 | 572 | 0 | 180 |
| g2 | 2,923 | 27 | 27 | 1,515 | 441 | 0 | 20 |
| g3 | 4,967 | 139 | 139 | 2,414 | 889 | 4 | 28 |
| g4 | 5,508 | 295 | 295 | 2,866 | 1,144 | 43 | 34 |
| g5 | 3,554 | 252 | 252 | 1,385 | 1,007 | 48 | 103 |
| k | 6,406 | 440 | 440 | 2,878 | 443 | 0 | 230 |

## By tool (top 30 by flags)

| Tool | no problem demo (generic steps only) | no demo | tool missing | does not load the problem's numbers | answer not in the set-up (demo cannot land on it) | loads 1 fraction of several | number tool on a problem with no numbers (may not fit) |
|---|---|---|---|---|---|---|---|
| numberline | 3,637 | 0 | 0 | 1,553 | 280 | 0 | 82 |
| pvchart | 2,229 | 0 | 0 | 1,416 | 460 | 0 | 53 |
| base10 | 1,385 | 0 | 0 | 800 | 329 | 0 | 44 |
| tenframe | 1,195 | 0 | 0 | 541 | 284 | 0 | 154 |
| barmodel | 1,247 | 0 | 0 | 576 | 66 | 0 | 30 |
| array | 1,057 | 0 | 0 | 327 | 366 | 0 | 34 |
| column | 875 | 0 | 0 | 324 | 318 | 0 | 18 |
| bundles | 728 | 0 | 0 | 459 | 252 | 0 | 40 |
| partwhole | 843 | 0 | 0 | 323 | 51 | 0 | 27 |
| multchart | 722 | 0 | 0 | 206 | 298 | 0 | 0 |
| fractionbar | 756 | 0 | 0 | 300 | 124 | 37 | 0 |
| countingstick | 544 | 0 | 0 | 194 | 217 | 0 | 3 |
| cube | 666 | 0 | 0 | 243 | 44 | 0 | 0 |
| shapes2d | 527 | 0 | 0 | 303 | 106 | 0 | 0 |
| arrowcards | 478 | 0 | 0 | 319 | 79 | 0 | 0 |
| decimalgrid | 433 | 0 | 0 | 350 | 72 | 0 | 0 |
| numbertrack | 505 | 0 | 0 | 260 | 49 | 0 | 23 |
| equalgroups | 570 | 0 | 0 | 195 | 9 | 0 | 15 |
| grid | 399 | 0 | 0 | 213 | 92 | 0 | 0 |
| hundred | 443 | 0 | 0 | 165 | 67 | 0 | 16 |
| barbuilder | 416 | 0 | 0 | 189 | 26 | 0 | 0 |
| fractionstrips | 358 | 0 | 0 | 143 | 83 | 33 | 0 |
| clock | 352 | 0 | 0 | 205 | 31 | 0 | 0 |
| geoboard | 410 | 0 | 0 | 99 | 48 | 0 | 0 |
| compare | 333 | 0 | 0 | 195 | 8 | 0 | 0 |
| zoomline | 304 | 0 | 0 | 167 | 30 | 0 | 0 |
| counters | 289 | 0 | 0 | 123 | 32 | 0 | 0 |
| areamodel | 290 | 0 | 0 | 67 | 86 | 0 | 0 |
| coins | 245 | 0 | 0 | 118 | 78 | 0 | 0 |
| rekenrek | 231 | 0 | 0 | 147 | 20 | 0 | 30 |

## Examples

**no problem demo (generic steps only)**

- g1-10-more-10-less warm-0 [tenframe]: 12 − 5 =
- g1-10-more-10-less warm-0 [numberline]: 12 − 5 =
- g1-10-more-10-less warm-0 [partwhole]: 12 − 5 =
- g1-10-more-10-less warm-1 [numbertrack]: Count in 3s: 3, 6, 9, 369
- g1-10-more-10-less warm-1 [equalgroups]: Count in 3s: 3, 6, 9, 369
- g1-10-more-10-less warm-1 [numberline]: Count in 3s: 3, 6, 9, 369
- g1-10-more-10-less warm-2 [unitmeasure]: Circle the longer pencil.ABABB
- g1-10-more-10-less warm-2 [cube]: Circle the longer pencil.ABABB

**no demo**

- g1-10-more-10-less warm-2 [numrods]: Circle the longer pencil.ABABB
- g1-compare-lengths-and-heights pre-2 [numrods]: Which is taller?AB
- g1-compare-lengths-and-heights youdo-6 [numrods]: ★★★Order the heights. Start with the tallest.
- g1-compare-number-sentences wedo-3 [equationbalance]: .spick{display:inline-block;border:3px solid #9aa3ad;border-radius:14p
- g1-compare-volume-and-capacity pre-0 [pour]: Which glass is full?AB
- g1-compare-volume-and-capacity pre-1 [pour]: Which glass has more?AB
- g1-compare-volume-and-capacity ido-0 [pour]: .spick{display:inline-block;border:3px solid #9aa3ad;border-radius:14p
- g1-compare-volume-and-capacity ido-1 [pour]: .spick{display:inline-block;border:3px solid #9aa3ad;border-radius:14p

**tool missing**

- g1-10-more-10-less warm-2 [numrods]: Circle the longer pencil.ABABB
- g1-compare-lengths-and-heights pre-2 [numrods]: Which is taller?AB
- g1-compare-lengths-and-heights youdo-6 [numrods]: ★★★Order the heights. Start with the tallest.
- g1-compare-number-sentences wedo-3 [equationbalance]: .spick{display:inline-block;border:3px solid #9aa3ad;border-radius:14p
- g1-compare-volume-and-capacity pre-0 [pour]: Which glass is full?AB
- g1-compare-volume-and-capacity pre-1 [pour]: Which glass has more?AB
- g1-compare-volume-and-capacity ido-0 [pour]: .spick{display:inline-block;border:3px solid #9aa3ad;border-radius:14p
- g1-compare-volume-and-capacity ido-1 [pour]: .spick{display:inline-block;border:3px solid #9aa3ad;border-radius:14p

**does not load the problem's numbers**

- g1-10-more-10-less warm-0 [tenframe]: 12 − 5 =
- g1-10-more-10-less pre-0 [base10]: Count in 10s: 20, , 40
- g1-10-more-10-less pre-0 [bundles]: Count in 10s: 20, , 40
- g1-10-more-10-less pre-1 [bundles]: 56 = tens and ones
- g1-10-more-10-less pre-2 [tenframe]: 1 less than 17 is
- g1-10-more-10-less ido-0 [hundred]: .frame:has(.jbox),.frame:has(.sbox),.ctxt:has(.jbox),.wtxt:has(.jbox){
- g1-10-more-10-less ido-0 [base10]: .frame:has(.jbox),.frame:has(.sbox),.ctxt:has(.jbox),.wtxt:has(.jbox){
- g1-10-more-10-less ido-0 [bundles]: .frame:has(.jbox),.frame:has(.sbox),.ctxt:has(.jbox),.wtxt:has(.jbox){

**answer not in the set-up (demo cannot land on it)**

- g1-10-more-10-less warm-0 [tenframe]: 12 − 5 =
- g1-10-more-10-less warm-3 [tenframe]: 8 + 7 =
- g1-10-more-10-less pre-0 [bundles]: Count in 10s: 20, , 40
- g1-10-more-10-less pre-1 [hundred]: 56 = tens and ones
- g1-10-more-10-less pre-1 [base10]: 56 = tens and ones
- g1-10-more-10-less pre-2 [tenframe]: 1 less than 17 is
- g1-10s-and-1s-on-the-number-line-to-100 warm-1 [tenframe]: 8 + 5 =
- g1-10s-and-1s-on-the-number-line-to-100 warm-2 [bundles]: Count in 10s: 30, 40, 50, 304050

**loads 1 fraction of several**

- g3-divide-a-2-digit-number-by-a-1-digit-number-1 warm-2 [fractionbar]: 1/5 + 2/5 = 35
- g3-divide-a-2-digit-number-by-a-1-digit-number-1 warm-2 [fractionstrips]: 1/5 + 2/5 = 35
- g3-round-to-the-nearest-10 warm-2 [fractionbar]: Circle the greater fraction.3767 3/7 6/7 67
- g3-round-to-the-nearest-10 warm-2 [fractionstrips]: Circle the greater fraction.3767 3/7 6/7 67
- g4-decimal-sequences warm-2 [fractionbar]: Write <, > or =: 3/8 5/8 3858385838 < 58
- g4-decimal-sequences warm-2 [fractionstrips]: Write <, > or =: 3/8 5/8 3858385838 < 58
- g4-extend-growing-shape-patterns warm-2 [fractionlines]: Which is smaller? Circle. 2/3 2/9 29
- g4-extend-growing-shape-patterns warm-2 [fractionstrips]: Which is smaller? Circle. 2/3 2/9 29

**number tool on a problem with no numbers (may not fit)**

- g1-10-more-10-less warm-2 [numrods]: Circle the longer pencil.ABABB
- g1-10s-on-the-number-line-to-100 warm-1 [bundles]: Count the tens and ones. tens ones
- g1-10s-on-the-number-line-to-100 warm-1 [pvchart]: Count the tens and ones. tens ones
- g1-10s-on-the-number-line-to-100 warm-1 [base10]: Count the tens and ones. tens ones
- g1-add-two-2-digit-numbers-across-a-10 youdo-6 [base10]: ★★★Find the missing digits.
- g1-add-two-2-digit-numbers-across-a-10 youdo-6 [bundles]: ★★★Find the missing digits.
- g1-add-two-2-digit-numbers-across-a-10 youdo-6 [column]: ★★★Find the missing digits.
- g1-add-two-2-digit-numbers-not-across-a-10 youdo-5 [base10]: ★★★Find the missing digits.

## Fixed in this PR: fraction compare loads every fraction

Rule (the owner, 8 Dec): any problem that compares or adds / subtracts two or more fractions loads ALL of them, stacked bars of the
same whole length lined up at the left edge, each with its own label and Parts / Shaded controls; the demo ends by pointing
to the longer shaded part. lessons/player/tk/fractionbar.js: on Load this problem, the fraction bar reads the problem's own
fractions; with 2 or more and a compare word (greater, less, order, <, >, same) or + / −, it loads one bar per fraction. For a
compare, Show steps shades one bar per step ("Bar 1: 7 equal parts. Shade 3 of them: 3/7.") and ends "The 6/7 bar has the
longer shaded part, so 6/7 is greater." with that part lit green. Picture: before-after-fractions.webp.

## Not done yet (next steps for the owner to choose)
1. A written demo per problem (3 to 6 steps, one action per Next) for the most used tools: number line, ten frame, base ten,
   bar model, part-whole (with M17), array. 28,000 set-ups rely on the tools' general steps today.
2. The 1,406 chips that name a tool the player does not have (numrods, pour, equationbalance ...): build or swap.
3. Fraction strips: the same all-fractions rule.
4. Array tool: divider to column 0 and the answer boxes overlap (the owner's 4th example).
5. The Demonstrate / Explore switch on every tool (the owner's rule for all visual tools).
