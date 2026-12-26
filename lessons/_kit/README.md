# Customized WRM Lesson build kit

Builds the simplified WRM lessons (student sheet PDF, HTML slide deck, pptx deck, answer key) from one content file.
Rules for what goes in a lesson: project doc `claude/customized-lesson-spec.md` and `HANDOFF - Customized WRM Lessons.md`.

## Files
- `lessons.py`: ALL lesson content as data (one dict per lesson). Add a new lesson here and append it to `LESSONS`.
- `svg.py`: drawing helpers (ten frames, base-10, packs of 10, number tracks, number lines, 100 square, speech boxes).
- `render_sheet_styleB.py`: student sheets in the chosen Style B (solid colour bars). Uses `render_sheet.py`.
- `render_sheet.py`: sheet engine (all styles) + answer key.
- `render_html.py` + `deck_template.html`: self-contained HTML slide deck with pen, highlighter and maths tools.
- `render_slides.py`: .pptx deck (Google Slides fallback).
- `img/`: WRM picture crops used by the two sample lessons. `fonts/`: Andika and Lexend.

- `check_copies.py`: does every copy of a problem (sheet, key, Steps, Guide, test help, tools) still match its slide? Run it after
  you change a problem and commit `copies.json` with your change. Rules in `copy_rules.py`; `check_copies_test.py` tries 400 swaps.

## Setup (once)
    pip install weasyprint python-pptx pillow
    # fonts for the pptx/svg rendering on this machine (optional):
    #   convert fonts/*.woff to .ttf with fontTools and put them in ~/.fonts, then fc-cache -f
    # rsvg-convert (librsvg) is needed by render_slides.py for drawn pictures

## Build (run in this folder; output goes to ./out)
    python render_sheet_styleB.py          # student sheets, WRM pictures
    python render_html.py out              # HTML decks
    python render_slides.py out            # pptx decks (all styles)
    python render_sheet.py out             # all sheet styles + answer keys
    REDRAW=1 python render_html.py out     # versions with redrawn pictures (Windows PowerShell: $env:REDRAW=1)

## Adding a lesson (short version)
1. Read the step's WRM Teaching slides, Worksheet, TA Worksheet, Answers (look at them), its Guide D, and its MW4K sheets.
2. Crop WRM pictures into `img/` (pictures only, never printed answers).
3. Add a dict to `lessons.py`: warm (4 rows low/high), prereq (from Guide D), intro, ido, wedo, youdo (stars), exit, answers, notes,
   `wide=True` on long problems, `tools=[...]` for the HTML deck, `warm_h`/`check_h` so page 1 is full.
4. Build, then check every page and slide and every answer. Sheets: 4 pages, 5 if the work space needs it.
