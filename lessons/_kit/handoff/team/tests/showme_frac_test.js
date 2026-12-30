// Show me for the fraction tools (tk/fracplan.js): fraction bars, strips, circles, number lines, partition, mixed numbers, and the
// tenths / hundredths / thousandths grids. Real set-ups, one or more for each kind of problem.
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/showme_frac_test.js PORT [KIND or tool]
// For each: Show me opens, its answer is the lesson's answer, the answer is hidden until the last step, every sum in the words is right,
// two compared fractions have wholes of the same size, nothing runs out of the picture or overlaps, and a stopped motion leaves the
// end picture.
require('./teacher_view.js');
require('./tools_ready.js');
const PW = process.env.PW || '/opt/node-tools/node_modules/playwright';
const { chromium } = require(PW);
const PORT = process.argv[2] || 8000, ONLY = process.argv[3] || '';
const S = [
  {"l": "g4-use-known-facts-to-add-and-subtract-decimals-within-1", "s": 10, "p": null, "key": "wedo-0", "c": {"k": "decimalgrid", "grid": 100, "shaded": 2, "shaded2": 6}, "kind": "add", "eq": "0.02 + 0.06 = 0.08", "a": "0.08"},
  {"l": "g4-add-tenths-and-hundredths-rename-tenths-as-hundredths", "s": 17, "p": 0, "key": "youdo-0", "c": {"k": "decimalgrid", "shaded": 10, "shaded2": 6, "show": "hidden"}, "kind": "add-unlike", "eq": "1/10 + 6/100 = 16/100", "a": "10/100 + 6/100 = 16/100"},
  {"l": "g3-tenths-on-a-number-line", "s": 18, "p": 0, "key": "youdo-0", "c": {"k": "decimalgrid", "grid": 10, "shaded": 2}, "kind": "arrow", "eq": "Missing = 0.20.50.9", "a": "0.2; 0.5; 0.9"},
  {"l": "g4-order-and-compare-decimals-same-number-of-decimal-places", "s": 11, "p": null, "key": "wedo-2", "c": {"k": "decimalgrid", "shaded": 31}, "kind": "claim", "eq": "0.299<0.312", "a": "No. 3 tenths are more than 2 tenths, so 0.312 is greater."},
  {"l": "g4-percentages-as-fractions", "s": 9, "p": null, "key": "wedo-0", "c": {"k": "decimalgrid", "shaded": 41}, "kind": "compare", "eq": "41%=41/100", "a": "41/100 . 41% = 41/100 (=)."},
  {"l": "g5-area-and-perimeter", "s": 1, "p": 2, "key": "warm-2", "c": {"k": "decimalgrid", "shaded": 25}, "kind": "convert", "eq": "1/4 = 0.25", "a": ""},
  {"l": "g3-tenths-on-a-place-value-chart", "s": 10, "p": null, "key": "wedo-1", "c": {"k": "decimalgrid", "grid": 10, "shaded": 6}, "kind": "count", "eq": "Count in tenths:1.11.2", "a": "1, 1.1, 1.2"},
  {"l": "g4-understand-percentages", "s": 10, "p": null, "key": "wedo-1", "c": {"k": "decimalgrid", "shaded": 60}, "kind": "decimal", "eq": "Shaded = 60%", "a": "No. Each part is 10%: 60%."},
  {"l": "g3-tenths-as-fractions", "s": 8, "p": null, "key": "ido-1", "c": {"k": "decimalgrid", "grid": 10, "shaded": 1}, "kind": "each-part", "eq": "Each part = 1/10", "a": "1/10"},
  {"l": "g4-equivalent-fractions-and-decimals", "s": 7, "p": null, "key": "ido-0", "c": {"k": "decimalgrid", "shaded": 50}, "kind": "equiv", "eq": "1/2 = 50/100", "a": "50/100 = 0.5"},
  {"l": "g4-complements-to-1", "s": 18, "p": 0, "key": "exit-0", "c": {"k": "decimalgrid", "shaded": 58}, "kind": "make-whole", "eq": "0.58 + 0.42 = 1", "a": ""},
  {"l": "g3-flexibly-partition-decimals", "s": 13, "p": null, "key": "wedo-3", "c": {"k": "decimalgrid", "shaded": 15, "shaded2": 53}, "kind": "missing", "eq": "0.6 + 0.08 = 0.68", "a": "0.08 and 0.53"},
  {"l": "g4-measure-angles-up-to-180", "s": 1, "p": 2, "key": "warm-2", "c": {"k": "decimalgrid", "grid": 100, "shaded": 45, "shaded2": 5}, "kind": "most", "eq": "Greater:0.5", "a": "0.5"},
  {"l": "g3-tenths-as-decimals", "s": 4, "p": 0, "key": "pre-0", "c": {"k": "decimalgrid", "grid": 10, "shaded": 3}, "kind": "name", "eq": "Shaded = 3/10", "a": ""},
  {"l": "g4-percentages-as-decimals", "s": 22, "p": null, "key": "youdo-4", "c": {"k": "decimalgrid", "shaded": 13}, "kind": "order", "eq": "Smallest first:0.0313%30%0.33", "a": "0.03 (3%), 13%, 30%, 0.33 (33%)."},
  {"l": "g4-equivalent-fractions-decimals-and-percentages", "s": 14, "p": 1, "key": "youdo-3", "c": {"k": "decimalgrid", "grid": 100, "shaded": 80}, "kind": "pick", "eq": "0.8is equal to4/5", "a": "c) 0.8"},
  {"l": "g3-hundredths-as-fractions", "s": 20, "p": null, "key": "youdo-4", "c": {"k": "decimalgrid", "shaded": 50, "shaded2": 7}, "kind": "split", "eq": "0.57 = 0.5 + 0.07", "a": "57/100 = 5/10 + 7/100"},
  {"l": "g4-understand-percentages", "s": 11, "p": null, "key": "wedo-2", "c": {"k": "decimalgrid", "shaded": 65}, "kind": "sub", "eq": "100% - 65% = 35%", "a": "65%. 35%."},
  {"l": "g4-use-known-facts-to-add-and-subtract-decimals-within-1", "s": 23, "p": null, "key": "youdo-7", "c": {"k": "decimalgrid", "grid": 100, "shaded": 63, "shaded2": 0}, "kind": "sub-unlike", "eq": "0.63 - 0.1 = 0.53", "a": "0.53 · False: 0.1 is 1 tenth, 10 hundredths"},
  {"l": "g4-equivalent-fractions-and-decimals-hundredths", "s": 4, "p": 1, "key": "pre-1", "c": {"k": "decimalgrid", "shaded": 100}, "kind": "to-improper", "eq": "1 = 100/100", "a": ""},
  {"l": "g4-subtract-decimals-with-the-same-number-of-decimal-places", "s": 4, "p": 0, "key": "pre-0", "c": {"k": "decimalgrid", "grid": 10, "shaded": 10}, "kind": "whole", "eq": "1 whole = 10tenths", "a": ""},
  {"l": "g3-add-two-or-more-fractions", "s": 11, "p": null, "key": "wedo-1", "c": {"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}, "kind": "add", "eq": "2/5 + 4/5 = 6/5 = 1 1/5", "a": "6/5 = 1 1/5"},
  {"l": "g4-add-fractions-with-total-greater-than-1", "s": 7, "p": null, "key": "ido-0", "c": {"k": "fractionbar", "den": 6, "shaded": 9}, "kind": "add-unlike", "eq": "2/3 + 5/6 = 9/6 = 1 3/6", "a": "4/6 + 5/6 = 9/6 = 1 3/6"},
  {"l": "g2-count-in-fractions-on-a-number-line", "s": 22, "p": null, "key": "youdo-4", "c": {"k": "fractionbar", "den": 9, "labelParts": true, "shaded": "?", "answer": 5}, "kind": "arrow", "eq": "Arrow = 5/9", "a": "5/9"},
  {"l": "g4-compare-fractions-less-than-1", "s": 13, "p": null, "key": "wedo-3", "c": {"k": "fractionbar", "den": 5, "shaded": 4}, "kind": "claim", "eq": "4/5>4/9", "a": "No. 4/5 > 4/9 (fifths are bigger than ninths)."},
  {"l": "g4-compare-fractions-less-than-1", "s": 19, "p": 0, "key": "exit-0", "c": {"k": "fractionbar", "den": 4, "shaded": 3}, "kind": "compare", "eq": "3/4>5/8", "a": ""},
  {"l": "g4-equivalent-fractions-and-decimals", "s": 22, "p": null, "key": "youdo-4", "c": {"k": "fractionbar", "den": 4, "shaded": 3}, "kind": "convert", "eq": "3/4 = 0.75", "a": "b) 0.75"},
  {"l": "g3-understand-improper-fractions", "s": 4, "p": 2, "key": "pre-2", "c": {"k": "fractionbar", "den": 4, "shaded": 2, "bars": 1}, "kind": "count", "eq": "Count in fourths:3/4", "a": ""},
  {"l": "g4-equivalent-fractions-and-decimals", "s": 23, "p": null, "key": "youdo-5", "c": {"k": "fractionbar", "den": 10, "shaded": 5}, "kind": "decimal", "eq": "0.5 = 5/10 = 1/2", "a": "5/10 = 1/2"},
  {"l": "g3-understand-improper-fractions", "s": 10, "p": null, "key": "wedo-0", "c": {"k": "fractionbar", "den": 3, "shaded": 12, "bars": 4}, "kind": "divide-whole", "eq": "4 ÷ 1/3 = 12", "a": "12 thirds: 12/3"},
  {"l": "g3-tenths-as-fractions", "s": 8, "p": null, "key": "ido-1", "c": {"k": "fractionbar", "den": 10, "shaded": 1, "bars": 1, "labelParts": true}, "kind": "each-part", "eq": "Each part = 1/10", "a": "1/10"},
  {"l": "g3-equivalent-fraction-families", "s": 24, "p": null, "key": "youdo-7", "c": {"k": "fractionbar", "den": 3, "shaded": 1, "bars": 1}, "kind": "equiv", "eq": "1/3 = 3/9", "a": "No. 1/3 = 3/9 comes from splitting each part into 3, not hal"},
  {"l": "g4-find-the-whole", "s": 10, "p": null, "key": "wedo-1", "c": {"k": "fractionbar", "den": 4, "shaded": 3}, "kind": "find-whole", "eq": "3/4of40 = 30", "a": "10. 40."},
  {"l": "g3-understand-the-numerators-of-non-unit-fractions", "s": 21, "p": 1, "key": "exit-1", "c": {"k": "fractionbar", "den": 6, "shaded": 5}, "kind": "groups", "eq": "5/6 = 5 * 1/6", "a": ""},
  {"l": "g1-tables", "s": 1, "p": 2, "key": "warm-2", "c": {"k": "fractionbar", "den": 2, "shaded": 1}, "kind": "is-shaded", "eq": "Shaded = 1/2", "a": "yes"},
  {"l": "g3-fractions-on-a-number-line", "s": 21, "p": null, "key": "youdo-4", "c": {"k": "fractionbar", "den": 8, "shaded": 0, "labelParts": true}, "kind": "lines", "eq": "8 equal parts = 7lines inside", "a": "7 marks and 9 marks"},
  {"l": "g2-partition-the-whole", "s": 19, "p": 2, "key": "youdo-2", "c": {"k": "fractionbar", "den": 10, "shaded": 7}, "kind": "make-whole", "eq": "3/10 + 7/10 = 1", "a": "3/10"},
  {"l": "g3-partition-a-mixed-number", "s": 19, "p": 3, "key": "youdo-3", "c": {"k": "fractionbar", "den": 9, "shaded": 52, "bars": 6}, "kind": "missing", "eq": "3 + 2 7/9 = 5 7/9", "a": "2 7/9"},
  {"l": "g3-add-fractions-and-mixed-numbers", "s": 4, "p": 0, "key": "pre-0", "c": {"k": "fractionbar", "den": 5, "shaded": 17, "bars": 4}, "kind": "mixed-parts", "eq": "3 2/5 = 3 + 2/5", "a": ""},
  {"l": "g3-add-and-subtract-1s-10s-100s-and-1000s", "s": 1, "p": 2, "key": "warm-2", "c": {"k": "fractionbar", "den": 5, "shaded": 3}, "kind": "most", "eq": "Greater:3/5", "a": "35"},
  {"l": "g4-multiply-a-mixed-number-by-an-integer", "s": 11, "p": null, "key": "wedo-1", "c": {"k": "fractionbar", "den": 4, "shaded": 22}, "kind": "multiply", "eq": "2 3/4 * 2 = 5 2/4", "a": "5 2/4 (4 + 6/4 = 4 + 1 2/4 )"},
  {"l": "g3-understand-the-whole", "s": 8, "p": null, "key": "ido-1", "c": {"k": "fractionbar", "den": 8, "shaded": 8}, "kind": "name", "eq": "Shaded = 8/8", "a": "8/8 = 1 whole"},
  {"l": "g3-understand-improper-fractions", "s": 17, "p": 2, "key": "youdo-6", "c": {"k": "fractionbar", "den": 3, "shaded": 11, "bars": 4}, "kind": "name-more", "eq": "Shaded = 11/3 = 3 2/3", "a": "Both. 11/3 = 3 2/3 ."},
  {"l": "g2-non-unit-fractions-of-a-set-of-objects", "s": 21, "p": null, "key": "youdo-2", "c": {"k": "fractionbar", "den": 5, "shaded": 2}, "kind": "of-amount", "eq": "2/5of20 = 8", "a": "8"},
  {"l": "g4-compare-and-order-fractions-greater-than-1", "s": 9, "p": null, "key": "ido-2", "c": {"k": "fractionbar", "den": 5, "shaded": 11, "bars": 3}, "kind": "order", "eq": "Smallest first:1 7/82 1/54 3/4", "a": "1 7/8 , 2 1/5 , 4 3/4"},
  {"l": "g2-compare-and-order-unit-fractions", "s": 4, "p": 2, "key": "pre-2", "c": {"k": "fractionbar", "den": 6, "shaded": 0}, "kind": "parts", "eq": "Equal parts = 6", "a": ""},
  {"l": "g4-equivalent-fractions-decimals-and-percentages", "s": 14, "p": 1, "key": "youdo-3", "c": {"k": "fractionbar", "den": 5, "shaded": 4}, "kind": "pick", "eq": "0.8is equal to4/5", "a": "c) 0.8"},
  {"l": "g4-subtract-two-mixed-numbers", "s": 4, "p": 2, "key": "pre-2", "c": {"k": "fractionbar", "den": 6, "shaded": 13, "bars": 3}, "kind": "regroup", "eq": "2 1/6 = 1 7/6", "a": ""},
  {"l": "g4-add-tenths-and-hundredths-rename-tenths-as-hundredths", "s": 4, "p": 0, "key": "pre-0", "c": {"k": "fractionbar", "den": 100, "shaded": 23}, "kind": "shade", "eq": "Show23/100✓", "a": ""},
  {"l": "g4-subtract-two-mixed-numbers", "s": 18, "p": 3, "key": "youdo-6", "c": {"k": "fractionbar", "den": 4, "shaded": 25, "bars": 6}, "kind": "sub", "eq": "6 1/4 - 2 3/4 = 3 2/4", "a": "6 1/4 - 2 3/4 = 3 2/4 ; 3 2/4 - 1 2/4 = 2 m"},
  {"l": "g5-add-and-subtract-any-two-fractions", "s": 18, "p": 1, "key": "youdo-1", "c": {"k": "fractionbar", "den": 12, "shaded": 9, "bars": 1}, "kind": "sub-unlike", "eq": "3/4 - 1/3 = 5/12", "a": "3/4 = 9/12 ; 1/3 = 4/12 ; 9/12 - 4/12 = 5/12"},
  {"l": "g3-subtract-from-whole-amounts", "s": 11, "p": null, "key": "wedo-1", "c": {"k": "fractionbar", "den": 3, "shaded": 9, "bars": 3}, "kind": "sub-whole", "eq": "3 - 5/3 = 4/3 = 1 1/3", "a": "4/3 = 1 1/3"},
  {"l": "g3-convert-mixed-numbers-to-improper-fractions", "s": 26, "p": null, "key": "wedo-2", "c": {"k": "fractionbar", "den": 3, "shaded": 7}, "kind": "to-improper", "eq": "2 1/3 = 7/3", "a": "Neither. 2 wholes = 6 thirds, add 1 more third: 7/3 ."},
  {"l": "g4-add-and-subtract-fractions-with-the-same-denominator", "s": 4, "p": 1, "key": "pre-1", "c": {"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}, "kind": "to-mixed", "eq": "6/5 = 1 1/5", "a": ""},
  {"l": "g4-subtract-fractions", "s": 23, "p": null, "key": "youdo-7", "c": {"k": "fractionbar", "den": 12, "shaded": 9}, "kind": "took", "eq": "3/4 - 4/12 = 5/12", "a": "4/12 ( 3/4 = 9/12 ; 9/12 - 4/12 = 5/12 )"},
  {"l": "g2-understand-the-denominators-of-unit-fractions", "s": 9, "p": null, "key": "wedo-0", "c": {"k": "fractionbar", "den": 4, "shaded": 1}, "kind": "top-bottom", "eq": "Denominator of1/4 = 4", "a": "4 equal parts. Denominator 4. 1 fourth"},
  {"l": "g1-non-unit-fractions", "s": 24, "p": null, "key": "exit-1", "c": {"k": "fractionbar", "den": 3, "shaded": 1}, "kind": "unit", "eq": "Non-unit fractions:2/3", "a": "2/3"},
  {"l": "g3-understand-angles-as-turns", "s": 4, "p": 2, "key": "pre-2", "c": {"k": "fractionbar", "den": 4, "shaded": 4}, "kind": "whole", "eq": "1 whole = 4fourths", "a": ""},
  {"l": "g2-reasoning-with-fractions-of-an-amount", "s": 21, "p": null, "key": "youdo-7", "c": {"k": "fractioncircles", "den": 5, "shaded": 2}, "kind": "add", "eq": "2/5 + 3/5 = 5/5 = 1", "a": "12. 2 fifths + 3 fifths = 5 fifths, the whole bar, so 8 + 12"},
  {"l": "g1-count-in-fractions-up-to-a-whole", "s": 20, "p": null, "key": "wedo-3", "c": {"k": "fractioncircles", "den": 4, "shaded": 4}, "kind": "claim", "eq": "4/4=1", "a": "True. All 4 parts are shaded."},
  {"l": "g1-count-in-fractions-up-to-a-whole", "s": 18, "p": 2, "key": "youdo-2", "c": {"k": "fractioncircles", "den": 5, "shaded": 4}, "kind": "count", "eq": "Count in fifths:4/5", "a": "4/5"},
  {"l": "g2-understand-the-denominators-of-unit-fractions", "s": 23, "p": null, "key": "youdo-7", "c": {"k": "fractioncircles", "den": 4, "shaded": 1}, "kind": "each-part", "eq": "Each part = 1/4", "a": "Any 4 equal parts (e.g. 4 strips, or a 2 by 2 grid). 1 part "},
  {"l": "g2-equivalent-fractions-as-bar-models", "s": 23, "p": null, "key": "youdo-7", "c": {"k": "fractioncircles", "den": 8, "shaded": 4}, "kind": "equiv", "eq": "1/2 = 2/4", "a": "2/4 , 3/6 , 4/8"},
  {"l": "g2-understand-the-numerators-of-non-unit-fractions", "s": 21, "p": 1, "key": "exit-1", "c": {"k": "fractioncircles", "den": 6, "shaded": 5}, "kind": "groups", "eq": "5/6 = 5 * 1/6", "a": ""},
  {"l": "g1-recognise-a-third", "s": 13, "p": 1, "key": "youdo-1", "c": {"k": "fractioncircles", "den": 3, "shaded": 1}, "kind": "is-shaded", "eq": "Shaded = 1/3", "a": ""},
  {"l": "g3-compare-and-order-non-unit-fractions", "s": 4, "p": 1, "key": "pre-1", "c": {"k": "fractioncircles", "den": 7, "shaded": 5}, "kind": "make-whole", "eq": "5/7 + 2/7 = 1", "a": ""},
  {"l": "g3-add-two-or-more-fractions", "s": 10, "p": null, "key": "wedo-0", "c": {"k": "fractioncircles", "den": 9, "shaded": 6}, "kind": "missing", "eq": "2/9 + 4/9 = 6/9", "a": "4/9"},
  {"l": "g3-add-and-subtract-1s-10s-100s-and-1000s", "s": 1, "p": 2, "key": "warm-2", "c": {"k": "fractioncircles", "den": 5, "shaded": 3}, "kind": "most", "eq": "Greater:3/5", "a": "35"},
  {"l": "g1-count-in-fractions-up-to-a-whole", "s": 9, "p": null, "key": "wedo-0", "c": {"k": "fractioncircles", "den": 3, "shaded": 2}, "kind": "name", "eq": "Shaded = 2/3", "a": "2/3 (2 parts colored)"},
  {"l": "g2-non-unit-fractions-of-a-set-of-objects", "s": 19, "p": null, "key": "wedo-2", "c": {"k": "fractioncircles", "den": 4, "shaded": 3}, "kind": "of-amount", "eq": "3/4 of 12 = 9: Disagree", "a": "Disagree. Divide by 4 (the denominator): 3. Multiply by 3 (t"},
  {"l": "g2-compare-and-order-non-unit-fractions", "s": 12, "p": null, "key": "wedo-3", "c": {"k": "fractioncircles", "den": 10, "shaded": 3}, "kind": "order", "eq": "Smallest first:1/103/107/109/10", "a": "1/10 , 3/10 , 7/10 , 9/10"},
  {"l": "g2-partition-the-whole", "s": 4, "p": 2, "key": "pre-2", "c": {"k": "fractioncircles", "den": 8, "shaded": 0}, "kind": "parts", "eq": "Equal parts = 8", "a": ""},
  {"l": "g2-compare-and-order-non-unit-fractions", "s": 21, "p": null, "key": "youdo-5", "c": {"k": "fractioncircles", "den": 8, "shaded": 3}, "kind": "pick", "eq": "5/8 , 7/8are greater than3/8", "a": "5/8 and 7/8"},
  {"l": "g3-subtract-two-fractions", "s": 8, "p": null, "key": "ido-1", "c": {"k": "fractioncircles", "den": 8, "shaded": 7}, "kind": "sub", "eq": "7/8 - 3/8 = 4/8", "a": "4 eighths"},
  {"l": "g3-subtract-from-whole-amounts", "s": 7, "p": null, "key": "ido-0", "c": {"k": "fractioncircles", "den": 10, "shaded": 10}, "kind": "sub-whole", "eq": "1 - 3/10 = 7/10", "a": "1 = 10/10 . 10/10 - 3/10 = 7/10"},
  {"l": "g4-read-and-plot-coordinates", "s": 1, "p": 1, "key": "warm-1", "c": {"k": "fractioncircles", "den": 8, "shaded": 8}, "kind": "to-improper", "eq": "1 = 8/8", "a": ""},
  {"l": "g3-subtract-from-whole-amounts", "s": 25, "p": null, "key": "youdo-7", "c": {"k": "fractioncircles", "den": 8, "shaded": 32}, "kind": "took", "eq": "4 - 5/8 = 3 3/8", "a": "5/8"},
  {"l": "g2-understand-the-denominators-of-unit-fractions", "s": 7, "p": null, "key": "ido-0", "c": {"k": "fractioncircles", "den": 3, "shaded": 1}, "kind": "top-bottom", "eq": "Denominator of1/3 = 3", "a": "3 equal parts. Denominator 3. 1 third"},
  {"l": "g1-non-unit-fractions", "s": 24, "p": null, "key": "exit-1", "c": {"k": "fractioncircles", "den": 3, "shaded": 2}, "kind": "unit", "eq": "Non-unit fractions:2/3", "a": "2/3"},
  {"l": "g2-turns-and-angles", "s": 4, "p": 2, "key": "pre-2", "c": {"k": "fractioncircles", "den": 4, "shaded": 4}, "kind": "whole", "eq": "1 whole = 4fourths", "a": ""},
  {"l": "g4-add-fractions-with-total-greater-than-1", "s": 8, "p": null, "key": "ido-1", "c": {"k": "fractionlines", "dens": [4, 12], "to": 2}, "kind": "add-unlike", "eq": "3/4 + 7/12 = 16/12 = 1 4/12", "a": "9/12 + 7/12 = 16/12 = 1 4/12"},
  {"l": "g4-compare-fractions-less-than-1", "s": 13, "p": null, "key": "wedo-3", "c": {"k": "fractionlines", "dens": [5, 9], "marks": ["4/5", "4/9"]}, "kind": "claim", "eq": "4/5>4/9", "a": "No. 4/5 > 4/9 (fifths are bigger than ninths)."},
  {"l": "g5-compare-and-order-denominator", "s": 22, "p": 3, "key": "youdo-3", "c": {"k": "fractionlines", "dens": [3, 6], "to": 1, "marks": ["5/6", "2/3"]}, "kind": "compare", "eq": "5/6>2/3", "a": "5/6 > 4/6 , so 5/6 > 2/3"},
  {"l": "g2-equivalent-fractions-as-bar-models", "s": 11, "p": null, "key": "wedo-1", "c": {"k": "fractionlines", "dens": [3, 6], "marks": ["2/3"]}, "kind": "equiv", "eq": "2/3 = 4/6", "a": "2/3 = 4/6"},
  {"l": "g4-add-fractions-within-1", "s": 18, "p": 3, "key": "youdo-6", "c": {"k": "fractionlines", "dens": [3, 12], "to": 1}, "kind": "missing", "eq": "1/3 + 7/12 = 11/12", "a": "7 ( 1/3 = 4/12 ; 4/12 + 7/12 = 11/12 )"},
  {"l": "g4-thousandths-as-fractions", "s": 1, "p": 2, "key": "warm-2", "c": {"k": "fractionlines", "dens": [3, 5], "marks": ["1/3", "1/5"]}, "kind": "most", "eq": "Greater:1/3", "a": "13"},
  {"l": "g4-order-fractions-less-than-1", "s": 21, "p": null, "key": "youdo-4", "c": {"k": "fractionlines", "dens": [12, 3, 6, 4], "marks": ["1/4", "7/12", "2/3", "5/6"]}, "kind": "order", "eq": "Smallest first:1/47/122/35/6", "a": "2/3 = 8/12 , 5/6 = 10/12 , 1/4 = 3/12 , so 1/4 , 7/12 , 2/3 "},
  {"l": "g4-regular-and-irregular-polygons", "s": 1, "p": 2, "key": "warm-2", "c": {"k": "fractionlines", "dens": [2, 4, 3], "marks": ["1/2", "2/4"]}, "kind": "pick", "eq": "2/4is equal to1/2", "a": "24"},
  {"l": "g4-subtract-fractions", "s": 4, "p": 0, "key": "pre-0", "c": {"k": "fractionlines", "dens": [10], "to": 1, "marks": [{"den": 10, "num": 7}, {"den": 10, "num": 4}]}, "kind": "sub", "eq": "7/10 - 3/10 = 4/10", "a": ""},
  {"l": "g4-subtract-fractions", "s": 21, "p": 1, "key": "exit-1", "c": {"k": "fractionlines", "dens": [5, 10], "to": 1, "marks": [{"den": 10, "num": 6}, {"den": 10, "num": 5}]}, "kind": "sub-unlike", "eq": "3/5 - 1/10 = 5/10", "a": ""},
  {"l": "g4-subtract-fractions", "s": 23, "p": null, "key": "youdo-7", "c": {"k": "fractionlines", "dens": [4, 12], "to": 1, "marks": [{"den": 12, "num": 9}, {"den": 12, "num": 5}]}, "kind": "took", "eq": "3/4 - 4/12 = 5/12", "a": "4/12 ( 3/4 = 9/12 ; 9/12 - 4/12 = 5/12 )"},
  {"l": "g4-find-fractions-equivalent-to-a-non-unit-fraction", "s": 4, "p": 0, "key": "pre-0", "c": {"k": "fractionlines", "dens": [5, 8, 6, 3]}, "kind": "unit", "eq": "Non-unit fractions:3/5 , 5/6", "a": ""},
  {"l": "g3-add-two-or-more-fractions", "s": 9, "p": null, "key": "ido-2", "c": {"k": "fractionstrips", "dens": [1, 5], "pieces": ["3/5", "3/5", "2/5"]}, "kind": "add", "eq": "3/5 + 3/5 + 2/5 = 8/5 = 1 3/5", "a": "8/5 = 1 3/5"},
  {"l": "g5-add-and-subtract-any-two-fractions", "s": 12, "p": null, "key": "wedo-2", "c": {"k": "fractionstrips", "dens": [1, 3, 4, 12]}, "kind": "add-unlike", "eq": "1/4 + 1/3 = 7/12", "a": "No. 3/12 + 4/12 = 7/12 . Bilal added the denominators."},
  {"l": "g3-count-beyond-1", "s": 11, "p": null, "key": "wedo-1", "c": {"k": "fractionstrips", "dens": [1, 5], "line": "1 3/5"}, "kind": "arrow", "eq": "Arrow = 1 3/5", "a": "1 3/5"},
  {"l": "g4-recognise-equivalent-fractions", "s": 8, "p": null, "key": "ido-1", "c": {"k": "fractionstrips", "dens": [1, 5, 20], "shade": {"5": 3}}, "kind": "claim", "eq": "3/5=12/20", "a": "Yes. Both are × 4."},
  {"l": "g4-compare-fractions-less-than-1", "s": 19, "p": 0, "key": "exit-0", "c": {"k": "fractionstrips", "dens": [1, 4, 8], "line": "3/4"}, "kind": "compare", "eq": "3/4>5/8", "a": ""},
  {"l": "g3-count-beyond-1", "s": 22, "p": null, "key": "youdo-5", "c": {"k": "fractionstrips", "dens": [1, 8], "line": "1 7/8"}, "kind": "count", "eq": "Count in eighths:1 7/81 6/8", "a": "1 7/8 , 1 6/8"},
  {"l": "g4-understand-percentages", "s": 1, "p": 1, "key": "warm-1", "c": {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 7}}, "kind": "decimal", "eq": "7/10 = 0.7", "a": ""},
  {"l": "g3-fractions-on-a-number-line", "s": 18, "p": 0, "key": "exit-0", "c": {"k": "fractionstrips", "dens": [1, 7], "labels": "fraction"}, "kind": "each-part", "eq": "Each part = 1/7", "a": ""},
  {"l": "g3-equivalent-fractions-on-a-number-line", "s": 7, "p": null, "key": "ido-0", "c": {"k": "fractionstrips", "dens": [1, 3, 12]}, "kind": "equiv", "eq": "2/3 = 8/12", "a": "2/3 = 8/12 and 4/12 = 1/3"},
  {"l": "g2-understand-the-numerators-of-non-unit-fractions", "s": 21, "p": 1, "key": "exit-1", "c": {"k": "fractionstrips", "dens": [1, 6], "shade": {"6": 5}}, "kind": "groups", "eq": "5/6 = 5 * 1/6", "a": ""},
  {"l": "g1-recognise-a-third", "s": 13, "p": 1, "key": "youdo-1", "c": {"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 1}}, "kind": "is-shaded", "eq": "Shaded = 1/3", "a": ""},
  {"l": "g2-partition-the-whole", "s": 8, "p": null, "key": "ido-1", "c": {"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 1}}, "kind": "make-whole", "eq": "1/3 + 2/3 = 1", "a": "2/3"},
  {"l": "g4-decompose-a-fraction-into-a-sum-of-fractions-equations-and-drawings", "s": 12, "p": null, "key": "wedo-2", "c": {"k": "fractionstrips", "dens": [1, 10], "line": "7/10"}, "kind": "missing", "eq": "3/10 + 2/10 + 2/10 = 7/10", "a": "7/10 = 3/10 + 2/10 + 2/10"},
  {"l": "g3-add-two-4-digit-numbers-one-exchange", "s": 1, "p": 2, "key": "warm-2", "c": {"k": "fractionstrips", "dens": [1, 5, 8], "shade": {"5": 3, "8": 3}}, "kind": "most", "eq": "Greater:3/5", "a": "3 fifths"},
  {"l": "g4-multiply-a-non-unit-fraction-by-an-integer", "s": 18, "p": 0, "key": "exit-0", "c": {"k": "fractionstrips", "dens": [1, 9], "shade": {"9": 8}}, "kind": "multiply", "eq": "2/9 * 4 = 8/9", "a": ""},
  {"l": "g2-reasoning-with-fractions-of-an-amount", "s": 12, "p": null, "key": "wedo-2", "c": {"k": "fractionstrips", "dens": [1, 11], "shade": {"11": 3}}, "kind": "name", "eq": "Shaded = 3/11", "a": "3/11 (2 + 6 + 3 = 11 in all)"},
  {"l": "g3-understand-improper-fractions", "s": 11, "p": null, "key": "wedo-1", "c": {"k": "fractionstrips", "dens": [1, 2], "line": "5/2"}, "kind": "name-more", "eq": "Shaded = 5/2 = 2 1/2", "a": "5/2 and 9/4"},
  {"l": "g2-reasoning-with-fractions-of-an-amount", "s": 11, "p": null, "key": "wedo-1", "c": {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 4}}, "kind": "of-amount", "eq": "4/5of20 = 16", "a": "True. 4/5 of 20 = 16. 20 - 4 = 16."},
  {"l": "g4-order-fractions-less-than-1", "s": 19, "p": 2, "key": "youdo-2", "c": {"k": "fractionstrips", "dens": [1, 9], "line": "1/9"}, "kind": "order", "eq": "Smallest first:1/92/94/97/9", "a": "1/9 , 2/9 , 4/9 , 7/9"},
  {"l": "g4-equivalent-fractions-and-decimals", "s": 4, "p": 2, "key": "pre-2", "c": {"k": "fractionstrips", "dens": [1, 4]}, "kind": "parts", "eq": "Equal parts = 4", "a": ""},
  {"l": "g5-common-multiples", "s": 1, "p": 3, "key": "warm-3", "c": {"k": "fractionstrips", "dens": [1, 2, 6], "line": "1/2"}, "kind": "pick", "eq": "3/6is equal to1/2", "a": "b) 3 sixths"},
  {"l": "g3-halves-and-quarters-as-decimals", "s": 4, "p": 0, "key": "pre-0", "c": {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 1}}, "kind": "shade", "eq": "Show1/4✓", "a": ""},
  {"l": "g3-subtract-two-fractions", "s": 22, "p": null, "key": "youdo-2", "c": {"k": "fractionstrips", "dens": [1, 9], "shade": {"9": 7}}, "kind": "sub", "eq": "7/9 - 4/9 = 3/9", "a": "3 ninths"},
  {"l": "g5-add-and-subtract-any-two-fractions", "s": 9, "p": null, "key": "ido-2", "c": {"k": "fractionstrips", "dens": [1, 4, 5]}, "kind": "sub-unlike", "eq": "3/4 - 2/5 = 7/20", "a": "3/4 = 15/20 ; 2/5 = 8/20 ; 15/20 - 8/20 = 7/20"},
  {"l": "g3-subtract-from-whole-amounts", "s": 11, "p": null, "key": "wedo-1", "c": {"k": "fractionstrips", "dens": [1, 3], "line": "5/3"}, "kind": "sub-whole", "eq": "3 - 5/3 = 4/3 = 1 1/3", "a": "4/3 = 1 1/3"},
  {"l": "g4-decompose-a-fraction-into-a-sum-of-fractions-equations-and-drawings", "s": 4, "p": 1, "key": "pre-1", "c": {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}, "kind": "to-improper", "eq": "1 = 5/5", "a": ""},
  {"l": "g3-understand-improper-fractions", "s": 4, "p": 1, "key": "pre-1", "c": {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}, "kind": "to-mixed", "eq": "4/4 = 1", "a": ""},
  {"l": "g3-subtract-from-whole-amounts", "s": 26, "p": null, "key": "exit-1", "c": {"k": "fractionstrips", "dens": [1, 10], "line": "2 3/10"}, "kind": "took", "eq": "3 - 7/10 = 2 3/10", "a": "7 tenths"},
  {"l": "g2-understand-the-denominators-of-unit-fractions", "s": 7, "p": null, "key": "ido-0", "c": {"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 1}}, "kind": "top-bottom", "eq": "Denominator of1/3 = 3", "a": "3 equal parts. Denominator 3. 1 third"},
  {"l": "g4-find-fractions-equivalent-to-a-unit-fraction", "s": 4, "p": 0, "key": "pre-0", "c": {"k": "fractionstrips", "dens": [1, 4, 7], "shade": {"4": 1}}, "kind": "unit", "eq": "Unit fractions:1/4 , 1/7", "a": ""},
  {"l": "g3-measure-to-the-half-and-quarter-inch", "s": 4, "p": 0, "key": "pre-0", "c": {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}, "kind": "whole", "eq": "1 whole = 4fourths", "a": ""},
  {"l": "g4-add-to-a-mixed-number", "s": 8, "p": null, "key": "ido-1", "c": {"k": "mixedfrac", "whole": 4, "num": 5, "den": 7, "shape": "square"}, "kind": "add", "eq": "4 1/7 + 4/7 = 4 5/7", "a": "4 1/7 + 4/7 = 4 5/7"},
  {"l": "g4-add-to-a-mixed-number", "s": 18, "p": 2, "key": "youdo-3", "c": {"k": "mixedfrac", "whole": 1, "num": 5, "den": 8, "shape": "square"}, "kind": "add-unlike", "eq": "1 1/4 + 3/8 = 1 5/8", "a": "1/4 = 2/8 ; 1 2/8 + 3/8 = 1 5/8"},
  {"l": "g3-count-beyond-1", "s": 11, "p": null, "key": "wedo-1", "c": {"k": "mixedfrac", "whole": 1, "num": 3, "den": 5}, "kind": "arrow", "eq": "Arrow = 1 3/5", "a": "1 3/5"},
  {"l": "g3-convert-mixed-numbers-to-improper-fractions", "s": 24, "p": null, "key": "exit-1", "c": {"k": "mixedfrac", "whole": 3, "num": 1, "den": 4, "show": "mixed"}, "kind": "claim", "eq": "3 1/4>5/4", "a": "No. 3 wholes = 12 fourths, + 1 = 13 fourths"},
  {"l": "g3-compare-and-order-mixed-numbers", "s": 17, "p": 0, "key": "youdo-0", "c": {"k": "mixedfrac", "whole": 3, "num": 1, "den": 2}, "kind": "compare", "eq": "3 1/2>2 1/2", "a": "3 1/2 > 2 1/2"},
  {"l": "g3-count-beyond-1", "s": 17, "p": 1, "key": "youdo-3", "c": {"k": "mixedfrac", "whole": 2, "num": 2, "den": 5}, "kind": "count", "eq": "Count in fifths:1 4/52 1/5", "a": "1 4/5 and 2 1/5"},
  {"l": "g3-understand-improper-fractions", "s": 18, "p": 0, "key": "exit-0", "c": {"k": "mixedfrac", "num": 12, "den": 4}, "kind": "divide-whole", "eq": "3 ÷ 1/4 = 12", "a": ""},
  {"l": "g4-add-two-mixed-numbers", "s": 25, "p": null, "key": "youdo-7", "c": {"k": "mixedfrac", "whole": 4, "num": 4, "den": 5, "shape": "square"}, "kind": "missing", "eq": "1 2/5 + 3 2/5 = 4 4/5", "a": "3 2/5 (1 + 3 = 4; 2/5 + 2/5 = 4/5 )"},
  {"l": "g3-partition-a-mixed-number", "s": 20, "p": 0, "key": "exit-0", "c": {"k": "mixedfrac", "whole": 4, "num": 2, "den": 3, "show": "mixed"}, "kind": "mixed-parts", "eq": "4 2/3 = 4 + 2/3", "a": ""},
  {"l": "g4-multiply-a-non-unit-fraction-by-an-integer", "s": 9, "p": null, "key": "ido-2", "c": {"k": "mixedfrac", "num": 30, "den": 6}, "kind": "multiply", "eq": "5/6 * 6 = 30/6 = 5", "a": "30/6 = 5"},
  {"l": "g4-convert-improper-fractions-to-mixed-numbers", "s": 20, "p": 1, "key": "youdo-1", "c": {"k": "mixedfrac", "num": 12, "den": 5}, "kind": "name-more", "eq": "Shaded = 12/5 = 2 2/5", "a": "12/5 = 2 2/5"},
  {"l": "g4-compare-and-order-fractions-greater-than-1", "s": 9, "p": null, "key": "ido-2", "c": {"k": "mixedfrac", "num": 11, "den": 5}, "kind": "order", "eq": "Smallest first:1 7/82 1/54 3/4", "a": "1 7/8 , 2 1/5 , 4 3/4"},
  {"l": "g4-subtract-two-mixed-numbers", "s": 4, "p": 2, "key": "pre-2", "c": {"k": "mixedfrac", "whole": 2, "num": 1, "den": 6, "shape": "square"}, "kind": "regroup", "eq": "2 1/6 = 1 7/6", "a": ""},
  {"l": "g4-subtract-two-mixed-numbers", "s": 25, "p": null, "key": "wedo-3", "c": {"k": "mixedfrac", "whole": 3, "num": 1, "den": 3, "shape": "square"}, "kind": "sub", "eq": "3 1/3 - 1 2/3 = 1 2/3", "a": "3 1/3 = 2 4/3 ; 2 - 1 = 1; 4/3 - 2/3 = 2/3 ; 1 2/3"},
  {"l": "g4-subtract-from-a-mixed-number", "s": 12, "p": null, "key": "wedo-2", "c": {"k": "mixedfrac", "whole": 3, "num": 5, "den": 10, "shape": "square"}, "kind": "sub-unlike", "eq": "3 1/2 - 3/10 = 3 2/10", "a": "1/2 = 5/10 ; 5/10 - 3/10 = 2/10 ; 3 2/10"},
  {"l": "g4-convert-mixed-numbers-to-improper-fractions", "s": 19, "p": 1, "key": "youdo-1", "c": {"k": "mixedfrac", "whole": 2, "num": 3, "den": 8}, "kind": "to-improper", "eq": "2 3/8 = 19/8", "a": "19/8"},
  {"l": "g4-add-two-mixed-numbers", "s": 4, "p": 2, "key": "pre-2", "c": {"k": "mixedfrac", "num": 13, "den": 9, "shape": "square"}, "kind": "to-mixed", "eq": "13/9 = 1 4/9", "a": ""},
  {"l": "g3-subtract-from-mixed-numbers", "s": 24, "p": null, "key": "youdo-7", "c": {"k": "mixedfrac", "whole": 3, "num": 8, "den": 16}, "kind": "took", "eq": "3 8/16 - 9/16 = 2 15/16", "a": "9/16"},
  {"l": "g2-understand-the-whole", "s": 23, "p": null, "key": "youdo-7", "c": {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 4}, "kind": "claim", "eq": "No. 4 fourths = 1 whole", "a": "No. 4 fourths = 1 whole."},
  {"l": "g2-understand-the-whole", "s": 22, "p": null, "key": "youdo-5", "c": {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, "kind": "compare", "eq": "1/4<1/3", "a": "False. One is 1 fourth. One is 1 third."},
  {"l": "g3-partition-shapes-into-equal-areas", "s": 18, "p": 2, "key": "youdo-3", "c": {"k": "partition", "shape": "rectangle", "parts": 2, "ways": 2}, "kind": "each-part", "eq": "Equal: 4 squares each, 1/3", "a": "Equal: 4 squares each. 3 equal parts: each is 1/3 of the are"},
  {"l": "g3-understand-the-numerators-of-non-unit-fractions", "s": 8, "p": null, "key": "ido-1", "c": {"k": "partition", "shape": "rectangle", "parts": 5, "shade": 2}, "kind": "groups", "eq": "2/5 = 2 * 1/5", "a": "2/5 . 2/5 is 2 groups of 1/5 ."},
  {"l": "g1-recognise-a-half", "s": 7, "p": null, "key": "ido-0", "c": {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, "kind": "is-shaded", "eq": "Shaded = 1/2", "a": "Yes. 1 of 2 equal parts."},
  {"l": "g2-fractions-on-a-number-line", "s": 18, "p": 2, "key": "youdo-3", "c": {"k": "partition", "shape": "rectangle", "parts": 6}, "kind": "lines", "eq": "6 equal parts = 5lines inside", "a": "5 lines"},
  {"l": "g2-understand-the-whole", "s": 18, "p": 1, "key": "youdo-1", "c": {"k": "partition", "shape": "rectangle", "parts": 3, "shade": 1}, "kind": "make-whole", "eq": "1/3 + 2/3 = 1", "a": "Shade 2 more. 1 third and 2 thirds make 1 whole."},
  {"l": "g1-recognise-three-quarters", "s": 7, "p": null, "key": "ido-0", "c": {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}, "kind": "name", "eq": "Shaded = 3/4", "a": "4 equal parts. 3 parts are shaded: three fourths."},
  {"l": "g1-equal-and-unequal-parts", "s": 12, "p": null, "key": "wedo-2", "c": {"k": "partition", "shape": "rectangle", "parts": 3}, "kind": "parts", "eq": "Equal parts = 3", "a": "3 equal parts."},
  {"l": "g2-understand-the-whole", "s": 21, "p": null, "key": "youdo-4", "c": {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 4}, "kind": "to-improper", "eq": "1 whole = 4 fourths", "a": "4 fourths; 3 thirds"},
  {"l": "g3-understand-the-numerators-of-non-unit-fractions", "s": 9, "p": null, "key": "ido-2", "c": {"k": "partition", "shape": "rectangle", "parts": 6, "shade": 4}, "kind": "unit", "eq": "Non-unit fractions:4/6 , 5/8", "a": "4/6 and 5/8"},
  {"l": "g4-equivalent-fractions-decimals-and-percentages", "s": 20, "p": null, "key": "youdo-7", "c": {"k": "percentgrid", "shaded": 25}, "kind": "claim", "eq": "1/4<0.4", "a": "No. 1/4 = 25/100 = 0.25. 0.4 is 4 tenths, which is 2/5 ."},
  {"l": "g4-percentages-as-fractions", "s": 16, "p": 1, "key": "youdo-3", "c": {"k": "percentgrid", "shaded": 50}, "kind": "compare", "eq": "50%>5/10025%<50/100", "a": "50% > 5/100 . 25% < 50/100 . 40/100 = 40%."},
  {"l": "g4-percentages-as-fractions", "s": 11, "p": null, "key": "wedo-2", "c": {"k": "percentgrid", "shaded": 20}, "kind": "convert", "eq": "1/5 = 20%", "a": "1/5 = 20/100 = 20%."},
  {"l": "g4-understand-percentages", "s": 8, "p": null, "key": "ido-1", "c": {"k": "percentgrid", "shaded": 60}, "kind": "decimal", "eq": "1/10 = 10%", "a": "10%. 60% (not 6%)."},
  {"l": "g4-equivalent-fractions-decimals-and-percentages", "s": 8, "p": null, "key": "ido-1", "c": {"k": "percentgrid", "shaded": 60}, "kind": "equiv", "eq": "3/5 = 60/100", "a": "60/100 = 0.6 = 60%."},
  {"l": "g4-percentages-as-fractions", "s": 16, "p": 2, "key": "youdo-6", "c": {"k": "percentgrid", "shaded": 20}, "kind": "most", "eq": "Greater:30%", "a": "Dana. 1/5 = 20/100 = 20%, and 30% > 20%."},
  {"l": "g4-percentages-as-fractions", "s": 18, "p": null, "key": "wedo-3", "c": {"k": "percentgrid", "shaded": 42}, "kind": "order", "eq": "Smallest first:35%4/1042/10043%", "a": "35%, 4/10 (40%), 42/100 (42%), 43%."},
  {"l": "g4-percentages-as-fractions", "s": 22, "p": null, "key": "youdo-5", "c": {"k": "percentgrid", "shaded": 50}, "kind": "pick", "eq": "50/100 , 1/2 , 5/10are equal to50%", "a": "A, C and D ( 50/100 , 1/2 , 5/10 ). Not B ( 5/100 = 5%)."},
  {"l": "g4-understand-percentages", "s": 11, "p": null, "key": "wedo-2", "c": {"k": "percentgrid", "shaded": 65}, "kind": "sub", "eq": "100% - 65% = 35%", "a": "65%. 35%."},
  {"l": "g4-thousandths-as-decimals", "s": 19, "p": 0, "key": "exit-0", "c": {"k": "thousandgrid", "shaded": 625}, "kind": "add-unlike", "eq": "6/10 + 2/100 + 5/1000 = 625/1000 = 0.625", "a": ""},
  {"l": "g4-thousandths-on-a-place-value-chart", "s": 23, "p": null, "key": "youdo-7", "c": {"k": "thousandgrid", "shaded": 4}, "kind": "claim", "eq": "0.4=0.400", "a": "True. False. 0.4 is 4 tenths = 400 thousandths. 0.004 is onl"},
  {"l": "g4-order-and-compare-decimals-same-number-of-decimal-places", "s": 9, "p": null, "key": "wedo-0", "c": {"k": "thousandgrid", "shaded": 508}, "kind": "compare", "eq": "0.542>0.508", "a": "sugar (0 hundredths are less than 4 hundredths)"},
  {"l": "g4-thousandths-as-fractions", "s": 8, "p": null, "key": "ido-1", "c": {"k": "thousandgrid", "shaded": 149}, "kind": "decimal", "eq": "Shaded = 149/1000", "a": "149/1000"},
  {"l": "g4-thousandths-on-a-place-value-chart", "s": 10, "p": null, "key": "wedo-1", "c": {"k": "thousandgrid", "shaded": 16}, "kind": "missing", "eq": "0.01 + 0.006 = 0.016", "a": "0.006. 16 thousandths."},
  {"l": "g4-order-and-compare-decimals-same-number-of-decimal-places", "s": 22, "p": null, "key": "youdo-7", "c": {"k": "thousandgrid", "shaded": 565}, "kind": "most", "eq": "Greater:0.565", "a": "0.565. The tenths are the same. 6 hundredths are more than 5"},
  {"l": "g4-order-and-compare-any-decimals-with-up-to-3-decimal-places", "s": 19, "p": 1, "key": "exit-1", "c": {"k": "thousandgrid", "shaded": 405}, "kind": "order", "eq": "Smallest first:0.4050.450.5460.654", "a": ""},
  {"l": "g4-thousandths-as-fractions", "s": 26, "p": null, "key": "youdo-5", "c": {"k": "thousandgrid", "shaded": 15}, "kind": "pick", "eq": "15/1000is greater than1/100", "a": "b) 15/1000 ( 1/100 = 10/1000 )"},
  {"l": "g1-count-in-fractions-up-to-a-whole", "s": 11, "p": null, "key": "wedo-2", "c": {"k": "fractionbar", "den": 2, "shaded": 6, "bars": 3}, "kind": "break", "eq": "6 halves=3whole apples", "a": "6 halves=3whole apples"},
  {"l": "g1-count-in-fractions-up-to-a-whole", "s": 22, "p": null, "key": "youdo-5", "c": {"k": "fractioncircles", "den": 5, "shaded": 5}, "kind": "counting", "eq": "Countingdown", "a": "Countingdown"},
  {"l": "g1-describe-turns", "s": 7, "p": null, "key": "ido-0", "c": {"k": "fractioncircles", "den": 4, "shaded": 4}, "kind": "turn", "eq": "full turn", "a": "full turn"},
  {"l": "g1-recognise-three-quarters", "s": 10, "p": null, "key": "wedo-0", "c": {"k": "fractionbar", "den": 4, "shaded": 3}, "kind": "words", "eq": "Shaded= 3/4", "a": "Shaded= 3/4"},
  {"l": "g1-tell-the-time-to-5-minutes", "s": 1, "p": 2, "key": "warm-2", "c": {"k": "fractioncircles", "den": 2, "shaded": 1}, "kind": "clock", "eq": "The time:half past 3", "a": "The time:half past 3"},
  {"l": "g2-draw-polygons", "s": 1, "p": 1, "key": "warm-1", "c": {"k": "fractioncircles", "den": 4, "shaded": 3}, "kind": "clock-quarter", "eq": "The time:2:45", "a": "The time:2:45"},
  {"l": "g2-hours-and-minutes-use-start-and-end-times", "s": 4, "p": 1, "key": "pre-1", "c": {"k": "fractioncircles", "den": 2, "shaded": 1}, "kind": "half-hour", "eq": "Half an hour =30 minutes", "a": "Half an hour =30 minutes"},
  {"l": "g2-add-fractions", "s": 20, "p": null, "key": "youdo-4", "c": {"k": "fractionbar", "den": 4, "shaded": 3}, "kind": "circle-total", "eq": "1/4 + 2/4 = 3/4", "a": "1/4 + 2/4 = 3/4"},
  {"l": "g2-fractions-and-scales", "s": 11, "p": null, "key": "wedo-2", "c": {"k": "fractionbar", "den": 4, "shaded": "?", "answer": 1}, "kind": "scale", "eq": "Mass= 1/4 kg", "a": "Mass= 1/4 kg"},
  {"l": "g2-understand-the-whole", "s": 9, "p": null, "key": "ido-2", "c": {"k": "fractionbar", "den": 2, "shaded": 2}, "kind": "one-whole", "eq": "2 halves 4 fourths 3 thirds", "a": "2 halves 4 fourths 3 thirds"},
  {"l": "g3-build-a-line-plot-from-inch-measurements", "s": 7, "p": null, "key": "ido-0", "c": {"k": "fractionbar", "den": 2, "shaded": 0, "labelParts": true}, "kind": "measure", "eq": "A2 1/2 B3 C2 1/2", "a": "A2 1/2 B3 C2 1/2"},
  {"l": "g3-convert-improper-fractions-to-mixed-numbers", "s": 10, "p": null, "key": "wedo-0", "c": {"k": "fractionbar", "den": 5, "shaded": 12, "bars": 3}, "kind": "group-fifths", "eq": "12/5 =2 2/5", "a": "12/5 =2 2/5"},
  {"l": "g3-compare-and-order-mixed-numbers", "s": 4, "p": 2, "key": "pre-2", "c": {"k": "fractionstrips", "dens": [1, 4], "line": "2 1/4", "labels": "fraction"}, "kind": "arrow", "eq": "Arrow=2 1/4", "a": "Arrow=2 1/4"},
  {"l": "g3-compare-and-order-mixed-numbers", "s": 11, "p": null, "key": "wedo-1", "c": {"k": "fractionlines", "dens": [9], "to": 7, "marks": ["6 7/9", "6 2/9"]}, "kind": "true-false", "eq": "6 7/9 >6 2/9", "a": "6 7/9 >6 2/9"},
  {"l": "g3-equivalent-fractions-on-a-number-line", "s": 4, "p": 0, "key": "pre-0", "c": {"k": "fractionstrips", "dens": [1, 5]}, "kind": "count-in", "eq": "Missing: 2/5 and 4/5", "a": "Count in fifths: 2/5 4/5"},
  {"l": "g3-equivalent-fractions-on-a-number-line", "s": 18, "p": 0, "key": "exit-0", "c": {"k": "fractionlines", "dens": [3, 12], "to": 1, "marks": ["1/3"]}, "kind": "line-pick", "eq": "1/3 = 4/12", "a": "1/3 = 4/12"},
  {"l": "g3-partition-a-mixed-number", "s": 9, "p": null, "key": "ido-2", "c": {"k": "mixedfrac", "whole": 4, "num": 2, "den": 5, "show": "mixed"}, "kind": "two-ways", "eq": "4 2/5 =4 + 2/5 =3 + 1 2/5", "a": "4 2/5 =4 + 2/5 =3 + 1 2/5"},
  {"l": "g4-subtract-from-a-mixed-number", "s": 17, "p": 2, "key": "youdo-6", "c": {"k": "mixedfrac", "whole": 4, "num": 5, "den": 8, "shape": "square"}, "kind": "take-two", "eq": "4 5/8 −1 = 3 5/8", "a": "4 5/8 −1 = 3 5/8"},
  {"l": "g5-divide-a-fraction-by-an-integer", "s": 4, "p": 1, "key": "pre-1", "c": {"k": "fractionbar", "den": 7, "shaded": 6}, "kind": "share-parts", "eq": "6/7 ÷2= 3/7", "a": "6/7 ÷2= 3/7"},
  {"l": "g5-fraction-line-plots", "s": 9, "p": null, "key": "ido-2", "c": {"k": "fractionbar", "den": 2, "shaded": 3, "label": "3 halves"}, "kind": "cups", "eq": "3× 1/2 = 3/2 = 1 1/2", "a": "3× 1/2 = 3/2 = 1 1/2"},
  {"l": "g5-multiply-fractions-by-integers", "s": 22, "p": null, "key": "youdo-4", "c": {"k": "fractionbar", "den": 5, "shaded": 12, "bars": 3}, "kind": "times-parts", "eq": "2 2/5 ×3=7 1/5", "a": "2 × 3 = 6; 2/5 × 3 = 1 1/5; 7 1/5"},
  {"l": "g3-add-fractions-and-mixed-numbers", "s": 11, "p": null, "key": "wedo-1", "c": {"k": "fractionbar", "den": 5, "shaded": 9, "bars": 2}, "kind": "mixed-add", "eq": "1 1/5 + 3/5 =1 4/5", "a": "1 1/5 + 3/5 =1 4/5"},
  {"l": "g3-add-fractions-and-mixed-numbers", "s": 19, "p": 3, "key": "youdo-3", "c": {"k": "mixedfrac", "num": 13, "den": 10, "show": "improper"}, "kind": "mixed-better", "eq": "5 7/10 + 6/10 = 6 3/10", "a": "6 3/10"},
  {"l": "g4-equivalent-fractions-and-decimals", "s": 11, "p": null, "key": "wedo-1", "c": {"k": "fractionbar", "den": 5, "shaded": 1}, "kind": "five-gaps", "eq": "1/5 = 2/10", "a": "1/5 = 2/10"},
  {"l": "g4-understand-percentages", "s": 21, "p": null, "key": "youdo-4", "c": {"k": "fractionbar", "den": 10, "shaded": 3}, "kind": "percent-true", "eq": "3/10 =30%", "a": "3/10 =30%"},
  {"l": "g5-equivalent-fractions-and-simplifying", "s": 18, "p": 3, "key": "youdo-6", "c": {"k": "fractionstrips", "dens": [1, 8, 9], "shade": {"8": 6, "9": 5}}, "kind": "simplest", "eq": "Simplest form: 5/9", "a": "Simplest form: 5/9"},
  {"l": "g5-pie-charts-with-percentages", "s": 4, "p": 2, "key": "pre-2", "c": {"k": "fractioncircles", "den": 4, "shaded": 1}, "kind": "percent-of", "eq": "1/4 of80=20", "a": "1/4 of80=20"}
];
let ok = 0, bad = 0; const no = (t, m) => { bad++; console.log('  ✗', t, m); }, yes = () => { ok++; };
// "3/4 = 6/8", "2 × 4 = 8", "2 1/3 > 1 2/3": every number sentence in the words
const NUM = '(?:\\d+ \\d+\\/\\d+|\\d+\\/\\d+|\\d+(?:,\\d{3})*(?:\\.\\d+)?%?)', SUM = new RegExp(`${NUM}(?: [+\\-×÷=<>] ${NUM})+`, 'g');
const val = t => { const p = /%$/.test(t); t = t.replace(/,/g, '').replace('%', ''); const m = t.match(/^(?:(\d+) )?(\d+)\/(\d+)$/); const v = m ? +(m[1] || 0) + m[2] / m[3] : +t; return p ? v / 100 : v; };
function side(t) { const L = t.split(/ ([+\-×÷]) /); let v = [val(L[0])], add = []; for (let i = 1; i < L.length; i += 2) { const b = val(L[i + 1]); if (L[i] === '×') v[v.length - 1] *= b; else if (L[i] === '÷') v[v.length - 1] /= b; else v.push(L[i] === '-' ? -b : b); } return v.reduce((a, b) => a + b, 0); }
function sums(text) { const out = []; text = text.replace(/ of (?=\d+ = )/g, ' × ').replace(/−/g, '-'); for (const m of text.matchAll(SUM)) { const after = text.slice(m.index + m[0].length, m.index + m[0].length + 12); if (/^( (with|is false|[a-z]+(ths?|rds?|half|halves))\b|, \d+ left)/.test(after)) continue; const P = m[0].split(/ ([=<>]) /); for (let i = 1; i < P.length; i += 2) { const a = side(P[i - 1]), b = side(P[i + 1]), r = P[i] === '=' ? Math.abs(a - b) < 1e-6 : P[i] === '<' ? a < b - 1e-9 : a > b + 1e-9; if (!r) out.push(m[0]); } } return out; }
const { report } = require('./still_there.js'), GONE = [], PART = (([i, n]) => (x, j) => !n || j % n === +i)((process.env.SHARD || '').split('/'));   // SHARD=0/4 runs the first of 4 parts
(async () => {
  const L = S.filter(x => !ONLY || x.kind === ONLY || x.l === ONLY || x.c.k === ONLY).filter(PART), by = {}; L.forEach(x => (by[x.l] = by[x.l] || []).push(x));
  const b = await chromium.launch(); let n = 0;
  for (const l in by) {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }), p = await ctx.newPage(), errs = []; await p.addInitScript(() => { window.AWSAJ_ASK_OFF = true; }); p.on('pageerror', e => errs.push(String(e).slice(0, 160)));
    await ctx.addInitScript(() => { localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); localStorage.setItem('awsajPlayer:tk:mode', '"show"'); });
    await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    await p.goto(`http://127.0.0.1:${PORT}/lessons/${l}/index.html?layout=aplus&bar=simple`, { waitUntil: 'domcontentloaded' });
    await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready, null, { timeout: 30000 }); await p.waitForTimeout(250);
    for (const x of by[l]) {
      const t = `${x.c.k} ${x.kind} ${l} ${x.key}:`; n++;
      const r = await p.evaluate(async x => {
        const sl = ms => new Promise(r => setTimeout(r, ms)); AwsajTK.live().forEach(c => { const q = c.win && c.win.querySelector('.close,.pclose,.apx,[aria-label="Close"]'); if (q) q.click(); }); await sl(60);
        const TC = typeof AwsajNav.toc === 'function' ? AwsajNav.toc() : AwsajNav.toc, at = TC.flatMap(t => t.items).find(i => i.key === x.key) || { slide: x.s, pick: x.p };      // where the problem is today, slides move
        AwsajPlayer.nav.go(at.slide, at.pick != null ? at.pick : -1); await sl(300); const cp = AwsajPlayer.currentProblem(); if (!cp || cp.key !== x.key) await sl(500);
        const row = document.querySelector('.gbest-top[data-best]'), flatc = c => JSON.stringify(Object.entries(c).filter(([k]) => k !== 'k').map(String).sort()), here = !!row && AwsajPlayer.bestParse(row).list.some(c => c.k === x.c.k && [c, AwsajPlayer.toolSwap(Object.assign({}, c))].some(d => flatc(d) === flatc(x.c)));   // is this set-up still offered on this problem?
        localStorage.setItem('awsajPlayer:tk:mode', '"show"'); AwsajAplus.openTool(AwsajPlayer.toolSwap(Object.assign({}, x.c))); await sl(600);
        const c = AwsajTK.live().filter(c => c.root.isConnected).pop(); if (!c) return { none: 'no tool', here }; if (!c.dplan) return { none: 'no Show me', here };
        const flat = h => { const d = document.createElement('div'); d.innerHTML = h; d.querySelectorAll('.fr').forEach(f => { f.textContent = ' ' + [...f.children].map(k => k.textContent).join('/') + ' '; }); return d.textContent.replace(/\u200a/g, ' ').replace(/\s+/g, ' ').replace(/ ([.,:;)])/g, '$1').trim(); };
        const own = /^[A-E]$/.test(c.dplan.kind || ''), out = { here, lands: !own || (c.parts && c.parts.length > 1) /* part 1 of several: its own answer */ ? !own || Math.abs(c.dplan.tr.ans.c / c.dplan.tr.ans.d - c.part.v[0]) < 1e-6 : AwsajTK.FracShow.judge(c.loaded, 'mixedfrac', c.dplan.tr.ans.c / c.dplan.tr.ans.d) !== false, kind: c.dplan.kind || '', own, n: c.dplan.steps.length, eq: flat(c.dplan.eq(true)), steps: [] };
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
      if (r.none) { if (r.here) no(t, r.none); else GONE.push(t.slice(0, -1)); continue; }
      const same = r.eq.replace(/\s/g, '') === x.eq.replace(/\s/g, '').replace(/\*/g, '×').replace(/-/g, '−'); if (r.own ? r.lands : same || r.eq.replace(/[\s−-]/g, '') === x.eq.replace(/[\s−-]/g, '').replace(/\*/g, '×').replace(/([\d.]) ?\/ ?(\d)/g, '$1/$2')) yes(); else if (!r.here) { GONE.push(t.slice(0, -1)); r.gone = 1; } else no(t, `says "${r.eq}", the lesson says "${x.eq}"`);
      if (r.n >= 3 && r.n <= 6) yes(); else no(t, r.n + ' steps');
      r.steps.forEach((s, i) => {
        const w = r.gone ? [] : sums(s.say); if (w.length) no(t, `step ${i + 1}: ${w.join(' ; ')}`); else yes();
        if (s.o.length) no(t, `step ${i + 1}: ${s.o.slice(0, 3).join(' | ')}`); else yes();
        if (s.still) no(t, `step ${i + 1}: ${s.still} parts not at their end after stop`); else yes();
        if (new Set(s.E).size > 1) no(t, `step ${i + 1}: wholes of ${s.E.join(', ')} px`); else yes();
        const last = i === r.n - 1; if (!last && s.eqEl) no(t, `step ${i + 1}: the answer shows already`); else if (last && !s.ends) no(t, 'no Why / Class echo at the end'); else yes();
      });
      if (errs.length) { no(t, errs[0]); errs.length = 0; }
    }
    await ctx.close();
  }
  if (!ONLY && !report(GONE, n)) no('all', 'too few cases are left');
  await b.close(); console.log(`${n} set-ups, ${ok} checks passed, ${bad} failed`); process.exit(bad ? 1 : 0);
})();
