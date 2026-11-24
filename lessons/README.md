# Customized lessons

Simplified White Rose lessons for SPED / ELL students: an HTML slide deck and an A4 student sheet per lesson,
played on the site with one shared player.

| Path | What it is |
|---|---|
| `player/` | The shared player: `player.js`, `player.css`, fonts (Andika, Lexend) and pdf.js. Every lesson uses it. |
| `<grade>-<title>/` | One lesson: `index.html` (slides + settings), `img/` (its pictures), `sheet.pdf` (the student sheet). |
| `index.json` | The list of finished lessons. The site reads it (through `_kit/patch_site_lessons.py`) to show ▶ READY and the paperclip links. |
| `_kit/` | The build kit: `lessons.py` (all lesson content as data, including Guide D notes for each problem), `render_site.py`, the sheet renderer, drawings, WRM picture crops. |

## Player
Slides: arrow keys, pen (P), highlighter (H), eraser (E), pencil size (thin, medium, thick; [ and ] keys, remembered in that browser), undo, the 🧰 Tools menu (this lesson's tools first, then the whole library), 👁 Answer, 📝 teacher notes (N).
Opening a lesson: ▶ READY on the site asks which view to open: Presentation (the slides) or Student page (the sheet view).
Arrow keys: all four arrows move through the problems in the same order as the student sheet (→ ↓ next, ← ↑ back), with any tool on, pen included, in the slides, the sheet view and the You Do pop-up alike. On a slide with no problems they move to the next or last slide; on an answer slide, moving onto a problem shows its answer. Space, Page Up and Page Down move a whole slide or page. The slides list problems in the sheet's order (warm-up row by row, ★ then ★★; check A, B, C; You Do 1 to 8; exit 1, 2).
Picking a problem: on slides with several problems, click one (or press an arrow or ▲ ▼, so the teacher never has to leave the pen to move on) and it gets a glowing yellow edge with an almost clear fill (never blue), with its Guide D note and the matching teacher wording glowing the same way. ⛶ full screen (F) is at the far left of the toolbar.
You Do pop-up: on the You Do slide, click a problem (or pick it and press ⤢ or Enter) to show it big for the whole class. The pen draws on it (each problem keeps its own marks). ◀ Back and Next ▶ on the pop-up, the toolbar ◀ ▶ and the arrow keys cycle through the You Do problems without closing it (after the last comes the first). ✕ Close or Esc closes it.
On answer slides (warm-up, check and You Do answers) each answer appears one at a time: press → or ▶, or click a question to show just its answer. Going back shows them all.
Tools: drag the blue dot on a piece (or the corner of a tool panel) to make it bigger or smaller; panels also have A− / A+. The 100 square has colours: pick one, then click or drag over squares (click again to clear, ⌫ erases).
📄 Sheet (S): the student sheet page by page, to write on with the same pens; 🖨 Print saves a marked copy as a PDF.
📘 Guide (G): a sidebar with Guide D notes for this problem, this part of the lesson, or the whole guide.
💬 Feedback (K): a note on the exact slide or sheet page, sent to the tracker (see `_kit/TRACKER_FEEDBACK.md`).
Marks and pieces are saved in that browser only. Link to a slide with `#slide=8`, to the sheet with `#sheet`.

## Add or rebuild a lesson
    cd lessons/_kit
    pip install weasyprint            # once: draws the pictures and prints the student sheets (render_sheet_weasy.py, no Chrome)
    python3 render_site.py            # all lessons, or: python3 render_site.py G4_Multiples
    python3 patch_site_lessons.py ../../index.html ../index.json
Then check every slide, sheet page and answer before publishing.

## Student sheet layout (render_sheet2.py)
Page 1 is always I can + Warm-up + Check. Everything after is packed onto as few A4 pages as possible without any
problem going below its minimum size, then every page is stretched so it is full: the extra room goes to the problems
(bigger pictures and work space), never to empty margins. Target 4 pages; 5 only when the work needs the room.
A section bar stays with its first problem and the exit ticket stays whole.

Grid paper: every problem that needs ordered working out, where digits must line up in columns, gets written working space
on square grid paper (7.5 mm squares in Grades 4 and 5, larger in younger grades: see Writing space by grade). The grid is sized to the method:
- Addition and subtraction (both numbers 2 digits or more, including money and decimals such as $2.50 + $1.25): 5 squares
  high (a row for carried or exchanged digits, the first number, the second number with its sign, the answer, and a spare row
  for crossing out and rewriting) and the digits + 2 squares wide (the + or − sign, and an answer that grows a digit: a 5-digit
  problem gets 7 by 5; the $ sign and decimal point take no column of their own).
- Column multiplication by a 1-digit number: 5 high (carries, the number, × the number, the answer, a spare row), digits + 2 wide.
  By a 2-digit number or more: carries, both numbers, one row for each partial product, and the answer (6 high for 2 digits),
  as wide as both numbers' digits + 1.
- Short division (1-digit divisor): 4 high (the answer, the number, exchanges, a spare row), the divisor and dividend digits + 1 wide.
- Long division (2-digit divisor, DMSB: Divide, Multiply, Subtract, Bring down): the answer row, the number row and 2 rows for
  each step (up to 10 high), the divisor and dividend digits + 1 wide.
- Grades 3 to 5 only for × and ÷. No grid for facts (times tables, a division with a 1-digit answer, no-exchange cases such as 13 × 2
  or 84 ÷ 4), for × or ÷ by 10, 100, 1,000 or their multiples (digits move, the point stays), for guided strategy frames
  (3 or more blanks, "use it", partition, double and halve, efficient methods, estimate) or comparisons, or where the answer is given.
On page 1 (warm-up and check, which must stay one page) and when a sheet will not fit its pages, a grid is one row lower, never
under 4; on page 1 it sits beside the calculation when there is room. Problems with a picture, bar model, drawing box or their own
drawn place-value frame keep their own work space. `gridify()` and `muldiv_grid()` in `render_sheet2.py` add the grids; a check must
confirm every such problem has one, and the page counts still fit.

### Writing space by grade
Younger children write bigger and need more room, so every writing area scales with the grade (Teacher's rules: "for lower
grades its larger areas to write ... grade appropriate/proportionate", then "for all make bigger"). Every grade is about a
quarter larger than the first scale, and each younger grade steps up from the one above:

| Grade | Answer box (w × h) | Writing line / frame line | Grid square | Drawing box | Pictures students write on |
|---|---|---|---|---|---|
| G4, G5 | 19 × 15 mm | 15 / 16.25 mm | 7.5 mm | 50 mm | × 1.25 |
| G3 | 21 × 17 mm | 17 / 18 mm | 8.75 mm | 56 mm | × 1.4 |
| G2 | 22.5 × 18 mm | 18 / 19.5 mm | 9.5 mm | 60 mm | × 1.5 |
| G1 | 24.5 × 19.5 mm | 19.5 / 21 mm | 10 mm | 65 mm | × 1.63 |
| K | 26 × 21 mm | 21 / 22.5 mm | 10.5 mm | 70 mm | × 1.75 |
| PK4 | 29 × 24 mm | 24 / 25 mm | 11.25 mm | 78 mm | × 1.88 |

`GRADE_SCALE` and `GRADE_CSS` in `render_sheet2.py` set these through a class on the sheet's body (g5, g4, g3, g2, g1, gk, gpk).
When a sheet must tighten to fit its pages (levels 1 and 2), lines and drawing boxes shrink by a little from the grade's own
size, never down to the older grades' size. If the bigger spaces push a sheet past its page target, keep the spaces and
let the sheet take the extra page; report which sheets did.

## Lesson content rules (every grade)
- Fidelity: each lesson follows its White Rose small step (Teaching Guide, slides, worksheet, answers) or, for a custom lesson,
  its CCSS standard and Essential Element. Simplify for SPED and ELL students (2 to 3 years below grade level, Arabic L1), keep the objective.
- Parts: warm-up (4 rows), check (3), Learn (3 words, rule, stem), I Do (2 or 3), We Do (4), You Do (8: ★ ★ ★ ★★ ★★ ★★ ★★★ ★★★), exit (2).
  No item repeats between I Do, We Do, You Do and exit, and the guide's show-call examples repeat none of them.
- Guide D: every problem has a note with its point, ELL access, Tier 2 access and Watch for (the error and the teacher's response line);
  You Do notes also have How to do it and Tell students. Key wording in curly quotes, short, specific to that problem.
- Language: short plain sentences and sentence stems; contexts that fit a school in Qatar; US money ($ and cents); no em dashes;
  no pig-related words (pig, hog, ham, pork, lard, sow, bacon) anywhere in classroom materials; named characters get no guessed
  pronouns (use the name; Tiny is "they").
- Teacher conventions: DMSB long division (Divide, Multiply, Subtract, Bring down); the multiplication chart is read down the
  columns; never "add a zero" or "move the decimal point" (the digits move, the point stays).
- Pictures: drawn, uncluttered, big enough for SPED students, numbers matching the prompt; a picture never gives the answer away;
  a picture students write into has `data-write="1"`.

## Warm-ups
The warm-up reviews EARLIER skills, never today's lesson:
1. Four rows from four different strands (number and place value, addition and subtraction, multiplication and division, fractions,
   measurement, time, money, data, geometry). Two names for one strand count as one ("times" and "multiples").
2. No row practises the lesson's own skill, its CCSS cluster or what the lesson builds on (that is the Check's job); avoid the
   lesson's CCSS domain when the grade has 4 other strands (Grade 1: split measurement into length, time and data).
3. Only skills taught in an earlier week this year or an earlier grade.
4. High quality: ★ accessible but not babyish, ★★ the same strand and clearly harder; under a minute each, one clear answer.
5. No repeated items across lessons; neighbouring lessons vary numbers and contexts.
6. The slide says the same as the sheet; the guide's "Rotate:" line lists the four strands in order; page 1 still fits on one page.

## Build and check (how lessons are made)
- Draft on a branch; build and check with a team of agents, one grade per agent, then an independent reviewer per batch who did not build it.
- Check every lesson against this spec and the plan from the earlier build chat: no errors, bugs, omissions or gaps
  (every answer recomputed, every picture looked at, every guide note present, the sheet's page count and fit).
- Test the slides and sheets in a browser (the cloud browser) before publishing.
- Push checked lessons to `main` as soon as they pass, and confirm them on the live site.

## PK4 lessons (White Rose Reception)
PK4 lessons follow the same file format and player, scaled down for 4-year-olds. The lesson is led on the slides as an
interactive, picture-based whole-class activity; the sheet is a short picture page to support it.
- One lesson for every topic (small step) in the PK4 pacing, titled exactly as the pacing names it. `grade="PK4"` (site id PK, folder `pk-<title>`).
- Sources: the step's Reception Teaching slides, the WRM step page (notes and guidance, key questions, sentence stems, adult-led activities)
  and the step's Guide D (Teaching Guide). Reception has no worksheet: You Do items are drawn from the slides and activities.
- Warm-up: 2 rows (★ and ★★), from 2 different areas taught in EARLIER PK4 weeks (sorting and matching, comparing size, mass and capacity,
  patterns, earlier numbers, shapes, position, time of day), never today's area. All picture items: point, circle, colour, match, count.
- Check: 2 picture items from Guide D's prerequisite check.
- Learn: 3 words with pictures, one rule, one sentence stem the class says together.
- I Do (1 or 2) and We Do (3 or 4): the class activities from the slides and the adult-led ideas (count and sort into hoops, find it,
  feely bag, matching game, move and say). Each has a big clear picture on the slide and the teacher's steps in its note.
  These stay on the slides only (`sheet_skip={"learn","ido","wedo"}`).
- You Do: 4 picture items, ★ ★ ★★ ★★★: circle, colour, draw, match with a line, trace. No reading needed: one short prompt the teacher reads out.
  Numerals only where the step itself teaches them.
- Exit: 1 item, the Guide D exit ticket (point and say or count out), with a picture the teacher marks.
- Student sheet: every PK4 lesson has one, like the other grades: 2 pages (page 1 warm-up and check; page 2 You Do and exit), 3 only
  if a picture needs the room. Activities and pictures suit 4-year-olds: circle, trace, draw, colour, match with a line, count and
  stick or draw; big pictures, few objects, very little text (the teacher reads each prompt), lots of space.
- Resources: use the step's White Rose Reception resources (slides, activities and printable resources) and the site's linked
  worksheets for the class activity; where nothing fits, make the resource (cards, mats, pictures) and draw it in the lesson.
  The guide's Learn or I Do note lists the resources to get ready ("Resources: ...").
- Same rules as every lesson: every problem has its Guide D note (point, ELL, Tier 2, watch for; You Do also steps and tell),
  no em dashes, no pig-related words, contexts that fit a school in Qatar, no repeats between parts.
