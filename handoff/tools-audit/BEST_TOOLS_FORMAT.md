# Best tools per problem: proposed data format (Work step 2, proposal only)

Date: 4 Dec 2026. For TOOLS_PLAN decision 10 ("every problem is tagged with its 2 to 5 most effective tools, best
first") and decisions 4 and 5 (load sets up everything the problem gives, answer hidden; two models in one tool).

## How many problems

| Where | Problems | Tool configs today |
|---|---|---|
| Lessons: Warm-up | 3,740 | |
| Lessons: Check | 2,695 | |
| Lessons: I Do | 2,343 | |
| Lessons: We Do | 3,620 | |
| Lessons: You Do | 3,510 | |
| Lessons: Exit | 1,365 | |
| Lessons: Extra Practice | 4,410 | |
| **Lessons, total (935 lessons)** | **21,683** | ★ row on 16,534 (2,457 with 2 tools, 14,077 with 3); old tools row only on 5,041; nothing on 108 |
| Assessments (`lessons/tests/`, 135 units, 609 student forms) | 4,090 question blocks, about **1,890 different questions** (pre / post and the 3 pacing versions repeat items) | none |
| **To tag** | **about 23,600 problems** (21,683 + about 1,890) | at 2 to 5 tools each: about 47,000 to 118,000 configs |

By grade (lesson problems): PK 1,853 (110 lessons), K 2,848 (119), G1 3,075 (128), G2 3,530 (149), G3 3,477 (144),
G4 3,591 (150), G5 3,201 (135). A sheet problem and its slide share one key (`warm-0`, `youdo-3` ...), so they are one
record. 543 lesson problems have no key today (older lessons: the slide's boxes only); they need keys first.
The diagnostic (`lessons/tests/diagnostic/`) uses another layout and is not counted.

## What is wrong with today's format

`<div class="gbest" data-src="best" data-best='[cfg, cfg, cfg]' data-meta='{...}'>` inside the note HTML
(`lessons/_kit/lessons.py` `_gd(best=...)` / `set_best`):

- Capped at 3 (the player draws `slice(0, 3)`), and 2 at most in the support card.
- A config is one tool's setup, with no record of what the problem gives, so nothing can test that it is complete.
- One tool, one model: no shared way to put two models in one load.
- Answers are sometimes the loaded value (fraction bar shaded to the sum), not a hidden field.
- It lives in escaped HTML inside the note, in three places (`.gbest`, `.gtools`, `.gstool`) with overlapping content.
- The key check (`tools_catalog.py`) is imported by `lessons.py` but is not in the repo.

## Proposed format

One JSON object per problem, stored in the lesson data as `window.LESSON.best` (keyed by problem key), written by the lesson
build from the Python def (`_gd(best=...)` keeps working; it just takes the new shape). The player renders the ★ row from
it; the `.gbest` div is no longer needed (or is generated from it for older code until that is removed).

```json
"best": {
  "pre-2": {
    "text": "1 half = ___ tenths",
    "gives": ["1/2", "tenths"],
    "answer": ["5/10"],
    "tools": [
      {
        "k": "fractionbar",
        "why": "A half bar above a tenths bar shows 1 half = 5 tenths.",
        "models": [
          { "den": 2,  "shaded": 1,   "label": "1/2" },
          { "den": 10, "shaded": "?", "answer": 5 }
        ],
        "align": "stack",
        "covers": ["1/2", "tenths"]
      },
      {
        "k": "fractionstrips",
        "why": "The wall shows halves and tenths lined up.",
        "dens": [1, 2, 10], "shade": { "2": 1, "10": "?" }, "answers": { "10": 5 },
        "covers": ["1/2", "tenths"]
      },
      {
        "k": "numberline",
        "why": "1 half and 5 tenths land on the same point.",
        "models": [
          { "from": 0, "to": 1, "den": 2,  "marks": ["1/2"] },
          { "from": 0, "to": 1, "den": 10, "marks": [{ "at": "5/10", "show": "?" }] }
        ],
        "align": "stack",
        "covers": ["1/2", "tenths"]
      }
    ]
  }
}
```

### Fields

| Field | Required | Meaning |
|---|---|---|
| key (`"pre-2"`) | yes | The problem key (`data-q`), the same on slides, sheet and guide. Assessments: `<unit>/<form>/<item number>`. |
| `text` | yes | The problem's words with fractions written `a/b` (a copy for checks and feedback; today's `currentProblem().text` loses the slash). |
| `gives` | yes | **Everything the problem gives**: every number (`"6,175"`, `"3/4"`, `"2 1/3"`, `"0.25"`, `"45 mm"`, `"3:45"`, `"QR 4.50"`) and every named model or unit (`"tenths"`, `"2 people's coins"`, `"trapezoid 3, 6, 10, 10 cm"`). This is the list the test checks against. |
| `answer` | yes (if the problem has one) | The answer values, so the test can check none of them shows before Show answer. |
| `tools` | yes | **2 to 5** tool configs, best first. |
| `tools[].k` | yes | Tool key (one of the 83 kit keys, or a planned key with `"planned": true`). |
| `tools[].why` | yes | One sentence: why this tool fits this problem (shown in the ★ row tip and the "coming soon" pop-up). |
| the tool's own setup keys | yes | Exactly today's config keys (`den`, `shaded`, `from`, `to`, `marks`, `whole`, `parts` ...), so every tool keeps its `init(cfg)`. |
| `tools[].models` | when the problem has 2 or more models | A list of setups of the **same tool**, drawn together and lined up (decision 5). Each item uses the tool's normal setup keys. Replaces ad hoc keys such as `count2`, `shaded2`, `vals2`, `to`. |
| `tools[].align` | with `models` | `"stack"` (one above the other, same whole width: fraction bars, number lines, ten frames), `"side"` (side by side: arrays, coins, shapes) or `"overlay"` (one picture: two marks on one line). |
| `"?"` values + `answer` / `answers` | yes | The existing convention: a value the class must find is `"?"`, its value is in `answer` (one) or `answers` (several, by field). Never put an answer value in a shown field. |
| `tools[].covers` | yes | Which items of `gives` this tool shows. A test checks that the union over `models` covers them, and that ★1 covers all of `gives` (or the problem is listed as an exception with a reason). |
| `tools[].label` | no | The small line under the tool name in the ★ row (as today). |
| `tools[].planned` | no | `true` for a tool not built yet (gray "coming soon" chip). The test then needs a built tool earlier in the list. |
| `tools[].role` | no | `"concrete"` or `"visual"`: lets the support card take its tools from the same list instead of separate `.gstool` divs. |

### Rules the build and the test enforce

1. 2 to 5 tools; best first; no duplicate configs.
2. ★1 is a built tool and covers every item of `gives` (decision 4). Exceptions need `"partial": "reason"`.
3. No `answer` value appears in a shown field of any tool (decision 4: answer hidden until Show answer).
4. A problem with two models (two fractions to compare, two amounts, two shapes, a claim and a check) has a ★1 with
   `models` holding both (decision 5).
5. The tool, loaded with the config, reports the numbers it shows (a new `def.shows(ctx)` returning the values on screen,
   or the header `read(ctx)` plus part labels); `tools_touch_test.js` compares that list with `gives`. This makes the
   check run on the real tool, not on the config.

### Where it is written

- **Lessons**: the Python defs (`lessons/_kit/defs/*.py`) through `_gd(best=...)` / `set_best(...)`, extended to take
  the new object; the lesson build writes `window.LESSON.best` into `lessons/<lesson>/index.html`. 722 defs call
  `set_best` today, so most problems already have a starting list to widen.
- **Assessments**: one `best` object per item in each unit's `items.json` (`lessons/tests/<unit>/items.json`), rendered
  into the test HTML for the teacher key and read-aloud views.
- **Tools catalog**: put `tools_catalog.py` (key list, names, planned keys, the `why` defaults) back in the repo, or move
  the key list to a JSON file both the Python build and `tools_touch_test.js` read.

### Migration from today's data

1. Copy each problem's ★ row configs into `tools` (keep order), add the old tools row and support tools not already there,
   up to 5.
2. Fill `text`, `gives` and `answer` from the problem (the extraction used for `LOAD_GAPS.md` gives a first draft:
   numbers in the text, answers from the key) and correct by hand where the numbers are only in a picture (about 5,200
   lesson problems have no number in their text).
3. Turn second-model keys into `models` (fraction bar pairs, compare problems, two-person money, two arrays).
4. Move answer values out of shown fields.
5. Run the coverage test; the first run should match the about 5,500 gaps estimated in `LOAD_GAPS.md`.
