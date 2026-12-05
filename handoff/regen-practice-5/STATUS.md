# Regenerate and Practice, round 5: status (branch `regen-practice-5`)

Head: see `git log -1 origin/regen-practice-5` (the last commit is this file). origin/main is merged in (no new main commits during the round).
Tim's decisions used (5 Dec): "Circle True or False for each one" statements become 3-sentence cards, one kind of statement per card; a 3-sentence card follows the lesson's single operation.

## 1. Statement cards, one kind per card (commit 2aaa24fcd)
New single-sentence types and their 3-sentence cards (`lessons/regen/types/check.js`, solvers in `check_solve.js`):

| Type | Example lines | Tiers (field `k`) |
|---|---|---|
| `checkall_compare` | 0.09 > 0.1, 4.3 = 4.30, 0.25 < 0.205 | d1 tenths, d2 hundredths, d12 tenths and hundredths, d3, d23 (G4, G5) |
| `checkall_pvwords` | 3 tenths = 0.03, 1 tenth = 10 hundredths, 1.07 = 1 one and 7 hundredths | tenths, hundredths, thousandths |
| `checkall_fracof` | 1/3 of 33 = 11, If 2/3 is 12, the whole is 18 | unit, nonunit, whole |
| `checkall_fracdec` | 1/4 = 0.25, 5/10 = 0.5, 7/100 = 0.07 | tenths, hundredths, halves (2, 4, 5), eighths (G5) |

- Every false line is a real mistake and the key names it ("looked at how many digits, not the place values", "the 7 is in the tenths place there", "found 1/5, not 4/5", "used 12 as one part", "wrote the numerator and the denominator after the point").
- The solvers read only the statement: exact decimal compare, place value words parsed to thousandths, fraction of an amount and find the whole, fraction = decimal by cross-multiplying. Each line has a kind score, so Easier < Same < Harder holds per card.
- **One operation per card:** `checkall_addsub` takes `params.op` (+ or −) from the lesson's lines; every line of a subtraction card is a subtraction, at every level. `checkall_decimal` lessons that are all × or all ÷ get × or ÷ by 10, 100 and 1,000 in three tiers (then decimal × or ÷ a whole number, decimal × decimal), so Easier, Same and Harder keep the operation. `regen_test` checks every line's operation (`extra`).
- **New tiers for lesson kinds that had none:** `check_addsub` tens (20 + 70 = 90; G1, G2), `check_fraction` mixed number × whole (1 1/3 × 2) and fraction ÷ whole (6/7 ÷ 3; G5), `check_decimal` decimal × or ÷ a whole number (0.12 × 9, 9.6 ÷ 4; G5).
- **Coverage rule** (`coverage_strands.py`): each line gets a kind; the card's kind is the kind of at least 2 lines, the other line of that kind or a close one (a place value line on a compare card). Also read now: "Circle True or False." and "True or false? Circle." with 2 to 4 lines. `card_params` sets the card's own `k` and `op`. Left out on purpose (`no_tier_for`): 3-digit + 1 across a 10 (no tier), ÷ by a decimal, decimal × a whole number outside G5; mixed cards (order of operations, related facts with products on both sides, "5,000 − 999" strategy lines, exponents 10²).
- 35 lesson problems are on 3-sentence cards now (8 before).

## 2. Word problems: `multdiv_story` (commit d21c4c0cb)
- One-step multiply and divide stories, G2 to G5 (`lessons/regen/strands/multdiv.js`, solver in `multdiv_test.js`). Kinds (`params.kind`): mul, share, group, needed (rounds up), full (rounds down).
- **Stories are generated from hand-written frames**, so a practice page never repeats a story: 16 Qatar settings (dates, mangoes, samosas, souq, Corniche, Katara, desert camp ...) × 2 frames per kind, a checked Qatar name first, US spelling. Numbers come from the tier: tables 2, 5, 10; facts to 12; 2-digit by 1-digit; 3-digit by 1-digit; 2-digit by 2-digit.
- The answer box carries the unit ("[ ][ ] dates"). The steps say what to do and why ("The 5 left need one more shelf."). The key names the mistake ("97 = forgot the 5 left over").
- Coverage rule (`story_kind`, read last, only problems no other rule takes): G3 to G5, two numbers in the story, one question that says the kind; share and group must divide exactly, needed and full must leave a remainder. 17 lesson problems ("150 people come to a party. Each table seats 8 people. How many tables are needed?").
- The CPV and addition word problems stay with the existing story banks; nothing added there this round.

## Audits
- **CPV match audit** (`audit.py`): 1,192 matched, **wrong type 0, range off 0** (picture 244, choose 132, two asks 177, object 48), unchanged.
- **Strand tier audit** (`audit_strands.py`): 2,245 strand matches, in tier 1,749, no numbers 308, exception 186, **miss 2** (the same 2 as round 4: G4 "12 × 20", "7 × 20"), exact size 1,162; Easier / Harder one tier from Same: ok 2,245, bad 0. The 12 new exceptions are new matches with no tier of that exact size (for example the G5 "18,451 strawberries" story, compare cards whose lines span 2 sizes).
- A G2 story ("10 children stand in 2 equal lines") was a miss, so stories start at G3.

## Coverage (lesson problems that match a generator)
| Strand | Before (origin/main) | After |
|---|---|---|
| CPV | 1,192 / 2,836 | 1,192 (no CPV rules changed) |
| Addition and subtraction | 639 / 1,493: PK 31, K 118, G1 150, G2 225, G3 46, G4 69 | **641**: PK 31, K 118, G1 152, G2 225, G3 46, G4 69 |
| Fractions, decimals, percentages | 1,178 / 2,274: G1 56, G2 6, G3 237, G4 526, G5 353 | **1,201**: G1 56, G2 6, G3 241, G4 535, G5 363 |
| Multiplication and division | 481 / 1,357: PK 0, K 15, G1 8, G2 102, G3 144, G4 128, G5 84 | **499**: PK 0, K 15, G1 8, G2 102, G3 150, G4 135, G5 89 |
| All four | 3,490 / 7,960 (44%) | **3,533 / 7,960 (44%)**, +43 |
| Player: problems with buttons (`build_regen_matches.py`) | 3,488 | **3,531** (engine failed 1: the G2 story bank, as before) |

Grade totals per strand: addition PK 52, K 409, G1 339, G2 433, G3 100, G4 160; fractions G1 177, G2 39, G3 486, G4 922, G5 650; multiplication PK 76, K 35, G1 19, G2 230, G3 389, G4 315, G5 293.

## Tests (origin/main merged, `python3 -m http.server 8813`)
All on this branch after merging origin/main:
- Player tests (`NODE_PATH=$(npm root -g) node lessons/_kit/handoff/team/tests/<name>_test.js 8813`), all 0 failed: menus 110, lessonlist 3,057, paper_player 134, papers_land 7,880, home 167, guide_tabs 660, probsteps 206, fullscreen_link 77, station_timer 87, regen_buttons 110.
- `regen_test.js 20`: 36,995 problems, 746,358 checks, 0 failed (was 34,595).
- `strands_test.js 20`: 23,525 problems, 423,853 checks, 0 failed (was 22,325).
- `lessons/regen/pictures/drawing_audit.js`: 16,487 pictures (20 seeds), 0 with problems, 0 generate errors.
- `check_guide3.py`: 935 lessons, 20,867 slides, 0 failures.
- `escape_scan_test.py`: 4,228 pages, 0 failed.
- `publish.py --check`: OK (0.873 of 1.000 GB).
- `audit.py` and `audit_strands.py`: see Audits.
- The new types have no pictures, so the strand drawing audit was not run for them.

## Screenshots (Chromium, 1366 x 768, deviceScaleFactor 2), all here
Drawn with the player's own renderer (`regenview.js problemHTML`, student and key side by side); each names the lesson problem it regenerates.
- `compare-3-sentences.png`: compare card and key (G4 Order and compare decimals), Same and Easier.
- `subtraction-only-card.png`: G3 subtraction lesson, Same and Harder, every line a subtraction.
- `new-statement-types.png`: place value words, a fraction of an amount, find the whole, fractions and decimals (each with its key).
- `new-tiers.png`: tens (G1), mixed number × whole, fraction ÷ whole, decimal × or ÷ a whole number, a ÷ lesson's card.
- `word-problems.png`: multiply, share, how many needed, how many full (with keys).

## Not done / notes
- "Write N in words" not added (not decided). The 11 new counting objects not wired in.
- No edits to probsteps.js, player.js, guide3.js, lesson defs, rendered lessons, warm-up/homework code or assessments.
- `checkall_multdiv` does not take `op` yet (its tiers are × or ÷ by kind); no current multdiv card is all one operation with a mismatch at Same.
- The demo pages (`demo.html`, `demo_strands.html`) do not list the new types.

## Questions for Tim
1. Word problems: the regenerated stories use objects and containers only (no people in buses or at tables), so big numbers still read sensibly. OK, or also people settings with numbers kept under 1,000? Recommendation: objects only for now.
2. Mixed "for each one" cards (a place value line among decimal subtractions, order of operations, "5,000 − 999 = 4,001" strategy lines) stay without buttons. Make a card that mixes kinds like the lesson? Recommendation: no; one kind per card as decided.
3. Next coverage: "Complete." with a picture (36 fraction problems, mostly number lines and bar models) and CPV "Complete." (33). Recommendation: number line "Complete." next.
