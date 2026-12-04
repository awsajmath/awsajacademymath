# Guide3: SAY / ASK / LOOK FOR for every slide

Tim's 3-line Guide (SPED_ELL_DECISIONS.md, "Simplify" item 2; mockups `handoff/simplify/02-guide.png`, `02-guide-g3.png`).
One hand-written file per lesson: `lessons/guide3/<slug>.json`. The simplify-player session reads these first and falls back to its own derivation when a lesson has no file.

## The JSON

```json
{"slug": "pk-compare-mass",
 "slides": [
  {"n": 1, "say": "Today we find the heavier one.", "ask": "What does heavy mean?",
   "look_for": {"right": "Heavy is hard to lift.", "mistake": "Thinks big always means heavy."}}
 ]}
```

- Exactly the keys `slug`, `slides`; each slide exactly `n`, `say`, `ask`, `look_for` {`right`, `mistake`}. UTF-8, LF line ends, 1 slide per line is fine.
- One entry per slide, `n` = 1, 2, 3 ... in the player's slide order (below). Every slide is covered once.

## Slide order (how the player numbers slides)

The player (`lessons/player/player.js`, line ~91) takes `document.querySelectorAll('#stage section')`: **every `<section>` in `lessons/<slug>/index.html`, top to bottom**. Slide n is the n-th `<section>` (1-based; the player's `#slide=n` link opens it). `window.LESSON.guideSlides[n-1]` and `notes[n-1]` are the existing guide and notes for slide n.

Every built lesson (932 with slides) has this shape:

| slides | `data-sec` | bar | comes from the def (`lessons/_kit/defs/*.py`, `L` dict) | slide answer |
|---|---|---|---|---|
| 1 | Title | (title, I can) | `title`, `ican` | none |
| 2 | Warm-up | Warm-up | `warm4` (4 boxes, badges 1 to 4) | the answers slide (3) |
| 3 | Warm-up | Warm-up answers | `warm4` answers | `.aval` per box |
| 4 | Check | Check: what do I already know? | `prereq` (badges A, B, C) | the answers slide (5) |
| 5 | Check | Check answers | `prereq` answers | `.aval` per box |
| 6 | Learn | Let's learn | `intro` (vocab, rule, stem) | none |
| next | I Do | I Do | one slide per `ido` item | `Answer:` (hidden) |
| next | We Do | We Do | one slide per `wedo` item | `Answer:` (hidden) |
| next | You Do | You Do | the starred list (badges 1 to n; the core `youdo` items chosen for the sheet) | the answers slide (next) |
| next | You Do | You Do answers | the same list with answers | `.a` per item |
| next | Exit | Exit ticket | `exit` (1 or 2 cards, badges 1, 2) | `Answer:`; 2 cards = 2 answers split by " \| " |
| last | You Do | Extra Practice | the remaining `youdo` items (one per slide) | `Answer:` (hidden) |

Notes:
- Most lessons (868) end with Extra Practice slides; 20 have none, 31 have one, 16 have only one We Do. Check each lesson with `--slides` (below); never assume a count.
- The def file is not always the id lowercased (e.g. `G3_Round_to_the_nearest_10` is `defs/g3_round_to_nearest_10.py`); `grep -l 'id="<id>"' lessons/_kit/defs/*.py` finds it. The per-problem `_gd(...)` guide data (intro, steps, say, watch, ell) is a good source, but write the lines yourself: short, plain and right.
- See any lesson's slides and the answers the checker will hold you to:
  `PYTHONDONTWRITEBYTECODE=1 python3 lessons/guide3/check_guide3.py --slides <slug>`

## The three lines

- **SAY**: one short sentence in the teacher's voice (ends with . or !; no question). What the teacher says to launch this slide.
- **ASK**: one question, ending in "?". About the math of this slide.
- **LOOK FOR**
  - `right`: the exact right answer.
    - Slides with one answer (I Do, We Do, Exit with 1 card, Extra Practice): the answer as the slide says it, e.g. `"7 tens and 5 ones = 75"` for slide answer `75`. Write numbers the way the slide does (digits, commas, fractions as `3/4`, mixed numbers `1 3/4` or the slide's words "1 and 3 fourths").
    - Slides with several problems (Warm-up, Warm-up answers, Check, Check answers, You Do, You Do answers, Exit with 2 cards): every problem, with its badge label, joined by " · ": `"1: 2 · 2: the duck · 3: the big ball · 4: the 2 fish"`, `"A: 345 · B: 3 hundreds"`. The question slide uses the answers of its answers slide.
    - Slides with no answer (Title, Learn): what a right student answer to your ASK sounds like.
  - `mistake`: one real, common misconception for THIS problem (what the student does or says), e.g. "Says 57: swaps the tens and ones." Not a generic "makes an error".

## Rules the checker enforces (`lessons/guide3/check_guide3.py`, must report 0 failures)

1. Every slide covered once, in order (`n` = 1..N, N = number of `<section>`s); right keys; slug = file name.
2. `right` matches the slide's own answer where the slide has one. Numbers are compared after normalizing (commas in numbers, "seven" = 7, 3.50 = 3.5, fractions n/d, "·" and "|" separators):
   - every number in `right` appears in the slide answer;
   - the "core" of the slide answer is the part before the first "(", ". " or "; ". If the core has numbers, `right` names the first or the last number of the core or of the whole answer outside brackets (so "16" passes for "16 (200 ÷ 50 = 4; 4 × 4 = 16)" and "QR 1,149" for "About 1,200, so ... The answer is QR 1,149."). Numbers only in brackets are hints ("the circle (3rd)"): name them or not;
   - answers that start Yes / No / True / False: `right` starts with the same word;
   - an answer whose core is `<`, `>` or `=`: `right` contains that sign; a core that is a choice letter ("a (b is 4, c is 6)", "a) 5 tenths"): `right` starts with that letter;
   - a core with no numbers: `right` shares a key word with the core ("the letter" for "the letter. The letter is lighter than the hat.").
   - multi-problem slides: `right` lists every badge label in order (`1: ... · 2: ...`) and each part is matched to its own answer.
3. SAY is one sentence (ends . or !, no ?); ASK is one question ending in ?; `mistake` differs from `right`.
4. Word limits (words per line):

| grade | say | ask | right (per problem) | mistake |
|---|---|---|---|---|
| PK4, K | 10 | 8 | 12 | 12 |
| G1, G2 | 14 | 12 | 16 | 16 |
| G3 to G5 | 18 | 15 | 22 | 20 |

5. Wording: US spelling (UK list and -ise words flagged), no em dashes, never "test" in any form (say "assessment"; for the verb say "check" or "try"), never "TA" ("instructional assistant"), no 11-digit numbers starting with 2 or 3.

## Rules the checker cannot check (do them yourself)
- Beginning-level English: short words, present tense, the same question verbs every time ("How many in all?", "How many are left?"). PK4 and K: "in all", not "altogether".
- Names and contexts are Qatar names and settings (Tim, 4 Dec), with US spelling.
- Math right for THIS slide: read the slide (and its picture) before writing. The mistake is real for this problem (e.g. swapped digits, counted a dot twice, read the scale from the wrong side).
- Voice: the teacher talks to the class ("Let's count the apples."), not about the class.
- No student data.

## Run

```
PYTHONDONTWRITEBYTECODE=1 python3 lessons/guide3/check_guide3.py               # all files
PYTHONDONTWRITEBYTECODE=1 python3 lessons/guide3/check_guide3.py --grade g3    # one grade
PYTHONDONTWRITEBYTECODE=1 python3 lessons/guide3/check_guide3.py --coverage    # lessons done per grade
PYTHONDONTWRITEBYTECODE=1 python3 lessons/guide3/check_guide3.py --slides <slug>
```

## Preview (screenshots for Tim)
`lessons/guide3/preview.html?slug=<slug>&n=<slide>` (not linked from the site) shows the player slide on the left and the 3 lines on the right, at 1366 x 768. Screenshots go in `handoff/guide3/`.
