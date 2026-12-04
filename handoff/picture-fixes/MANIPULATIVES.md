# One look per manipulative (style guide, in progress)

Tim, 4 Dec ("Simplify" item 8): each manipulative is drawn ONE way everywhere (slides, sheets, assessments, homework,
warm-ups, Regenerate, tools). The full picture sheet (base-ten style A, counters, ten frames, place value counters, number
lines, fraction bars) follows after the wrong/misleading pass, matched to the tools-frame drawings, and goes to Tim BEFORE any
drawing code changes. The clock is done first (priority request).

## Analog clock (done: one module)
- **Python:** `lessons/_kit/clock.py`, `clock_svg(h, m, size="3.5cm", hands=True, hour_hand=True, minute_hand=True,
  numbers=True, hour_col, min_col, face, label)` returns an `<svg>` string.
- **JS:** `lessons/_kit/clock.js`, `AwsajClock.clockSVG(h, m, {size, hands, hourHand, minuteHand, numbers, hourCol, minCol,
  face, label})` (browser global, or `require()` in Node). Same geometry: the Python and JS output are byte-identical.
- **Picture:** `clock-sheet.png` (8:00, 12:30, 3:15, 9:45, 6:30, 11:55). Make it again with `python3 lessons/_kit/clock.py > clocks.html`.

Rules (Tim, 4 Dec):
- At least **3.5 cm across on paper** (the default size). On slides, at least **60% of its space**.
- **Numbers 1 to 12 large** (24 of 200 units, bold) and **never hidden**: they are drawn last with a white halo, so a hand passes
  under a number with a clear gap.
- **Hour hand thick and clearly shorter:** 11 wide and 40 long, against 5.5 wide and 62 long for the minute hand. It moves with
  the minutes, so 3:30 points half way between 3 and 4.
- Hour hand **blue**, minute hand **red** (the same colors the clock tool uses when the hands are colored).
- **60 minute ticks**, with the 5-minute ticks longer and thicker.
- `hands=False` gives a blank face for "Draw the hands".

Users to switch to it: lesson defs (the clock helpers in `defs/_w07_g1.py`, `_w07_g3.py`, `_yb*.py`, `_pk_a.py`, `_g3_rounding.py`),
papers in the player (`lessons/paper/paper.js`, owned by the papers-in-player session), warm-up and homework generators
(warmups-all session) and Regenerate.
