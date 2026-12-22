// Show me for the fraction tools (tk/fracplan.js): fraction bars, strips, circles, number lines, partition, mixed numbers, and the
// tenths / hundredths / thousandths grids. Real set-ups, one or more for each kind of problem.
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/showme_frac_test.js PORT [KIND or tool]
// For each: Show me opens, its answer is the lesson's answer, the answer is hidden until the last step, every sum in the words is right,
// two compared fractions have wholes of the same size, nothing runs out of the picture or overlaps, and a stopped motion leaves the
// end picture.
const PW = process.env.PW || '/opt/node-tools/node_modules/playwright';
const { chromium } = require(PW);
const PORT = process.argv[2] || 8000, ONLY = process.argv[3] || '';
const S = [
  {"l": "g4-find-fractions-equivalent-to-a-non-unit-fraction", "s": 22, "p": null, "key": "youdo-5", "c": {"k": "fractionbar", "den": 28, "shaded": 16}, "kind": "equiv", "eq": "4/7 = 8/144/7 = 12/21", "a": "For example 8/14 , 12/21 , 16/28"},
  {"l": "g5-compare-and-order-numerator", "s": 25, "p": null, "key": "youdo-9", "c": {"k": "fractionbar", "den": 9, "shaded": 2, "bars": 1, "labelParts": true}, "kind": "compare", "eq": "2/9>2/11", "a": "2/9 > 2/11"},
  {"l": "g3-properties-of-multiplication-commutative-identity-and-distributive", "s": 1, "p": 2, "key": "warm-2", "c": {"k": "fractionbar", "den": 4, "shaded": 1}, "kind": "name", "eq": "Shaded = 1/4", "a": "14"},
  {"l": "g4-add-two-mixed-numbers", "s": 7, "p": null, "key": "ido-0", "c": {"k": "fractionbar", "den": 5, "shaded": 4}, "kind": "add", "eq": "2 1/5 + 3 3/5 = 5 4/5", "a": "2 + 3 = 5; 1/5 + 3/5 = 4/5 ; 5 4/5"},
  {"l": "g4-subtract-two-mixed-numbers", "s": 20, "p": null, "key": "wedo-2", "c": {"k": "fractionbar", "den": 14, "shaded": 62, "bars": 5}, "kind": "sub-unlike", "eq": "4 3/7 - 2 11/14 = 1 9/14", "a": "No. 6/14 is not enough to take 11/14 . 4 6/14 = 3 20/14 ; 3 "},
  {"l": "g4-subtract-from-a-mixed-number-breaking-the-whole", "s": 20, "p": null, "key": "youdo-2", "c": {"k": "fractionbar", "den": 5, "shaded": 22, "bars": 5}, "kind": "sub", "eq": "4 2/5 - 3/5 = 3 4/5", "a": "3 4/5"},
  {"l": "g4-use-fractions-as-operators", "s": 18, "p": 3, "key": "youdo-3", "c": {"k": "fractionbar", "den": 3, "shaded": 6, "bars": 2}, "kind": "multiply", "eq": "2/3 * 9 = 18/3 = 6", "a": "2/3 of 9. 9 × 2/3 . 18/3 . (All are 6.)"},
  {"l": "g4-add-fractions-within-1", "s": 23, "p": null, "key": "youdo-7", "c": {"k": "fractionbar", "den": 10, "shaded": 5}, "kind": "add-unlike", "eq": "2/5 + 1/10 = 5/10", "a": "Yes. 4/10 + 1/10 = 5/10 , and 5/10 = 1/2 ."},
  {"l": "g3-multiply-a-2-digit-number-by-a-1-digit-number", "s": 1, "p": 2, "key": "warm-2", "c": {"k": "fractionbar", "den": 4, "shaded": 7, "bars": 2}, "kind": "to-mixed", "eq": "7/4 = 1 3/4", "a": "134"},
  {"l": "g4-percentages-as-fractions", "s": 16, "p": 2, "key": "youdo-6", "c": {"k": "fractionbar", "den": 5, "shaded": 1}, "kind": "most", "eq": "Greater:30%", "a": "Dana. 1/5 = 20/100 = 20%, and 30% > 20%."},
  {"l": "g4-fraction-of-an-amount", "s": 11, "p": null, "key": "wedo-2", "c": {"k": "fractionbar", "den": 5, "shaded": 2}, "kind": "of-amount", "eq": "2/5of20 = 8", "a": "No. Divide by the denominator 5: 20 ÷ 5 = 4. Then × 2: 8."},
  {"l": "g4-convert-mixed-numbers-to-improper-fractions", "s": 7, "p": null, "key": "ido-0", "c": {"k": "fractionbar", "den": 2, "shaded": 6}, "kind": "to-improper", "eq": "3 = 6/2", "a": "6 halves. 3 = 6/2"},
  {"l": "g2-partition-the-whole", "s": 19, "p": 1, "key": "youdo-1", "c": {"k": "fractionbar", "den": 9, "shaded": 3}, "kind": "make-whole", "eq": "3/9 + 6/9 = 1", "a": "6/9"},
  {"l": "g4-equivalent-fractions-and-decimals-tenths", "s": 18, "p": null, "key": "youdo-4", "c": {"k": "fractionbar", "den": 10, "shaded": 5}, "kind": "claim", "eq": "1/10=0.1", "a": "True. True. False ( 5/10 = 0.5)."},
  {"l": "g4-equivalent-fractions-and-decimals", "s": 23, "p": null, "key": "youdo-5", "c": {"k": "fractionbar", "den": 10, "shaded": 5}, "kind": "decimal", "eq": "0.5 = 5/10", "a": "5/10 = 1/2"},
  {"l": "g3-equivalent-fractions-on-a-number-line", "s": 25, "p": null, "key": "wedo-2", "c": {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": true}, "kind": "pick", "eq": "2/8is equal to1/4", "a": "2/8"},
  {"l": "g4-decompose-a-fraction-into-a-sum-of-fractions-equations-and-drawings", "s": 7, "p": null, "key": "ido-0", "c": {"k": "fractionbar", "den": 8, "shaded": 3}, "kind": "decompose", "eq": "3/8 = 1/8 + 1/8 + 1/8", "a": "3/8 = 1/8 + 1/8 + 1/8 and 3/8 = 1/8 + 2/8"},
  {"l": "g3-tenths-as-fractions", "s": 9, "p": null, "key": "ido-2", "c": {"k": "fractionbar", "den": 10, "shaded": 10, "bars": 1}, "kind": "arrow", "eq": "Missing numbers = 3/106/109/10", "a": "3/10 · 6/10 · 9/10 · then 10/10 = 1"},
  {"l": "g4-multiply-a-unit-fraction-by-an-integer", "s": 22, "p": null, "key": "youdo-7", "c": {"k": "fractionbar", "den": 4, "shaded": 4}, "kind": "find-whole", "eq": "1/4of4 = 1", "a": "9 - 5 = 4 pieces. 4 × 1/4 = 4/4 = 1 m."},
  {"l": "g3-understand-the-whole", "s": 7, "p": null, "key": "ido-0", "c": {"k": "fractionbar", "den": 4, "shaded": 0}, "kind": "each-part", "eq": "Each part = 1/4", "a": "4 equal parts. Each part is 1/4 ."},
  {"l": "g3-compare-and-order-non-unit-fractions", "s": 9, "p": null, "key": "ido-2", "c": {"k": "fractionbar", "den": 9, "shaded": 0, "labelParts": true}, "kind": "order", "eq": "Smallest first:1/93/95/98/9", "a": "1/9 , 3/9 , 5/9 , 8/9"},
  {"l": "g1-tell-the-time-to-5-minutes", "s": 1, "p": 3, "key": "warm-3", "c": {"k": "fractionbar", "den": 2, "shaded": 1}, "kind": "shade", "eq": "Show1/2✓", "a": "1 part of 2 colored"},
  {"l": "g3-tenths-as-fractions", "s": 22, "p": null, "key": "youdo-5", "c": {"k": "fractionbar", "den": 10, "shaded": 4, "bars": 1}, "kind": "find-shape", "eq": "Show4/10✓", "a": "A and C. B has 10 parts, but they are not equal."},
  {"l": "g3-partition-a-mixed-number", "s": 19, "p": 3, "key": "youdo-3", "c": {"k": "fractionbar", "den": 9, "shaded": 52, "bars": 6}, "kind": "missing", "eq": "3 + 2 7/9 = 5 7/9", "a": "2 7/9"},
  {"l": "g2-subtract-fractions", "s": 23, "p": null, "key": "youdo-7", "c": {"k": "fractionbar", "den": 8, "shaded": 8}, "kind": "sub-whole", "eq": "1 - 3/8 = 5/8", "a": "5/8"},
  {"l": "g1-o-clock-and-half-past", "s": 1, "p": 1, "key": "warm-1", "c": {"k": "fractionbar", "den": 4, "shaded": 1}, "kind": "is-shaded", "eq": "Shaded = 1/4", "a": "yes"},
  {"l": "g1-equal-and-unequal-parts", "s": 8, "p": null, "key": "ido-1", "c": {"k": "fractionbar", "den": 4, "shaded": 1}, "kind": "equal", "eq": "The parts areequal", "a": "Equal. 4 equal parts."},
  {"l": "g1-count-in-fractions-up-to-a-whole", "s": 10, "p": null, "key": "wedo-1", "c": {"k": "fractionbar", "den": 4, "shaded": 3, "bars": 1}, "kind": "count", "eq": "Count in fourths:3/4", "a": "3/4"},
  {"l": "g1-unit-fractions", "s": 12, "p": null, "key": "wedo-2", "c": {"k": "fractionbar", "den": 4, "shaded": 1}, "kind": "unit", "eq": "1/4isa unit fraction", "a": "Yes. 1 part of 4 equal parts. 1 is on top."},
  {"l": "g1-recognise-a-third", "s": 18, "p": null, "key": "youdo-4", "c": {"k": "fractionbar", "den": 4, "shaded": 1}, "kind": "parts", "eq": "Equal parts = 4", "a": "fourths (4 equal parts)"},
  {"l": "g4-equivalent-fractions-and-decimals", "s": 8, "p": null, "key": "ido-1", "c": {"k": "fractionbar", "den": 4, "shaded": 1}, "kind": "convert", "eq": "1/4 = 0.25", "a": "0.25"},
  {"l": "g3-number-lines-with-mixed-numbers", "s": 22, "p": null, "key": "youdo-4", "c": {"k": "fractionbar", "den": 3, "bars": 2, "labelParts": true}, "kind": "mark", "eq": "Mark3 1/3and4 2/3✓", "a": "Arrows at the 1st mark after 3 and the 2nd mark after 4."},
  {"l": "g2-understand-the-denominators-of-unit-fractions", "s": 17, "p": 1, "key": "youdo-1", "c": {"k": "fractionbar", "den": 5, "shaded": 1}, "kind": "top-bottom", "eq": "Denominator of1/5 = 5", "a": "Denominator 5"},
  {"l": "g3-understand-the-whole", "s": 21, "p": null, "key": "youdo-7", "c": {"k": "fractionbar", "den": 4, "shaded": 4}, "kind": "whole", "eq": "1 whole = 4fourths", "a": "4/4 is all 4 parts: 1 whole."},
  {"l": "g4-subtract-fractions", "s": 23, "p": null, "key": "youdo-7", "c": {"k": "fractionbar", "den": 12, "shaded": 9}, "kind": "took", "eq": "3/4 - 4/12 = 5/12", "a": "4/12 ( 3/4 = 9/12 ; 9/12 - 4/12 = 5/12 )"},
  {"l": "g4-convert-improper-fractions-to-mixed-numbers", "s": 20, "p": 1, "key": "youdo-1", "c": {"k": "fractionbar", "den": 5, "shaded": 12, "bars": 3}, "kind": "name-more", "eq": "Shaded = 12/5 = 2 2/5", "a": "12/5 = 2 2/5"},
  {"l": "g1-equal-and-unequal-parts", "s": 13, "p": null, "key": "wedo-3", "c": {"k": "fractionbar", "den": 2}, "kind": "cut", "eq": "2 equal parts, each is1/2", "a": "One line down the middle, across the middle, or corner to co"},
  {"l": "g3-fractions-on-a-number-line", "s": 23, "p": null, "key": "exit-1", "c": {"k": "fractionbar", "den": 5, "shaded": 0, "labelParts": true}, "kind": "lines", "eq": "5 equal parts = 4lines inside", "a": "4 marks"},
  {"l": "g2-understand-the-numerators-of-non-unit-fractions", "s": 12, "p": null, "key": "wedo-2", "c": {"k": "fractionbar", "den": 4, "shaded": 3}, "kind": "groups", "eq": "3/4 = 3 * 1/4", "a": "3"},
  {"l": "g3-understand-improper-fractions", "s": 10, "p": null, "key": "wedo-0", "c": {"k": "fractionbar", "den": 3, "shaded": 12, "bars": 4}, "kind": "divide-whole", "eq": "4 / 1/3 = 12", "a": "12 thirds: 12/3"},
  {"l": "g2-unit-fractions-of-a-set-of-objects", "s": 1, "p": 1, "key": "warm-1", "c": {"k": "fractioncircles", "den": 3, "shaded": 1}, "kind": "name", "eq": "Shaded = 1/3", "a": "1 third"},
  {"l": "g2-add-fractions", "s": 7, "p": null, "key": "ido-0", "c": {"k": "fractioncircles", "den": 7, "shaded": 3}, "kind": "add", "eq": "1/7 + 2/7 = 3/7", "a": "3 sevenths"},
  {"l": "g2-subtract-fractions", "s": 16, "p": 0, "key": "youdo-0", "c": {"k": "fractioncircles", "den": 5, "shaded": 3}, "kind": "sub", "eq": "3/5 - 1/5 = 2/5", "a": "2/5"},
  {"l": "g3-subtract-from-whole-amounts", "s": 18, "p": 1, "key": "youdo-1", "c": {"k": "fractioncircles", "den": 3, "shaded": 6}, "kind": "sub-whole", "eq": "2 - 2/3 = 4/3 = 1 1/3", "a": "1 1/3"},
  {"l": "g2-partition-the-whole", "s": 19, "p": 0, "key": "youdo-0", "c": {"k": "fractioncircles", "den": 6, "shaded": 4}, "kind": "make-whole", "eq": "4/6 + 2/6 = 1", "a": "2/6"},
  {"l": "g1-recognise-the-equivalence-of-a-half-and-two-quarters", "s": 19, "p": null, "key": "youdo-1", "c": {"k": "fractioncircles", "den": 4, "shaded": 2}, "kind": "shade", "eq": "Show2/4✓", "a": "Color any 2 of the 4 parts."},
  {"l": "g2-understand-the-denominators-of-unit-fractions", "s": 21, "p": null, "key": "youdo-4", "c": {"k": "fractioncircles", "den": 6, "shaded": 1}, "kind": "top-bottom", "eq": "Denominator of1/6 = 6", "a": "c) 6"},
  {"l": "g1-count-money-pounds-notes-and-coins-us-dollars-cents", "s": 1, "p": 1, "key": "warm-1", "c": {"k": "fractioncircles", "den": 4, "shaded": 3}, "kind": "find-shape", "eq": "Show3/4✓", "a": "A"},
  {"l": "g2-recognise-and-describe-2d-shapes", "s": 1, "p": 2, "key": "warm-2", "c": {"k": "fractioncircles", "den": 2, "shaded": 1}, "kind": "is-shaded", "eq": "Shaded = 1/2", "a": "Yes"},
  {"l": "g2-apply-number-bonds-within-10", "s": 1, "p": 2, "key": "warm-2", "c": {"k": "fractioncircles", "den": 4, "shaded": 1}, "kind": "parts", "eq": "Equal parts = 4", "a": "fourths"},
  {"l": "g1-count-in-fractions-up-to-a-whole", "s": 10, "p": null, "key": "wedo-1", "c": {"k": "fractioncircles", "den": 4, "shaded": 3}, "kind": "count", "eq": "Count in fourths:3/4", "a": "3/4"},
  {"l": "g2-equivalent-fractions-as-bar-models", "s": 21, "p": null, "key": "youdo-4", "c": {"k": "fractioncircles", "den": 10, "shaded": 2}, "kind": "claim", "eq": "1/4>2/10", "a": "is not ( 2/10 is less than 1/4 )"},
  {"l": "g4-compare-fractions-less-than-1", "s": 11, "p": null, "key": "wedo-1", "c": {"k": "fractionstrips", "dens": [1, 4, 10], "line": "3/4"}, "kind": "compare", "eq": "3/103/4", "a": "3/10 < 3/4"},
  {"l": "g2-equivalent-fractions-as-bar-models", "s": 18, "p": 1, "key": "youdo-1", "c": {"k": "fractionstrips", "dens": [1, 3, 6], "shade": {"3": 1}}, "kind": "equiv", "eq": "1/3 = 2/6", "a": "2/6"},
  {"l": "g2-add-fractions", "s": 16, "p": 0, "key": "youdo-0", "c": {"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 2}}, "kind": "add", "eq": "1/3 + 1/3 = 2/3", "a": "2 thirds"},
  {"l": "g4-perimeter-of-rectilinear-shapes", "s": 1, "p": 3, "key": "warm-3", "c": {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 5}}, "kind": "most", "eq": "Greater:5/8", "a": "58"},
  {"l": "g5-add-and-subtract-any-two-fractions", "s": 12, "p": null, "key": "wedo-2", "c": {"k": "fractionstrips", "dens": [1, 3, 4, 12]}, "kind": "add-unlike", "eq": "1/4 + 1/3 = 7/12", "a": "No. 3/12 + 4/12 = 7/12 . Bilal added the denominators."},
  {"l": "g4-order-fractions-less-than-1", "s": 8, "p": null, "key": "ido-1", "c": {"k": "fractionstrips", "dens": [1, 7, 9, 12], "line": "5/7"}, "kind": "order", "eq": "Greatest first:5/75/95/12", "a": "5/7 , 5/9 , 5/12"},
  {"l": "g1-non-unit-fractions", "s": 11, "p": null, "key": "wedo-1", "c": {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 2}}, "kind": "name", "eq": "Shaded = 2/4", "a": "2/4"},
  {"l": "g4-multiply-a-unit-fraction-by-an-integer", "s": 17, "p": 3, "key": "youdo-6", "c": {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}, "kind": "multiply", "eq": "3 * 2/5 = 6/5 = 1 1/5", "a": "6/5 = 1 1/5"},
  {"l": "g4-decompose-a-fraction-into-a-sum-of-fractions-equations-and-drawings", "s": 18, "p": 3, "key": "youdo-6", "c": {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}, "kind": "decompose", "eq": "2 3/5 = 5/5 + 5/5 + 3/5", "a": "2 3/5 = 5/5 + 5/5 + 3/5"},
  {"l": "g3-subtract-two-fractions", "s": 11, "p": null, "key": "wedo-1", "c": {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 9}}, "kind": "sub", "eq": "9/10 - 3/10 = 6/10", "a": "6 tenths"},
  {"l": "g2-equivalent-fractions-as-bar-models", "s": 13, "p": null, "key": "wedo-3", "c": {"k": "fractionstrips", "dens": [1, 4, 5], "shade": {"4": 2, "5": 2}}, "kind": "claim", "eq": "2/52/4", "a": "I do not agree. The shaded amounts are different."},
  {"l": "g2-compare-and-order-non-unit-fractions", "s": 21, "p": null, "key": "youdo-5", "c": {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 3}}, "kind": "pick", "eq": "5/8 , 7/8are greater than3/8", "a": "5/8 and 7/8"},
  {"l": "g5-compare-and-order-numerator", "s": 27, "p": null, "key": "youdo-11", "c": {"k": "fractionlines", "dens": [4, 11], "to": 1, "marks": ["3/4", "6/11"]}, "kind": "compare", "eq": "3/4>6/11", "a": "3/4 = 6/8 ; 6/8 > 6/11 , so 3/4 > 6/11"},
  {"l": "g2-equivalent-fractions-as-bar-models", "s": 8, "p": null, "key": "ido-1", "c": {"k": "fractionlines", "dens": [2, 8], "marks": ["1/2"]}, "kind": "equiv", "eq": "1/2 = 4/8", "a": "1/2 = 4/8"},
  {"l": "g5-add-and-subtract-any-two-fractions", "s": 10, "p": null, "key": "wedo-0", "c": {"k": "fractionlines", "dens": [3, 5], "to": 1}, "kind": "add-unlike", "eq": "2/3 + 1/5 = 13/15", "a": "2/3 = 10/15 ; 1/5 = 3/15 ; 10/15 + 3/15 = 13/15"},
  {"l": "g4-subtract-fractions", "s": 7, "p": null, "key": "ido-0", "c": {"k": "fractionlines", "dens": [4, 8], "to": 1, "marks": [{"den": 8, "num": 6}, {"den": 8, "num": 3}]}, "kind": "sub-unlike", "eq": "3/4 - 3/8 = 3/8", "a": "3/4 = 6/8 ; 6/8 - 3/8 = 3/8"},
  {"l": "g2-compare-and-order-unit-fractions", "s": 23, "p": null, "key": "exit-1", "c": {"k": "fractionlines", "dens": [2, 3, 7, 9]}, "kind": "order", "eq": "Smallest first:1/91/71/31/2", "a": "1/9 , 1/7 , 1/3 , 1/2"},
  {"l": "g5-compare-and-order-denominator", "s": 22, "p": 6, "key": "youdo-6", "c": {"k": "fractionlines", "dens": [5, 6], "to": 1, "marks": ["5/6", "4/5"]}, "kind": "most", "eq": "Greater:5/6", "a": "25/30 > 24/30 . Amir eats more."},
  {"l": "g4-regular-and-irregular-polygons", "s": 1, "p": 2, "key": "warm-2", "c": {"k": "fractionlines", "dens": [2, 4, 3], "marks": ["1/2", "2/4"]}, "kind": "pick", "eq": "2/4is equal to1/2", "a": "24"},
  {"l": "g4-find-fractions-equivalent-to-a-non-unit-fraction", "s": 24, "p": null, "key": "exit-1", "c": {"k": "fractionlines", "dens": [3, 12], "marks": ["2/3"]}, "kind": "claim", "eq": "8/1210/14", "a": "No. You must multiply or divide, not add. 8/12 = 2/3 but 10/"},
  {"l": "g4-order-fractions-less-than-1", "s": 22, "p": null, "key": "youdo-5", "c": {"k": "fractionlines", "dens": [16, 4, 8, 2], "marks": ["13/16", "3/4", "5/8", "1/2"]}, "kind": "shade", "eq": "Show3/4✓", "a": "3/4 = 12/16 , 5/8 = 10/16 , 1/2 = 8/16 , so 13/16 , 3/4 , 5/"},
  {"l": "g4-add-and-subtract-fractions-with-the-same-denominator", "s": 21, "p": null, "key": "youdo-4", "c": {"k": "fractionlines", "dens": [4, 8], "to": 2, "marks": ["3/8", "13/8", "7/8"]}, "kind": "missing", "eq": "3/8 + 10/8 = 13/8", "a": "10 ( 3/8 + 10/8 = 13/8 ) and 6 ( 13/8 - 6/8 = 7/8 )"},
  {"l": "g3-understand-the-numerators-of-non-unit-fractions", "s": 24, "p": null, "key": "youdo-7", "c": {"k": "partition", "shape": "circle", "parts": 6, "shade": 3}, "kind": "name", "eq": "Shaded = 3/6", "a": "3/6 and 3/4 . Same: the numerator is 3. Different: the denom"},
  {"l": "g3-partition-shapes-into-equal-areas", "s": 12, "p": null, "key": "wedo-2", "c": {"k": "partition", "shape": "rectangle", "parts": 4, "ways": 2}, "kind": "equal", "eq": "The parts areequal", "a": "Equal: 4 squares each. Each part is 1/4 of the area."},
  {"l": "g1-recognise-a-half", "s": 7, "p": null, "key": "ido-0", "c": {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, "kind": "is-shaded", "eq": "Shaded = 1/2", "a": "Yes. 1 of 2 equal parts."},
  {"l": "g3-understand-the-whole", "s": 24, "p": null, "key": "youdo-2", "c": {"k": "partition", "shape": "rectangle", "parts": 4}, "kind": "find-shape", "eq": "The parts areequal", "a": "A and C"},
  {"l": "g3-understand-the-numerators-of-non-unit-fractions", "s": 11, "p": null, "key": "wedo-1", "c": {"k": "partition", "shape": "rectangle", "parts": 8, "shade": 3}, "kind": "shade", "eq": "Show3/8✓", "a": "Any 3 of the 8 parts shaded."},
  {"l": "g2-understand-the-whole", "s": 13, "p": null, "key": "wedo-3", "c": {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, "kind": "make-whole", "eq": "1/2 + 1/2 = 1", "a": "1 half"},
  {"l": "g3-partition-shapes-into-equal-areas", "s": 18, "p": 2, "key": "youdo-3", "c": {"k": "partition", "shape": "rectangle", "parts": 2, "ways": 2}, "kind": "each-part", "eq": "Each part = 1/3", "a": "Equal: 4 squares each. 3 equal parts: each is 1/3 of the are"},
  {"l": "g1-unit-fractions", "s": 12, "p": null, "key": "wedo-2", "c": {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, "kind": "unit", "eq": "1/4isa unit fraction", "a": "Yes. 1 part of 4 equal parts. 1 is on top."},
  {"l": "g2-apply-number-bonds-within-10", "s": 1, "p": 2, "key": "warm-2", "c": {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, "kind": "parts", "eq": "Equal parts = 4", "a": "fourths"},
  {"l": "g4-subtract-from-a-mixed-number", "s": 10, "p": null, "key": "wedo-0", "c": {"k": "mixedfrac", "whole": 3, "num": 4, "den": 5, "shape": "square"}, "kind": "sub", "eq": "3 4/5 - 2 = 1 4/5", "a": "3 - 2 = 1; 1 4/5"},
  {"l": "g3-convert-improper-fractions-to-mixed-numbers", "s": 8, "p": null, "key": "ido-1", "c": {"k": "mixedfrac", "num": 15, "den": 4, "show": "improper"}, "kind": "to-mixed", "eq": "15/4 = 3 3/4", "a": "3 and 3 fourths"},
  {"l": "g5-add-mixed-numbers", "s": 7, "p": null, "key": "ido-0", "c": {"k": "mixedfrac", "whole": 3, "num": 5, "den": 6, "shape": "square"}, "kind": "add-unlike", "eq": "2 1/3 + 1 1/2 = 3 5/6", "a": "1/3 = 2/6 ; 1/2 = 3/6 ; 2 + 1 = 3; 2/6 + 3/6 = 5/6 ; 3 5/6"},
  {"l": "g4-subtract-from-a-mixed-number", "s": 9, "p": null, "key": "ido-2", "c": {"k": "mixedfrac", "whole": 1, "num": 6, "den": 8, "shape": "square"}, "kind": "sub-unlike", "eq": "1 3/4 - 5/8 = 1 1/8", "a": "3/4 = 6/8 ; 6/8 - 5/8 = 1/8 ; 1 1/8"},
  {"l": "g3-convert-mixed-numbers-to-improper-fractions", "s": 26, "p": null, "key": "wedo-2", "c": {"k": "mixedfrac", "whole": 2, "num": 1, "den": 3, "show": "mixed"}, "kind": "to-improper", "eq": "2 1/3 = 7/3", "a": "Neither. 2 wholes = 6 thirds, add 1 more third: 7/3 ."},
  {"l": "g4-multiply-a-mixed-number-by-an-integer", "s": 26, "p": null, "key": "wedo-3", "c": {"k": "mixedfrac", "num": 9, "den": 8}, "kind": "multiply", "eq": "3 * 1 3/8 = 4 1/8", "a": "b) 4 1/8 (3 + 9/8 = 3 + 1 1/8 )"},
  {"l": "g4-add-and-subtract-fractions-with-the-same-denominator", "s": 22, "p": null, "key": "youdo-5", "c": {"k": "mixedfrac", "num": 17, "den": 9}, "kind": "add", "eq": "7/9 + 2/9 + 8/9 = 17/9 = 1 8/9", "a": "17/9 = 1 8/9 and 16/5 = 3 1/5"},
  {"l": "g3-count-beyond-1", "s": 10, "p": null, "key": "wedo-0", "c": {"k": "mixedfrac", "whole": 1, "num": 1, "den": 3}, "kind": "arrow", "eq": "Missing numbers = 1 1/31 2/3", "a": "1 1/3 , 1 2/3"},
  {"l": "g3-compare-and-order-mixed-numbers", "s": 7, "p": null, "key": "ido-0", "c": {"k": "mixedfrac", "whole": 2, "num": 1, "den": 3}, "kind": "compare", "eq": "2 1/3>1 2/3", "a": "2 1/3 > 1 2/3"},
  {"l": "g4-add-fractions-with-total-greater-than-1", "s": 23, "p": null, "key": "youdo-7", "c": {"k": "mixedfrac", "whole": 1, "num": 2, "den": 9, "shape": "square"}, "kind": "missing", "eq": "2/3 + 5/9 = 1 2/9", "a": "5 ( 2/3 = 6/9 ; 6/9 + 5/9 = 11/9 = 1 2/9 )"},
  {"l": "g4-convert-improper-fractions-to-mixed-numbers", "s": 20, "p": 1, "key": "youdo-1", "c": {"k": "mixedfrac", "num": 12, "den": 5}, "kind": "name-more", "eq": "Shaded = 12/5 = 2 2/5", "a": "12/5 = 2 2/5"},
  {"l": "g3-count-beyond-1", "s": 17, "p": 1, "key": "youdo-3", "c": {"k": "mixedfrac", "whole": 2, "num": 2, "den": 5}, "kind": "count", "eq": "Count in fifths:1 4/52 1/5", "a": "1 4/5 and 2 1/5"},
  {"l": "g3-compare-and-order-mixed-numbers", "s": 12, "p": null, "key": "wedo-2", "c": {"k": "mixedfrac", "whole": 2, "num": 3, "den": 4, "show": "mixed"}, "kind": "mark", "eq": "Mark2 3/4and1 1/4and2 1/4✓", "a": "1 1/4 is 1 step after 1; 2 1/4 is 1 step after 2; 2 3/4 is 3"},
  {"l": "g3-convert-mixed-numbers-to-improper-fractions", "s": 24, "p": null, "key": "exit-1", "c": {"k": "mixedfrac", "whole": 3, "num": 1, "den": 4, "show": "mixed"}, "kind": "claim", "eq": "3 1/4>5/4", "a": "No. 3 wholes = 12 fourths, + 1 = 13 fourths"},
  {"l": "g4-thousandths-on-a-place-value-chart", "s": 9, "p": null, "key": "wedo-0", "c": {"k": "decimalgrid", "shaded": 1}, "kind": "decimal", "eq": "10 thousandths = 0.010", "a": "1. 0.01 (or 0.010)."},
  {"l": "g3-make-a-whole-with-tenths", "s": 12, "p": null, "key": "wedo-3", "c": {"k": "decimalgrid", "grid": 10, "shaded": 2}, "kind": "make-whole", "eq": "0.2 + 0.8 = 1", "a": "Shaded 0.2. Not shaded 0.8."},
  {"l": "g4-millimetres-and-millilitres", "s": 1, "p": 2, "key": "warm-2", "c": {"k": "decimalgrid", "shaded": 40}, "kind": "compare", "eq": "0.4=0.40", "a": "="},
  {"l": "g4-add-tenths-and-hundredths-rename-tenths-as-hundredths", "s": 12, "p": null, "key": "wedo-2", "c": {"k": "decimalgrid", "shaded": 10, "shaded2": 9, "show": "hidden"}, "kind": "add-unlike", "eq": "9/100 + 1/10 = 19/100", "a": "9/100 + 10/100 = 19/100"},
  {"l": "g4-equivalent-fractions-decimals-and-percentages", "s": 19, "p": null, "key": "youdo-5", "c": {"k": "decimalgrid", "grid": 100, "shaded": 20}, "kind": "claim", "eq": "1/5>0.15", "a": "False ( 1/5 = 0.2). True. True."},
  {"l": "g4-add-decimals-with-the-same-number-of-decimal-places", "s": 8, "p": null, "key": "ido-1", "c": {"k": "decimalgrid", "shaded": 85, "shaded2": 26, "show": "hidden"}, "kind": "add", "eq": "0.85 + 0.26 = 1.11", "a": "1.11"},
  {"l": "g3-hundredths-as-fractions", "s": 16, "p": 2, "key": "youdo-3", "c": {"k": "decimalgrid", "shaded": 70}, "kind": "equiv", "eq": "7/10 = 70/100", "a": "7/10 = 70/100 . 80/100 = 8/10 ."},
  {"l": "g4-understand-and-use-degrees", "s": 1, "p": 2, "key": "warm-2", "c": {"k": "decimalgrid", "grid": 100, "shaded": 63}, "kind": "most", "eq": "Greater:0.7", "a": "0.7"},
  {"l": "g4-equivalent-fractions-decimals-and-percentages", "s": 18, "p": null, "key": "youdo-4", "c": {"k": "decimalgrid", "grid": 100, "shaded": 75}, "kind": "pick", "eq": "0.75 , 75% , 75/100are equal to3/4", "a": "0.75, 75% and 75/100 ."},
  {"l": "g4-subtract-decimals-with-the-same-number-of-decimal-places", "s": 19, "p": 2, "key": "youdo-2", "c": {"k": "decimalgrid", "grid": 10, "shaded": 8}, "kind": "sub", "eq": "0.8 - 0.5 = 0.3", "a": "0.3"},
  {"l": "g3-halves-and-quarters-as-decimals", "s": 17, "p": 0, "key": "youdo-0", "c": {"k": "decimalgrid", "shaded": 25}, "kind": "convert", "eq": "1/4 = 0.25", "a": "25 squares shaded. 0.25."},
  {"l": "g3-hundredths-on-a-place-value-chart", "s": 21, "p": 4, "key": "youdo-4", "c": {"k": "decimalgrid", "grid": 100, "shaded": 47}, "kind": "missing", "eq": "0.07 + 0.40 = 0.47", "a": "0.4"},
  {"l": "g4-percentages-as-decimals", "s": 22, "p": null, "key": "youdo-4", "c": {"k": "decimalgrid", "shaded": 13}, "kind": "order", "eq": "Smallest first:0.0313%30%0.33", "a": "0.03 (3%), 13%, 30%, 0.33 (33%)."},
  {"l": "g3-tenths-as-decimals", "s": 9, "p": null, "key": "ido-2", "c": {"k": "decimalgrid", "grid": 10, "shaded": 3}, "kind": "arrow", "eq": "Arrow = 0.3", "a": "0.3"},
  {"l": "g4-percentages-as-decimals", "s": 8, "p": null, "key": "ido-1", "c": {"k": "percentgrid", "shaded": 45}, "kind": "decimal", "eq": "Shaded = 45%", "a": "45. 45% = 0.45."},
  {"l": "g4-equivalent-fractions-decimals-and-percentages", "s": 14, "p": 1, "key": "youdo-3", "c": {"k": "percentgrid", "shaded": 80}, "kind": "pick", "eq": "0.8is equal to4/5", "a": "c) 0.8"},
  {"l": "g4-percentages-as-fractions", "s": 9, "p": null, "key": "wedo-0", "c": {"k": "percentgrid", "shaded": 41}, "kind": "compare", "eq": "41%=41/100", "a": "41/100 . 41% = 41/100 (=)."},
  {"l": "g4-percentages-as-fractions", "s": 20, "p": null, "key": "youdo-2", "c": {"k": "percentgrid", "shaded": 90}, "kind": "equiv", "eq": "9/10 = 90/100", "a": "9/10 = 90/100 = 90%"},
  {"l": "g4-percentages-as-fractions", "s": 16, "p": 2, "key": "youdo-6", "c": {"k": "percentgrid", "shaded": 20}, "kind": "most", "eq": "Greater:30%", "a": "Dana. 1/5 = 20/100 = 20%, and 30% > 20%."},
  {"l": "g4-thousandths-as-fractions", "s": 23, "p": null, "key": "exit-1", "c": {"k": "thousandgrid", "shaded": 7}, "kind": "compare", "eq": "1/100>7/1000", "a": "1/100 , because 1/100 = 10/1000 and 10/1000 > 7/1000"},
  {"l": "g4-thousandths-as-decimals", "s": 7, "p": null, "key": "ido-0", "c": {"k": "thousandgrid", "shaded": 434}, "kind": "decimal", "eq": "Shaded = 0.434", "a": "0.434 (4 tenths, 3 hundredths, 4 thousandths)"},
  {"l": "g4-thousandths-as-decimals", "s": 10, "p": null, "key": "wedo-1", "c": {"k": "thousandgrid", "shaded": 137}, "kind": "missing", "eq": "0.1 + 0.02 + 0.017 = 0.137", "a": "0.017"},
  {"l": "g4-thousandths-as-decimals", "s": 20, "p": null, "key": "youdo-4", "c": {"k": "thousandgrid", "shaded": 207}, "kind": "add-unlike", "eq": "2 + 7/100 + 1/1000 = 2071/1000 = 2.071", "a": "2.071. 0.207."},
  {"l": "g4-thousandths-as-fractions", "s": 18, "p": 3, "key": "youdo-6", "c": {"k": "thousandgrid", "shaded": 7}, "kind": "claim", "eq": "4/10=400/1000", "a": "True. False ( 1/100 = 10/1000 > 7/1000 )."}
];
let ok = 0, bad = 0; const no = (t, m) => { bad++; console.log('  ✗', t, m); }, yes = () => { ok++; };
// "3/4 = 6/8", "2 × 4 = 8", "2 1/3 > 1 2/3": every number sentence in the words
const NUM = '(?:\\d+ \\d+\\/\\d+|\\d+\\/\\d+|\\d[\\d,]*(?:\\.\\d+)?%?)', SUM = new RegExp(`${NUM}(?: [+\\-×÷=<>] ${NUM})+`, 'g');
const val = t => { const p = /%$/.test(t); t = t.replace(/,/g, '').replace('%', ''); const m = t.match(/^(?:(\d+) )?(\d+)\/(\d+)$/); const v = m ? +(m[1] || 0) + m[2] / m[3] : +t; return p ? v / 100 : v; };
function side(t) { const L = t.split(/ ([+\-×÷]) /); let v = [val(L[0])], add = []; for (let i = 1; i < L.length; i += 2) { const b = val(L[i + 1]); if (L[i] === '×') v[v.length - 1] *= b; else if (L[i] === '÷') v[v.length - 1] /= b; else v.push(L[i] === '-' ? -b : b); } return v.reduce((a, b) => a + b, 0); }
function sums(text) { const out = []; for (const m of text.replace(/−/g, '-').matchAll(SUM)) { const after = text.slice(m.index + m[0].length, m.index + m[0].length + 12); if (/^ (with|is false)/.test(after)) continue; const P = m[0].split(/ ([=<>]) /); for (let i = 1; i < P.length; i += 2) { const a = side(P[i - 1]), b = side(P[i + 1]), r = P[i] === '=' ? Math.abs(a - b) < 1e-6 : P[i] === '<' ? a < b - 1e-9 : a > b + 1e-9; if (!r) out.push(m[0]); } } return out; }
(async () => {
  const L = S.filter(x => !ONLY || x.kind === ONLY || x.c.k === ONLY), by = {}; L.forEach(x => (by[x.l] = by[x.l] || []).push(x));
  const b = await chromium.launch(); let n = 0;
  for (const l in by) {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }), p = await ctx.newPage(), errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 160)));
    await ctx.addInitScript(() => { localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); localStorage.setItem('awsajPlayer:tk:mode', '"show"'); });
    await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    await p.goto(`http://127.0.0.1:${PORT}/lessons/${l}/index.html?layout=aplus&bar=simple`, { waitUntil: 'domcontentloaded' });
    await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready, null, { timeout: 30000 }); await p.waitForTimeout(250);
    for (const x of by[l]) {
      const t = `${x.c.k} ${x.kind} ${l} ${x.key}:`; n++;
      const r = await p.evaluate(async x => {
        const sl = ms => new Promise(r => setTimeout(r, ms)); AwsajTK.live().forEach(c => { const q = c.win && c.win.querySelector('.close,.pclose,.apx,[aria-label="Close"]'); if (q) q.click(); }); await sl(60);
        AwsajPlayer.nav.go(x.s, x.p != null ? x.p : -1); await sl(300); const cp = AwsajPlayer.currentProblem(); if (!cp || cp.key !== x.key) await sl(500);
        localStorage.setItem('awsajPlayer:tk:mode', '"show"'); AwsajAplus.openTool(AwsajPlayer.toolSwap(Object.assign({}, x.c))); await sl(600);
        const c = AwsajTK.live().filter(c => c.root.isConnected).pop(); if (!c) return { none: 'no tool' }; if (!c.dplan) return { none: 'no Show me' };
        const flat = h => { const d = document.createElement('div'); d.innerHTML = h; d.querySelectorAll('.fr').forEach(f => { f.textContent = ' ' + [...f.children].map(k => k.textContent).join('/') + ' '; }); return d.textContent.replace(/\u200a/g, ' ').replace(/\s+/g, ' ').replace(/ ([.,:;)])/g, '$1').trim(); };
        const own = !(c.dplan.steps[0].run && c.dplan.kind), out = { kind: c.dplan.kind || '', own, n: c.dplan.steps.length, eq: flat(c.dplan.eq(true)), steps: [] };
        for (let s = 1; s <= out.n; s++) {
          if (s > 1) { const q = c.v.dm.querySelector('[data-dm="next"]'); if (q) q.click(); } await sl(160);
          if (c.hop && c.hop.stop) c.hop.stop(); await sl(40);
          const svg = c.v.box.querySelector('svg'), R = svg.getBoundingClientRect(), H = c.v.host.getBoundingClientRect(), o = [], T = [...svg.querySelectorAll('text')].filter(e => e.textContent.trim()).map(e => [e.textContent, e.getBoundingClientRect()]);
          T.forEach(([w, q]) => { if (q.left < R.left - 2 || q.right > R.right + 2 || q.top < R.top - 3 || q.bottom > R.bottom + 3) o.push('out: ' + w); });
          for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) { const A = T[i][1], B = T[j][1], w = Math.min(A.right, B.right) - Math.max(A.left, B.left), h = Math.min(A.bottom, B.bottom) - Math.max(A.top, B.top); if (w > 3 && h > Math.min(A.height, B.height) * 0.35) o.push('overlap: ' + T[i][0] + ' / ' + T[j][0]); }
          if (R.bottom > H.bottom + 3 || R.right > H.right + 3) o.push('picture past its room');
          const edge = q => { const e = svg.querySelector(`[data-id="e${q}_0"]`); return e ? Math.round(e.getBoundingClientRect().width) : 0; }, E = []; for (let q = 0; edge(q); q++) E.push(edge(q));
          const still = [...svg.querySelectorAll('[data-id]')].filter(e => { const cs = getComputedStyle(e); return +cs.opacity < 0.99 || (cs.transform !== 'none' && cs.transform !== 'matrix(1, 0, 0, 1, 0, 0)'); }).length + svg.getAnimations({ subtree: true }).filter(a => a.playState === 'running').length;
          const eqEl = [...c.root.querySelectorAll('.eq-a')].filter(e => e.offsetWidth && e.textContent.trim()).length;
          out.steps.push({ say: flat(c.dplan.steps[s - 1].say), o: [...new Set(o)], E, still, eqEl, ends: !!c.v.dm.querySelector('.dm-whyl') && !!c.v.dm.querySelector('.dm-echo') });
        }
        return out;
      }, x);
      if (r.none) { no(t, r.none); continue; }
      const same = r.eq.replace(/\s/g, '') === x.eq.replace(/\s/g, '').replace(/\*/g, '×').replace(/-/g, '−'); if (r.own ? true : same || r.eq.replace(/[\s−-]/g, '') === x.eq.replace(/[\s−-]/g, '').replace(/\*/g, '×').replace(/([\d.]) ?\/ ?(\d)/g, '$1/$2')) yes(); else no(t, `says "${r.eq}", the lesson says "${x.eq}"`);
      if (r.n >= 3 && r.n <= 6) yes(); else no(t, r.n + ' steps');
      r.steps.forEach((s, i) => {
        const w = sums(s.say); if (w.length) no(t, `step ${i + 1}: ${w.join(' ; ')}`); else yes();
        if (s.o.length) no(t, `step ${i + 1}: ${s.o.slice(0, 3).join(' | ')}`); else yes();
        if (s.still) no(t, `step ${i + 1}: ${s.still} parts not at their end after stop`); else yes();
        if (new Set(s.E).size > 1) no(t, `step ${i + 1}: wholes of ${s.E.join(', ')} px`); else yes();
        const last = i === r.n - 1; if (!last && s.eqEl) no(t, `step ${i + 1}: the answer shows already`); else if (last && !s.ends) no(t, 'no Why / Class echo at the end'); else yes();
      });
      if (errs.length) { no(t, errs[0]); errs.length = 0; }
    }
    await ctx.close();
  }
  await b.close(); console.log(`${n} set-ups, ${ok} checks passed, ${bad} failed`); process.exit(bad ? 1 : 0);
})();
