# Step 1 brief: build Tim's 24 Nov answers into the 7 samples (team of 3)

Repo: /home/user/awsajacademymath, branch **drafts-w09** (already checked out; NOT main; main is the frozen live site).
Read first: lessons/HANDOFF.md (section "Tim's answers, 24 Nov evening (Q1 to Q15)" overrides older notes, then "Fix next"),
lessons/README.md ("Student sheet layout", "Writing space by grade", "Fill the box", "Design rules", "Lesson content rules", "Warm-ups",
"Teacher notes and tools", "Teacher wording layout", "Fixed math words"), lessons/_kit/handoff/briefs/COMMON.md (rules; its paths are from an
older machine: here the repo is /home/user/awsajacademymath and your scratch dir is
/tmp/claude-0/-home-user-awsajacademymath/77a5f556-5d8c-5111-b6d4-f1e5f2de3585/scratchpad/step1/<your letter>/).
Samples: PK_1_more, K_Count_from_50_to_100, G1_Count_on_to_120, G2_The_3_times_table, G3_Understand_improper_fractions, G4_Multiples (in lessons.py), G5_Solve_multi_step_problems.
Render samples: bash lessons/_kit/handoff/scripts/samp.sh OUTDIR (fix its paths in your own copy if needed). Sheets: render_sheet_weasy.py (WeasyPrint, never Chrome for sheets). Slides/player: render_site.py; a static server runs at http://localhost:8765/ from the repo root (start `python3 -m http.server 8765` there if not); Playwright is at /opt/node-tools/node_modules/playwright for screenshots of slides only.

## Tim's answers you build to (short)
1-2 Warm-up = ONE set of 4 large boxes in a 2×2 grid (about 90 × 65 mm), boxes 1-2 easier, 3-4 harder; a box spans a full row only if its picture needs it. Slide shows the same 4.
3 Calculation cells = Option A everywhere: the whole cell is grid paper edge to edge (G4/5 8 mm squares, bigger for lower grades per README sizes), the problem in large type across the top on a white band, NO answer box: the answer is written on the grid. Applies to warm-up, check and any problem whose work is a bare calculation ("57 + 26 =", "8 × 7 =").
4 Other answer boxes (sentence frames, number sentences with words or pictures) = tall, at least the grade's box height, width fitted to the expected answer.
5 K page cap 4 (PK4 2, G1-G5 5): move the last We Do and the ★★★ You Do to Extra Practice; never shrink pictures to fit.
6 Exit ticket, all grades: if it fits in half a page leave it; else shrink a little; else keep one exit problem (rest to Extra Practice).
7-8 Money = Qatari: generic riyal (QR) notes and dirham coins (1, 5, 10, 25, 50 dh; 100 dh = QR 1), plain circles/notes, no real designs. Up to G2 amounts in dirhams (120 dirhams); G3 up riyals with dirhams (QR 1.20). No $, ¢, cents, dollars, US coin names anywhere.
9 Teacher wording: student-facing line first ("In this lesson we will ..." / "In this problem we ..."), then shaded blocks with colored headings (Say, Do, Watch for, ELL / Tier 2), one short line each. Step by step but short.
10 Arabic key words (Arabic script + English-letter transliteration, key words only, never sentences): sheet vocab box, Learn slide AND the teacher guide. Use lessons/_kit/wordbank.py (ar(), translit()); flag unsure Arabic for Tim.
11 Spaced warm-ups: the 4 boxes rotate through time (last week, last month, last term or earlier grade, fluency) and strands; picture-led where it helps (Corbett 5-a-day style, our own drawings).
12 Number-line tool: jumps hidden, appear one by one per click, plus a "Show all" button.
Also: wording must match the picture (e.g. "double number line" only when two aligned lines are drawn).

## Shared data format (all three builders use this)
- New warm-up field on a lesson: `L["warm4"] = [dict(q=HTML, a="answer", slide="slide text", strand="Number", when="last week"|"last month"|"last term"|"fluency", calc=True|False), ×4]` in easy→hard order. `calc=True` marks a bare calculation (option A grid cell). If a lesson has no warm4 yet, the renderers derive one from the old `warm` rows (row 0 low, row 1 low, row 2 high, row 3 high) so all 171 lessons render in the new layout before their content is rewritten.
- Any problem dict (prereq/ido/wedo/youdo/exit) may carry `calc=True` to force option A; renderers may also detect a bare calculation automatically (number sentence with one box at the end and no picture).
- Guide notes: `_gd(...)` gains an `intro=` field (student-facing line, shown first). Lesson-level student line: `L["student_intro"]` ("In this lesson we will ...").
- Money text/pictures: one helper, `lessons.money(amount_dirhams, grade)` returning the right written form, and `lessons.coins_svg(...)` / a notes helper drawing generic dh coins and QR notes.

## Who owns what (touch ONLY your files; no git commit/push/stash/reset/checkout; the lead commits)
- **A, layout:** render_sheet2.py, render_sheet_weasy.py, render_html.py, render_site.py, check_layout.py, handoff/scripts/samp.sh. Build: 4-box 2×2 warm-up (sheet + slide), option A calc cells, fitted tall boxes, K cap 4 and exit rule, Arabic under vocab words on the sheet and Learn slide, Arabic and the intro/student line passed into the player's guide data (LESSON.guideProblems etc.), teacher slide notes in the new order. check_layout.py: add rules for option A cells, empty share of a cell under 35%, box height and fit, money words ($, ¢, cent, dollar, US coin names = FAIL), page caps, exit half page.
- **B, content:** the 7 sample defs (defs/*.py and the G4_Multiples part of lessons.py), lessons.py money/coin helpers, svg.py, wordbank.py, spaced.py. Write `warm4` (spaced, 4 boxes) for each sample, `student_intro`, `intro=` on every problem note, Qatari money in the samples, fix "double number line" wording/pictures (defs/g3_understand_improper_fractions.py and any sample stem that names a model), Arabic key words for each sample's 3 vocab words (wordbank). Keep every problem note complete (point, ell, tier2, watch; You Do also steps, tell).
- **C, player and tools:** lessons/player/* (player.js/css, tools.js/css, tools3d, toolscol, dock.js/css). Build: guide panel in the new layout (student line first, shaded colored blocks), Arabic key words shown in the guide, Extra Practice button when LESSON.extra is set, number-line tool jumps one by one + Show all, money tool in QR notes and dh coins only, finish the dock (two tools side by side) and zoom-to-problem with a settings switch (on by default, remembered) per handoff/briefs/H_dock.md, and smoke-test tools3d and toolscol in a real browser (Playwright) on a sample lesson page.

## Quality bar
Everything big, clear, uncluttered and centered; no tiny boxes in big cells; nothing overflows; answers correct; no em dashes; US spelling; Tiny is "they". Look at your output (PNG) before you report. Finish with a SHORT report: files changed, what you tested, anything Tim must decide.

## SPED / ELL language (teacher rule, applies to every word students or teachers read)
- Student-facing text: short sentences (about 10 words or fewer), one instruction per sentence, present tense, everyday words.
- Start prompts with one clear command verb from this set: Count, Circle, Write, Draw, Match, Color, Find, Show, Complete, Compare, Order, Explain, Cross out.
- Use only the fixed math words from lessons/README.md "Fixed math words" and the word bank; say the same thing the same way every time; no idioms, no slang, no tricky names or long contexts.
- Numbers as digits; one question per box; never two steps hidden in one sentence (split them: "1. ... 2. ...").
- Teacher wording: short and step by step; sentence frames for students ("I see ___. There are ___.").
- Read your text aloud once: if a 2nd-language 7-year-old could not follow it, simplify.
- Answer boxes (Tim, 24 Nov, replaces "tall" in Q4): landscape like a picture frame. Height = the grade box height; width = the bigger of the fitted answer width and 1.5 x height (G2: 17 mm tall, at least 26 mm wide).
- Fill the cell (Tim, 24 Nov): pictures (ten frames, counters, models) scale UP to fill the free space in their cell; choice and answer boxes grow with them. No big empty bands under a small picture.
- PK warm-up (Tim, 24 Nov): PK uses the same 4 boxes in a 2x2 grid as other grades (not 2).
- Picture + sentence in one cell (Tim, 24 Nov): stack them, picture big on top (full width), the number sentence below in large type with landscape boxes. Never a small picture beside small text. Digits at least half the box height.
- Teacher wording builds understanding, not only steps (Tim, 24 Nov): every note, and ELL / Tier 2 / SPED support above all, grows conceptual understanding along with procedural fluency. Steps say HOW; the Point and Say lines also say WHY (the model or picture shows the idea: "8 quarters make 2 wholes because 4 quarters fill 1 bar"). Supports keep the thinking (concrete, then picture, then symbols; ask "How do you know?"; link back to the model), they never replace it with a trick or a rule to memorize.
