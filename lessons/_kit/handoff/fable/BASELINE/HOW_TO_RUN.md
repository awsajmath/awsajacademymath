# How to run the full baseline (stage 2: right before Fable starts)

Run it on the **stable build**: after stage 0 (hlfix and magicpen merged into drafts-w09, best tools assigned to the
26 sample lessons). The smoke run in `smoke/` (27 Nov) only proves the harness works.

## 0. Prepare
```bash
git fetch origin drafts-w09 && git checkout -B fable-baseline origin/drafts-w09
cd lessons/_kit/handoff/fable/journeys
node -e "require('/opt/node22/lib/node_modules/playwright')" && which ffmpeg    # Playwright (pre-installed) and ffmpeg (optional, for mp4)
for s in $(grep -o '`[a-z0-9-]*`' ../SAMPLE.md | tr -d '`' | sort -u); do [ -d ../../../../$s ] || echo "missing lesson: $s"; done
```
The runner starts its own `python3 -m http.server` on a free port from 8790 (never 8765), serving the repo root.

## 1. The baseline run (evidence, no videos): about 40-70 min
```bash
node run.js --out ../BASELINE/run-$(date +%Y%m%d) --configs board,laptop,touch \
  --journeys all --passes all --free 25 --seed 1 --shots fail+one
```
16 journeys × 4 passes (p1, p2, p3, free) × 3 configs = 192 passes, ~30 steps each. Screenshots: failing steps + one
per pass, JPEG q70, about 80-120 KB each, so roughly 30-60 MB. If the folder is over ~60 MB, keep failing steps plus
one per pass (that is the default) and drop `--free` screenshots by re-running free play with `--shots none`.

The other 10 SAMPLE.md lessons (no scripted journey), standard passes:
```bash
node run.js --out ../BASELINE/run-$(date +%Y%m%d)-rest --configs board,laptop,touch --journeys none \
  --lessons pk-composition-of-4-and-5,pk-compare-length,k-count-from-50-to-100,k-number-bonds-to-10,g1-recognise-tens-and-ones,g1-unit-fractions,g2-hundreds-tens-and-ones,g2-the-3-times-table,g5-solve-multi-step-problems,g5-angles-in-a-triangle \
  --passes all --free 25 --seed 2
```

## 2. Videos (for Fable to watch, and clips for Tim)
Record the 1920×1080 board config and the touch config for all journeys (natural teacher pacing):
```bash
node run.js --out ../BASELINE/video-$(date +%Y%m%d) --configs board --journeys all --passes all --video --mp4 --shots none
node run.js --out ../BASELINE/video-touch-$(date +%Y%m%d) --configs touch --journeys j01,j02,j06,j08,j15 --passes p1 --video --mp4 --shots none
```
Size: a pass is 2-4 minutes. webm at 1920×1080 is about 6-10 MB per minute; mp4 (`--mp4`, libx264 crf 30) about
1-2 MB per minute. All journeys × 3 passes + free on the board config ≈ 64 videos ≈ 3 hours ≈ 250-400 MB mp4.
**Do not commit the full video set to git**: keep it in a folder outside the repo (or a release / Drive) and commit
only `results.json`, `index.html`, `summary.json`, the chapters / vtt files and at most 2-3 short clips. The report's
`<video>` links still work when the videos sit next to it.

Options: `--pace 1.5` (slower, for Tim), `--pace 0.5` (faster review), `--slowmo 100` (debug every Playwright action).

## 3. One journey while developing (stage 5 regression)
```bash
node run.js --out /tmp/j08 --configs laptop --journeys j08 --passes p1 --shots all          # fast, no video
node run.js --out /tmp/j08v --configs laptop --journeys j08 --passes p1 --video --mp4       # with video
node report.js /tmp/j08                                                                     # rebuild the HTML report
```
Exit code 1 when any step failed (warnings do not fail).

## 4. After the run
- Open `index.html`; write `BASELINE.md`: per check id, how many steps failed, which lessons and configs; label
  failures from work in progress (if any are still open) as "known, fix in progress"; list the worst 10 moments with
  their screenshots / video seconds.
- Keep the folder under ~60 MB in git; move the rest out (see 2).
- Tools inventory (thumbnails, from `journeys/`): `python3 catalog_dump.py /tmp/catalog.json && node tools_inventory.js /tmp/catalog.json ../inventory`
  (about 3 minutes; then refresh TOOLS_INVENTORY.md).
