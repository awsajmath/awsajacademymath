# Review lessons last in the week (question 8): before and after

Counted with `review_order_counts.js` on the lesson list (core blocks), using the site's own code on each version of `index.html`. Before = this branch before the fix; after = with the fix (rule and data).

| Grade | Pacing | Reviews pulled into a unit run | Easier review after a harder lesson, same week | Units gathered in 2+ blocks | Other-strand lessons inside a unit run | Weeks reordered by the lesson list |
|---|---|---|---|---|---|---|
| PK | Standard | 0 -> 0 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 0 -> 0 |
| PK | Priority | 0 -> 0 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 0 -> 0 |
| PK | Essential | 0 -> 0 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 0 -> 0 |
| K | Standard | 4 -> 0 | 2 -> 1 | 3 -> 2 | 3 -> 3 | 5 -> 2 |
| K | Priority | 4 -> 0 | 1 -> 0 | 3 -> 2 | 3 -> 1 | 5 -> 2 |
| K | Essential | 0 -> 0 | 0 -> 0 | 2 -> 2 | 1 -> 1 | 0 -> 0 |
| G1 | Standard | 6 -> 0 | 3 -> 2 | 1 -> 1 | 2 -> 5 | 8 -> 5 |
| G1 | Priority | 5 -> 0 | 3 -> 0 | 1 -> 1 | 2 -> 3 | 10 -> 5 |
| G1 | Essential | 3 -> 0 | 0 -> 0 | 1 -> 1 | 2 -> 4 | 10 -> 6 |
| G2 | Standard | 14 -> 0 | 7 -> 6 | 1 -> 1 | 1 -> 6 | 7 -> 0 |
| G2 | Priority | 7 -> 0 | 0 -> 1 | 1 -> 1 | 0 -> 6 | 8 -> 0 |
| G2 | Essential | 3 -> 0 | 0 -> 0 | 1 -> 0 | 0 -> 3 | 8 -> 0 |
| G3 | Standard | 23 -> 0 | 10 -> 8 | 3 -> 1 | 4 -> 14 | 19 -> 6 |
| G3 | Priority | 18 -> 0 | 8 -> 9 | 2 -> 1 | 5 -> 11 | 14 -> 3 |
| G3 | Essential | 13 -> 0 | 2 -> 2 | 1 -> 0 | 2 -> 5 | 8 -> 2 |
| G4 | Standard | 3 -> 0 | 2 -> 2 | 1 -> 1 | 6 -> 6 | 11 -> 11 |
| G4 | Priority | 2 -> 0 | 0 -> 0 | 0 -> 0 | 7 -> 7 | 8 -> 8 |
| G4 | Essential | 2 -> 0 | 0 -> 0 | 0 -> 0 | 5 -> 5 | 8 -> 8 |
| G5 | Standard | 12 -> 0 | 5 -> 2 | 1 -> 1 | 2 -> 0 | 14 -> 4 |
| G5 | Priority | 9 -> 0 | 3 -> 2 | 1 -> 1 | 1 -> 1 | 15 -> 4 |
| G5 | Essential | 8 -> 0 | 2 -> 0 | 1 -> 0 | 1 -> 1 | 12 -> 3 |
| **All** | | **136 -> 0** | **48 -> 35** | **24 -> 16** | **47 -> 82** | **170 -> 69** |

Lesson counts per pacing are unchanged (`pacing_counts.py`); every lesson stays in its block (each week is cut at its domain assessment first).

How to read two columns after the fix:
- "Easier review after a harder lesson, same week" (48 -> 35): reviews now come last in their week on purpose, labeled Review, so a review of an easier lesson can follow that week's new lessons. What remains is that intended order. No review copy sits inside a unit's run any more (first column: 0).
- "Other-strand lessons inside a unit run" (47 -> 82): before, the lesson list pulled these review copies into a unit's run without a label. Now each keeps its own slot and shows the Review label, so more are counted. They are the review copies the pacing data places in those weeks (for example the Multiplication and Division reviews in the Grade 3 place value weeks).

Screenshots: `g3-w12-w15-before.png`, `g3-w12-w15-after.png` (Grade 3, Standard). In W13, Round to the nearest 10, Round to the nearest 100, then Round to the nearest 10, 100 or 1,000, with the reviews last.
