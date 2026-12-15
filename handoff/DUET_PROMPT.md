# Prompt for Google Duet / Gemini (report-only jobs, 7 Dec)

You are helping on the Awsaj Academy K-5 math website (GitHub repo awsajmath/awsajacademymath, branch main; live site https://awsajmath.github.io/awsajacademymath/). Teachers in Qatar use it with SPED and ELL students. Do NOT change any site files. These jobs are READ AND REPORT ONLY. If you can commit, put your reports only in the folders named below, on a new branch called duet-reports (never on main). If you cannot commit, give the report as one Markdown document I can paste.

Writing rules: plain, short sentences; say "assessment" (not "test") and "instructional assistant" (not "TA"); never use em dashes; give real lesson names and file paths as evidence; mark anything you are unsure of as "unsure".

Background to read first: handoff/PLAN.md (jobs S0, M9, L5, L6) and handoff/SPED_ELL_DECISIONS.md, section "Concrete and visual in every K-3 problem; materials list" and the lines after it.
Lesson files: lessons/<slug>/index.html (slides), the teacher guide lines in lessons/guide3/, papers in lessons/papers/<slug>/, the player in lessons/player/. Slugs start with pk-, k-, g1- ... g5-.

## Job 1 (S0): K-3 concrete, visual, abstract audit -> handoff/cpa-audit/REPORT.md
Tim wants, for Kindergarten, Grade 1, Grade 2 and Grade 3, every problem to move from concrete (simple school manipulatives: counters, linking cubes, base 10, ten frames, bead strings, number lines, fraction pieces, clocks, coins, plus printouts and cards reused across a unit) to visual (picture, bar model, number line) to abstract/written. The existing teacher wording stays mostly as it is; the new steps go in front of it. If concrete does not make sense (numbers too large, mostly G2 and G3), the flow is visual then abstract. A Concrete on/off switch, remembered per class; when off, the concrete step becomes a support button on each problem. The problems themselves stay the same.
Write, per grade and per domain or kind of lesson:
1. Which problems should get concrete + visual + abstract, and which only visual + abstract, with the reason (number size, topic).
2. Which manipulatives and which reusable printouts/cards; where concrete stops being useful.
3. How the added steps fit in front of the existing slides, Steps and guide SAY/ASK/LOOK lines.
4. The EXISTING concrete/visual support button: find it (code in lessons/player/aplus.js, guide3.js, nav.js, nopencil.js, player.js), describe what it gives on each kind of problem (picture, manipulative, which visual tool it opens), how often it appears and how good it is. Recommend: keep, merge into the new flow, or split into separate Concrete and Visual supports.
5. Two or three worked examples per grade, written out step by step (concrete, visual, abstract).
6. Your overall recommendation and the open questions for Tim.

## Job 2 (M9 draft): materials lists -> handoff/materials/DRAFT.md
For K to G3 (start with Grade 1 if time is short): for each unit, list the materials a teacher must prepare, with amounts (for example "base 10 rods: 10 per pair", "ten frame cards: 1 per child"), reused objects first, then printouts. Then the list per strand (the 8 strands). Then, for 5 sample lessons per grade, the lesson's own list. Say where each item comes from (slide, guide line, paper, tool). Suggest where the list should show (a Materials button on the Today screen lesson card, a pop-up at the start of the lesson, the print pack) with pros and cons.

## Job 3 (L5 prep): Steps coverage count -> handoff/steps-style/COVERAGE.md
Tim's target look is handoff/steps-style/model-we-find-why.png: a "We find:" goal line, short numbered steps, stacked fractions, and a final "Why?" line with a one-sentence explanation. Using lessons/player/probsteps.js and handoff/steps-audit/ (AUDIT.md, STATUS.md), count per grade how many problems have Steps, how many have the "We find" line and a Why, and list the kinds of problems with no Steps or no Why. Do not build anything.

Finish with a short summary: what you produced, where, and the top 5 questions for Tim.
