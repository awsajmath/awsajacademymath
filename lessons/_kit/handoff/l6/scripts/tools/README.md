# Tools for the type passes (no browser needed)

Install once: `cd lessons/_kit/handoff/l6/scripts/tools && npm install` (jsdom and @resvg/resvg-js).

- `dump.js`: loads every K-G5 lesson in jsdom, runs lessons/player/cpa_types.js on every problem, and writes one JSON list of problems {slug, grade, q, slide, sec, label, mode, text, ans, guide, card, type, make, see}. Use it to see how many problems each template types and to catch a new template stealing problems from another type.
  `node --max-old-space-size=12000 dump.js REPO '^(k|g[1-5])-' OUT.json [--pics]` (2 to 5 minutes for all lessons; add --pics to keep the SVG pictures; use a narrower slug regex for a quick run).
- `render.js`: before/after mockup PNGs (left: the card's own Make it / See it; right: the template's steps and pictures).
  `node render.js OUT.json OUTDIR slug|q ...` (render a few ids per run; a long list once exited with code 2 and no message).
- `chain.py`: checks the arithmetic chains in L5 Write it files. `python3 chain.py lessons/steps-write` (4 known errors come from main).
- `cw.py`: rule checks on L5 drafts in a folder. `python3 cw.py DIR/` (its chained-sum flags are false positives).
- L5 also has handoff/L5/check_write.py (rules and arithmetic) and lessons/tests/steps_write_test.js.
