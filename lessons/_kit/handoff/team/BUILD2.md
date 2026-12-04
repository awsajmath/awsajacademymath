# Build brief: new lessons (PK and CCSS) in the NEW design (24 Nov)

Repo /home/user/awsajacademymath, branch drafts-w09 (checked out; never touch main). Do NOT git commit/push/stash/reset/checkout; the lead commits.
Other builders edit other files at the same time: only create/edit YOUR lesson defs (lessons/_kit/defs/<yourfile>.py) and your own helper file (defs/_<yourname>.py). Never edit shared files (render_*.py, lessons.py, svg.py, wordbank.py, player/*); if you need a shared change, say so in your report.

Read, in this order:
1. lessons/HANDOFF.md section "Tim's answers, 24 Nov evening (Q1 to Q15)" (binding).
2. lessons/_kit/handoff/team/STEP1.md section "Shared data format" (warm4, calc=True, intro=, student_intro, Qatari money).
3. lessons/_kit/handoff/team/BRIEF.md (how a lesson def is built, fetch_step.py, CCSS custom lessons, required guide note fields, audit). Its old paths/examples still apply; where it conflicts with 1 or 2, 1 and 2 win (e.g. money is Qatari riyal/dirham, NOT US; warm-up is warm4).
4. lessons/README.md: "PK4 lessons (White Rose Reception)" (for PK), "Lesson content rules", "Teacher notes and tools", "Fixed math words".
Models: PK: lessons/_kit/defs/pk_1_more.py. Other grades: the samples named in STEP1.md and recent defs of the same grade.

Rules for every lesson you build:
- `L["warm4"]`: 4 spaced warm-up boxes (PK: 2 boxes), easy to hard, rotating last week / last month / last term or earlier grade / fluency and strands, picture-led where it helps; never today's skill. Set calc=True on bare calculations.
- `L["student_intro"]` ("In this lesson we will ..."), and `intro=` (student-facing line) first in every problem's _gd note, plus point, ell, tier2, watch on every problem; steps and tell on every You Do. Step by step but SHORT. Key wording in curly quotes.
- Money: Qatari riyal (QR) notes and dirham coins (1, 5, 10, 25, 50 dh); up to G2 in dirhams, G3 up "QR 1.20". Never $, ¢, cents, dollars or US coins. If lessons.money / coins helpers exist, use them; otherwise write the text and draw plain circles labelled "25 dh".
- Wording matches the picture. Pictures big, clear, uncluttered; answers correct; no em dashes; US spelling; no pig-related words; Tiny is "they"; contexts fit a school in Qatar.
- Titles exactly as the site's PACING/CURRICULUM spells them (the site links by title).
- Build with `cd lessons/_kit && python3 render_site.py ID` (sheets come from the built-in WeasyPrint builder). Audit: `python3 lessons/_kit/handoff/team/audit.py IDS` must end "problems missing something: 0"; also `python3 check_layout.py IDS` (fix FAILs you can fix in your def). Look at each sheet (pdftoppm PNG) once.
- The layout code is being upgraded right now by another builder (4-box warm-up, grid calculation cells). If a render fails because of THEIR in-progress change, wait a minute and retry; never edit their files.
- Short final report: ID, title, slug, pages, anything for Tim.

## SPED / ELL language (teacher rule, applies to every word students or teachers read)
- Student-facing text: short sentences (about 10 words or fewer), one instruction per sentence, present tense, everyday words.
- Start prompts with one clear command verb from this set: Count, Circle, Write, Draw, Match, Color, Find, Show, Complete, Compare, Order, Explain.
- Use only the fixed math words from lessons/README.md "Fixed math words" and the word bank; say the same thing the same way every time; no idioms, no slang, no tricky names or long contexts.
- Numbers as digits; one question per box; never two steps hidden in one sentence (split them: "1. ... 2. ...").
- Teacher wording: short and step by step; sentence frames for students ("I see ___. There are ___.").
- Read your text aloud once: if a 2nd-language 7-year-old could not follow it, simplify.
- Coin labels (Tim, 24 Nov): from G3 the generic coin circles show riyal decimals (0.01, 0.05, 0.10, 0.25, 0.50) and amounts read QR 1.25; K to G2 coins show whole dirhams (25 dh). Still plain circles, no real designs.
- Answer boxes (Tim, 24 Nov, replaces "tall" in Q4): landscape like a picture frame. Height = the grade box height; width = the bigger of the fitted answer width and 1.5 x height (G2: 17 mm tall, at least 26 mm wide).
- Fill the cell (Tim, 24 Nov): pictures (ten frames, counters, models) scale UP to fill the free space in their cell; choice and answer boxes grow with them. No big empty bands under a small picture.
- PK warm-up (Tim, 24 Nov): PK uses the same 4 boxes in a 2x2 grid as other grades (not 2).
- Picture + sentence in one cell (Tim, 24 Nov): stack them, picture big on top (full width), the number sentence below in large type with landscape boxes. Never a small picture beside small text. Digits at least half the box height.
- Teacher wording builds understanding, not only steps (Tim, 24 Nov): every note, and ELL / Tier 2 / SPED support above all, grows conceptual understanding along with procedural fluency. Steps say HOW; the Point and Say lines also say WHY (the model or picture shows the idea: "8 quarters make 2 wholes because 4 quarters fill 1 bar"). Supports keep the thinking (concrete, then picture, then symbols; ask "How do you know?"; link back to the model), they never replace it with a trick or a rule to memorize.
- Tools (24 Nov): all tool keys now work (lessons/player/tools2.js, see TOOLS_SPEC.md). Composing/decomposing shapes lessons use "patternblocks" (or "tangram"). Pass each problem's own numbers to tools: lineplot data, decimalgrid shaded, convert pair, jug/scale value, protractor deg, dots n.
- Working grids (Tim, 24 Nov): graph paper in a cell always fills all the space left, down to the bottom edge and side to side. No blank band under the grid.
- Fractions (Tim, 24 Nov): NEVER write a fraction with a slash (4/6) anywhere students or teachers read: sheets, slides, answers, notes, prints. Always stacked: numerator over a bar over denominator; mixed numbers = whole number + stacked fraction. Fraction answer boxes are stacked too (box over bar over box). The renderer converts a/b in text; in SVG pictures draw fractions stacked (svg.py helpers).
- CCSS tests (Tim, 24 Nov): every problem type on our CCSS domain tests must be explicitly taught and practised in the lessons (same format and skill). See lessons/_kit/handoff/team/tests/gaps_by_lesson.md (when present) and add the listed types to your lessons.
- Never overflow (Tim, 24 Nov): nothing crosses a cell edge. A number sentence that is too wide wraps so "= [box]" goes on its own line. Operators (+ - x / =) are the same size as the digits.
- Multi-step problems (Tim, 24 Nov): any multi-step problem (word problems with 2+ steps, change, compare-then-total, etc.) gets its own working area of grid paper next to it (full row: problem left, grid right; or grid below to the bottom). Mark it work=True in the problem dict. Amounts never break across lines (QR 1.35 stays together); numbers inside sentences stay the sentence size.
- Test formats (Tim, 24 Nov, from the CCSS test review): practise the test formats too: column (vertical) + and - from G1, 3-4 option multiple choice and "circle all that apply", "Explain why" items, true/false equations. Add the problem types listed for your lesson in lessons/_kit/handoff/team/tests/gaps_by_lesson.md.
- K problems: at most 2 fact lines / number sentences per problem (K page cap 4). Multi-step flag: use multistep=True.
