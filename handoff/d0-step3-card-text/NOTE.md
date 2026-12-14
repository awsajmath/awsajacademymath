# D0 step 3: K-3 card text pass (note for L6)

Branch: `claude/project-thread-tfhk8y`. Not live yet. Going live needs Tim's yes.

## What changed

- The "Concrete (hands-on)" and "Visual" lists inside the teacher support cards
  (`<details class="gsupport">`) on 411 K-3 lesson pages, 3,352 card edits in all.
  Nothing outside the cards changed on those pages.
- The one exception is `g1-o-clock-and-half-past`, which also has a hand fix
  (box 6 changed to 2) made through `lessons/_kit/defs/g1_oclock_and_half_past.py`.
  Never restore that page from main.
- Some cards point to a different built tool, with a new setup (`data-best`).
  Every key in the new setups is one the tool's code reads.
- A bug from the first run is fixed: cards whose planned tool row had a
  `data-meta` attribute ended up with two tool rows for one part. There are now 0.

## card_text_k3.py must run after every re-render

The text lives in `lessons/_kit/card_text_k3.json` and is applied by
`lessons/_kit/card_text_k3.py`. It matches each card by its old lists, so it is
safe to run again. Any script that rebuilds the guide cards wipes the edits, for
example `teacher_wording.py --write`, `student_fourth.py --write`,
`reprint_text.py`, `students_say.py apply`, `tier23.py apply` and
`land_papers.py --parts-only`. After any of those, finish with:

```
python3 lessons/_kit/card_text_k3.py apply
python3 lessons/_kit/card_text_k3.py check
```

`apply SLUG` and `check SLUG` work on one lesson.

## Materials lists (M9) need a rebuild

`lessons/_kit/materials/<slug>.json` copies the Concrete steps and was not
rebuilt on this branch, because it belongs to the materials owner. A trial run of
`python3 -I lessons/_kit/materials_build.py` changes 256 files, and 173 of those
lessons get different items or amounts. The materials owner should run it once
this branch is live.

## Checks run

- `check_guide3.py`: same 37 failures as main, none new.
- `escape_scan_test.py`: 4,239 pages, 0 failed.
- `publish.py --check`: OK for Cloudflare and GitHub Pages.
- `tools_catalog.py` audit: no planned or unknown keys in the new tool rows.
- The simplify_guide failure is on main too (its expected line moved to slide 12).
- Browser tests could not run in this session (no Chrome). The earlier session ran
  menus, lessonlist, papers_land, home and guide_tabs with 0 failures.
- Quality review: two seeded samples (59 and 40 cards) were reviewed against the
  rendered slide. Kindergarten picture lines that didn't match the slide were redone
  across 1,614 cards.

## Still open

- Teacher words still say "tick" or "sweets" on a few cards (the script doesn't
  touch Teacher words).
- `k-understand-10` slide 24: set B shows 9 counters but the answer says "A and B".
  This is a slide bug, not card text.
- Planned tools still named on cards (463 rows: pour, seqcards, estimateline,
  perimeter, shapehunt, storymat and others) until those tools are built.
- Stock list items: hoops (137 cards), play dough (7), marbles (7).
- About 343 older cards where the tool button may not match the text. These were
  not part of this pass.
- Coins setups with no currency were not checked on screen.
