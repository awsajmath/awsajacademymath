# Do the site's own browser tests work? (Audit 3.0, main 49675a306)
**Score: 2 of 5.** The tests are many and look at the right things, but most of them cannot be trusted today: a true alarm is hard to see among old test data and fixed waits. A 5 needs: green on main, test problems read from the lesson and not typed in, waits for the page and not for a time, one command that ends in an hour.

## What was run
The folder holds 206 test files. 69 were started, on a crowded machine, as 99 runs. 32 runs ended well. By file: 27 passed whole, 42 failed or did not end. **137 files were not run at all**, and 22 runs stopped at 7 minutes before their end. I started no test again. I opened named lessons by hand. guide_tabs, help and home stopped when the browser was closed, so they say nothing about the site.

## Failed tests, sorted
| Kind | Tests |
|---|---|
| Failed before this audit (list in ADDENDUM) | base10_calm (same 2), showme_place (63 lines; base10 10 were known), tools_aplus (more than the 1 known), tryit_place (same 1), tools_planned1, draw_tools (stops) |
| **Test out of date** | showme_count, showme_line, showme_part, showme_place, showme_arr, showme_frac: the test holds the problem and answer typed in from before the lessons changed. 270 fault lines in 150 lessons. 252 were set beside today's problem and nearly all name another problem or a tool that is no longer on its row; 18 could not be matched. 13 opened to the end: 12 tools end on the right answer of today's problem, 1 is 3-T-04 below. barmodel_round2 and grid_round2: new words for Why, and 100 - 61 now takes the 1 first, as the owner decided. ell_box: needs a port number. exchange_digits, 2,546 / 8: the 2 already stands in the thousands place, the slide is right. |
| Test stops with an error of its own (likely out of date, not proved) | equalgroups_round2, tools_planned_a, bigview, bubble_close, glance_b2, fullscreen_link, areatiles_demo |
| Timeout or busy machine only | tools_touch, exit_corrections, group_lesson (no fault line at all); guide_step_scroll, feedback_everywhere, help, home, guide_tabs; find_all_boxes (12 lines "did not go back": 4 slides opened by hand, all go back); exchange_digits on g4-subtract-two-mixed-numbers slide 25 (fills and hides rightly); base10_move (another reader ran it alone, 42 of 42); challenge (both pop-ups open by hand, no error) |
| Not settled | answer_focus (2 lines), catchup (2), clear_main_bar (1), aplus and besttools (small buttons, order of the Guide), tools_planned_b and c (1 paper folding opened: not cut) |
| **The site is wrong** | see below |

## Real faults the tests found
| ID | What | Where | Count | Size | How seen |
|---|---|---|---|---|---|
| 3-T-01 | The student page leaves out Daily fluency without a word. The link asks for fluency and exit; only the exit ticket opens. k-1-more is right | k-near-doubles opened; also k-compare-numbers-with-the-same-number-of-tens, k-find-a-half-of-an-object-or-a-shape, k-find-a-quarter-of-an-object-or-a-shape, k-find-and-make-number-bonds-to-20, k-tell-the-time-to-the-half-hour, k-tell-the-time-to-the-hour, g1-recognise-a-third | 12 by the test (it names 8), 1 opened | medium | opened |
| 3-T-02 | The answer is on the slide before Show answer: 1.42 stands over the division while the box under it is empty | g5-divide-decimals-by-integers I Do 3 (slide 10) | 1 | medium | opened |
| 3-T-03 | The Steps ask for a number that is already shown | g2-add-fractions Warm-up 1 (632 in the picture and in the step before), g4-short-division homework 13 (8). g1-add-by-making-10 Warm-up 4 is right | 2 seen; the test stopped early | small | opened |
| 3-T-04 | The part-whole model says 6 + 7 = 13 and never answers "Is Saad right?" | k-write-number-sentences We Do 2 | 1 | small | opened |

## Not run
137 of 206 files, among them those after "home_row" in the alphabet, apart from the tools tests that were run first. So nothing here speaks for printing, MW4K, new numbers, Steps, search or Intervention tests. mw4k_large, pdf_view_tools and frac_bars passed alone for another reader.

## Advice
1. Read the problem and the answer from the lesson, not from a typed list. This clears most of about 270 false alarms.
2. Wait for "ready", not for a fixed time.
3. Add three checks for faults this audit found by eye: each thing stands on its pan; no old answer mark after new numbers; two frames of a PDF never meet.
4. A test must not write in the site's folder: 2 pictures in lessons/_kit/handoff/team/qa/guide_tabs were changed by the run and must not be saved to main.

## Update, 29 December: the rest of the files
All 206 files were started or tried. 102 passed, 74 failed, 25 ran out of time (10 minutes) and 5 did not finish. The machine was busy all the time. The score stays 2.
- print_builder_test with its port: 80 passed, 1 timeout. search_test with its port: 163 passed, 1 timeout.
- Most new failures expect the older screen (simplify_*), older start values of a tool (tools_w1a to tools_w4, tools_preload) or Talk first, parts and skill records on review days (talk_first, papers_land, xpsheet). They were read in the logs and not opened on the site one by one.
- Not settled: parts_test on g4-order-fractions-less-than-1 You Do 6 (fraction strips), ownparts_test, wordcards_test (1 line), steps_ask_test (1 line).
