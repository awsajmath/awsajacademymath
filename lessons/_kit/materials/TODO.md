# Printable materials: items 16 and up

Built (top 15, Ana's order): two-color counters, linking cubes, base 10 (rods, units, flats), ten frames, number line strips, number tracks, hundred / 120 chart, place value mats, part-whole mat, digit and sign cards, Qatar coins and notes, paper clock, fraction strips, 25 cm ruler strips, square tiles and grid paper. Code: `lessons/_kit/materials/printables.js`.

Items 16 and up (built 11 Dec, same file; ids are the materials-list ids, so `mapId` finds them). Order kept from the list (Ana's list first, then by how many lessons use it):

| # | Item | Today | Printable stand-in to make | Lessons |
|---|---|---|---|---|
| 1 | Place value counters (1s, 10s, 100s, 1000s, decimals) | print, no page yet | place value counter cards in rows | 247 |
| 2 | Fraction circles | print, no page yet | fraction circles printed in square cells | 5 |
| 3 | 2D shapes (pattern blocks, shape cut-outs) | print, no page yet | shape cards cut on straight lines | 58 |
| 4 | 3D shapes (solids) | real object | nets printed on card | 40 |
| 5 | Geoboard and bands | real object | dot paper | 27 |
| 6 | Right-angle checker or protractor | print, no page yet | paper right-angle checker (folded square) | 48 |
| 7 | Thermometer | print, no page yet | paper thermometer with a sliding strip | 8 |
| 8 | Calendar | print, no page yet | make one | 9 |
| 9 | Word or picture cards | print, no page yet | make one | 61 |
| 10 | Dice | real object | printed spinner with a pencil and paper clip | 28 |
| 11 | Paper strips, squares or circles to fold and cut | print, no page yet | make one | 342 |
| 12 | Paper plates, cups or hoops (for equal groups) | real object | group mats (squares on a sheet) | 333 |
| 13 | Multiplication chart | print, no page yet | make one | 163 |
| 14 | Small toys or objects to count and sort | real object | card counters | 132 |
| 15 | Jugs, cups and containers with water or rice | real object | picture card of the jug scale | 111 |
| 16 | String or ribbon | real object | none needed | 82 |
| 17 | Balance scale | real object | picture card of the scale (no real weighing) | 68 |
| 18 | Stickers or sticky notes | real object | none needed | 65 |
| 19 | Weights or mass objects (1 kg, 100 g ...) | real object | none needed | 43 |
| 20 | Mini whiteboard and pen | real object | laminated blank card | 36 |
| 21 | Bead string or rekenrek | real object | bead strip card with a paper clip marker | 34 |
| 22 | Small objects to measure with (paper clips, blocks, hand spans) | real object | paper clip strip cards | 21 |
| 23 | Bags or boxes to sort into | real object | sorting mat (2 or 3 squares on a sheet) | 17 |
| 24 | Dot cards or dominoes | print, no page yet | make one | 13 |
| 25 | Sand timer or stopwatch | real object | none needed | 12 |
| 26 | Mirror | real object | fold the paper on the line | 9 |

Notes:
- `paper_to_fold` (342 lessons): plain strips, squares and circles to fold; one page with all three.
- PR 39 `manip.js` already draws quick pages for multiplication grid, dot paper, hundredths grid, equal groups and bar model: reuse their layout, redraw with the cut-line rules.
- Real-only items with no stand-in stay on the list only.

## Status (11 Dec)
- Built: every row with a stand-in (22 items, 26 page sets with variants). Variants: place value counters `whole` / `decimal`; angle tools `checker` / `protractor`; word cards `days-months` / `shapes` / `blank`; bead strips `20` / `100`; sorting mat `2` / `3`. `variantFor` picks one from the lesson's grade, title and example.
- List only, no page: string or ribbon, stickers or sticky notes, weights, sand timer or stopwatch.
- 3D nets: edges used by one face are cut lines (gray dashes), edges shared by two faces are fold lines (blue). Cylinder and cone ends are taped on.
