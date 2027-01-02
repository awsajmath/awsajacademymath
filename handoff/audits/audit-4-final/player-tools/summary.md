# Lesson player and tools: results of the final audit

Version checked: main at efe61ae (PR 661). Nothing was changed. Faults found: 4 serious, 7 medium, 5 small. None of them stops a lesson on Sunday 3 or Monday 4 January, but all four serious ones are on slides taught from 4 to 7 January.

## What was checked
- **Steps:** a script played 4,054 Steps in 114 lessons to the end, with all 1,077 of week 15. No page error, no stuck step, no false sum. 6 were played and read by eye.
- **Tools:** a script opened all 4,867 tools of the 28 lessons of week 15. About 85 kinds of tool were opened by hand at 1366 x 768, with Show me to the end and most with Try it.
- **Fraction sums and black bars:** a script opened the tools of 548 of about 1,000 lessons, with every lesson that has a fraction in an exit ticket.
- **Player, by real taps at 1366 and 1920:** Slides, PDF, Both, Show answer, Support, Full guide, Class echo, the large tool window, 2 groups and 3 groups, Show or Print, and the Print screen with its key, groups and settings. No writing access on 2 problems. Easier, Same and Harder on 2 problems. iPad size on one lesson.
- **The site's own tests:** always_tools (109) and printpop (31) passed. print_builder passed 77 checks before my time limit stopped it.

## The 5 most important faults
1. **Column method sticks fraction digits together.** 3 1/5 − 4/5 becomes 65 − 45 = 20. 27 problems in 15 Grade 4 and 5 lessons, nearly all exit tickets. 12 are in week 15.
2. **Bar model paints a part near-black** so its number cannot be read. 32 problems in 18 lessons so far. Week 15: Grade 3 Two-step word problems, We Do 2.
3. **Ruler says a false length.** Grade 2 Solve longer by, We Do 1: "The stick is 16 cm long" for sticks of 52 and 36 cm. Week 15.
4. **Steps teach edges with a ten rod.** "How many edges?" shows 1 ten and 2 ones and says "Count the tens". 3 homework questions opened. Week 15: Grade 3 Find the rule, Homework 12.
5. **Easier, Same and Harder are on 57% of the problems of week 15** (404 of 711). The goal is about 80%. Four Grade 3 lessons are under 16%.

All places: `tool-faults-by-problem.csv`. Rows marked "no" under `sure` are only candidates found by script.

## Old serious faults, opened again
- **Not fixed:** the steps that count 12 edges as 1 ten and 2 ones (fault 4 above).
- **Fixed:** things off the pans of the Scale; the 100 chart that counted up for 60 − 40; the number line that never said 85; the old sign that stayed after new numbers; the homework steps that left out the number work; the early picture for 79.

## What is good
- Each step asks one thing, the whole problem stays at the top, and every one looked at ends with a class echo and a reason.
- Tools open beside the slide, and Show me and Try it work the same way in nearly every one.
- Print is clear: the part on screen is already chosen, the pages show, and one button says how many pages.
- Groups cut the lesson to 9 slides (2 groups) and mark who works alone.

## What was not checked
- The other lessons for faults 1 and 2 (no fraction exit tickets among them), and other Ruler problems with numbers past 45.
- 13 warm-up Steps in 5 other lessons that the script could not open. I opened one by hand and it was right.
- MW4K sheets, paper from a real printer, sound, and a real iPad or board.
- group_lesson, nopencil and tool_window tests did not finish in the time I gave them. These parts were tried by hand only.
