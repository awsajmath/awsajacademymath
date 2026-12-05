# Paper item format (paper player)

One format for every paper a teacher goes over on the board: unit, rung and strand assessments, short pre-assessments (Preskills), weekly quizzes, warm-ups, homework and review lesson sheets. The paper player (`lessons/paper/`) turns it into the lesson player's format: **one question per slide**, with the same options as lesson problems (A+ layout, pens, tools, teacher wording, No writing access, Concrete/visual access; no read-aloud play button, Tim, 4 Dec). Builders write this format; nothing else in the player changes.

- Open a paper: `lessons/paper/?pdf=<site path of the paper or key PDF>` (the player finds `items.json` in the same folder), or `lessons/paper/?src=<site path of a .json file>&form=<form id>`.
- **Print on demand** (Tim, 4 Dec, "File limit"): add `&print=sheet.html` (and `&view=key` for the key). The player builds the printable paper or key from the same file: 210 x 279 mm pages (fit A4 and Letter), one page where the drawings still fit, else two; joined digit boxes at the grade size; choices and words circled in place; the key's answers in red, with an "Answer:" note per question. A paper with no PDF uses this page as its Sheet view and Print, so **no PDF or HTML needs to be committed**.
- **Student view** (default): answers are **never** in the page. The player does not copy any key-only field (marked **KEY** below) into the page or into `window.LESSON`.
- **Key view**: `&view=key`, or a `?pdf=` that names the key PDF. Beside the question, **Show steps** (DESIGN_RULES 4b): one fixed, numbered column whose room is kept from the start; **Next step** shows one step and acts on the picture in that step's color, **Back a step**, **Start over**, "Step 2 of 4"; earlier steps are dimmed, the current one is marked; the Guide's Say line follows the step; the answer fills the joined box only on the last step. **Show answer** (the player's Answer button) is separate and shows only the final answer.
- **Layout**: when the paper has its HTML twin (`standard-pre.html`, `A.html`, `rung-pre.html`), each question is rebuilt from it for the slide: the words big at the top, the paper's own drawing as big as the room allows, then its answer line with the joined digit box, or its choices to circle. Without a twin, the cut-out picture is shown. The paper's `data-an` answers only give the number of digit spaces in the student view.

The existing `items.json` files (unit, rung and strand assessments, weekly quizzes) are already read as they are (see "Shapes the player reads now"). New builders (warm-ups, homework, Preskills, review lesson sheets) should write the generic shape below.

## The generic shape

```json
{
  "format": "awsaj-paper/1",
  "paper": {
    "kind": "warm-up",
    "title": "Warm-up",
    "subtitle": "Compare numbers to 1,000 · Core",
    "grade": "G2",
    "pdf": "lessons/warmups/g2-w03/core.pdf",
    "key_pdf": "lessons/warmups/g2-w03/core-key.pdf",
    "minutes": 10,
    "teacher": {
      "launch": ["Say: \"Warm-up time. Do your best.\""],
      "routine": ["Quick facts first: 3 minutes.", "Then the bigger problems."],
      "access": "Point, say or write: every answer counts.",
      "going_over": "Go over each answer with Show answer, one step at a time.",
      "next": ["Most students miss one problem: reteach it tomorrow."]
    }
  },
  "sections": [
    { "title": "Quick facts", "color": "#D9731A", "items": [ ... ] },
    { "title": "Review", "items": [ ... ] }
  ]
}
```

`sections` is optional: a flat `"items": [...]` works too. `paper.kind` is one of `assessment`, `pre-assessment`, `preskills`, `weekly-quiz`, `warm-up`, `homework`, `review`, `exit-ticket` (the lesson's Exit ticket as its own short paper, `lessons/papers/<slug>/exit.json`, written by the lesson render); it picks the default teacher wording and the slide color. All paths are site paths from the repository root (with or without a leading `/`).

## One item (one slide)

| Field | Who sees it | What it is |
|---|---|---|
| `id` | all | Unique id (for example `G5_OA_2-standard-pre-2`). |
| `n` | all | The question number printed on the paper. |
| `prompt` | all | The student's words, as on the paper. Short, present tense, beginning English. |
| `image` | all | The question's cut-out picture (`lessons/_kit/paper_cutouts.py`). It must not show the answer. When it is there, the slide shows only the picture (it already has the number, the words and the answer boxes). |
| `svg` | all | Instead of `image`: an inline drawing (the focus picture only). The player adds the number, the words and the answer boxes. |
| `pic_mm` | all | Optional, a quick fact's `svg` (count dots, Support ten frames): the picture's printed height in mm. The player draws it that tall, and the card stays a quick fact in the facts grid (it spans 2 columns when the picture is wider than one). PK4, K, G1 and G2: the answer box sits beside the picture (picture left, box right, on one line under the prompt) when both fit the card's width; a picture too wide for that (a ten frame, a long dot row) keeps its own line above the answer. G3 to G5: the picture is always above the answer. The picture's width is its `svg` width and height attributes' ratio times `pic_mm`. |
| `pic_span` | all | Optional, a quick fact with `pic_mm`: the facts-grid columns the fact takes at least (2). The player gives the card `data-span` and spans it over that many columns, so a picture too wide to have its answer box beside it in one column (an 18 x 40 mm ten frame, a long dot row) has the box beside it (PK4 to G2, `body.pfside`: the picture and the box side by side, the pair centered under the prompt, 8 mm apart). The scheduler (`lessons/_kit/warmup/scheduler.py` `_arrange_facts`, from 5 Dec) sets it only on PK4 and K papers, only when it makes the whole paper shorter; such a long dot row is then drawn at its full height (count dots 20 mm, other pictures 18 mm; at most 85 mm wide) instead of shortened to fit one column (it was 12.6 mm tall). Ignored outside the facts grid (a block of fewer than 3 quick facts). |
| `kind` | all | `number`, `text`, `choice`, `fraction`, `time`, `measure`, `money`, `circle` (the choices are the things to compare: shown big, side by side, to circle, no letters). |
| `choices` | all | Choice items: the choices in paper order (words, or an inline `<svg>` drawing). The player letters them A, B, C as a list at the bottom (Option 5); with `kind: "circle"` they are shown big, side by side, to circle. |
| `boxes` | all | Number items with no `image`: how many digit spaces the joined answer box has (the same count as the paper). |
| `frac_boxes` | all | Optional, `kind` "fraction": `[whole, top, bottom]` digit spaces. The player draws the top box over a fraction bar over the bottom box, with a whole-number box in front when `whole` is more than 0. |
| `work` | all | Optional: the answer area as the paper prints it (HTML): answer lines `<p class="frame">` or `<p class="big">` with boxes `<span class="box" data-n="2"></span>` (`data-n` = digit spaces; 0 = a box for a word or sign), words to circle in place `<span class="pick">`, choices to circle `<p class="choices"><span class="ch">`, write lines `<div class="wline">`, drawings `<div class="vis"><svg>`. No answer in it. With `work`, the slide and the print show the focus drawing (`svg`) then `work`, in order; with `work` empty, the answer is written in the drawing. Weekly quizzes write it. |
| `answer_line` | all | The answer line on the paper, with `___` for the blank (for example `There are ___ cubes.`). It is also the No writing "say" frame. |
| `read_aloud` | all | The read-aloud line, as the teacher says it (`Say: "..." Point to the picture.`). Shown as teacher wording. |
| `ccss` | all | Standards, for the teacher wording. |
| `source_lesson` | all | `{title, url, problem}`: the lesson the question comes from. It is the reteach ("If stuck"). |
| `teacher` | all | Optional per-question wording: `{introduce, say, ell, tier2, if_stuck}`. Missing parts get the paper kind's default wording. |
| `supports` | all | Optional: `{visual, concrete, tools}`. `visual` and `concrete` are short steps (a string or a list); `tools` is a list of tool set-ups in the lesson guide format (`[{"k": "numberline", ...}]`). They make the Concrete/visual access card. |
| `nowrite` | all | Optional: `{mode, prompt}` for No writing access. `mode` is `point` or `say`. The player never gives the board a key in the student view. |
| `picture_alt` | **KEY** | A description of the picture (it can give counts away, so key only). |
| `answer` | **KEY** | The answer, as it is marked; for choice items the choice's words or its index (0 = the first). |
| `paper_answer` | **KEY** | The answer as written on the key (digits that go in the boxes). |
| `answer_full` | **KEY** | The full answer with its working, parts joined by ` · ` (for example `( ) = 11 · Answer 33`). Each part is one step of Show answer. |
| `steps` | **KEY** | Optional: the worked steps, in order. Each is a short string, or `{"do": "10 more: add 1 ten", "change": "5 tens → 6 tens", "say": "Say: \"Add 1 ten.\"", "light": [".t"], "color": "#C0392B"}`: `do` says what we do and why in a few words, `change` is the number change shown beside it, `say` is the Guide's Say line for that step, `light` are CSS selectors of the parts of the drawing (`svg`) that light up in the step's color. One idea per step; the last step gives the answer. Without `steps`, the parts of `answer_full` are used (no working is made up). |
| `svg` parts | **KEY** | In a drawing, an element with class `pp-add` (for example the ten that is added) is shown only when a step lights it, and is left out of the student view. |
| `mistakes` | **KEY** | Optional: for choice items, `{choice: "the mistake it shows"}` (for example `{"37": "tens and ones swapped"}`), or one string. Shown on the key as a step. |
| `box_answers` | **KEY** | With `work`: the answer in each box, in order (red in the key; empty when not known: the key's note gives the answer). |
| `pick_answers` | **KEY** | With `work`: the indexes (0 = first) of the right `.pick` words. |
| `accept` | **KEY** | Other answers to accept (Forms marking). Never shown. |

Rules the builder keeps (`handoff/DESIGN_RULES.md`): one question per item; every item has a `read_aloud`; choices are common mistakes and the key names them; the cut-out or drawing helps solve the problem; "assessment", never "test", in any shown text; US spelling; no em dashes.

## Shapes the player reads now (no change needed)

| Source | Where the items are | Form id (`&form=`) |
|---|---|---|
| Unit assessments (`render_unit_test.py`) | `versions.<version>.forms.<pre|post>.items` | `standard/pre`, `essential/post`, ... |
| Rung assessments (`render_rung_test.py`) | `versions.rung.forms.<pre|post>.items` | `rung/pre`, `rung/post` |
| Strand assessments (`render_strand_test.py`) | `forms.<A|B>.sections[].items`, PDFs in `paper.<A|B>` | `A`, `B` |
| Preskills (`preskills_cpv.json`, preskills-pilot) | `preskills[].questions` and `targets[].core`: write the generic shape from the renderer | |
| Weekly quizzes (`render_weekly_quiz.py`) | one generic file per quiz, `lessons/tests/quiz-cpv-*/<pacing>-wNN.json` (`items.json` stays for the Forms) | (none) |
| Anything new | the generic shape above | (none) |

From these sources, `help` and `read_aloud` become the teacher wording, `picture` (when it is a description) becomes `picture_alt` (key only), and the form `name` "Pre-test" / "Post-test" is shown as "Pre-assessment" / "Post-assessment".

## What the player makes from it
- A title slide (paper title, grade, number of questions, minutes) with the launch and routine wording.
- One slide per item, labeled "Question n" (Contents lists them).
- Teacher wording per question (Guide): Introduce, Say (the read-aloud line), ELL access, Tier 2-3 access, If stuck (the source lesson), and in the key view "Going over it" with the steps.
- Concrete/visual access card (picture way and hands-on way, with the tools), and a No writing access strip (point or say; the adult records what the student shows).
- The Sheet view shows the paper PDF (student view) or the key PDF (key view).

## Lesson papers and the part bar
A lesson's papers live in `lessons/papers/<lesson-slug>/`: `warmup-core.json`, `warmup-support.json`, `homework-core.json`, `homework-support.json` (landed by `lessons/_kit/land_papers.py` from the warm-up builder) and `exit.json` (kind `exit-ticket`, written on every lesson render). `parts.json` (format `awsaj-parts/1`) lists them for the part bar, in lesson order (Warm-up, Exit ticket, Homework): `{lesson, parts: [{key, name, slides, levels: {core, support}}]}`, `slides` = questions + the title slide. After a render that writes `exit.json`, run `python3 lessons/_kit/land_papers.py --parts-only`. A deck opens at `lessons/paper/?src=<path>&back=lessons/<slug>/`; the paper player then sets `LESSON.partsNav` (`[{key, name, url, slides, level, levels, current}]`, the lesson first).
