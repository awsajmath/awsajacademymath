# L5 Write it brief: time-durations (how long, end and start times, units of time, the 24-hour clock)

The Write it text for time problems. Students are ELL and SPED, K-5, so every line is short, plain and mathematically correct. The words follow L6's See it for this type (cpa_types.js time-durations template): a time line with stops, then jumps ("to the o'clock first, then whole hours, then the minutes left"); a bar model for units ("1 hour is 60 minutes. Draw 3 bars of 60."); a shaded clock for half, a quarter and three quarters of an hour; the day line 0 to 24 with a jump of 12 hours. Make it is a geared clock turned in the same jumps.

## Input and output
- Problem list: the L6 template's problems (lessons/_kit/handoff/l6/types/time-durations.md, 187 problems in 62 lessons) plus the non-quick problems of the 13 core lessons (g1-hours-in-a-day, g1-minutes-in-an-hour, g2-days-and-hours, g2-hours-and-minutes-use-durations, g2-hours-and-minutes-use-start-and-end-times, g2-minutes-and-seconds, g2-solve-problems-with-time, g2-units-of-time, g3-convert-from-the-24-hour-clock, g3-convert-to-the-24-hour-clock, g3-hours-minutes-and-seconds, g3-years-months-weeks-and-days, g4-convert-units-of-time): 308 problems; no key had an entry yet.
- Output per lesson: lessons/steps-write/<slug>.json, { "<q>": { goal, steps, why, say, answer, note? } }, bare problem ids as keys.
- Work folder: /home/claude/l5work/time-durations/ (sel_sorted.json the list, drafts/lib.py the builders, b1-b3.py the entries, fix.py the hand fixes, build.py writes out/).

## How long from A to B (the See it's stops)
The stops are the template's tdStops: inside one hour, one jump (or a jump to the next 10 first when the start is not on a 10, as the See it draws it: 9:15, 9:20, 9:50); across an hour, the o'clock first, then whole hours, then the minutes left.
- One jump, minutes in 5s: "Start at 2:10." / "Count on in 5s to 2:45: 15, 20, 25, 30, 35, 40, 45." / "That is 7 jumps of 5: 35 minutes." / "So from 2:10 to 2:45 is 35 minutes."
- Stops: "Start at 3:35. Jump to the o'clock first." / "Jump to 4:00: 25 minutes." / "Jump to 4:12: 12 minutes." / "Add the jumps: 25 + 12 = 37 minutes." / So line. Quick boxes drop the first line.
- Hours and minutes: "Add the minutes: 10 + 35 = 45. Then add 1 hour." / or "40 + 45 = 85 minutes." "85 minutes is 60 + 25: 1 hour and 25 minutes." The So line uses the card's form ("1 hour and 25 minutes", "1 h 17 min", "2 hours 16 minutes").

## End time and start time (jumps on or back)
Hours first, then to the o'clock if the minutes cross it, then the rest: "Start at 6:45 p.m." / "Jump on 1 hour to 7:45 p.m." / "Jump on 15 minutes to 8:00 p.m." / "Jump on 8 more minutes to 8:08 p.m." / "So the film ends at 8:08 p.m." Start times: "Start at 8:45 p.m. Count back." / "Jump back 1 hour to 7:45 p.m." ... "So it starts at 7:15 p.m." "70 minutes" first says "70 minutes is 60 + 10: 1 hour and 10 minutes." Times are written as the card writes them (a.m. / p.m. on every time when the card uses them; 24-hour 09:50 stays 24-hour). A 24-hour or 12-hour answer adds one line before So ("12:45 a.m. is just after midnight. Midnight is 00: 00:45.").

## Units of time (bar model)
- Big to small: "1 hour is 60 minutes." / "Draw 3 bars of 60." / K-G2 "Add: 60 + 60 + 60 = 180." G3-G5 "3 groups of 60: 3 × 60 = 180." (G3-G4 warm-ups whose guide adds keep the adding) / "Add the 17 seconds: 120 + 17 = 137." / "So 3 hours = 180 minutes."
- Small to big: "1 minute is 60 seconds." / "Draw a bar of 360. Cut off 60 at a time." / G3+ "How many 60s make 360? 360 ÷ 60 = 6." (G2 counts in 60s) / left over: "Count in 7s: 7, 14 ... 49. That is 7 weeks." "52 − 49 = 3 days are left."
- Facts: 1 hour (long hand once round, count in 5s), 1 minute (second hand), 1 day (hour hand round 2 times: 12 + 12), 1 week (say the days and count), 1 year (say the months and count).
- Half, a quarter, three quarters of an hour: "Draw a clock. Shade a quarter of it: 12 round to the 3." / "Count the 5s in the shaded part: 5, 10, 15." / So.

## The 24-hour clock (day line)
- 24 to 12: "Find 18 on the day line. It is after 12 noon." / "18 is 13 or more. Jump back 12 hours: 18 − 12 = 6." / "The minutes stay 10." / "So 18:10 is 6:10 p.m." (00 is midnight: 12 a.m.; 12:xx is p.m.; under 13 the hour stays).
- 12 to 24: "It is p.m. Count on 12 hours: 8 + 12 = 20." / a.m. "The hour stays 8. Use 2 digits: 08." / 12 a.m. is 00, 12 p.m. stays 12.

## Other kinds (written by hand)
Circle the unit (quick or long), compare (change to the same unit, then <, > or =), order shortest first, true or false and "says" items (the check, then "So circle False. ..."), leap years (the gap, ÷ 4), calendars and months, stopwatches, races (fewer seconds is faster), the bike hire (QR beside the price, riyals in the words), TV after homework (the gap).

## QC (done for every entry)
Built from explicit numbers in drafts/b1-b3.py; every So line checked against the card key (or the guide where an Exit key is empty, with a note). check_write.py and cw.py: only chained-sum false positives ("24 + 24 + 24 = 72" read as "24 + 24 = 72"); chain.py 0 errors. No say chunk over 7 words (signs count), no step over 16. US spelling, no em dashes, no swap / regroup / trade / borrow / carry.
