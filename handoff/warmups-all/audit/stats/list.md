# Drawing audit: Statistics

30 random papers (seed 1). Contact sheet: contact.png.

| # | Grade | Lesson | Paper | Level | Problems (by eye) |
|---|---|---|---|---|---|
| 1 | G2 | g2-draw-pictograms | homework | Core | card 10 pictogram prints about 16 mm tall in the homework card (labels unreadable): layout, see A2 |
| 2 | G2 | g2-collect-and-represent-data | homework | Support | cards 7 (tally) and 8 (bar chart scale) print about 10 mm tall: layout, see A2 |
| 3 | G2 | g2-show-measurement-data-on-a-line-plot | warmup | Support | none |
| 4 | G2 | g2-interpret-bar-charts | warmup | Support | key reads "= 1 children" (grammar): fixed, "= 1 child" |
| 5 | G2 | g2-interpret-bar-charts | warmup | Core | none |
| 6 | G2 | g2-two-way-tables | homework | Core | cards 9 (two-way table) and 10 (tally) print about 15 mm tall: layout, see A2 |
| 7 | G2 | g2-interpret-bar-charts | warmup | Core | none |
| 8 | G2 | g2-draw-pictograms | warmup | Support | key reads "= 1 children": fixed |
| 9 | G2 | g2-interpret-bar-charts | homework | Support | cards 7 (bar chart) and 8 (pictogram) print about 10 mm tall: layout, see A2 |
| 10 | G2 | g2-draw-bar-charts | warmup | Core | none |
| 11 | G2 | g2-interpret-bar-charts | homework | Support | cards 7 and 8 print about 10 mm tall: layout, see A2 |
| 12 | G2 | g2-draw-pictograms | homework | Core | card 10 pictogram about 16 mm tall: layout, see A2 |
| 13 | G2 | g2-draw-bar-charts | homework | Support | cards 7 (scale) and 8 (bar chart) about 10 mm tall: layout, see A2 |
| 14 | G2 | g2-collect-and-represent-data | homework | Support | as 2 |
| 15 | G2 | g2-two-way-tables | homework | Support | cards 7 (two-way table) and 8 (tally) about 10 mm tall: layout, see A2 |
| 16 | G2 | g2-interpret-bar-charts | warmup | Core | none |
| 17 | G2 | g2-interpret-pictograms | warmup | Core | none |
| 18 | G2 | g2-interpret-bar-charts | homework | Core | cards 9 (bar chart) and 10 (pictogram) about 16 mm tall: layout, see A2 |
| 19 | G2 | g2-interpret-pictograms | warmup | Core | none |
| 20 | G2 | g2-interpret-pictograms | homework | Support | cards 7 (pictogram) and 8 (line plot) about 3 to 10 mm tall (check_pages SMALL 39%): layout, see A2 |
| 21 | G2 | g2-collect-and-represent-data | homework | Core | cards 9 (tally) and 10 (scale) about 16 mm tall: layout, see A2 |
| 22 | G2 | g2-two-way-tables | homework | Support | as 15 |
| 23 | G2 | g2-show-measurement-data-on-a-line-plot | homework | Support | card 7 (line plot) about 10 mm tall: layout, see A2 |
| 24 | G2 | g2-draw-pictograms | warmup | Core | key reads "= 1 children": fixed |
| 25 | G2 | g2-show-measurement-data-on-a-line-plot | warmup | Core | none |
| 26 | G2 | g2-show-measurement-data-on-a-line-plot | warmup | Support | none |
| 27 | G2 | g2-draw-pictograms | homework | Core | as 12 |
| 28 | G2 | g2-interpret-bar-charts | homework | Support | as 9 |
| 29 | G2 | g2-draw-pictograms | warmup | Support | key reads "= 1 children": fixed |
| 30 | G2 | g2-interpret-pictograms | warmup | Support | none |

## First pass (stats cards only): 20 papers with a problem, 2 kinds

- **A1. Pictogram key "= 1 children"** (papers 4, 8, 24, 29): fixed in bank/stats.py (the key says "1 child", "1 book"
  when 1 circle = 1).
- **A2. Charts on the homework "This year" row print too small to read** (papers 1, 2, 6, 9, 11 to 15, 18, 20 to 23,
  27, 28). The drawings are right (counts, scales, bars, keys and X marks match the data; nothing cut off or
  overlapping), but the 3-column homework card leaves the picture only 3 to 16 mm of height after the prompt and the
  answer box (measured: card 7 of g2-interpret-pictograms Support homework, picture area 179 x 11 px). Every stats item
  carries `min_h_mm` (tally 27, pictogram 32 to 38, bar chart and scale 42, line plot 29 to 33, two-way table 21, sort
  25, pictogram rows 30); the shared one-page fit must honor it. Bank side: shorter prompts; Support uses only the short
  "How many chose ...?" wording. Not fixable inside the bank: reported to the coordinator.
- Warm-up cards and the review cards on other strands' papers (10 other G2 lessons checked: tally, pictogram, sort,
  pictogram rows) were fine: the right object, counts match, nothing cut or overlapping, the picture fills the card.

## Re-run (same seed 1, 30 papers)

re-run: A1 0 problems (every key reads "1 child" or "2 children" ...); A2 still on 17 papers (layout: needs the shared
min_h_mm fit). check_pages on all G2 papers: overflow 0, cut 0; SMALL 2 on stats cards (g2-interpret-pictograms
homework Support card 7, pages 2 and 4, the A2 case), 23 SMALL on other banks' cards.
