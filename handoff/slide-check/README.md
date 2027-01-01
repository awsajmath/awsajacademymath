# Answer slides: the full read before a new audit

Written 27 December 2026, when main was 8eb02e9a9. Site code: `lessons/player/`. This folder is not published.

The check opens every lesson in the real player as a teacher sees it, presses Show answer on each slide, reads the finished slide and
lists what is wrong. It costs almost no tokens: a script does the reading. Tokens go to looking at pictures and mending.

| File | What it does |
|---|---|
| `lessons/_kit/slide_check.js` | the check (how to run it is at its top) |
| `lessons/_kit/slide_read.js`, `slide_rules.js` | how a slide is read, what counts as a fault |
| `lessons/_kit/slide_check.json` | `seen` (what was read), `faults` (known, not mended yet), `fine` (a person looked: it is right) |
| `lessons/_kit/handoff/team/tests/slide_check_test.js` | its test; add `rules` for the 1 second part |
| `handoff/slide-check/part.js` | the lessons of part 1 of 5, 2 of 5 and so on |
| `handoff/slide-check/shot.js` | a picture of any slide after Show answer |
| `handoff/slide-check/you_do_measure.js` | You Do answers: rows on each other, off the slide, tiny drawings |
| `handoff/slide-check/fillscan.js`, `fillscan_judge.py` | numbers filled into the wrong boxes |
| `handoff/slide-check/join_lists.js` | joins two versions of `slide_check.json` |

## State on 27 December

- main's list has 159 findings in 103 lessons, but it is behind: of 43 of those lessons, read again on a page that has not changed
  since, 40 were clean. Expect the full read to take most of them off.
- 878 of 1,090 lesson pages changed since they were last read (952 lessons on the calendar, the rest are older pages). So read all of them.
- Known and small, if nobody has mended them since: g5-solve-problems-with-coordinates slides 31, 38, 39, 45, 46, 48, 50, 52, 54 (a −1 on
  the axis is covered); g5-introduction-to-long-division slide 24 (the small box in the sentence stays empty); g5-ratio-and-fractions
  slide 20 (rows touch by 9 to 13 px).

## How to run it

Needs Node with Playwright and Chromium. If `require('playwright')` fails: `export NODE_PATH=$(npm root -g)`.

1. `python3 lessons/_kit/publish.py --check` (30 seconds, up to 2 minutes the first time), `python3 lessons/_kit/check_copies.py --check`
   (about 1 minute), `python3 lessons/_kit/extra_order.py --check` (15 seconds). On 8eb02e9a9 all three pass: 0 copies differ, 0 lessons out of order.
   `publish.py --check` also fails on conflict marks in published files. For the rest: `git grep -lE '^(<{7}|>{7}) '` (read each hit: a
   document or test may quote them).
   Required too: `python3 lessons/_kit/check_copies.py --pdf`. The publish does not compare the printed PDFs with their sheets, so only this finds a PDF that is out of date.
   Required too: read a sample of the newly written Steps and Guide notes against their slides. The copy check can miss a mistake in them when the slide itself did not change.
   A copy that differs from its slide now stops both publishes (PR 578). The error names the fix.
2. The read. On one machine with 4 cores: `node lessons/_kit/slide_check.js --all`, about 3 to 4 hours. Run it in the background and keep the
   output in a file. If it stops, run it again without `--all`: it goes on with the lessons not read yet.
   With helpers, each on its OWN machine or its own copy of the repo and branch:
   `node lessons/_kit/slide_check.js $(node handoff/slide-check/part.js 1 5)` (then 2 5, 3 5 ...), about 45 minutes with 5 machines.
   Two runs in one copy overwrite each other's list. Join the lists after: each part changes only the lines of its own lessons.
3. `node handoff/slide-check/you_do_measure.js OUT.json LESSONS` and `node handoff/slide-check/fillscan.js OUT.json LESSONS` for all lessons
   (use `part.js` again), then `python3 handoff/slide-check/fillscan_judge.py OUT.json`. About 15 and 50 minutes on 4 cores. In
   `OUT.json` of the measure, `o` holds the faults of a lesson; no `o` lines means right.
4. After a mend: `node lessons/_kit/slide_check.js LESSON ...` for the lessons it touched, and commit `slide_check.json` with it. A change in
   the player's own code (`lessons/player/*.js`, `*.css`) does NOT start a new reading by itself: name the lessons.
5. Done when the list holds only `spare`, and every other finding is mended or marked fine after someone looked at its picture.

## How to judge a finding

Look at the slide (`node handoff/slide-check/shot.js OUTDIR lesson:slide`) before you mend or mark anything.
Right after a look: `node lessons/_kit/slide_check.js --fine LESSON SLIDE KIND`. It stays right until the problem changes.

| KIND | What it says | Usually |
|---|---|---|
| sum | a number sentence that is not true | real, mend first. Not a fault: "find all" answers such as "4 to 7" in a fraction |
| point | the decimal point is missing | real |
| box, gone | a box shows another number than the answer, or the answer is nowhere | real, mend first |
| ring, wrongring | nothing is ringed, or the wrong choice | real. Not a fault: a counter ringed to show an exchange; a ring that is drawn late (look at the picture) |
| empty | an answer box stays empty | real, unless the answer is shown right beside it (then small) |
| code | code on the slide | real, mend first |
| hidden, off | numbers hidden, words run off the slide | real |
| covered, words | something covers words, two texts on each other | look: see below |
| spare | a "find all" problem keeps an empty box, its answers are in the green bar | on purpose, leave it |

`covered` and `words` that are right:
- counters crossed out in a subtraction (g2-add-and-subtract-100s 12, g2-add-and-subtract-10s 11, g3-subtract-two-4-digit-numbers-one-exchange 8)
- a red frame round groups (g3-thousands 25), an exchange (g3-divide-a-2-digit-number-by-a-1-digit-number-1 9)
- the yellow mark behind "1 more" (pk-1-more 8 to 12)
- a wrong number replaced by the right one (g4-inverse-operations-addition-and-subtraction 13)
- small labels that stand close but can be read (g1-make-the-same-amount-us-dollars-cents 9, g2-interpret-pictograms 20, g2-measure-in-millimetres 12 and 24)
- also looked at and right: g4-compare-fractions-less-than-1 18 (sum), g4-equivalent-fractions-and-decimals-tenths 2 (ring)

Real `covered` and `words`: a point's letter over a step number, a filled shape over the axis numbers, one side length over another,
an answer over the word "inches".

`fillscan_judge.py` false alarms: gaps in two rows of a number track (8 / 10, 14, 16) and a table filled row by row. Compare each with its key.

## Traps

- The check does NOT see numbers that stand in the wrong boxes. On 27 December a change filled "7/4 = 3 4/4" and "4/7 > 5/4 > 4/11"
  on You Do answers, and it was published. After any change to `keyFill`, `cellFill` or `seenFill` in `lessons/player/magic.js` run
  `fillscan.js` on all lessons, and look at tables with gaps in more than one row.
- It cannot see meaning: a wrong reason, a picture that shows another number than the problem, a wrong paint color. The audit reads those.
- Always open lessons with `?layout=aplus&bar=simple&stems=auto`. Without it a test browser shows old layouts that no teacher sees.
- A machine under heavy load gives false faults. Read a lesson again alone before you call it broken.
- Never run two builders or two checks that write the same file at the same time.
- `slide_check.json` conflicts often. In a merge: save `git show :2:`, `:3:` and `:1:lessons/_kit/slide_check.json` to three files, then
  `node handoff/slide-check/join_lists.js OURS THEIRS BASE`. It says which lessons both sides read (`both`): read those again.
- The check only reports; it must not stop a publish. The owner has not said yes to that. Ask the owner with one question when the list is short.
- `lessons/_kit/publish.py --write` before every merge: it rebuilds the packed lesson files that the site really serves. A lesson change
  without it is not on the site.
