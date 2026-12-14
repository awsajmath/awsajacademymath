> **14 Dec 2026: work paused.** To resume, read `handoff/L6-L5/RESTART_PROMPT.md` first (it lists types done, head commits, method, rules and the next type, add-sub-one-place).

# L6 "Make it, See it, Write it, Know it": handoff (14 Dec 2026)

Branch `claude/project-thread-5j7oc5`, draft PR 87 (open, mergeable, **do not merge without Tim's yes**).

## Done and pushed
- `lessons/player/cpa.js` + `cpa.css` (loaded from `player.js`, 3 lines): chip row Make it › See it › Write it › Know it in the slide bar on teacher-led slides (Learn, I Do, first We Do), K-G5. Exit ticket pill "Make it or show it, then write it on paper". No new slides, no Concrete switch, no Skip button.
- Modes per slide: `full` (Learn/I Do/first We Do: Make + See), `line` (later We Do/You Do: See, Make behind "Make it if you need to"), `quick` (Warm-up/Check: See only), `pill` (Exit).
- Small hook in `lessons/player/probsteps.js`: Make/See steps run before Write it with one step count; stage chips inside the Steps head (tap to jump, so Make it can be skipped: Ana); Know it after the last Write it step (`st.kn`, `showKnow`, `AwsajSteps._know`); own ink per stage.
- Know it (Ana chose, 13 Dec): gold last step, "Class echo" chunks then the answer sentence. Reads `data.src.write.say` (array, max 7 words a chunk) and `.answer` from L5's `lessons/steps-write/<slug>.json`. Fallback: last number sentence in lesson words ("4 groups of 8. That is 32."). Card shrinks to fit (040fcc9cb4).
- `lessons/player/cpa_types.js`: type templates with their own SVG pictures, each Fable-checked (PASS):
  - make-10-to-add (add/subtract across 10). Locked by Ana as the template look.
  - times-table-array (counters in rows, sketch dot array counted row by row, split line; share onto plates then bar; "n in each" rings groups then count-up line; quick facts = one skip-count line).
  - number-bonds (K-G2, to 20: ten frames, known part red; part-whole model with gold ?; K points).
- Tests: `lessons/_kit/handoff/team/tests/cpa_test.js` (32 checks). Write-engine tests pin `window.AWSAJ_CPA_OFF = true`. Last runs: probsteps 279, probsteps2 74, probsteps3 66, guidefit 140, inverse 123, rounding 351, fractions 9, menus 110, cpa 32: all pass.
- Problem lists for L5 (Write it pass): `types/*.md` here.

## Still to do
1. More type templates, in catalog order (`/mnt/project-files/large/L6/types/CATALOG.json`, mockups in `.../types/batch*`): count-sequence, shapes-2d, fraction-of-shape, add-sub-one-place, rounding, time-durations, fraction-of-set, count-money, ... (78 types). For each: template in `cpa_types.js` (match(text) -> {make, see} with pic()), screenshots (scripts/ttshots.js), Fable design check at medium (redo at high if it fails), before/after for Tim/Ana, problem list `types/<type>.md` for L5.
2. G4/G5 rules (Tim): Make it at any size with place value counters; always Make it for graphs, equations, conversions, angles; quick facts = See + Write. K-3 always Make it, even big numbers.
3. Known issue for L5 (their area): multi-part Steps (`ps-multi`) put "Step x of N" and earlier-step lines over the equation.
4. Merge L5's branch `claude/project-thread-ut1dxd` (say/answer data) and PR 87 only after Tim says yes. Leave steps-guide-guard unmerged.

## How to run
`python3 -m http.server 8977` at repo root, then `node lessons/_kit/handoff/team/tests/cpa_test.js 8977`. Screenshot helpers in `scripts/` (Playwright; edit port/paths). Mockups and build images: `/mnt/project-files/large/L6/` (q/, types/, build/).

## Rules (PROMPT.md "How to work")
Fable designs and checks every look, Opus builds; subagents at medium effort. Mockups before (left) and after (right) before any question; one decision card at a time. Class echo: plain, max 7 words a chunk, no rhymes. Do not touch: tk.js/tk.css/aplus.js, tips, assessments, pacing, short.js, Class Progress, Fast facts.
