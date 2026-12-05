# Guide: SAY, ASK, LOOK FOR coverage

Made by `node handoff/simplify-player/guide_counts.js <port> both <every pk- and g3- slug>` on 2026-12-04 (lessons/player/guide3.js). Lessons: every PK4 (pk-) and G3 (g3-) lesson that uses the player (254), named on the command line (a run over all 935 lessons was cut short to report in time). The Guide reads lessons/guide3/<slug>.json first (main 3104affca: a file for every lesson) and makes a line from the lesson's own data only when the file, the slide's entry or that field is missing.

### Classic layout (?layout=classic)

A unit is one slide with a guide note, or one problem on a slide with several problems (each one is picked in turn). 254 lessons, 4653 slides with a guide note, 8273 units; 254 slides have no "This problem" note or are the title slide, and show the guide as before; 0 units have a note but none of the three lines (no card, the guide shows as before).

Each cell: units lacking the line as shown (lessons/guide3 entry first, the made line when it is missing) / units lacking it with the made lines only (no guide3 file).

| Group | Units | With a guide3 entry | No SAY | No ASK (before the fallback) | No ASK at all | No LOOK FOR ✓ (right answer) | No LOOK FOR ✗ (mistake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| All | 8273 | 8273 | 0 (0.0%) / 4 (0.0%) | 0 (0.0%) / 3611 (43.6%) | 0 / 4 | 0 (0.0%) / 4 (0.0%) | 0 (0.0%) / 164 (2.0%) |
| PK4 (pk-) | 3025 | 3025 | 0 (0.0%) / 4 (0.1%) | 0 (0.0%) / 871 (28.8%) | 0 / 4 | 0 (0.0%) / 4 (0.1%) | 0 (0.0%) / 99 (3.3%) |
| G3 | 5248 | 5248 | 0 (0.0%) / 0 (0.0%) | 0 (0.0%) / 2740 (52.2%) | 0 / 0 | 0 (0.0%) / 0 (0.0%) | 0 (0.0%) / 65 (1.2%) |

Where ASK came from: hand 8273 (note = a question in the teacher words or Watch for Say; slide = the slide's own question; made = "What is 6,058 + 30?", "How many dots?", "<the task> How do you know?"; steps = "What do we do first?"; hand = lessons/guide3/<slug>.json).

Where LOOK FOR ✓ came from: hand 8273 (answer = the slide's .aval / Answer / answers slide; students = the note's Students say (no blanks); np = No writing access "Correct when"; frame = a Students say sentence frame with blanks; hand = lessons/guide3/<slug>.json).

### A+ layout (?layout=aplus)

A unit is one slide with a guide note, or one problem on a slide with several problems (each one is picked in turn). 254 lessons, 4653 slides with a guide note, 8273 units; 254 slides have no "This problem" note or are the title slide, and show the guide as before; 0 units have a note but none of the three lines (no card, the guide shows as before).

Each cell: units lacking the line as shown (lessons/guide3 entry first, the made line when it is missing) / units lacking it with the made lines only (no guide3 file).

| Group | Units | With a guide3 entry | No SAY | No ASK (before the fallback) | No ASK at all | No LOOK FOR ✓ (right answer) | No LOOK FOR ✗ (mistake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| All | 8273 | 8273 | 0 (0.0%) / 4 (0.0%) | 0 (0.0%) / 3611 (43.6%) | 0 / 4 | 0 (0.0%) / 4 (0.0%) | 0 (0.0%) / 164 (2.0%) |
| PK4 (pk-) | 3025 | 3025 | 0 (0.0%) / 4 (0.1%) | 0 (0.0%) / 871 (28.8%) | 0 / 4 | 0 (0.0%) / 4 (0.1%) | 0 (0.0%) / 99 (3.3%) |
| G3 | 5248 | 5248 | 0 (0.0%) / 0 (0.0%) | 0 (0.0%) / 2740 (52.2%) | 0 / 0 | 0 (0.0%) / 0 (0.0%) | 0 (0.0%) / 65 (1.2%) |

Where ASK came from: hand 8273 (note = a question in the teacher words or Watch for Say; slide = the slide's own question; made = "What is 6,058 + 30?", "How many dots?", "<the task> How do you know?"; steps = "What do we do first?"; hand = lessons/guide3/<slug>.json).

Where LOOK FOR ✓ came from: hand 8273 (answer = the slide's .aval / Answer / answers slide; students = the note's Students say (no blanks); np = No writing access "Correct when"; frame = a Students say sentence frame with blanks; hand = lessons/guide3/<slug>.json).

Classic and A+ give different lines on 0 of the units both walked.

Run time 439 s.

Notes
- A guide3 entry is per slide: on a slide with several problems (Warm-up, Check, You Do, Exit) its lines stay the same when another problem is picked; only the box name on the card changes. Without an entry the made lines follow the picked problem.
- "Before the fallback" = an ASK found in the data (guide3, a question in the teacher words or Watch for Say, or the slide's own question). The made ASK ("What is 6,058 + 30? How do you know?", "How many dots?", "<the task> How do you know?", "What do we do first?") fills the rest.
- A made-lines-only sample of 40 lessons across all grades (1,382 units, before the guide3 files) gave: no SAY 0, no ASK before the fallback about 44%, no LOOK FOR ✓ 0, no LOOK FOR ✗ 18 (1.3%), plus 1 unit with no lines at all.
