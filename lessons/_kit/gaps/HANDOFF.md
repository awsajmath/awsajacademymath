# Handoff: Show me steps for every first-three Best tool (27 Dec)

Tim's rule: a Best tool must open with the problem's own numbers and work through the WHOLE problem step by step (Show me). A tool that does not suit comes off, and a better one takes its place. Every row should show 3 tools that work; 2 is fine when no third one truly fits.

## Done (not for you)
- Number line, Place value chart, Base-ten blocks, Array, Counting stick: live (PRs 560, 569).
- 94 hand-swapped problems (best_fixes_gaps.json) and 957 problems (a1 to a6.js): written, being published from the project thread.
- 1,770 more problems (b1 to b8.js), all lessons that are not in lists/lessons-left.txt: written and checked with check.js, being published from the project thread.
Do not edit a1 to b8.js. Use new file names (c1.js, c2.js, ...).

## Done on 27 Dec, second project (c1 to c51.js)
- **c1 to c29.js**: the 483 lessons of lists/lessons-left.txt. Counted in a real browser: 3,132 slide problems had a first-three tool with no steps, or a short row (968 of them Extra Practice). All written, read a second time, played. Live with PR 585.
- **c31 to c40.js**: old steps that stopped before the whole answer (the list below, lists/tools-to-mend.csv where it still held, handoff/tool-check/LEFT_27DEC.md, and what the tool check found): about 700 tools on 446 problems. `swap(id, 'tool', 'tool', work)` (the same name twice) from c31.js on gives the data `first: 1`: gapsteps.js then asks these steps before the tool's own, and the button stays as it is.
- **c42.js**: 30 rows that showed the same tool two times: the second one is another tool now.
- **c43.js, c44.js**: a last count of all 1,090 lessons in a real browser (scan, then click) found 45 tools with no Show me in lessons of the first part: all written. Open tasks ("Find 2 ways") that showed only 1 way: mended.
- **c45 to c50.js**: the last steps of 1,446 open or three-star problems were read in the lessons of the first part. About 515 tools that stopped too early or answered another question: mended. A tool that shows 1 way and says "Now find another way" was kept where the key does not list every way.
- **Mastery**: 16 doubtful tools and about 900 sharemat were clicked in a real browser: all open their steps. 12,824 mastery rows show only 1 or 2 tools on purpose: they are left as they are.
- The thermometer's upward arrows (extra_d_shapes.js) now point up.

## Left
See the last lines of this file ("Not done").

## How the steps work
- `lessons/_kit/gaps/*.js`: hand-written files. They call `put / swap / add / off` (read `dsl.js`, 30 lines).
- `build.js` makes `lessons/player/tk/gaps/<grade>.js` (data) and `marks.json`. `lessons/player/tk/gapsteps.js` asks that data LAST, only when a tool has no steps of its own, so older steps never change (but see `first` above, and a button that is only a name, { k: 'partwhole' }). A problem is found by a mark of its words and answer; if either changes it loses the steps, so finish word changes first.
- A changed row (swap, add, off) is a record in `lessons/_kit/best_fixes_gaps.json` (sixth list of `best_fixes_smd.py`). A row stands in SEVERAL guide notes of a lesson; `gaprows.py` finds all copies.

## Steps of the work (scratch folder WORK, outside the repo; run the kit from inside it; kit = lessons/_kit/gaps/kit)
1. Count: `node kit/scan.js scan.jsonl LESSONS.txt` (first three tools of every slide problem; about 4 seconds a lesson, 4 browsers).
2. Drop false alarms: `node kit/click.js in.json ck1.out` with `[{slug,q,k}]` clicks the real button. Do it for partwhole, coordgrid, areamodel and sharemat (some have steps only when clicked). Name the output ck*.out: mklist.py reads those.
3. Lists: `mkdir w; python3 kit/mklist.py c 8 scan.jsonl` makes w/c1.txt and w/c1.json ... (about 200 problems for each helper).
4. Helpers: give each one `lessons/_kit/gaps/BRIEF.md` (write WORK and the repo root into it) and its NAME. Medium effort, never max. One helper does 200 to 230 problems in 20 minutes for about 270,000 tokens.
5. `node lessons/_kit/gaps/build.js WORK/w/c*.json --rows rows.json`
6. `node kit/toc2.js slugs.json` (a JSON list of the lessons in rows.json; writes toc_g.json), then `python3 kit/gaprows.py new.json rows.json w/c*.json` with only the rows of your own files, add its records to best_fixes_gaps.json, then `python3 lessons/_kit/best_fixes_smd.py LESSONS` and `python3 kit/gapcheck.py HEAD best_fixes_gaps.json` (0 wrong).
7. Play them in the real lessons: `node kit/play.js places.json out.jsonl 4`; read every line with `none`, `off`, `word`.
8. `node lessons/_kit/tool_check.js LESSONS` (names the changed lessons; commit tool_check.json, player/toolsoff.js, handoff/tool-check/to-fix.csv). A right tool that it takes off: read it, then `--fine LESSON PROBLEM TOOL`.

## Before each merge
Join the newest main; no conflict marks (`git grep -lE '^(<<<<<<< |>>>>>>> )'`); `python3 lessons/_kit/build_assess_help.py --check`; `python3 lessons/_kit/publish.py --write` then `--check`; `python3 lessons/_kit/check_copies.py` must say 0 differ, commit copies.json; `node lessons/_kit/handoff/team/tests/showmore_test.js` 0 failed. One merge at a time, only when no publish runs. It is live when both "Publish GitHub Pages" and "Deploy Cloudflare site" pass at your merge or a later one. Packed site size stays under 900 MB (815 MB on 27 Dec), files under 19,000.

## Traps

- **2 or 3 ways: the number sentence at the top must name every way.** The last picture shows the last way, so a top line with only way 1 does not fit it. `toplines.json` holds the top lines of 70 tools that had this fault; `build.js` puts them in place of the one in the hand-written file.
- **The name of the steps on the page is `AwsajToolSteps`.** Until 27 Dec it was `AwsajGaps`, a name that `cpa_types.js` also uses for its own pictures. The file that came last wiped out the other: a tool tapped early had no steps, and the Steps panel lost its written pictures. Before you give a page a new `window.` name, look for it in all of `lessons/player`.
- Match a problem's row to its WHOLE note, not its first words: near-twin problems got each other's tool until that was fixed.
- Problems of one lesson with the same words and answer are kept apart by their place ('youdo-3@mark').
- `cards` steps: keep `<` outside `*...*`. `bx` marks the answer with [ ], the others with *...*.
- Do not write a problem's picture from a guess: say only what the words, the key and the working tools say.
- The old `rod` button has no Show me: dsl.js turns put(.., 'rod', ..) into a swap for base10.
- The guard in extrawork.js drops steps of the older extra files for a first-three tool when the page has no answer; gapsteps.js is not touched by it.
- A row can hold a tool the check keeps off (3 written, 2 seen): a new tool takes that place (gaprows.py does it).
- The browser work is the slow part: do not run more than 4 pages at once on 4 cores.

- A button with no numbers of its own ({ k: 'partwhole' }) used to open empty; gapsteps.js now loads it when its steps exist. If a tool still says none in play.js, look at `resolve()` in tk.js first.

- `build.js` reads the files in number order (c9 before c31): when two files hold the same problem and tool, the later file wins.
- A Why line that starts with "Check: a + b = c" is turned into other words by the player (tk.js): write "Check it: ...".
- A real browser is not on every computer. Then: a check-only workflow on a branch of its own (contents: read, no secrets, never merged) that runs kit/scan.js, kit/play.js, kit/click.js or tool_check.js, 12 lessons a shard, and prints the results as notes on the run.
- After a publish a browser that had the site open can show old player files for some time. GitHub Pages lets a browser keep a file for 10 minutes; Cloudflare asks it to check each time. The service worker (sw.js) shows its kept copy when the network is slow (over 10 seconds). Test in a fresh browser.

## Old steps seen to be wrong: all mended in c31 to c40.js
- g5-fractions-as-division ido-0 sharemat: shows 20 dates, not 22
- g1-divide-by-5 youdo-7 equalgroups, array: "Now divide by 20"
- g1-recognise-three-quarters youdo-9 paperfold: says red, the cubes are green
- g1-tell-time-to-the-hour youdo-8 countingstick: 15 minutes, the slide shows 10
- g1-find-a-third youdo-8 fractionbar: solves 2 ÷ 1/3
- g1-measure-in-centimetres youdo-6 numberline: "Stop at 2" does not answer it
- g1-subtract-two-2-digit-numbers-across-a-10 youdo-7 base10: 27 − 0, no exchange
- g2-measure-lengths-of-a-set-of-objects-to-the-nearest-whole-unit youdo-7, youdo-6 ruler: inches for cm, 5 for 4
- g2-show-measurement-data-on-a-line-plot youdo-6 numberline, partwhole: not the question
- g2-complements-to-100 youdo-6 base10: ends 100 + 0
- g2-add-up-to-four-two-digit-numbers youdo-2 column, numberline: end at 7, not 78
- g2-compare-lengths youdo-0 doublenumberline: "5 m and 50 cm is longer"
- g3 no-exchange subtraction lesson youdo-9 base10, column: 3,210 − 0
- g4-multiplicative-comparison-...-unknown-multiplier youdo-6 barbuilder: says Ben, the slide says Bilal
- pk-how-many-did-i-take-away youdo-0 (extra_a_count.js): 10 to 8, the slide shows 8 to 6
- pk-compare-capacity wedo-3 pour: says the wide glass, the key says the bottle
- g1-choose-notes-and-coins youdo-7 numberline, g1-bonds-to-100-tens youdo-10 numberline, g1-compare-numbers youdo-14 base10: do not end on the whole answer
- extra_d_shapes.js `therm`: upward arrows (mended)

## Not done
- 12,824 short Mastery rows (1 or 2 tools) were left as they are.
- Rows that show the same tool two times with different numbers (about 1,700 in all lessons) were left: only rows of this job with a doubled tool were changed.
- Pictures of the new steps were judged on sheets drawn without a browser, so the font there is not the lesson's own. A sample was looked at on the live site.
- The endings of open tasks ("Find 2 ways") were read for every lesson; the steps before them only where a helper mended them.
- Answer slides (27 Dec, after the answer slide check of all lessons): about 150 lessons have an answers list whose small pictures hold numbers under 9 px (of a slide 1,600 px wide). The green answer beside them is big. Only pk-verbal-counting-beyond-20 slide 18 and the powers of 10 lesson slide 19 got a taller picture row (`style="flex-grow:4"` on the row).
- The printed We Do and You Do pages of the powers of 10 lesson keep the exponent close to the 0 (7.25 × 10²): it can be read. The slides were mended.
