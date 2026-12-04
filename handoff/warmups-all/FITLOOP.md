# One page in the paper player's print: `warmup/fitloop.py` (for the grade-by-grade rollout)

Tim wants each warm-up and homework paper to print on ONE page. The paper player (`lessons/paper/paper.js`, `fitPrint`) lays the page out in the browser by its own rules:
- quick facts go 4 to a row only when every fact is short;
- picture choices are at least 2.5 cm each, and clocks 4.5 cm, so 3 picture choices take a full row;
- a drawing too wide for its card takes a full row.

The generator's own mm budget (`fit.py`) cannot see these rules. `fitloop.py` asks the player itself.

## What it does
1. Renders the grade and lands it (`land_papers.py --dir ... --only`).
2. Opens every paper's print view in the paper player (`print_pages.js`) and counts its pages.
3. Raises a "lean" level for each paper over one page, in `warmup/fit_overrides.json`, keyed `slug|warmup|Core` and so on. The levels:
   - 1: review cards are the most compact of several domains and draws;
   - 2: today's, the recent and the Check cards are the most compact of several draws (the Check: of its 3 questions);
   - 3: the mental facts are their one-line variants.
4. Repeats on the papers still over.

The levels are committed, so every later build gives the same papers. With an empty `fit_overrides.json`, the output is byte-identical to the generator without the loop: on G3, 576 of 576 papers are the same.

## Run it per grade (after the banks for that grade are in)
```
python3 -m http.server 8979                      # repo root, leave it running
cd lessons/_kit && python3 -m warmup.fitloop G3 --rounds 3
```
Each round prints `round N: X papers checked, Y over one page`, and the papers still over are listed at the end. Then:
- run the usual checks (verify, check_choice_agree --papers, check_pages, land_papers --landed, papers_print_audit.js, the three site tests);
- commit `lessons/_kit/warmup/fit_overrides.json` together with the re-landed `lessons/papers/` of the grade.

## Results so far
| Grade | Over one page before | After 3 rounds |
|---|---|---|
| G2 (an earlier build) | 343 of 596 (159 once the mixed facts printed as quick facts) | 49 |
| G3 (warmups-all at 334d50aa5) | 202 of 576 | 69 |

The G3 levels from that trial are in `fit_overrides.json`. They take effect at the next G3 re-land; the papers on the branch were not changed.

## What it cannot fix
The papers still over are mostly homework whose OWN lesson card needs a full row, such as 3 clock choices at 4.5 cm or a wide bar chart. Fixing those needs a bank change (for example, one clock with "Write the time") or a player layout rule. The loop never removes or changes a lesson's own question, only picks among its variants.
