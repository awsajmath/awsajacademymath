# Guide3 status (SAY / ASK / LOOK FOR per slide)

Rules, slide order and the checker: `handoff/guide3/README.md`. Run `PYTHONDONTWRITEBYTECODE=1 python3 lessons/guide3/check_guide3.py` (must show 0 failures) before every push.
One section per grade; each grade's agent edits only its own section.

## PK4 (pilot)
In progress.

## G3 (pilot)
In progress.

## K

- Lessons done: 119 / 119. Slides written: 2,808.
- Checker (`--grade k`): 119 lessons, 2808 slides checked: 0 failures.
- Method: each slide's lines come from that slide's own prompt, answer box and per-problem guide (`window.LESSON.guideSlides`: Introduce, Watch for) in `lessons/<slug>/index.html`, shortened to the K word limits; then every checker failure and every weak line found in review was rewritten by hand. Multi-problem slides list every badge answer from the slide's answers slide. Sign answers name both numbers ("40 < 70"). True/False slides name the speaker ("Is Tiny right?") and, where the claim is wrong, the mistake states the wrong belief ("Thinks 1 less than 6 is 7.").
- Odd things (lessons not changed; for Tim):
  - `lessons/index.json` slide counts are out of date for 55 K lessons (e.g. k-1-less says 25; the built page has 30 slides). The lines follow the built page.
  - Some K slides use names that are not Qatar names (Jack, Max, Ron, Kim, Ben, Kay, Sam, Alex, Tom, Ned, Mo, Jo). The lines use the slide's own names so they match.
  - Draw, estimate and "show it 2 ways" slides have no single answer; LOOK FOR describes a right drawing (e.g. "Any 3 lines through the middle").
  - k-1-more-1-less slide 26: the lesson's own Watch for ("Writes 1 less than 10 is 19 or 0") does not match the problem (1 more than 36, 1 less than 41); the guide line uses "Writes 35 or 42: goes the wrong way."
  - Many Warm-up / Check slides hold 3 or 4 problems; the ASK line asks about one of them (box 1 on the question slide, box 3 or C on the answers slide).

## G1

- Lessons done: 43 / 128. Slides written: 953.
- Checker (`--grade g1`): 43 lessons, 953 slides checked: 0 failures
- Odd things found so far (lessons not changed; for Tim):
  - Some slides use non-Qatar names (Max, Rosie, Sam, Jack, Kim, Alex). The lines use the slide's own names.

## G2

Lessons done: 52 / 149. Slides written: 1100. Checker (`--grade g2`): 0 failures.
Notes:
- Slides with several problems (Warm-up, Check, You Do list, 2-card Exit) list every answer with its badge, taken from the slide's own answers slide.
- Extra Practice slides that repeat a We Do problem word for word reuse that We Do slide's lines.

## G4
30 / 150 lessons done, 610 slides. Checker: 0 failures (--grade g4).
Method: lines written per slide from each lesson's slides, answers and notes (lessons/<slug>/index.html); multi-problem slides (Warm-up, Check, You Do, Exit) list every answer.

## G5
In progress: 45 / 135 lessons, 916 slides (alphabetical order; next: g5-equivalent-fractions-on-a-number-line). Checker: 0 failures.
- Multi-problem slides (Warm-up, Check, You Do lists and answers, 2-card exits) list every badge answer exactly as the slide gives it.
- Odd: several lessons use names that are not Qatar names (Dora, Tommy, Whitney, Rosie, Scott, Ron, Eva ...); the lines avoid names.
