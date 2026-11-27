"""Tool catalogue: every digital tool the lesson player can open today (EXISTING) and the tools we still want to build
(PLANNED), with what each shows, what it is best for, its setup keys and an example setup.

Used by:
  - lessons._gd(best=[...]): every key in a problem's `best` list must be in this catalogue (unknown key = error).
  - lessons/_kit/best_tools_report.py: how often each tool (above all each planned tool) is chosen as a best tool.
  - lessons/_kit/publish_main.py: WARNING (not a failure) for problems with fewer than 2 best tools.
  - lessons/_kit/handoff/team/TOOLS_CATALOG.md: the human-readable copy, written by `python3 tools_catalog.py`.

Run `cd lessons/_kit && python3 tools_catalog.py` after changing this file or after adding a tool to the player: it
checks that every key registered in lessons/player/*.js is in EXISTING (and the other way round) and rewrites
TOOLS_CATALOG.md. When a planned tool is built: register its key in the player, move its entry from PLANNED to EXISTING
(keep the key, so every `best` that already names it starts working with no def change), and re-run this file.

Setup keys follow lessons/README.md "Tool setup keys" and lessons/_kit/TOOLS_SPEC.md (the full contract). Any number may
be "?" (a tap-to-show box; the value comes from answers[i], then answer). `label` on any tool replaces the button text.
"""
import os, re, json

KIT = os.path.dirname(os.path.abspath(__file__))
PLAYER = os.path.join(KIT, '..', 'player')
MD = os.path.join(KIT, 'handoff', 'team', 'TOOLS_CATALOG.md')

EXISTING, PLANNED = {}, {}


def T(key, name, file, shows, concepts, ccss, grades, setup, example, variant_of=None):
    """One built tool. concepts: what it teaches best; ccss: domains / standards; grades: e.g. "K-2"."""
    EXISTING[key] = dict(key=key, name=name, status='built', file=file, shows=shows, concepts=concepts, ccss=ccss,
                         grades=grades, setup=setup, example=dict({'k': key}, **example), variant_of=variant_of)


def P(key, name, priority, est, grades, ccss, purpose, spec, setup, example, bridges, near=''):
    """One planned tool. priority: build order (1 = first). est: estimated problems (of ~20,600 in 935 lessons) where it
    would be a top-3 best tool. purpose: one line (shown on the player's "coming soon" chip). near: built tools that
    stand in for it today."""
    PLANNED[key] = dict(key=key, name=name, status='planned', priority=priority, est_problems=est, grades=grades,
                        ccss=ccss, purpose=purpose, spec=spec, setup=setup, example=dict({'k': key}, **example),
                        bridges=bridges, near=near)


PJ, T1, T2, T3D, TC = 'player.js', 'tools.js', 'tools2.js', 'tools3d.js', 'toolscol.js'

# ======================================================================= EXISTING (built, registered in the player)
# --- counting and early number
T('counters', 'Two-color counters', PJ, 'n counters in rows; tap one to flip red/yellow.',
  'counting, one-to-one, number bonds (two colors), arrays, sharing', 'K.CC, K.OA, 1.OA, 2.OA', 'PK-3',
  'n, color ("red"|"yellow"), rows (counters in each row)', {'n': 7, 'color': 'red', 'rows': 5})
T('objects', 'Picture counters', T2, 'Pictures (apples, cars, teddies...) to add, drag, sort into hoops; "How many?" tap-to-show.',
  'counting real things, sorting, comparing sets, story problems with objects', 'K.CC, K.MD.B.3, K.OA', 'PK-1',
  'kind, n, color, or items [{kind, n, color, size}]', {'items': [{'kind': 'apple', 'n': 3, 'color': 'red'}, {'kind': 'apple', 'n': 2, 'color': 'green'}]})
T('fingers', 'Fingers', T2, 'Two hands; n fingers up, read as "5 and 2" over 5; flash.',
  'subitizing, 5 and 10 structure, counting on, bonds to 10', 'K.CC, K.OA.A.3-5', 'PK-1',
  'n (0 to 10), hide (number as "?"), flash (seconds)', {'n': 7})
T('dice', 'Dice', T2, 'One or two dice (dots or numerals, 6/9/10/12 sides); roll, total tap-to-show.',
  'subitizing, adding two small numbers, doubles, games', 'K.CC.B.5, K.OA, 1.OA.C.6', 'PK-2',
  'n (dice), values [a, b], value, sides, doubles, numerals', {'n': 2, 'values': [3, 4]})
T('dotcards', 'Dot cards', T2, 'A dot card 0 to 10 (dice, domino, ten frame, line, scatter), two colors, flash.',
  'subitizing, part-whole seen at once (3 and 2), conceptual subitizing', 'K.CC.B.4-5, K.OA.A.3', 'PK-1',
  'n, layout ("dice"|"domino"|"frame"|"line"|"scatter"), parts [a, b], flash', {'n': 5, 'layout': 'dice', 'parts': [3, 2]})
T('dots', 'Dot paper / dot cards', T2, 'With n: dot cards (as dotcards); with no n: dot paper background on/off.',
  'PK dot cards; dot paper for drawing shapes', 'K.CC, 2.G', 'PK-5', 'n, layout (as dotcards); none for dot paper', {'n': 4},
  variant_of='dotcards')
T('tenframe', 'Ten frame', PJ, 'Ten frame (five frame, double, or one frame per 10) filled with counters; tap to add.',
  'numbers to 20 as 10 and some more, bonds to 10, make 10, teen numbers', 'K.CC, K.NBT.A.1, K.OA.A.4, 1.OA.C.6', 'PK-2',
  'count (or n), count2 (second color), frames (2, or 3+), five (true: five frame)', {'count': 8, 'count2': 5})
T('rekenrek', 'Rekenrek (bead string)', T1, '20 or 100 beads in fives (red/white); tap to slide.',
  'groups of 5 and 10, doubles and near doubles, counting on, making 10', 'K.OA, 1.OA.C.6, 2.OA.B.2', 'K-2',
  'beads (20|100), show (beads slid across)', {'beads': 20, 'show': 13})
T('numbertrack', 'Number track', T1, 'Boxes with one number each (forwards or back), blanks, a marker.',
  'counting forwards/back, 1 more/1 less, before/after (before the number line)', 'K.CC.A.2, 1.NBT.A.1', 'PK-1',
  'from, to (from > to counts back), hide [values], marker', {'from': 0, 'to': 10, 'hide': [7], 'marker': 4})
T('numcards', 'Number cards', T2, 'Cards from..to to drag into order and turn over.',
  'ordering, before/after/between, missing numbers', 'K.CC, 1.NBT, 2.NBT.A.4', 'PK-2',
  'from, to (up to 21 cards), order ("shuffle"), hide [values face down]', {'from': 11, 'to': 20, 'order': 'shuffle'})
T('hundred', '100 square / 120 chart', PJ, '1-100 (or 0-99, 1-120) chart; shade, hide numbers, multiples, a window of rows.',
  'counting patterns, 10 more/10 less, skip counting, multiples, missing numbers', 'K.CC.A.1, 1.NBT.A.1, 1.NBT.C.5, 2.NBT.A.2, 4.OA.B.4', 'K-4',
  'start (0|1), end (100|120), shade [n], hide [n], multiples (n), window [first, last]', {'end': 100, 'shade': [34, 44, 54], 'window': [31, 60]})
T('compare', 'Compare (<, >, =)', T2, 'Two numbers with cube towers; tap the box for <, > or =.',
  'comparing numbers with a picture of size, the symbols', 'K.CC.C.6-7, 1.NBT.B.3, 2.NBT.A.4', 'K-2',
  'a, b, towers (false hides the towers)', {'a': 14, 'b': 9})
# --- place value
T('bundles', 'Tens and ones bundles', T1, 'Bundles of 10 sticks and single sticks; tap a bundle to break it into 10.',
  'unitizing ten, tens and ones, exchange for subtraction', 'K.NBT.A.1, 1.NBT.B.2, 2.NBT.A.1', 'K-2',
  'tens, ones', {'tens': 3, 'ones': 6})
T('rod', 'Ten rods (base-10)', PJ, 'n base-10 ten rods side by side (no cfg: one loose rod to drag).',
  'tens as one unit; with cubes, tens and ones', '1.NBT.B.2, 2.NBT.A.1', 'K-3', 'n (rods)', {'n': 4})
T('cube', 'Unit cubes / cube towers', PJ, 'Cube towers side by side, or one tower of n (no cfg: one loose cube).',
  'counting, comparing heights, ones with rods, measuring with cubes', 'K.CC, K.MD, 1.NBT', 'PK-2',
  'towers [a, b] or n / count', {'towers': [6, 4]})
T('cubes', 'Cube towers', PJ, 'Same as cube (towers default [5, 3]).', 'as cube', 'K.CC, K.MD', 'PK-2',
  'towers [a, b] or n', {'towers': [5, 3]}, variant_of='cube')
T('flat', 'Hundred flat (base-10)', PJ, 'One hundred flat to drag (no setup).', 'hundreds as one unit', '2.NBT.A.1', '2-3', '(none)', {})
T('pv100', 'Place value counter 100', PJ, 'One 100 counter to drag (no setup).', 'place value counters', '2.NBT, 3.NBT', '2-4', '(none)', {})
T('pv10', 'Place value counter 10', PJ, 'One 10 counter to drag (no setup).', 'place value counters', '1.NBT, 2.NBT', '1-4', '(none)', {})
T('pv1', 'Place value counter 1', PJ, 'One 1 counter to drag (no setup).', 'place value counters', '1.NBT, 2.NBT', '1-4', '(none)', {})
T('pvchart', 'Place value chart (with counters / disks)', T1,
  'Columns millions to thousandths with place value counters for the number, written number tap-to-show; exchange 10 for 1 and break 1 into 10.',
  'reading/writing/partitioning numbers to millions and thousandths, exchange, comparing, x/÷ by 10', '1.NBT.B.2, 2.NBT.A.1, 4.NBT.A.1-2, 5.NBT.A.1-3', '1-5',
  'digits (or n / value: "3,748,215", "3045.27"), cols ["M","HTh","TTh","Th","H","T","O","t","h","th"], show ("number"|"hidden")',
  {'digits': '3,045.27'})
T('partwhole', 'Part-whole model (number bond)', T1, 'Whole circle and 2-4 part circles ("?" to tap); optional fact family.',
  'number bonds, addition and subtraction as one structure, partitioning', 'K.OA.A.3, 1.OA.B.4, 1.OA.C.6, 2.NBT.B.5', 'K-3',
  'whole, parts [2 to 4], answer / answers, facts (true: the fact family)', {'whole': 10, 'parts': [7, '?'], 'answer': 3})
T('factfamily', 'Fact family', T1, 'The part-whole model with its 4 (or 8) facts, each "?" to tap.',
  'inverse relationship of + and −, × and ÷', '1.OA.B.4, 3.OA.B.6', '1-3', 'whole, parts [a, b], facts (8: eight facts)',
  {'whole': 12, 'parts': [8, 4]}, variant_of='partwhole')
# --- addition and subtraction
T('numberline', 'Number line (open, fractions, decimals, jumps)', PJ,
  'A number line from..to with ticks, labels, marks ("?" boxes), jumps shown one by one (Show all); open number line; fraction or decimal ticks.',
  'counting on/back, adding/subtracting in jumps, rounding, fractions and decimals as numbers, elapsed time', 'K.CC, 1.OA, 2.MD.B.6, 2.NBT, 3.NBT.A.1, 3.NF.A.2, 4.NF, 5.NBT.A.4', 'K-5',
  'from, to, step ("1/4" for fraction ticks), den, decimals (places), labels ("all"|"ends"|"none"|[values]), marks ([6, {at, show:"?", answer}]), jumps ([[from, to, "+10"]]), open (true)',
  {'from': 0, 'to': 1, 'den': 4, 'labels': 'ends', 'marks': [{'at': '3/4', 'show': '?'}]})
T('barmodel', 'Bar model (tape diagram)', T1, 'Part-whole, compare, equal-groups, share and group bars with labels and a "?".',
  'word problems: the structure of +, −, ×, ÷; compare (how many more); fractions of amounts', '1.OA.A.1, 2.OA.A.1, 3.OA.A.3, 3.OA.D.8, 4.OA.A.2-3, 5.NF.B.6', '1-5',
  'mode ("partwhole": whole, parts; "compare": bars [{label, value}], diff; "equal"/"share"/"group": total, groups, each), unit, labels, answer',
  {'mode': 'compare', 'bars': [{'label': 'Amir', 'value': 45}, {'label': 'Noor', 'value': 28}], 'diff': '?', 'answer': 17})
T('bar', 'Bar model (from parts)', T1, 'A part-whole bar model whose whole is the parts\' total.', 'as barmodel (part-whole)', '1.OA, 2.OA', '1-5',
  'parts [a, b], whole', {'parts': [41, 19]}, variant_of='barmodel')
T('column', 'Column method (+, −, ×, ÷)', TC,
  'The problem lined up in a place value grid, worked step by step (regrouping, exchange, DMSB long division) or filled in by the class.',
  'written methods with place value meaning: exchange, partial products, long and short division, decimals', '2.NBT.B.7, 3.NBT.A.2, 4.NBT.B.4-6, 5.NBT.B.5-7', '2-5',
  'op ("+"|"-"|"x"|"÷"), a, b, mode ("steps"|"manual"), layout ("long"|"short" for ÷), carry ("below"|"above")',
  {'op': '-', 'a': 506, 'b': 248, 'mode': 'steps'})
T('balance', 'Balance (objects)', T2, 'A balance scale with objects on each pan; tips to the heavier side.',
  'heavier/lighter, equal mass, the idea of "the same as"', 'K.MD.A.2, 1.MD', 'PK-2', 'left [kinds], right [kinds]',
  {'left': ['apple', 'apple'], 'right': ['teddy']}, variant_of='scale')
# --- multiplication and division
T('multchart', 'Multiplication chart', PJ, '12 × 12 chart; highlight down a column (read down the columns), a row, or a product.',
  'times tables, patterns, multiples, related facts, division as missing factor', '3.OA.C.7, 3.OA.D.9, 4.OA.B.4', '2-5',
  'col, row, hit [row, col], upTo', {'col': 6, 'hit': [7, 6]})
T('array', 'Array', T1, 'rows × cols dots, a split line in two colors, "rows × cols = total" tap-to-show.',
  'multiplication as rows of equal size, commutative, distributive (split), area link', '2.OA.C.4, 3.OA.A.1, 3.OA.B.5, 3.MD.C.7', '2-4',
  'rows, cols, split (column), showTotal, total', {'rows': 4, 'cols': 7, 'split': 5})
T('equalgroups', 'Equal groups', T1, 'Plates/bags with the same number in each, a remainder, total "?".',
  'multiplication as equal groups, division by sharing/grouping, remainders', '2.OA.C.3-4, 3.OA.A.1-2, 4.NBT.B.6', '1-4',
  'groups, each, total (any "?"), remainder, item, answer', {'groups': 4, 'each': 5, 'total': '?', 'answer': 20, 'item': 'cookies'})
T('factorpairs', 'Factor pairs', T2, 'Every factor pair of n as a "?" to tap, with its array.',
  'factors, factor pairs, prime and composite', '4.OA.B.4', '4-5', 'n', {'n': 24})
T('sorter', 'Sorter', T2, 'Cards to tap into labeled boxes (by ones digit, even/odd, any groups).',
  'sorting and classifying numbers or shapes by a rule', '2.OA.C.3, 4.OA.B.4, K.MD.B.3', 'K-5',
  'items, groups, sort ("ones"|"even"), answers', {'items': [12, 15, 20, 7], 'groups': ['even', 'odd'], 'sort': 'even'})
# --- fractions and decimals
T('fractionbar', 'Fraction bars', T1, 'Bars cut into den equal parts; shade; unit fraction labels; "1 whole" ring.',
  'unit fractions, non-unit fractions, fractions greater than 1, equivalent fractions (stacked bars)', '1.G.A.3, 3.NF.A.1, 3.NF.A.3, 4.NF.A.1, 4.NF.B.3', '1-5',
  'den, shaded ("?": empty, answer shades), bars, labelParts', {'den': 4, 'shaded': 3, 'labelParts': True})
T('fractioncircles', 'Fraction circles', T1, 'Circles cut into den parts, shaded parts filled.',
  'fractions of a whole circle, mixed numbers', '3.NF.A.1, 4.NF', '2-5', 'den, shaded', {'den': 8, 'shaded': 5}, variant_of='mixedfrac')
T('mixedfrac', 'Mixed numbers', T1, 'Squares or circles showing an improper fraction and the mixed number together.',
  'improper fractions and mixed numbers as the same amount', '3.NF.A.3c, 4.NF.B.3, 5.NF', '3-5',
  'whole, num, den, shape ("square"|"circle"), show ("both"|"mixed"|"improper")', {'num': 11, 'den': 4})
T('fractionlines', 'Compare fraction lines', T1, '2 to 5 aligned number lines (halves, quarters, eighths ...); equal points ringed.',
  'equivalent fractions on number lines, comparing fractions', '3.NF.A.3, 4.NF.A.1-2', '3-5',
  'dens [2, 4, 8], to (1-3), marks ["3/4", {at, show:"?"}], labels (false)', {'dens': [2, 4, 8], 'marks': ['1/2']})
T('decimalgrid', 'Decimal grid', T2, '10 × 10 (or 1 × 10) grid shaded in two colors; reads 55/100 = 0.55.',
  'tenths and hundredths, decimal and fraction equivalence, adding decimals', '4.NF.C.5-7, 5.NBT.A.3', '3-5',
  'grid (100|10), shaded, shaded2, show ("hidden")', {'grid': 100, 'shaded': 30, 'shaded2': 25})
T('patternblocks', 'Pattern blocks', T2, 'Hexagon, trapezoid, rhombus, triangle, square pieces; fill an outline; snap.',
  'composing shapes, fractions of a hexagon, symmetry, angles', 'K.G.B.6, 1.G.A.2, 2.G, 3.NF', 'PK-3',
  'set ("blocks"|"tangram"), pieces [...], outline ("hexagon"|...), big', {'outline': 'hexagon', 'pieces': ['trapezoid', 'triangle']})
T('tangram', 'Tangram', T2, 'The 7 tangram pieces to turn, flip and fit.', 'composing and decomposing shapes', '1.G.A.2, K.G.B.6', 'K-3',
  'outline, pieces', {}, variant_of='patternblocks')
# --- measurement, time, money
T('ruler', 'Ruler', T2, 'An inch or cm ruler with an object; drag; starts need not be at 0.',
  'measuring length, starting at 0, length as distance between marks', '2.MD.A.1-4, 3.MD.B.4', '1-4',
  'unit ("in"|"cm"), length, start, end, marks (1|2|4|8), mm, object', {'unit': 'cm', 'start': 2, 'end': 9, 'object': 'pencil'})
T('unitmeasure', 'Measure with units', T2, 'Ribbons or cube towers to line up and measure with cubes or clips.',
  'comparing lengths/heights, measuring with non-standard units, no gaps no overlaps', 'K.MD.A.2, 1.MD.A.1-2', 'PK-1',
  'mode ("length"|"height"), items [{name, len, color}], unit ("cubes"|"clips"), units, aligned', {'items': [{'name': 'red', 'len': 8, 'color': 'red'}, {'name': 'blue', 'len': 5, 'color': 'blue'}], 'unit': 'cubes'})
T('scale', 'Weighing scale', T2, 'Balance (objects) or dial scale (value, max, step, unit).',
  'mass: comparing, reading scales with intervals', 'K.MD.A.2, 2.MD, 3.MD.A.2, 4.MD.A.1-2', 'PK-5',
  'mode ("balance": left, right | "dial": value, max, step, minor, unit)', {'mode': 'dial', 'value': 750, 'max': 1000, 'step': 100, 'unit': 'g'})
T('jug', 'Measuring jug', T2, 'A measuring jug with a scale, or 2-3 plain containers to compare.',
  'capacity: comparing, reading scales, ml and l', 'K.MD.A.2, 3.MD.A.2, 4.MD.A.1-2', 'PK-5',
  'value, max, step, minor, unit; or scale false with jugs [0.9, 0.4]', {'value': 400, 'max': 1000, 'step': 100, 'unit': 'ml'})
T('convert', 'Convert units', T2, 'Two-column conversion table ("1 gallon = 4 quarts"), answers tap-to-show.',
  'unit conversion as multiplication, measurement tables', '4.MD.A.1-2, 5.MD.A.1', '4-5',
  'pair ("m-cm", "kg-g", "l-ml", "ft-in", "h-min" ...) or from, to, factor; rows [1, 2, 3]', {'pair': 'm-cm', 'rows': [1, 2, 3, 4]})
T('clock', 'Clock', T1, 'Analog clock with draggable hands; digital tap-to-show; start and end time with the time between.',
  'telling time to hour/half/5 min/1 min, elapsed time', '1.MD.B.3, 2.MD.C.7, 3.MD.A.1', '1-3',
  'time ("3:45"), to (end time), digital, hands', {'time': '9:20', 'to': '9:45'})
T('calendar', 'Calendar', T2, 'A month (or the year); tap 2 dates to count the days between.',
  'days, weeks, months; durations in days', '1.MD, 3.MD.A.1', 'K-3', 'month, start, days, year, highlight, from, to, mode ("year")',
  {'month': 'March', 'from': 3, 'to': 20})
T('timer', 'Timer', PJ, 'Countdown timer 1/2/3/5 minutes (classroom management).', 'timed tasks (not a model)', '-', 'PK-5', '(none)', {})
T('coins', 'Money (QR notes, dh coins)', T1, 'Generic Qatari coins (dh) and notes (QR) to drag; price and total.',
  'counting money, making amounts, change', '1.MD (readiness), 2.MD.C.8, 4.MD.A.2', 'K-4',
  'coins [50, 25, 10, 5, 1], bills / notes [1, 5, 10, ...], price ("45 dh", "QR 4.50"), total, grade', {'coins': [25, 25, 10, 5], 'price': '65 dh'})
T('money', 'Money', T1, 'Same as coins.', 'as coins', '2.MD.C.8', 'K-4', 'as coins', {'bills': [5, 1], 'coins': [50]}, variant_of='coins')
T('volume', 'Volume explorer', T3D, 'A cuboid of unit cubes in 3D, built layer by layer; l × w × h.',
  'volume as packing unit cubes, layers, l × w × h', '5.MD.C.3-5', '4-5', 'l, w, h (any "?"), volume, layers, built, unit',
  {'l': 4, 'w': 3, 'h': 2, 'layers': True})
T('areatiles', 'Area tiles', PJ, 'A grid of square tiles to shade (cols × rows).', 'area by counting unit squares, rectangles, area as rows',
  '3.MD.C.5-7', '2-4', 'cols, rows', {'cols': 6, 'rows': 4})
# --- geometry, position
T('shapes2d', '2D shapes', T3D, 'Named 2D shapes; tap sides/vertices to count; symmetry lines and angles; turn.',
  'naming and describing 2D shapes, sides and vertices, symmetry, right angles', 'K.G, 1.G.A.1, 2.G.A.1, 3.G.A.1, 4.G.A.1-3', 'PK-5',
  'shape or shapes (names or {name, regular, rotate}), show ["sides","vertices","symmetry","angles"], hideNames', {'shapes': ['triangle', 'square', 'hexagon'], 'show': ['sides']})
T('shapes3d', '3D shapes', T3D, '3D shapes to turn; tap faces, edges, vertices; flat faces as 2D shapes; nets.',
  'naming and describing 3D shapes, faces/edges/vertices, nets', 'K.G, 1.G.A.1, 2.G.A.1', 'PK-5',
  'shape or shapes, show ["faces","edges","vertices","faces2d","net"], hideNames', {'shape': 'cube', 'show': ['faces']})
T('angle', 'Angle maker', T2, 'Two rays to turn (5° steps); split angle a + b; acute/right/obtuse tap-to-show.',
  'angles as turns, comparing angles, additive angles', '4.MD.C.5-7, 4.G.A.1', '3-5', 'deg, split, parts [a, b], hideDeg, protractor',
  {'deg': 60, 'split': 25})
T('protractor', 'Protractor', T2, 'The angle maker with a protractor (1° steps).', 'measuring and drawing angles', '4.MD.C.6', '4-5',
  'deg, hideDeg', {'deg': 135}, variant_of='angle')
T('grid', 'Grid paper', PJ, 'Grid paper cols × rows to shade (no size: whole-slide grid paper on/off).',
  'area, arrays, drawing shapes, column working', '3.MD.C, 4.MD.A.3', '1-5', 'cols, rows, split, label', {'cols': 10, 'rows': 6})
T('position', 'Position', T2, 'A teddy (ball, car ...) to drag around a table: on, under, next to, behind ...',
  'position words', 'K.G.A.1', 'PK-K', 'obj, color, hide', {'obj': 'teddy'})
T('turns', 'Turns and directions', T2, 'An arrow or picture turning quarter/half/three-quarter/full, clockwise or counterclockwise.',
  'turns, clockwise, quarter turns, angles as turns', 'K.G.A.1 (readiness), 4.MD.C.5', 'K-4',
  'start, turn, dir, end, hide, char, around', {'start': 'up', 'turn': 'quarter', 'dir': 'clockwise'})
T('gridmap', 'Grid map moves', T2, 'A character on a grid moved by forwards/turns or up/down/left/right; routes; obstacles.',
  'position and direction, describing movement, coordinates (readiness)', 'K.G.A.1, 5.G.A.1', 'K-5',
  'size or cols, rows; start; face; goal; obstacles; items; route; showRoute; mode ("turns"|"arrows"); coords', {'size': 5, 'start': [0, 0], 'goal': [3, 2], 'mode': 'arrows'})
T('coordgrid', 'Coordinate grid', T2, 'A first-quadrant grid with axes; points with letters; plot mode.',
  'coordinates, plotting points, translation', '5.G.A.1-2', '4-5', 'xmax, ymax, points [[x, y, "A"]], plot', {'xmax': 10, 'ymax': 10, 'points': [[3, 7, 'A']], 'plot': True},
  variant_of='gridmap')
# --- data
T('tally', 'Tally chart', T2, 'Kind / Tally / Total rows; gates of 5; count in 5s.', 'collecting and counting data', '1.MD.C.4, 2.MD.D.10', 'K-3',
  'cats, counts (or n), hide, table', {'cats': ['red', 'blue', 'green'], 'counts': [7, 4, 9]})
T('pictogram', 'Picture graph', T2, 'Rows of pictures with a key (each = n); part pictures cut.', 'picture graphs, keys, comparing', '2.MD.D.10, 3.MD.B.3', '1-3',
  'cats, vals, key, unit, icon, hideKey', {'cats': ['Mon', 'Tue'], 'vals': [6, 4], 'key': 2}, variant_of='barchart')
T('picturegraph', 'Picture graph', T2, 'Same as pictogram.', 'as pictogram', '2.MD.D.10', '1-3', 'as pictogram', {'cats': ['A', 'B'], 'vals': [3, 5]}, variant_of='barchart')
T('barchart', 'Bar graph', T2, 'Bars on a scale (step 1, 2, 5, 10 ...), double bars, "?" bars; tap 2 bars to compare.',
  'reading and drawing bar graphs, scales, how many more', '2.MD.D.10, 3.MD.B.3', '1-5',
  'cats, vals, vals2 + series, step, max, title, axis, xlabel, showValues', {'cats': ['PE', 'Art', 'Math'], 'vals': [8, 6, 10], 'step': 2})
T('bargraph', 'Bar graph', T2, 'Same as barchart.', 'as barchart', '2.MD.D.10', '1-5', 'as barchart', {'cats': ['A', 'B'], 'vals': [4, 7]}, variant_of='barchart')
T('lineplot', 'Line plot', T2, 'A number line (wholes, halves ... eighths) with X marks stacked.',
  'line plots with fractional measurements', '2.MD.D.9, 3.MD.B.4, 4.MD.B.4, 5.MD.B.2', '2-5', 'from, to, den, data, title',
  {'from': 0, 'to': 2, 'den': 4, 'data': ['1/4', '1/2', '1/2', '1 1/4']})
T('datatable', 'Table', T2, 'A table with "?" cells, totals, two-way tables; tap 2 cells to compare.',
  'reading tables, two-way tables, finding missing values', '3.MD.B.3, 4.OA.C.5, 5.OA.B.3', '1-5',
  'cols, rows, data, corner, totals, hideTotals, highlight, title', {'cols': ['Boys', 'Girls'], 'rows': ['G4', 'G5'], 'data': [[12, 14], [11, '?']], 'answers': [15]})
# --- algebra and patterns
T('patternmaker', 'Pattern maker', T2, 'A repeating pattern (AB, AAB, ABC ...) with "?" next items or a mistake.',
  'repeating patterns, the unit of repeat', 'K.MD.B.3 (readiness), 4.OA.C.5', 'PK-2',
  'pattern, repeats, blanks, items ("shapes"|"colors"|"objects"), mistake', {'pattern': 'ABB', 'blanks': 2})
T('ruletable', 'Rule table', T2, 'IN → rule → OUT machine with an In/Out table, outputs tap-to-show.',
  'number patterns, rules, input/output, two numerical patterns', '3.OA.D.9, 4.OA.C.5, 5.OA.B.3', '2-5',
  'rule ("× 2 + 1"), inputs, outputs, hideRule', {'rule': '× 4', 'inputs': [1, 2, 3, 4]})
T('functionmachine', 'Function machine', T2, 'Input → rules → output; any "?" to find.', 'inverse operations, missing input/rule', '3.OA.A.4, 4.OA.C.5', '2-5',
  'input, rules (["× 6"] or ["+ 2", "× 3"]), output, answer / answers', {'input': 7, 'rules': ['× 6'], 'output': '?', 'answer': 42})


# ======================================================================= PLANNED (not built yet; ranked by build priority)
# est = estimated problems where it would be a top-3 best tool (title-keyword count of the 935 lessons × the share of their
# problems it fits; a rough guide until best_tools_report.py gives real counts).
P('areamodel', 'Area model (grid method)', 1, 1100, '3-5', '3.OA.B.5, 3.MD.C.7c-d, 4.NBT.B.5-6, 5.NBT.B.6, 5.NF.B.4b',
  'Split a rectangle by place value to multiply (partial products), divide (missing side) or multiply fractions.',
  'The teacher opens a rectangle labeled with the two factors (e.g. 23 × 14). Each factor is split by place value '
  '(20 + 3 and 10 + 4) into a 2 × 2 grid; the rectangle starts as an array of unit squares (small numbers) or as a '
  'proportional sketch (big numbers), so students see that the area IS the product. Tap a part to show its partial '
  'product (200, 30, 80, 12), then "Add the parts" totals them, side by side with the column method. Division mode: one '
  'side and the area are given and the missing side is built up in chunks (partial quotients). Fraction mode: a 1 × 1 '
  'square split into thirds one way and quarters the other, the overlap shaded (2/3 × 3/4). Students can drag the split '
  'lines (distributive property: 7 × 6 = 5 × 6 + 2 × 6).',
  'a, b (factors, any "?"), split ("place" (default) | [[20, 3], [10, 4]]), mode ("multiply"|"divide"|"fraction"), '
  'area (divide mode), units (true: unit squares), showParts, answer',
  {'a': 23, 'b': 14, 'split': 'place'},
  'Concrete array of unit squares → area sketch with partial products → the column method: the same four numbers in all three.',
  near='array (split), grid, areatiles, column')
P('fractionstrips', 'Fraction wall / strips', 2, 1100, '1-5', '1.G.A.3, 2.G.A.3, 3.NF.A.1, 3.NF.A.3, 4.NF.A.1-2, 4.NF.B.3, 5.NF.A.1',
  'A fraction wall: 1 whole over halves, thirds ... twelfths, to compare and find equal fractions.',
  'A stack of strips, each one whole long, cut into 1, 2, 3, 4, 5, 6, 8, 10, 12 equal parts (choose which rows). '
  'Students tap parts to shade, drag a vertical ruler line across the wall to find equal fractions (1/2 = 2/4 = 3/6 = '
  '4/8), and drag single pieces off the wall to build sums (3/8 + 2/8) or compare (is 2/3 bigger than 3/5?). The whole '
  'row is ringed "1 whole". Pre-loaded rows, shading and a compare line make the problem show at once.',
  'dens [1, 2, 4, 8], shade {"4": 3} (parts shaded per row), line (an "at" fraction for the ruler line), pieces, labels',
  {'dens': [1, 2, 3, 4, 6, 8], 'shade': {'4': 3, '8': 6}, 'line': '3/4'},
  'Paper strips folded in class → the same strips on screen → equal fractions written as numbers.',
  near='fractionbar, fractionlines')
P('base10', 'Base-ten blocks mat (regroup)', 3, 1200, 'K-4', 'K.NBT.A.1, 1.NBT.B.2-C.4, 2.NBT.A.1, 2.NBT.B.5-9, 3.NBT.A.2, 4.NBT.B.4',
  'Flats, rods and cubes on a place value mat; regroup 10 cubes into a rod (or break a rod) as you add or subtract.',
  'A hundreds / tens / ones mat with the problem\'s numbers built in base-ten blocks (e.g. 46 + 27 as two rows). '
  'Students drag blocks together; when a column has 10 or more, an "Exchange" button (or dragging 10 cubes onto a rod) '
  'animates them snapping into one rod and moving it to the tens column; for subtraction, tapping a rod breaks it into 10 '
  'cubes. The written column method runs beside it step by step, so each exchange matches the small 1 written in the '
  'column. Decimal mode: a flat is 1 whole (rods tenths, cubes hundredths).',
  'a, b, op ("+"|"-"|"show"), cols (["H","T","O"]), whole ("cube"|"flat": decimal mode), steps (true: step by step), answer',
  {'a': 46, 'b': 27, 'op': '+'},
  'Real blocks on a mat → the same blocks on screen with each exchange animated → the column method, digit by digit.',
  near='rod, cube, flat, bundles, pvchart, column')
P('barbuilder', 'Bar model builder (students draw it)', 4, 800, '1-5', '1.OA.A.1-2, 2.OA.A.1, 3.OA.D.8, 4.OA.A.3, 5.NF.B.6',
  'Read a word problem, then build its bar model: drag bars, split them, label parts and the "?".',
  'Starts blank or with the story sentence on top. Students drag out bars, stretch them to size (snap to a scale or free), '
  'split a bar into equal parts, write labels and numbers in each part, put the "?" where the unknown is, and add a brace '
  'for the whole or the difference. "Check" compares with the problem\'s model (from the setup) and "Show model" builds it '
  'step by step. Then the equation is written from the model (45 − 28 = ?). This is the bridge from words to the '
  'structure to the number sentence, the step barmodel (a finished picture) skips.',
  'story (the problem text), target (a barmodel setup to check against), parts, scale, allowSplit',
  {'story': 'Amir has 45 stickers. Noor has 28. How many more does Amir have?', 'target': {'mode': 'compare', 'bars': [{'label': 'Amir', 'value': 45}, {'label': 'Noor', 'value': 28}], 'diff': '?'}},
  'Act out the story with cubes → students draw the bar model themselves → write the equation from the bars.',
  near='barmodel, bar')
P('doublenumberline', 'Double number line', 5, 650, '2-5', '3.MD.A.1, 3.NF.A.3, 4.MD.A.1-2, 4.NF.B.4, 5.MD.A.1, 5.NF.B.3-5, 5.OA.B.3',
  'Two aligned number lines (e.g. wholes and quarters, m and cm, packs and items) to see a multiplicative relation.',
  'Two parallel lines with matching tick marks and dashed links between equal points, e.g. top 0, 1, 2 (meters) and '
  'bottom 0, 100, 200 (centimeters), or top 0, 1, 1 1/4, 2 and bottom 0/4, 4/4, 5/4, 8/4. Values can be "?" (tap to show). '
  'Students tap a tick to add a matching pair, and jumps can be drawn on both lines at once (× 3 on both). Used for '
  'improper fractions and mixed numbers, unit conversion, fraction of an amount, scaling and two related patterns.',
  'top {from, to, step, label}, bottom {from, to, step, label}, pairs [[1, 100], ["?", 350]], jumps, answers',
  {'top': {'from': 0, 'to': 3, 'step': 1, 'label': 'm'}, 'bottom': {'from': 0, 'to': 300, 'step': 100, 'label': 'cm'}, 'pairs': [[2.5, '?']], 'answers': [250]},
  'Measure a real 1 m stick in cm → two lined-up number lines → the rule "× 100" as a calculation.',
  near='numberline, fractionlines, convert')
P('arrowcards', 'Place value arrow cards', 6, 550, 'K-4', 'K.NBT.A.1, 1.NBT.B.2, 2.NBT.A.1, 2.NBT.A.3, 4.NBT.A.2',
  'Stack and pull apart arrow cards (300 + 40 + 7 = 347) to see the value of each digit.',
  'Cards for the number\'s parts (hundreds, tens, ones; up to millions and decimals) start stacked as one number (347). '
  'Tapping pulls them apart into 300, 40 and 7, showing each zero that hides under the digits; pushing back stacks them. '
  'Written as expanded form below (300 + 40 + 7) and in words. A zero digit (407) shows the empty tens card. Students can '
  'build a number by dragging cards into the stack.',
  'n (the number), split (true: start apart), words (true), cols',
  {'n': 347, 'split': True},
  'Base-ten blocks → arrow cards that pull apart → expanded form and the digit\'s value.',
  near='pvchart, partwhole')
P('zoomline', 'Zoom number line (decimals, rounding)', 7, 550, '3-5', '3.NBT.A.1, 4.NBT.A.3, 4.NF.C.6, 5.NBT.A.3-4',
  'A number line you zoom into: 3 to 4 opens into tenths, 3.4 to 3.5 into hundredths; rounding to the nearest.',
  'Shows a number line (e.g. 0 to 10); tapping an interval zooms it out into a new line split into 10 (3 to 4 becomes '
  '3.0, 3.1 ... 4.0), and again (3.4 to 3.5 in hundredths), with the zoom drawn as funnel lines so students see the small '
  'interval is the same piece. Rounding mode marks the number, the two multiples either side and the halfway point, then '
  'asks which is nearer. Pre-loaded with the problem\'s number and level.',
  'n (the number), from, to, levels (zoom levels to open), round ("10"|"100"|"1"|"0.1"), showHalf',
  {'n': 3.47, 'from': 3, 'to': 4, 'levels': 2},
  'Measuring with a ruler in cm and mm → zooming lines → decimal place value and rounding rules with meaning.',
  near='numberline (decimals), decimalgrid')
P('pvslide', 'Place value slider (× and ÷ by 10, 100, 1,000)', 8, 500, '3-5', '4.NBT.A.1, 5.NBT.A.1-2, 5.NBT.B.7',
  'Digits slide left or right across a place value chart when you multiply or divide by 10, 100 or 1,000.',
  'A place value chart with the problem\'s number in digit cards. Buttons × 10, × 100, ÷ 10, ÷ 1,000 animate every '
  'digit moving one, two or three places (the decimal point stays fixed), with placeholder zeros appearing in empty '
  'places. Readout: 3.7 × 100 = 370. This replaces the wrong rule "add a zero / move the decimal point" with the right '
  'picture: the digits move, the value of each digit gets 10 times bigger.',
  'n, op ("×"|"÷"), by (10|100|1000), cols, steps (true: one place at a time)',
  {'n': 3.7, 'op': '×', 'by': 100},
  'Exchange 10 counters for 1 in the next place → digits sliding → x/÷ by powers of 10 as a calculation.',
  near='pvchart')
P('geoboard', 'Geoboard', 9, 450, 'K-5', 'K.G.B.5, 1.G.A.1-2, 2.G.A.1, 3.G.A.1, 3.MD.C-D, 4.G.A.1-2',
  'Stretch bands on a peg grid to make shapes; count sides, vertices, area and perimeter.',
  'A 5 × 5 (up to 11 × 11) peg board. Students drag a band from peg to peg to make a shape; the tool counts sides and '
  'vertices, marks right angles and parallel sides, and shows area (squares inside) and perimeter (units around) on '
  'tap. Pre-load a shape to copy, to finish, or to change ("make it a rectangle with area 6").',
  'size, shapes [[[0, 0], [3, 0], [3, 2]]], show ["sides","area","perimeter","angles"], copy (true: shape shown beside, empty board)',
  {'size': 5, 'shapes': [[[0, 0], [3, 0], [3, 2], [0, 2]]], 'show': ['area', 'perimeter']},
  'Real geoboard and bands → the same on screen → the shape\'s properties named and counted.',
  near='shapes2d, grid, dots')
P('partition', 'Partition shapes (equal parts)', 10, 450, 'K-3', '1.G.A.3, 2.G.A.3, 3.G.A.2, 3.NF.A.1',
  'Cut a shape into equal parts (or see why parts are not equal) and name the parts.',
  'A rectangle, circle, square or other shape; students draw cut lines (snap to make equal parts) or choose "into 4". '
  'The tool checks the parts are equal (same area), shows one part as 1/4 and the whole as 4/4, and shows non-examples '
  '(unequal parts) side by side. Halves, thirds, quarters, and the same shape cut in different ways (all halves).',
  'shape ("rectangle"|"circle"|"square"|...), parts (2|3|4|...), ways (number of different cuts shown), unequal (true: a non-example), shade',
  {'shape': 'rectangle', 'parts': 4, 'ways': 2},
  'Fold paper shapes → cut lines on screen with an "equal?" check → fraction words and symbols.',
  near='fractionbar, shapes2d, patternblocks')
P('equationbalance', 'Number balance (equations)', 11, 400, 'K-5', 'K.OA.A.3, 1.OA.D.7-8, 2.OA.B.2, 3.OA.A.4, 4.OA.A.3, 5.OA.A.2',
  'A balance with numbers (or cubes) on each side: = means "the same as"; find the missing number.',
  'A pan balance with the left and right sides of an equation (8 + 4 = ? + 5). Each side can show cubes or number '
  'blocks; the beam tips while the sides are unequal and levels when they match. Students tap the "?" to try values '
  '(the beam moves) or drag cubes. True/false equations: "Is 6 + 2 = 2 + 6 true?". Inverse operations: take the same '
  'from both sides.',
  'left (["8", "+", "4"] or an expression "8 + 4"), right, unknown, show ("cubes"|"numbers"), answer',
  {'left': '8 + 4', 'right': '? + 5', 'answer': 7},
  'A real pan balance with cubes → the equation balance → the equals sign as "the same as", not "the answer is".',
  near='balance, scale, partwhole')
P('timeline', 'Time number line (elapsed time)', 12, 400, '1-4', '2.MD.C.7, 3.MD.A.1, 4.MD.A.2',
  'Hops along a time number line from a start time to an end time to find the time between.',
  'A horizontal line labeled in hours with 5-minute (or 15-minute) ticks, from the start time to the end time, beside an '
  'analog clock that moves as the hops are added. Jumps go to the next o\'clock first, then hours, then minutes '
  '(9:40 → 10:00 is 20 min, → 11:00 is 1 h, → 11:15 is 15 min: 1 h 35 min). Unknown start, end or duration as "?". '
  'a.m./p.m. and 24-hour labels optional.',
  'start ("9:40"), end ("11:15"), duration, ticks (5|15|30), jumps (list of times to hop through), clock (true)',
  {'start': '9:40', 'end': '11:15', 'ticks': 5},
  'Moving the hands on a real clock → hops on a time line → elapsed time as an addition of hours and minutes.',
  near='clock (to), numberline')
P('perimeter', 'Area and perimeter explorer (rectilinear shapes)', 13, 320, '2-5', '3.MD.C.5-7, 3.MD.D.8, 4.MD.A.3, 5.MD.C (readiness)',
  'Rectilinear shapes on squares: count area inside and perimeter around, split into rectangles, missing sides.',
  'A shape on a square grid (or a sketch with side lengths, not to scale). Tap the inside to count squares (area), tap '
  'the edges to walk round (perimeter, each side highlighted as it is added). "Split" draws a line to cut an L-shape into '
  'two rectangles (area = 4 × 3 + 2 × 5). Missing side lengths as "?" worked out from the opposite sides. Same area, '
  'different perimeter (drag to reshape).',
  'cells [[x, y], ...] or sides [6, 4, 2, ...], show ("area"|"perimeter"|"both"), split, unknown (side index), units',
  {'sides': [6, 4, 2, 2, 4, 2], 'show': 'both', 'unknown': 5},
  'Tiles on a table and string around them → the shape on squares → area and perimeter calculations.',
  near='areatiles, grid')
P('fractionofset', 'Fraction of an amount', 14, 320, '2-5', '2.G.A.3 (readiness), 3.NF.A.1, 4.NF.B.4, 5.NF.B.4a, 5.NF.B.6',
  'Share counters into equal groups to find a fraction of a number (3/4 of 12), with the bar model under it.',
  'A set of counters (12) with a bar model of the whole beneath. Pick a fraction: the counters share one by one into '
  'den equal groups (4 groups of 3), num groups are shaded (3 groups = 9), and the bar shows the same split with '
  'the numbers. Unknown whole mode: "1/4 is 3, what is the whole?". Bridges sharing objects to "÷ 4 then × 3".',
  'total, num, den, unknown ("part"|"whole"), item, answer',
  {'total': 12, 'num': 3, 'den': 4},
  'Share real counters onto plates → counters and bar model together → ÷ by the denominator, × by the numerator.',
  near='equalgroups, barmodel (share), counters')
P('thousandgrid', 'Thousandths grid (decimal 1,000)', 15, 260, '4-5', '4.NF.C.6-7, 5.NBT.A.1, 5.NBT.A.3-4',
  'A whole split into 1,000: tenths columns, hundredths squares, thousandths slivers, to read and compare decimals.',
  'A 10 × 10 grid where each hundredth square can open into 10 thousandths (zoom), or a 1,000-cube block (flat of '
  'slices). Shade 0.347 as 3 tenths, 4 hundredths, 7 thousandths; compare 0.3 and 0.25 by area. Readout as fraction '
  'and decimal (347/1,000 = 0.347).',
  'shaded (thousandths), shaded2, view ("grid"|"cube"), show ("hidden")',
  {'shaded': 347},
  'Base-ten blocks with a big cube as 1 → the grid → decimal digits to three places.',
  near='decimalgrid, pvchart')
P('countingstick', 'Counting stick', 16, 220, 'K-4', 'K.CC.A.1, 2.NBT.A.2, 3.OA.C.7, 4.OA.B.4',
  'A stick of 10 sections for counting in steps; hide, jump to the middle, and derive facts (5 × 7 from 10 × 7).',
  'A stick split into 10 equal parts, numbered 0 at one end and 10 × step at the other. Counting in the step reveals '
  'each mark; the teacher can hide marks, point to a mark ("what is here?") and use the middle (5 × step) and the end '
  '(10 × step) to work out nearby facts. Decimal or fraction steps too (0.1, 1/4).',
  'step, from (0), hide (true: start hidden), marks (which to show), ask (mark index as "?")',
  {'step': 7, 'hide': True, 'ask': [6]},
  'Counting in a step together → the counting stick → times-table facts linked by doubling and halving.',
  near='numberline, multchart, hundred')
P('ratiotable', 'Ratio table', 17, 250, '4-5', '4.OA.A.2, 4.MD.A.1, 5.OA.B.3, 5.MD.A.1',
  'A two-row table you grow by × and + (1 pack = 6, 2 packs = 12, 10 packs = 60), with the moves shown.',
  'Two rows of linked values; students add columns by doubling, × 10, or adding two columns, and arrows show the move '
  'on both rows. Unknown cells as "?". Pre-loaded with the problem\'s rate and target.',
  'rows ["packs", "cups"], pairs [[1, 6], [10, "?"]], moves (true: show the arrows), answers',
  {'rows': ['packs', 'cups'], 'pairs': [[1, 6], [5, '?'], [10, '?']], 'answers': [30, 60]},
  'Grouping real objects → the table with moves → multiplication and scaling.',
  near='convert, ruletable, datatable')
P('venn', 'Venn and Carroll diagrams', 18, 150, '1-5', 'K.MD.B.3, 3.G.A.1, 4.OA.B.4, 4.G.A.2',
  'Sort numbers or shapes into overlapping circles (Venn) or a 2 × 2 grid (Carroll) by two rules.',
  'Two (or three) overlapping hoops labeled with rules (multiples of 3, even) or a Carroll grid (has a right angle / '
  'not). Students drag cards into the regions; "Check" shows the wrong ones; the overlap is explained ("both").',
  'rules ["multiple of 3", "even"], items [...], type ("venn"|"carroll"), answers',
  {'rules': ['multiple of 3', 'even'], 'items': [6, 9, 10, 12, 15], 'type': 'venn'},
  'Sort real objects into hoops → cards in diagram regions → properties stated as rules.',
  near='sorter')
P('nets', 'Nets (fold and unfold)', 19, 130, '1-5', '1.G.A.2, 2.G.A.1, 5.MD.C (readiness)',
  'Fold a net into a 3D shape and unfold it again; test which nets make a cube.',
  'A net on a grid that folds up (animated) into its 3D shape and unfolds again, faces colored to match. Cube net test: '
  'drag squares to make a net, "Fold" checks whether it closes. Faces counted on the net and on the shape.',
  'shape ("cube"|"cuboid"|"triangular prism"|"square pyramid"), net (cell list), fold (0-1), test (true)',
  {'shape': 'cube', 'test': True},
  'Unfold a real box → fold the net on screen → faces, edges and vertices counted on both.',
  near='shapes3d (show net)')
P('expression', 'Order of operations stepper', 20, 110, '4-5', '5.OA.A.1-2',
  'Step through an expression with parentheses one operation at a time, underlining what is done next.',
  'The expression in large type (e.g. 3 × (4 + 2) − 5); each Next underlines the next operation, explains why (parentheses '
  'first, then × and ÷ left to right, then + and −) and writes the result below, line by line. A bar model or array can '
  'show what the expression means (3 groups of (4 + 2)).',
  'expr ("3 × (4 + 2) − 5"), steps (true), model (true: picture of the meaning)',
  {'expr': '3 × (4 + 2) − 5'},
  'Acting out "3 groups of 4 and 2" → a picture of the expression → evaluating it in order.',
  near='barmodel, array')
P('symmetry', 'Mirror and symmetry', 21, 90, '1-5', '4.G.A.3, 1.G (readiness)',
  'Draw or complete a shape across a mirror line; find lines of symmetry by folding.',
  'A grid with a mirror line (vertical, horizontal or diagonal). Students shade squares on one side and the reflection '
  'appears (or they complete it and Check). Fold mode: a shape folds along a candidate line and shows whether the halves '
  'match.',
  'line ("vertical"|"horizontal"|"diagonal"), cells [[x, y]], complete (true: students finish it), shape (fold mode)',
  {'line': 'vertical', 'cells': [[1, 1], [2, 1], [2, 2]], 'complete': True},
  'Folding paper and mirrors → reflection on the grid → lines of symmetry named.',
  near='shapes2d (show symmetry)')
P('linegraph', 'Line graph', 22, 60, '4-5', '5.G.A.2, 4.MD (readiness)',
  'Plot points of change over time and join them; read between points.',
  'Axes with a scale; points plotted from a table (or by students), joined with lines; tap two points for the change. '
  'Reading between points ("about what temperature at 11:30?").',
  'xs, ys, step, xlabel, ylabel, plot (true: students plot), title',
  {'xs': ['9:00', '10:00', '11:00', '12:00'], 'ys': [18, 21, 25, 27], 'step': 5},
  'A real temperature reading each hour → plotted points → reading the change.',
  near='barchart, coordgrid')
P('thermometer', 'Thermometer', 23, 50, '1-5', '2.MD.B.6 (readiness), 3.MD (readiness), 6.NS (readiness)',
  'A vertical number line thermometer (°C) with intervals, negatives, and temperature change.',
  'A thermometer from a min to a max with intervals of 1, 2, 5 or 10; drag the liquid; read the temperature; show the '
  'change between two readings as a jump (including below zero).',
  'min, max, step, value, value2 (change), unit ("°C")',
  {'min': -10, 'max': 40, 'step': 5, 'value': 23},
  'A real thermometer → the vertical number line → temperature differences as subtraction.',
  near='numberline, scale (dial)')
P('percentgrid', 'Percent grid', 24, 50, '5', '5.NBT (readiness), 6.RP.A.3c (readiness)',
  'A 100 grid read as percent, fraction and decimal at once.',
  'A 10 × 10 grid; shade n squares and read n% = n/100 = 0.n; common percents (50%, 25%, 10%) as quick buttons.',
  'shaded, show ("all"|"hidden")', {'shaded': 25},
  'Shading out of 100 → percent as "out of 100" → fraction and decimal equivalents.',
  near='decimalgrid')

# Virtual versions of the hands-on materials the Visual / concrete support cards ask for (Tim, 27 Nov: "for the visual
# concrete portion try to have a tool that is made to correspond to each of these as well").
P('paperfold', 'Paper folding (strips and squares)', 25, 700, '1-5', '1.G.A.3, 2.G.A.3, 3.NF.A.1-3, 4.NF.A.1, 5.NF.B.4',
  'Fold a paper strip (or square) into equal parts on screen, unfold, shade: the virtual twin of the paper-strip activity.',
  'A paper strip (or a square) that folds in half, in thirds or in n equal parts with an animated fold, then unfolds to '
  'show the crease lines. Students tap parts to shade (two colors), lay the strip on a 0 to 1 number line (strip mode: '
  'the creases become the tick marks), count the folds (n - 1) and the parts (n). Square mode folds columns one way and '
  'rows the other way and shades each in its own color, so the double-shaded overlap is a fraction of a fraction '
  '(2/3 x 4/5 = 8/15). The same moves the class did with real paper, slowed down and kept on the board.',
  'shape ("strip"|"square"|"rectangle"), parts (n) or folds (["half", "half"]; "diagonal" folds corner to corner), cut (true: cut on the folds into loose pieces), shade (parts), cols, rows, shadeCols, shadeRows (square mode), line (true: lay the strip on a 0 to 1 number line)',
  {'shape': 'strip', 'parts': 4, 'shade': 3, 'line': True},
  'Real paper folded in class -> the same fold on screen (creases -> ticks, overlap -> product) -> the fraction written.',
  near='fractionbar, numberline (den), grid')
P('partmat', 'Part-whole mat with counters', 26, 500, 'PK-2', 'K.OA.A.1-5, 1.OA.B.3-4, 1.OA.C.6, 2.OA.B.2',
  'A part-whole mat: counters start in the whole and are dragged out into the two parts and back again.',
  'Three circles joined by lines (whole on top, left, right or bottom). The whole holds the counters (or pictures: bugs, '
  'animals). Students drag them into the part circles; the numbers update ("5 is a part, 1 is a part, the whole is 6") '
  'and "Slide back" returns them to show the whole is unchanged. Unknown part mode: some counters are hidden under a cup. '
  'The virtual twin of the paper mat and counters, between real counters and the drawn part-whole model.',
  'whole, parts [a, b], kind ("counter"|picture-counter kind), start ("whole"|"parts"), side ("top"|"left"|"right"|"bottom"), hide ("part": one part under a cup)',
  {'whole': 6, 'parts': [5, 1], 'start': 'whole'},
  'Real counters on a paper mat -> counters dragged on the virtual mat -> the numbers in the part-whole model and the number sentence.',
  near='partwhole, counters, tenframe')

# ---- early years (PK/K) — added 27 Nov at Tim's request: "make sure for PK and KG we have effective visual math tools
#      for every lesson ... or at least conceptions of them"
P('countmat', 'Counting mat (one-to-one + how many)', 27, 400, 'PK-K', 'K.CC.B.4a-c, K.CC.B.5',
  'Tap each object once to count it: it lights up, a number word is spoken and shown, and it cannot be counted twice.',
  'A mat with objects (counters, animals, fruit) in a line, a ring, an array or scattered. Each tap marks the object, '
  'shows the next number above it and says it aloud; the last number grows into a big "How many? 7". Scattered mode '
  'lets students drag counted objects to a "done" side so none are missed. Shows that the last number said tells how '
  'many (cardinality) and that the arrangement does not change the count.',
  'n, kind (picture-counter kind), layout ("line"|"ring"|"array"|"scatter"), speak (true/false), done_side (true/false)',
  {'n': 7, 'kind': 'apple', 'layout': 'scatter'},
  'Touching real objects and counting aloud -> tapping pictures that light up -> the numeral and "how many".',
  near='objects, counters, numbertrack')
P('flashdots', 'Subitising flash (quick looks)', 28, 250, 'PK-1', 'K.CC.B.5, K.OA.A.3, K.OA.A.5',
  'Flash a dot pattern, a ten frame, fingers or a domino for 1-3 seconds, then hide it: "How many did you see? How did you see it?"',
  'Teacher picks the pattern and the flash time. After the flash the pattern can be shown again with the parts ringed '
  '("I saw 3 and 2"). Builds instant recognition of small amounts and part-whole seeing (5 and 1 more).',
  'n, style ("dice"|"tenframe"|"fingers"|"domino"|"random"), seconds, parts [a, b]',
  {'n': 6, 'style': 'tenframe', 'seconds': 2},
  'Real dot cards flashed by the teacher -> on-screen flash -> saying the number and its parts.',
  near='dotcards, dice, tenframe, fingers')
P('storymat', 'Number story mat', 29, 350, 'PK-1', 'K.OA.A.1, K.OA.A.2, 1.OA.A.1',
  'A scene (pond, bus, tree, beach) where objects join, leave or are compared; the teacher acts out the story and the number sentence builds below.',
  'Pick a scene and characters; drag or tap to make 2 more ducks join, 3 fly away, or line up two groups to compare. '
  'Below, the story becomes pictures, then numbers, then "4 + 2 = 6". Covers add to, take from, put together and compare '
  'problems and lets children act stories out before writing them.',
  'scene ("pond"|"bus"|"tree"|"beach"|"plate"), item, start, change, action ("join"|"leave"|"together"|"compare"), show ("pictures"|"numbers"|"sentence")',
  {'scene': 'pond', 'item': 'duck', 'start': 4, 'change': 2, 'action': 'join'},
  'Acting out with toys -> moving pictures in a scene -> the number sentence.',
  near='objects, partwhole, balance')
P('matchline', 'Match and compare (one-to-one lines)', 30, 200, 'PK-K', 'K.CC.C.6, K.CC.C.7, K.MD.A.2',
  'Two rows of objects; drag lines (or tap pairs) to match one to one and see which group has more, fewer or the same.',
  'Rows can start spread out so the longer row is not always the bigger number. Unmatched objects glow: "3 more cups". '
  'A height mode lines up two cube towers or two lengths side by side for taller/shorter and longer/shorter.',
  'a, b, kind_a, kind_b, spread ("even"|"tricky"), mode ("objects"|"towers"|"lengths")',
  {'a': 5, 'b': 7, 'kind_a': 'cup', 'kind_b': 'saucer', 'spread': 'tricky'},
  'Pairing real objects -> matching lines on screen -> "more / fewer / the same" and > < = later.',
  near='compare, cubes, unitmeasure')
P('numeralwrite', 'Write the number (formation)', 31, 150, 'PK-K', 'K.CC.A.3',
  'Animated stroke order for 0-20 with a start dot and arrows; students trace with finger or pen, then write it free.',
  'Shows the numeral next to its amount (dots or a ten frame) and the number word, so writing is linked to meaning. '
  'Common reversals (2, 3, 5, 7, 9) get a "which way?" check.',
  'n, show_amount (true/false), style ("trace"|"free")',
  {'n': 5, 'show_amount': True},
  'Making the numeral with playdough or sand -> tracing on screen -> writing it on paper.',
  near='numcards, tenframe')
P('pour', 'Pour and compare (capacity)', 33, 120, 'PK-1', 'K.MD.A.1, K.MD.A.2, 1.MD.A.2 (readiness)',
  'Fill one container, pour it into another: does it overflow, fit exactly or leave space? Holds more, holds less, full, half full, empty.',
  'Two or three containers (cup, bottle, jug, bucket, bowl, a tall thin and a short wide one). Tap a tap to fill one; drag it '
  'over another to pour, with the water level rising and an overflow splash when the second is too small ("The jug holds '
  'more"). Fill-with-scoops mode counts cups of water (or sand) into each container to compare by a unit. Tall-thin vs '
  'short-wide pairs show that the taller one does not always hold more. The virtual twin of the water tray.',
  'containers (["cup", "jug"] kinds: cup, bottle, jug, bucket, bowl, tall, wide), levels ([1, 0]: fractions full), mode ("pour"|"scoops"), scoop ("cup"), holds ([2, 2, 3]: scoops each container holds, scoops mode), ask ("more"|"less"|"full"|"empty")',
  {'containers': ['jug', 'cup'], 'levels': [1, 0], 'mode': 'pour'},
  'Pouring water between real containers at the water tray -> pouring on screen -> "holds more / holds less" and counting scoops.',
  near='jug (scale false, jugs), volume (capacity)')
P('placescene', 'Position scene (where is it?)', 34, 120, 'PK-1', 'K.G.A.1, 1.G (readiness)',
  'A picture scene (bedroom, park, classroom, farm) with toys to drag on, under, next to, between, behind, in front of, inside; the position sentence is read.',
  'Pick a scene and 2-4 movable objects; dragging one reads "The cat is under the bed" (or "between the tree and the house"). '
  'Quiz mode: "Put the ball behind the box" with a check, or a hidden object and position clues. A "from above" toggle '
  'turns the scene into a simple picture map of the same place (bridge to making maps), with a path to draw between places. '
  'The virtual twin of the small-world tray and the position song.',
  'scene ("bedroom"|"park"|"classroom"|"farm"|"table"), items ([["ball", "under", "table"], ...]), ask (a position word or sentence), hide (true: position words tap-to-show), above (true: start in the map view), path ([from, to])',
  {'scene': 'bedroom', 'items': [['teddy', 'on', 'bed'], ['ball', 'under', 'bed']], 'hide': True},
  'Moving real toys in a small-world tray -> dragging them in the scene -> saying the sentence, then the scene from above as a map.',
  near='position, gridmap (items)')
P('shapehunt', 'Shape hunt (everyday objects)', 35, 110, 'PK-2', 'K.G.A.1, K.G.A.2, K.G.B.4, 1.G.A.1',
  'Pictures of everyday things (tin, ball, box, party hat, clock, door, pizza slice) to sort by the shape inside them: tap one to see the 2D or 3D shape over it.',
  'A shelf or a room of everyday objects. Drag each into a shape hoop (cylinder, sphere, cube, cuboid, cone, pyramid; or '
  'circle, triangle, square, rectangle); tapping an object lays its shape over the picture (the tin becomes a cylinder with '
  'its circle faces lit). "Almost" objects (a castle tower with bumps, a rounded box) show what is the same and what is not. '
  'Bridges real shape hunts in the classroom to the shape names and their faces, sides and corners.',
  'mode ("3d"|"2d"), shapes (the hoops: ["cylinder", "sphere"]), objects (["tin", "drum", "ball", "orange", "box", "party hat", "book", "dice", "clock", "door", "pizza slice", "window", "plate", "sign"]), overlay (true: shape drawn over), ask (a shape name to find)',
  {'mode': '3d', 'shapes': ['cylinder', 'sphere'], 'objects': ['tin', 'ball', 'drum', 'orange', 'box']},
  'Finding shapes in the room and holding a real tin next to a cylinder -> the picture hunt with the shape laid over -> naming the shape and its faces.',
  near='shapes3d, shapes2d, objects (sorting hoops)')
P('sequence', 'Sequence cards (first, then, next; day and night)', 36, 100, 'PK-1', 'K.MD (readiness), 1.MD.B.3 (readiness)',
  'Picture cards of a familiar sequence (seed, sprout, plant, flower; wake, eat, school, sleep; day and night) to put in order and say "first, then, next, last".',
  'Two to five cards in a row of slots; drag them into order, then ▶ plays the story with the order words under each card '
  '(first, then, next, last). Sets: growing plant, getting dressed, making a sandwich, the school day, morning / afternoon / '
  'night, day and night sky, before and after. A "which comes first?" mode shows 2 cards to choose from. Builds the '
  'language of order and time before clocks.',
  'set ("plant"|"egg to chick"|"dressing"|"sandwich"|"school day"|"house to school"|"day and night"|"morning-night"), cards (number of cards, 2-5), ask ("first"|"next"|"last"|"day"|"night"), order ("shuffle")',
  {'set': 'plant', 'cards': 3, 'order': 'shuffle', 'ask': 'first'},
  'Acting out a routine and ordering real photos -> dragging the cards into order -> telling it with first, then, next.',
  near='numcards (order), clock, calendar')
P('shapepicture', 'Shape pictures (copy, make, spot the difference)', 37, 120, 'PK-1', 'K.G.B.6, K.G.A.1, 1.G.A.2',
  'A picture made of shapes (dog, house, rocket, boat, flower) beside a mat of the same loose shapes: copy it (same shape, same place, same turn), build on its outline, or spot the difference.',
  'Model on the left, workspace on the right (or the model as a faint outline to build on). Shapes snap when they match '
  'the model\'s shape, place and turn; a ✓ appears on each matched shape. Modes: copy (empty mat), outline (build on top), '
  'spot ("Is my copy the same?": one shape missing, turned or swapped, tap it), missing (draw or drag the missing shape), '
  'describe (tap a shape: "the triangle is above the square"). Teaches shape names, position words and turning in one place, '
  'between real shape tiles and drawing a shape picture.',
  'picture ("dog"|"house"|"rocket"|"boat"|"flower"|"car"|"tree" or a list of shapes [{name, x, y, rotate, color}]), mode ("copy"|"outline"|"spot"|"missing"|"describe"), diff ({shape, kind: "turned"|"missing"|"swapped"}), colors (true: match colors too)',
  {'picture': 'house', 'mode': 'copy'},
  'Putting real shape tiles on a printed picture -> dragging shapes to copy on screen -> drawing the shape picture and describing it.',
  near='patternblocks (outline), tangram, shapes2d, geoboard (planned, copy)')
# ---- early years, added 27 Nov (best tools wave, PK lessons B): pattern, map and sequencing ideas with no tool yet
P('actionpattern', 'Action and sound patterns (clap, stamp)', 32, 150, 'PK-K', 'K.OA (readiness), K.MD.B.3 (readiness)',
  'A repeating pattern of actions and sounds (clap, stamp, tap, jump) that plays in rhythm while the class joins in, then is translated into colors and letters.',
  'A strip of action cards (clap, stamp, tap knees, jump, click) built from the setup pattern (AB, AAB, ABB, ABC). Play '
  'lights each card in turn and plays its sound at a steady beat, looping, so children perform the pattern with their '
  'bodies; "?" cards at the end ask "What comes next?". Ring the unit of repeat. A Translate button shows the same rule '
  'as colored cubes, then as letters (clap clap stamp = red red blue = AAB), so children see that one rule can be made '
  'with different things. Spot-the-mistake mode plays one wrong action.',
  'pattern ("AB"|"AAB"|"ABB"|"ABC"|"AABB"), actions (["clap", "stamp"]), repeats, blanks, show ("actions"|"colors"|"letters"), mistake, beat (per minute)',
  {'pattern': 'AAB', 'actions': ['clap', 'clap', 'stamp'], 'repeats': 2, 'blanks': 3},
  'Clapping and stamping a pattern as a class -> the action strip lit up in rhythm -> the same rule in cubes and letters.',
  near='patternmaker')
P('topview', 'Scene and map builder (side view and view from above)', 33, 150, 'PK-K', 'K.G.A.1, K.G.B.5',
  'Build a small-world scene (houses, trees, roads, toys) on a mat, then switch between the side view and the view from above: the scene becomes a map.',
  'A mat with a bar of small-world pieces (house, school, tree, road, car, bridge, pond, blocks). Drag pieces on; a '
  'Turn button tilts the camera from the side view down to the bird\'s-eye view, so each piece becomes its map symbol '
  '(a roof becomes a square, a tree a circle). Copy mode shows a model scene or a map beside an empty mat to rebuild it '
  'piece by piece; From turns the side view round (front, back, left, right) so children see that one is in front of the log from one side and behind it from the other, and what is hidden; Route mode draws a path between two places and reads the position words (next to, in front of, '
  'behind, between, above). Pre-load the pieces at their places so the teacher opens THIS scene.',
  'items ([[x, y, "house"], ...]), cols, rows, view ("side"|"above"|"both"), from ("front"|"back"|"left"|"right": walk round the scene; what each child can see), copy (true: rebuild a model), route ([[x, y], ...]), words (true)',
  {'items': [[0, 0, 'house'], [2, 0, 'tree'], [1, 2, 'school']], 'cols': 4, 'rows': 4, 'view': 'both'},
  'Building with real blocks and toys and looking down on them -> the scene tilting into a map on screen -> reading and drawing a simple map.',
  near='gridmap, position, shapes3d')
P('sequencecards', 'Sequence cards (first, then, finally)', 34, 120, 'PK-K', 'K.MD (readiness: time and order)',
  'Picture cards of a routine or a story (wake up, eat, school; seed, sprout, flower) to drag into order under First, Then, Finally, or to sort into day and night.',
  'Cards start shuffled under empty First / Then / Finally slots (2 to 5 slots). Drag a card into a slot; Check rings the '
  'cards in the right order and plays the sentence "First ..., then ..., finally ...". Sort mode gives two labelled '
  'columns (day / night, morning / afternoon, before / after) to sort the cards into. A days-of-the-week strip mode '
  'lays out the 7 days in order to find a day, the day after and the day before. Pre-load the problem\'s cards.',
  'cards (["egg", "crack", "chick"]), order ([0, 1, 2]), slots (["First", "Then", "Finally"]), mode ("order"|"sort"|"week"), groups (["day", "night"]), find ("Thursday")',
  {'cards': ['seed', 'sprout', 'flower'], 'slots': ['First', 'Then', 'Finally']},
  'Ordering real photo cards of the class day -> dragging cards into First / Then / Finally on screen -> telling the sequence in words.',
  near='clock, calendar, numbertrack')
P('numrods', 'Number rods (Cuisenaire-style, lengths 1 to 10)', 35, 200, 'PK-2', 'K.MD.A.2, K.OA.A.3, 1.MD.A.1-2, 1.OA.C.6',
  'Colored rods of length 1 to 10 (white 1, red 2 ... orange 10) to line up, compare, match with small rods end to end and build stairs and doubles.',
  'A mat with a bar of the 10 rods (same colors every time). Drag rods out; they snap end to end into a train and line '
  'up at a start line (a "not fair" warning when the ends are not lined up). Tap a rod to show its unit cubes (4 = 4 '
  'white rods), compare two trains ("2 red rods measure the same as 1 purple rod": double), build a staircase 1 to 10 '
  'with a "?" step, and make 10 from two rods (number bonds). Lengths only at first; numbers on the rods are tap-to-show, '
  'so PK children reason about length before number.',
  'rods ([{"len": 4}, {"len": 2, "n": 2}] or lengths [4, 2, 2]), trains (lists of rods end to end), aligned (false: ends not lined up), units (true: show unit cubes), stairs (true: 1 to n with "hide"), hide, numbers (true)',
  {'rods': [{'len': 4}], 'trains': [[2, 2]], 'units': True},
  'Real number rods lined up on the table -> rods snapping into trains on screen -> "4 is double 2" and number bonds.',
  near='unitmeasure, cube, numbertrack')
P('sharemat', 'Share and group (deal one by one)', 32, 530, 'PK-3', 'K.OA.A.1 (readiness), 1.OA, 2.OA.C.3-4, 2.G.A.3 (readiness), 3.OA.A.2',
  'A pile of objects dealt one at a time onto plates ("one for you, one for you") or taken away in groups of n until none are left; then "Is it fair?".',
  'Share mode: a pile of total objects and groups plates (or children, boxes); tap Deal and one object goes to each plate in '
  'turn, so the shares are always equal; the count under each plate grows; a leftover (remainder) is flagged. Group mode: '
  'drag (or tap) a group of each objects into a new hoop until the pile is empty; the hoops are counted ("4 groups of 2"). '
  'Fair-check mode: start with an uneven share (start [6, 4]) and move one object at a time until every plate has the same; '
  'each plate\'s objects line up in a row so the rows can be matched. Halves mode: 2 plates, read as "half of 8 is 4". '
  'Below, the words build: "8 shared between 2 is 4 each" (later "8 ÷ 2 = 4"). Reuses countmat counters and speech.',
  'total (alias n), groups (plates; share mode), each (group mode; alias size), mode ("share"|"group"|"fair"|"groups"=group), pairs (true: line the two shares up in pairs to show the double / even-odd), deal ("one"|"drag"), start ([6, 4]: an uneven share to fix), '
  'item (picture kind; alias kind), plate ("plate"|"child"|"box"|"hoop"), answer',
  {'total': 8, 'groups': 2, 'mode': 'share', 'item': 'sweet', 'answer': 4},
  'Dealing real sweets onto paper plates -> dealing on screen with the count under each plate -> "8 shared between 2 is 4" '
  'and the bar model share later.',
  near='equalgroups, barmodel (share), counters')
P('pourfill', 'Fill and count (capacity with cups)', 33, 120, 'PK-2', 'K.MD.A.1, K.MD.A.2, 1.MD.A.2 (readiness), 2.MD.A.1 (readiness)',
  'Pour full cups (scoops, spoons) one at a time into a jug, bucket or bottle until it is full, and count the pours: "4 cups fill the jug".',
  'A container with a fill line at the top and a cup beside it. Tap Pour: the cup fills to its top line, tips into the '
  'container and a cube drops into the tally pot, so each pour is counted once; the level rises in equal steps. Half mode '
  '(Tiny\'s mistake): the cup is poured only half full, the container is not full after that many pours, and "Is each cup '
  'full?" is asked. Compare mode: two containers side by side filled with the same cup; the pour counts become two cube '
  'towers to compare (more cups = greater capacity). Repeat mode: "4 cups fill 1 jug, 2 jugs?" shows the jugs with their '
  'cups in equal groups. Overflow is shown if one pour too many is made.',
  'container ("jug"|"bucket"|"bottle"|"glass"|"pot"|"tank"|"cup"), cups (pours that fill it), unit ("cup"|"scoop"|"spoon"), '
  'half (true: half-full pours, the non-example), compare ({container, cups}: a second container), repeat (number of '
  'containers), answer',
  {'container': 'jug', 'cups': 4, 'unit': 'cup', 'answer': 4},
  'Pouring real cups of rice or water and dropping a cube for each -> pouring on screen with the tally -> "the capacity '
  'is 4 cups" and the measuring jug scale later.',
  near='jug, objects, cube')
P('seqcards', 'Sequence cards (days, months, events, line-ups)', 34, 200, 'PK-2', 'K.CC.A.1 (readiness), K.CC.A.2, K.CC.B.4 (ordinal readiness), 1.MD.B.3 (readiness), 2.MD.C.7 (readiness)',
  'Cards in order (the days of the week, the 12 months, the seasons, a day\'s events, or a line-up of pictures with 1st, 2nd, 3rd ... last) to line up, chant, turn over and find before, after, between, missing or the position.',
  'A row of big word cards (with a small picture and the order number, 1st to 12th, tap-to-show) that the class drags into '
  'order or reads as a strip; the strip can loop round (Sunday after Saturday, January after December) as a ring. Hide a '
  'card ("?" face down) for the missing one; a marker on one card asks the card before or after it; two markers ask for '
  'every card between; Count counts the cards (7 days, 12 months). Shuffle mode for ordering; events mode takes custom '
  'cards (wake up, school, lunch, bed) for first, next, then, last. Line-up mode (ordinal numbers): a queue of pictures '
  '(cubes, cars, children) behind a flag at the front (left or right); tap one to read its place (1st, 2nd, 3rd ... last); '
  'take one away and the places re-read; "3rd" rings 1 thing while "3" rings 3 things.',
  'set ("days"|"months"|"seasons"|"events"|"lineup"), cards (custom list for events), items ([{kind, color}]: the '
  'line-up pictures), front ("left"|"right"), remove (index taken away), hide [names], marker (name or place), ask '
  '("before"|"after"|"between"|"position"), to (second marker for between), ring (true: loop), order ("shuffle"), count (true), answer',
  {'set': 'months', 'marker': 'April', 'ask': 'after', 'answer': 'May'},
  'Children holding month cards and standing in order -> the strip on screen with before / after / missing -> reading '
  'the calendar\'s months and dates.',
  near='calendar, numcards')

# ---- K (27 Nov, best-Ka): estimating on a number line
P('estimateline', 'Estimate on a number line (place it, then check)', 34, 150, 'K-3', 'K.CC readiness, 1.NBT.B.3, 2.MD.B.6, 2.NBT.A.2',
  'A line with only its ends (and halfway) labeled: drag the arrow to where a number goes, or read an arrow; then reveal the true position.',
  'Shows a line such as 10 to 20 or 0 to 50 with only the end numbers. Step 1: find halfway (a fold line or a tap on '
  '"Halfway" marks 15). Step 2: students drag an arrow to where 17 goes, or say what number an arrow shows. Step 3: '
  'Check reveals all the ticks, the true place and how far off the estimate was ("1 too far"), with "closer to 10 or to '
  '20?" shading each half. A bead-string strip under the line (10 beads per ten) links the line to counting. Rounds of '
  'several numbers build the sense of where numbers live on a line.',
  'from, to, n (the number to place, or "?" when reading an arrow at), at (where the arrow points), half (true: show '
  'the halfway mark), ticks ("none"|"tens"|"fives"|"all"), reveal (false), beads (true: bead strip under the line)',
  {'from': 10, 'to': 20, 'n': 17, 'half': True, 'ticks': 'none'},
  'Placing a peg on a real bead string or a washing line -> dragging the arrow on an unmarked line and checking -> '
  'reading and estimating numbers on number lines and scales.',
  near='numberline, numbertrack, rekenrek')

# ======================================================================= where each built tool opens in the A+ layout
# `place` (lessons/_kit/handoff/team/APLUS.md): tab = in its own tab of the side deck (the default); band = a strip
# under (or over) the problem, for long, flat tools; split = beside the problem, for square work mats; overlay = a
# see-through layer on the problem, for measuring tools. The teacher can move a tool anywhere; this is the first time
# only. Pieces tools (counters, ten frame, rods, cubes ...) drop pieces on the slide and keep doing so.
PLACE = {
    'band': ['numberline', 'barmodel', 'bar', 'fractionbar', 'fractionlines', 'numbertrack', 'rekenrek', 'numcards',
             'lineplot', 'mixedfrac'],
    'split': ['bundles', 'pvchart', 'areatiles', 'array', 'hundred', 'multchart', 'decimalgrid', 'column', 'grid',
              'coordgrid', 'gridmap', 'patternblocks', 'tangram', 'volume', 'shapes3d', 'equalgroups'],
    'overlay': ['ruler', 'protractor', 'angle'],
}
for _pl, _keys in PLACE.items():
    for _k in _keys:
        assert _k in EXISTING, f'PLACE: unknown tool {_k}'
for _k, _t in EXISTING.items():
    _t['place'] = next((pl for pl, ks in PLACE.items() if _k in ks), 'tab')
PLACES_JS = os.path.join(PLAYER, 'aplus_places.js')


def write_places_js(path=PLACES_JS):
    """lessons/player/aplus_places.js: the catalogue's place of every built tool, for the A+ layout (aplus.js)."""
    d = {k: EXISTING[k]['place'] for k in sorted(EXISTING)}
    open(path, 'w', encoding='utf-8').write('/* generated by lessons/_kit/tools_catalog.py (PLACE): do not edit by hand */\n'
                                            'window.AWSAJ_TOOL_PLACES = ' + json.dumps(d, indent=0).replace('\n', '') + ';\n')
    return path


# build priority = rank by estimated use (ties: the order above); best_tools_report.py gives the real counts
for _i, _t in enumerate(sorted(PLANNED.values(), key=lambda t: (-t['est_problems'], t['priority']))): _t['priority'] = _i + 1
CATALOG = dict(EXISTING, **PLANNED)


# ======================================================================= helpers used by lessons._gd and the audits
def known(k):
    return k in CATALOG


def is_planned(k):
    return k in PLANNED


def meta(k):
    """Short facts the player needs for a chip: name, one-line purpose, planned or not."""
    c = CATALOG.get(k)
    if not c: return None
    return {'name': c['name'], 'why': c.get('purpose') or c.get('shows', ''), 'planned': c['status'] == 'planned'}


def validate_best(best, where=''):
    """best: an ordered list of 1 to 3 tool setups {"k": key, ...}. Raises ValueError on anything wrong."""
    if not isinstance(best, (list, tuple)):
        raise ValueError(f'best{where}: must be a list of tool setups, got {type(best).__name__}')
    if len(best) > 3:
        raise ValueError(f'best{where}: at most 3 tools (ranked best first), got {len(best)}')
    for i, t in enumerate(best):
        if not isinstance(t, dict) or not isinstance(t.get('k'), str):
            raise ValueError(f'best{where}[{i}]: each entry is a dict with "k" (tool key), got {t!r}')
        if t['k'] not in CATALOG:
            raise ValueError(f'best{where}[{i}]: unknown tool key {t["k"]!r} (not in lessons/_kit/tools_catalog.py; '
                             f'add it to PLANNED first if it is a new tool idea)')
    return list(best)


def validate_tools(tools, where='', maxn=2):
    """One tool setup or a list of up to maxn (the support card's concrete_tool / visual_tool). Returns a list."""
    if isinstance(tools, dict): tools = [tools]
    if not isinstance(tools, (list, tuple)) or not tools:
        raise ValueError(f'{where}: a tool setup {{"k": ...}} or a list of them, got {tools!r}')
    if len(tools) > maxn: raise ValueError(f'{where}: at most {maxn} tools, got {len(tools)}')
    for i, t in enumerate(tools):
        if not isinstance(t, dict) or not isinstance(t.get('k'), str):
            raise ValueError(f'{where}[{i}]: each entry is a dict with "k" (tool key), got {t!r}')
        if t['k'] not in CATALOG:
            raise ValueError(f'{where}[{i}]: unknown tool key {t["k"]!r} (not in lessons/_kit/tools_catalog.py; '
                             f'add it to PLANNED first if it is a new tool idea)')
    return list(tools)


GSTOOL_RE = re.compile(r'<div class="gstool" data-role="(\w+)" data-best="([^"]*)"')


def support_tools_in(html):
    """The Visual / concrete support card's tools: ({"concrete": [setups], "visual": [setups]}, has_card)."""
    import html as _h
    out = {}
    for m in GSTOOL_RE.finditer(html or ''):
        try: out[m.group(1)] = json.loads(_h.unescape(m.group(2)))
        except ValueError: out[m.group(1)] = []
    return out, '<details class="gsupport">' in (html or '')


GBEST_RE = re.compile(r'<div class="gbest" data-src="(\w+)" data-best="([^"]*)"')
GTOOLS_RE = re.compile(r'<div class="gtools" data-tools="([^"]*)"')
GSUP_RE = re.compile(r'<details class="gsupport">.*?</details>', re.S)


def best_in(html):
    """The best tools of one problem's guide html: (src, [setups]). src "best": chosen with _gd(best=...); "tools": no
    best, so the player falls back to the note's first 3 catalogued tools (the support card's tools do not count);
    None: no tools at all."""
    import html as _h
    m = GBEST_RE.search(html or '')
    if m:
        try: return 'best', json.loads(_h.unescape(m.group(2)))
        except ValueError: return 'best', []
    m = GTOOLS_RE.search(GSUP_RE.sub('', html or ''))
    if not m: return None, []
    try: lst = json.loads(_h.unescape(m.group(1)))
    except ValueError: return None, []
    lst = [t for t in lst if isinstance(t, dict) and t.get('k') in CATALOG][:3]
    return ('tools', lst) if lst else (None, [])


def problems(L):
    """Every problem's guide html in a lesson: [(label, html)] for the 4 warm-up boxes, checks, I Do, We Do, You Do, exit."""
    out, wg = [], list(L.get('warm4_guides') or [])
    for i, w in enumerate(L.get('warm4') or []):          # one note per warm-up box, as render_site.py picks it
        own = w.get('guide') if isinstance(w, dict) else ''
        out.append((f'warm{i + 1}', own or (wg[i] if i < len(wg) else '') or ''))
    for k in ('prereq', 'ido', 'wedo', 'youdo', 'exit'):
        for i, p in enumerate(L.get(k) or []):
            out.append((f'{k}[{i}]', p.get('guide', '') if isinstance(p, dict) else ''))
    return out


def audit_best(L):
    """WARNING list (not a gate failure yet): problems with fewer than 2 chosen best tools."""
    out = []
    for lab, g in problems(L):
        src, lst = best_in(g)
        if src != 'best' or len(lst) < 2:
            out.append(f'{lab}: {len(lst) if src == "best" else 0} best tools' + (' (falls back to its first tools)' if src == 'tools' else ''))
    return out


def audit_support(L):
    """WARNING list: support cards whose Concrete or Visual part has no matching tool (concrete_tool / visual_tool)."""
    out = []
    for lab, g in problems(L):
        st, has = support_tools_in(g)
        if not has: continue
        miss = [r for r in ('concrete', 'visual') if not st.get(r)]
        if miss: out.append(f'{lab}: support card has no {" or ".join(r + "_tool" for r in miss)}')
    return out


# ======================================================================= player sync check and the markdown copy
def player_keys():
    """Every tool key the player registers: the TOOLS object in player.js and each LESSON_TOOLS_EXTRA block."""
    keys = {}
    for f in ('player.js', 'tools.js', 'tools2.js', 'tools3d.js', 'toolscol.js'):
        src = open(os.path.join(PLAYER, f), encoding='utf-8').read()
        starts = [m.end() for m in re.finditer(r'const TOOLS = \{|LESSON_TOOLS_EXTRA = Object\.assign\(window\.LESSON_TOOLS_EXTRA \|\| \{\}, \{', src)]
        for s in starts:
            depth, i = 1, s
            while depth and i < len(src):
                depth += {'{': 1, '}': -1}.get(src[i], 0); i += 1
            for m in re.finditer(r'^\s{4}([a-z][a-z0-9]*): \[', src[s:i], re.M):
                keys.setdefault(m.group(1), f)
    return keys


def check_sync():
    pk = player_keys()
    return sorted(set(pk) - set(EXISTING)), sorted(set(EXISTING) - set(pk)), sorted(set(pk) & set(PLANNED))


def _ex(d):
    return json.dumps(d, ensure_ascii=False)


def write_md(path=MD):
    built = sorted(EXISTING.values(), key=lambda t: t['key'])
    plan = sorted(PLANNED.values(), key=lambda t: t['priority'])
    L = ['# Tool catalogue (generated: do not edit by hand)', '',
         'Source: `lessons/_kit/tools_catalog.py` (edit there, then `cd lessons/_kit && python3 tools_catalog.py`).',
         f'**{len(EXISTING)} tools the player opens today** ({sum(1 for t in built if not t["variant_of"])} distinct, '
         f'{sum(1 for t in built if t["variant_of"])} variants/aliases) and **{len(PLANNED)} planned tools** to build.',
         'Each problem names its 2-3 best tools with `_gd(best=[...])` (brief: `BESTTOOLS.md`). Setup keys: full contract in '
         '`lessons/_kit/TOOLS_SPEC.md` and `lessons/README.md` "Tool setup keys". Any number may be `"?"` (tap to show).', '',
         '## Planned tools (build priority)', '',
         '| # | key | name | est. problems | grades | purpose | stands in today |', '|---|---|---|---|---|---|---|']
    for t in plan:
        L.append(f'| {t["priority"]} | `{t["key"]}` | {t["name"]} | ~{t["est_problems"]} | {t["grades"]} | {t["purpose"]} | {t["near"]} |')
    L += ['', 'Estimates: title-keyword counts over the 935 lessons times the share of their problems the tool fits. '
          'Real counts once lessons have `best`: `python3 best_tools_report.py`.', '']
    for t in plan:
        L += [f'### {t["priority"]}. `{t["key"]}`: {t["name"]} (planned, ~{t["est_problems"]} problems)', '',
              f'- **Purpose:** {t["purpose"]}', f'- **Grades / CCSS:** {t["grades"]} · {t["ccss"]}',
              f'- **Build spec:** {t["spec"]}', f'- **Setup keys:** {t["setup"]}', f'- **Example:** `{_ex(t["example"])}`',
              f'- **Bridges understanding:** {t["bridges"]}', f'- **Use today instead:** {t["near"]}', '']
    L += ['## Built tools (the player opens these now)', '',
          '| key | name | shows | best for | CCSS | grades | file | A+ place |', '|---|---|---|---|---|---|---|---|']
    for t in built:
        nm = t['name'] + (f' (variant of `{t["variant_of"]}`)' if t['variant_of'] else '')
        L.append(f'| `{t["key"]}` | {nm} | {t["shows"]} | {t["concepts"]} | {t["ccss"]} | {t["grades"]} | {t["file"]} | {t["place"]} |')
    L += ['', '### Setup keys and an example for each built tool', '']
    for t in built:
        L.append(f'- `{t["key"]}`: {t["setup"]}. Example: `{_ex(t["example"])}`')
    L.append('')
    open(path, 'w', encoding='utf-8').write('\n'.join(L))
    return path


if __name__ == '__main__':
    import sys
    miss_cat, miss_player, both = check_sync()
    if miss_cat: print('In the player but not in EXISTING (add them):', miss_cat)
    if miss_player: print('In EXISTING but not registered in the player (fix or move to PLANNED):', miss_player)
    if both: print('Built in the player but still listed as PLANNED (move to EXISTING):', both)
    print(f'{len(EXISTING)} built tools, {len(PLANNED)} planned; wrote', os.path.relpath(write_md(), KIT), 'and',
          os.path.relpath(write_places_js(), KIT))
    sys.exit(1 if (miss_cat or miss_player or both) else 0)
