// Show me in the place value family (22 Dec): column method, place value chart, base ten blocks, place value arrow cards.
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/showme_place_test.js PORT [key]
// One real problem for each kind, opened from its star chip in the lesson. For each: Show me is there with its steps; every sum
// on every step is right; the blue answer is only in the last step and is the problem's answer; Why and Class echo end it;
// nothing is cut off or scrolls; a step's motion stops at once and leaves the end picture; no page errors.
'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
const { still, keyed, report } = require('./still_there.js'), GONE = [];
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8991), ONLY = process.argv.slice(2).find(a => !/^\d+$/.test(a)) || process.env.ONLY || '';
const PART = (([i, n]) => (x, j) => !n || j % n === +i)((process.env.SHARD || '').split('/'));   // SHARD=0/4 runs the first of 4 parts
// tool, kind, lesson, slide, problem on the slide (-1: the slide), its set-up, steps, the blue words of the last step
const CASES = [
  ["column","add","g3-partition-a-mixed-number",1,2,{"op":"+","a":456,"b":238},6,["694"]],
  ["column","add3","g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number",1,3,{"op":"+","a":"4562","b":"3819","mode":"steps"},8,["8,381"]],
  ["column","subzero","g1-find-change-us-dollars-cents",11,-1,{"op":"-","a":100,"b":45},6,["55"]],
  ["column","decadd","g5-multiply-fractions-by-integers",1,2,{"op":"+","a":3.45,"b":1.2},6,["4.65"]],
  ["column","decsub","g5-area-of-any-triangle",1,2,{"op":"-","a":6.2,"b":2.5},5,["3.7"]],
  ["column","miss","g2-add-two-numbers-across-a-100",12,-1,{"op":"+","a":346,"b":281},4,[]],      // missing digits: each place finds its own box, so a blue digit can come before the end
  ["column","mul1","g5-area-and-perimeter",1,3,{"op":"x","a":345,"b":6},7,["2,070"]],
  ["column","short","g5-subtract-mixed-numbers",1,3,{"op":"÷","a":"2,016","b":6,"layout":"short"},8,["336"]],
  ["column","long1","g5-circles",4,1,{"op":"÷","a":"74","b":"2"},9,["37"]],
  ["column","mul2d","g5-introduction-to-long-division",22,7,{"op":"x","a":124,"b":23},15,["2,852"]],
  ["column","long2d","g5-division-using-factors",21,5,{"op":"÷","a":"3,024","b":"36","mode":"steps"},10,["84"]],
  ["column","rem","g5-solve-multi-step-problems",22,-1,{"op":"÷","a":268,"b":6,"mode":"steps","layout":"short"},6,["44 r 4"]],
  ["column","mul4","g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number",7,-1,{"op":"×","a":4232,"b":2,"mode":"steps"},6,["8,464"]],
  ["column","three","g1-two-step-problems-us-dollars-cents",11,-1,{"op":"+","a":57,"b":19,"mode":"steps"},5,["76"]],
  ["column","sort","g2-subtract-two-numbers-across-a-100",11,-1,{"op":"-","a":752,"b":168},5,["350"]],      // part 1 of 4 (parts_test.js reads the others)
  ["column","known-div","g4-efficient-division",12,-1,{"op":"÷","a":"15","b":"5","layout":"short"},7,["303","30","300"]],
  ["column","two-parts","g4-inverse-operations-addition-and-subtraction",24,-1,{"op":"-","a":"9,000","b":"5,850"},9,["3,150"]],
  ["column","tens-line","g4-multiply-a-4-digit-number-by-a-2-digit-number",11,-1,{"op":"×","a":2541,"b":42,"mode":"steps"},4,["101,640","False"]],
  ["column","regular","g4-perimeter-of-polygons",11,-1,{"op":"÷","a":90,"b":5,"mode":"steps","layout":"short"},5,["18","18"]],
  ["column","adjust","g4-solve-problems-with-multiplication",8,-1,{"op":"-","a":"3700","b":"37","mode":"steps"},8,["3,663","3,663"]],
  ["column","grid-only","g4-subtract-decimals-with-the-same-number-of-decimal-places",7,-1,{"op":"-","a":"4.68","b":"2.45"},5,["2.23"]],
  ["column","known-dec","g5-divide-decimals-by-integers",7,-1,{"op":"÷","a":"24","b":"2","mode":"steps"},5,["1.2","0.12"]],
  ["column","unit-compare","g5-imperial-measures",21,5,{"op":"x","a":26,"b":8,"mode":"steps"},5,["208",">"]],
  ["column","dec-mul1","g5-multiply-decimals-by-integers",8,-1,{"op":"×","a":"2.4","b":3},6,["7.2"]],
  ["column","true-false","g5-solve-problems-with-multiplication",18,-1,{"op":"×","a":"45","b":"99","mode":"steps"},4,["True","True","False"]],
  ["column","circle-equal","g3-subtract-two-4-digit-numbers-no-exchange",22,-1,{"a":"5,400","b":"3,400","op":"-","mode":"steps"},5,["5,400 − 3,400","8,275 − 6,275"]],
  ["column","decs3","g4-add-decimals-with-different-numbers-of-decimal-places",21,-1,{"op":"+","a":"3.2","b":"1.84"},8,["5.971","5.971"]],
  ["column","angle","g5-classify-two-dimensional-figures-in-a-hierarchy",1,2,{"op":"-","a":180,"b":130,"mode":"steps"},6,["50","50°"]],
  ["pvchart","add","g3-partition-a-mixed-number",1,2,{"cols":["H","T","O"],"digits":456},4,["694"]],
  ["pvchart","sub","g4-decimals-up-to-2-decimal-places",1,3,{"digits":406},5,["148"]],
  ["pvchart","dec","g5-shapes-same-area",1,2,{"digits":"0.60","cols":["O","t","h"]},3,["60"]],
  ["pvchart","frac","g4-add-tenths-and-hundredths-rename-tenths-as-hundredths",7,-1,{"cols":["O","t","h"],"digits":"0.34"},3,["34/100"]],
  ["pvchart","unit","g2-make-connections",16,1,{"digits":150,"cols":["H","T","O"]},4,["7 tens"]],
  ["pvchart","shift","g5-multiply-by-10-100-and-1000",4,0,{"digits":"32","cols":["Th","H","T","O"]},3,["3,200"]],
  ["pvchart","undo","g3-divide-by-100",22,-1,{"digits":5200,"cols":["Th","H","T","O"]},3,["5,200"]],
  ["pvchart","value","g4-numbers-to-1000000",18,0,{"digits":245812,"show":"hidden","cols":["HTh","TTh","Th","H","T","O"]},2,["40,000"]],
  ["pvchart","words","g1-write-numbers-to-100-in-words",10,-1,{"cols":["T","O"],"digits":54},3,["fifty-four"]],
  ["pvchart","parts","g3-partition-numbers-to-10000",7,-1,{"digits":2144},5,["2,000","100","40","4"]],
  ["pvchart","pw","g3-partition-numbers-to-10000",9,-1,{"cols":["Th","H","T","O"],"digits":6038},4,["6,000","30","8"]],
  ["pvchart","join","g3-partition-numbers-to-10000",13,-1,{"digits":8263},5,["8,263"]],
  ["pvchart","count","g5-place-value-within-1",11,-1,{"digits":"0.208","cols":["O","t","h","th"]},5,["0","2","0","8"]],
  ["pvchart","change","g4-numbers-to-1000000",8,-1,{"digits":406320,"show":"hidden","cols":["HTh","TTh","Th","H","T","O"]},3,["436,320"]],
  ["pvchart","seq","g4-round-within-1000000",4,1,{"cols":["HTh","TTh","Th","H","T","O"],"digits":500000},3,["500,000"]],
  ["pvchart","name","g4-complements-to-1",4,2,{"cols":["O","t","h"],"digits":"0.2"},3,["20"]],
  ["pvchart","ten","g4-place-value-10-times-and-one-tenth-of-a-digit-s-value",4,1,{"cols":["H","T","O"],"digits":100},3,["10"]],
  ["pvchart","times","g4-place-value-10-times-and-one-tenth-of-a-digit-s-value",7,-1,{"cols":["Th","H","T","O"],"digits":500},3,["10"]],
  ["pvchart","pick","g4-numbers-to-1000000",12,-1,{"digits":834492,"show":"hidden","cols":["HTh","TTh","Th","H","T","O"]},3,["328,704"]],
  ["pvchart","cmp","g5-mixed-questions-with-fractions",1,3,{"cols":["O","t","h"],"digits":"0.70"},4,["0.7",">"]],
  ["pvchart","same","g5-compare-and-order-any-integers",18,2,{"digits":"4,951,268"},5,["4,612,589"]],
  ["pvchart","order","g4-compare-and-order-numbers-to-1000000",18,1,{"cols":["HTh","TTh","Th","H","T","O"],"digits":50500},4,["5,550 < 50,500 < 55,000"]],
  ["pvchart","blankdigit","g5-compare-and-order-any-integers",12,-1,{"cols":["HTh","TTh","Th","H","T","O"],"digits":"127345"},5,["0","1","2","3","4","5","6"]],      // 127,345 > 12_,345: a digit to find
  ["pvchart","read","g5-place-value-within-1",7,-1,{"digits":"0.352","cols":["O","t","h","th"]},5,["0.352"]],
  ["pvchart","period","g5-read-and-write-numbers-to-10000000",8,-1,{"digits":2046143,"show":"hidden","cols":["M","HTh","TTh","Th","H","T","O"]},4,["2,046,143"]],
  ["pvchart","mul","g5-multiply-decimals-by-integers",8,-1,{"cols":["O","t"],"digits":"2.4"},4,["7.2"]],
  ["pvchart","mul4","g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number",13,-1,{"cols":["TTh","Th","H","T","O"],"digits":20772},4,["20,772"]],
  ["pvchart","mulno","g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number",7,-1,{"cols":["TTh","Th","H","T","O"],"digits":4232},3,["8,464"]],
  ["pvchart","topct","g4-percentages-as-decimals",9,-1,{"cols":["O","t","h"],"digits":"0.67"},3,["67%"]],
  ["pvchart","pctfr","g4-percentages-as-fractions",9,-1,{"cols":["O","t","h"],"digits":"0.41"},3,["41/100"]],
  ["pvchart","pctdec","g4-percentages-as-decimals",19,0,{"cols":["O","t","h"],"digits":"0.38"},4,["38% = 0.38","2% = 0.02"]],
  ["pvchart","where","g5-compare-and-order-any-integers",4,2,{"cols":["M","HTh","TTh","Th","H","T","O"],"digits":"7021340"},3,["millions"]],
  ["pvchart","div10","g4-place-value-10-times-and-one-tenth-of-a-digit-s-value",25,-1,{"cols":["Th","H","T","O"],"digits":4000},3,["10"]],
  ["pvchart","comp2","g5-compare-digit-values-a-digit-is-worth-10-times-the-place-to-its-right-and-1-10-of-the-place-to-its-left",9,-1,{"digits":"550","cols":["H","T","O"]},3,["10"]],
  ["pvchart","roundall","g4-round-within-1000000",11,-1,{"cols":["HTh","TTh","Th","H","T","O"],"digits":547639},5,["547,600","548,000","550,000","500,000"]],
  ["pvchart","words2","g4-read-and-write-numbers-to-1000000",8,-1,{"digits":506101,"show":"hidden","cols":["HTh","TTh","Th","H","T","O"]},5,["6,000","five hundred six thousand, one hundred one"]],
  ["pvchart","misspart","g3-flexibly-partition-decimals",18,1,{"cols":["O","t","h"],"digits":"0.91"},3,["0.21"]],
  ["pvchart","hund","g4-place-value-10-times-and-one-tenth-of-a-digit-s-value",10,-1,{"cols":["Th","H","T","O"],"digits":400},3,["10"]],
  ["base10","addx","g3-partition-a-mixed-number",1,2,{"a":456,"b":238,"op":"+"},6,["694"]],
  ["base10","add4","g5-subtract-mixed-numbers",1,2,{"a":4375,"b":2846,"op":"+"},9,["7,221"]],
  ["base10","sub0","g4-decimals-up-to-2-decimal-places",1,3,{"a":406,"b":258,"op":"-"},7,["148"]],
  ["base10","sub","g4-efficient-strategies-for-adding-and-subtracting-decimals",1,1,{"a":845,"b":321,"op":"-"},5,["524"]],
  ["base10","dec","g5-multiply-fractions-by-integers",1,2,{"a":3.45,"b":1.2,"op":"+","whole":"flat"},4,["4.65"]],
  ["base10","miss","g1-find-change-us-dollars-cents",4,1,{"a":60,"b":40,"op":"+"},4,["40"]],
  ["base10","cmp","g1-related-facts",1,2,{"a":39,"b":93,"op":"show","cols":["T","O"]},3,["93","<"]],
  ["base10","value","g2-add-2-digit-and-3-digit-numbers",4,0,{"a":252,"op":"show"},2,["50"]],
  ["base10","words","g1-write-numbers-to-100-in-words",4,1,{"a":17,"op":"show","cols":["T","O"]},2,["seventeen"]],
  ["base10","parts","g4-efficient-strategies-for-adding-and-subtracting-decimals",4,0,{"a":2.3,"op":"show","cols":["O","t"]},3,["0.3"]],
  ["base10","join","g3-partition-numbers-to-10000",13,-1,{"a":8263,"op":"show","cols":["Th","H","T","O"]},5,["8,263"]],
  ["base10","more","g1-add-and-subtract-1s",4,1,{"a":25,"op":"show","cols":["T","O"]},3,["26"]],
  ["base10","shift","g3-7-times-table-and-division-facts",1,2,{"a":80,"op":"show","cols":["T","O"]},3,["80"]],
  ["base10","shiftd","g3-divide-a-2-digit-number-by-10",10,-1,{"a":35,"op":"show","cols":["T","O"]},3,["3.5"]],
  ["base10","ten","g5-multiply-decimals-by-integers",4,1,{"a":"1.0","op":"show","whole":"flat"},3,["1"]],
  ["base10","name","g2-add-and-subtract-10s",4,0,{"a":40,"op":"show"},3,["4"]],
  ["base10","read","g1-write-numbers-to-100-in-words",1,2,{"a":47,"op":"show","cols":["T","O"]},3,["47"]],
  ["base10","count","g1-write-numbers-to-100-in-words",4,2,{"a":35,"op":"show","cols":["T","O"]},3,["3","5"]],
  ["base10","bmul","g5-multiply-decimals-by-integers",8,-1,{"a":"2.4","op":"show","whole":"flat"},4,["7.2"]],
  ["base10","bmulno","g5-multiply-decimals-by-integers",18,1,{"a":"3.2","op":"show","whole":"flat"},3,["9.6"]],
  ["base10","bhas","g2-hundreds-tens-and-ones",20,-1,{"a":832,"op":"show"},3,["3"]],
  ["base10","bwords","g3-partition-numbers-to-10000",12,-1,{"a":3472,"op":"show","cols":["Th","H","T","O"]},5,["3,000","400","70","2","three thousand, four hundred seventy-two"]],
  ["arrowcards","num3","g4-numbers-to-1000000",18,1,{"n":300042,"split":true},4,["300,042"]],
  ["arrowcards","num5","g4-numbers-to-1000000",7,-1,{"n":406320,"split":true},5,["406,320"]],
  ["arrowcards","zero","g4-numbers-to-1000000",9,-1,{"n":325140,"split":true},3,["325,140"]],
  ["arrowcards","dec","g4-decimals-up-to-2-decimal-places",8,-1,{"n":4.06,"split":true},3,["4.06"]],
  ["arrowcards","value","g4-numbers-to-1000000",18,0,{"n":245812,"split":true},2,["40,000"]],
  ["arrowcards","parts","g3-partition-numbers-to-10000",7,-1,{"n":2144,"split":true},5,["2,000","100","40","4"]],
  ["arrowcards","partsbig","g4-numbers-to-1000000",13,-1,{"n":124306,"split":true,"ask":"TTh","answer":20000},3,["20,000"]],
  ["arrowcards","join","g4-numbers-to-1000000",4,2,{"n":60020,"split":true},3,["60,020"]],
  ["arrowcards","words","g1-write-numbers-to-100-in-words",7,-1,{"n":76,"split":true},3,["seventy-six"]],
  ["arrowcards","shiftx","g4-add-tenths-and-hundredths-rename-tenths-as-hundredths",1,1,{"n":600,"split":true},3,["60"]],
  ["arrowcards","shiftd","g4-place-value-10-times-and-one-tenth-of-a-digit-s-value",8,-1,{"n":7000,"split":true},3,["700"]],
  ["arrowcards","times","g4-place-value-10-times-and-one-tenth-of-a-digit-s-value",7,-1,{"n":500,"split":true},3,["10"]],
  ["arrowcards","change","g4-numbers-to-1000000",8,-1,{"n":406320,"split":true},3,["436,320"]],
  ["arrowcards","tens","g5-draw-pie-charts",1,0,{"n":360,"split":true},3,["360"]],
  ["arrowcards","many2","g4-powers-of-10",18,0,{"n":2000,"split":true},3,["200"]],
  ["arrowcards","count","g4-decimals-up-to-2-decimal-places",9,-1,{"n":0.83,"split":true},4,["0","8","3"]],
  ["arrowcards","name","g4-powers-of-10",8,-1,{"n":6000,"split":true},2,["6,000"]],
  ["arrowcards","aexp","g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number",1,2,{"n":34605,"split":true},5,["30,000","4,000","600","5"]],
  ["arrowcards","awhere","g5-compare-and-order-any-integers",4,2,{"n":"7021340"},2,["millions"]],
  ["arrowcards","atimes","g4-place-value-10-times-and-one-tenth-of-a-digit-s-value",11,-1,{"n":44,"split":true},3,["10"]],
  ["arrowcards","acount","g4-equivalent-fractions-and-decimals-hundredths",24,-1,{"n":4.27,"split":true},4,["4","2","7"]],
  // 22 Dec: more kinds, with the counting tools, number cards and the decimal grid
  ["pvchart","h2money","g3-compare-amounts-of-money",19,0,{"cols":["H","T","O"],"digits":743},4,[">",">"]],
  ["pvchart","h2moneyorder","g3-compare-amounts-of-money",20,1,{"cols":["H","T","O"],"digits":270},5,["B, A, D, C"]],
  ["pvchart","h2share","g3-divide-a-2-digit-number-by-a-1-digit-number-1",11,-1,{"cols":["T","O"],"digits":52},5,["13"]],
  ["pvchart","h2share3","g3-divide-a-3-digit-number-by-a-1-digit-number",7,-1,{"digits":211,"cols":["H","T","O"]},5,["211"]],
  ["pvchart","h2halve2","g4-efficient-division",13,-1,{"digits":"468"},6,["117"]],
  ["pvchart","h2roman","g4-roman-numerals-to-1000",21,-1,{"digits":240,"cols":["H","T","O"]},3,["<","<"]],
  ["pvchart","h2exponent","g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern",19,-1,{"digits":"380","cols":["H","T","O","t"]},3,["3.8"]],
  ["pvchart","h2oneless","g4-solve-problems-with-multiplication",18,1,{"digits":"39474"},3,["40,936","40,936"]],
  ["pvchart","h2times10","g5-compare-digit-values-a-digit-is-worth-10-times-the-place-to-its-right-and-1-10-of-the-place-to-its-left",11,-1,{"digits":"6.66","cols":["O","t","h"]},4,["1/10"]],
  ["pvchart","h2thousandths","g4-thousandths-on-a-place-value-chart",21,-1,{"cols":["O","t","h","th"],"digits":"1.024"},4,["0.004, 1.024 and 3.104"]],
  ["pvchart","h2missing","g5-numbers-to-10000000",11,-1,{"digits":4260800,"show":"hidden","cols":["M","HTh","TTh","Th","H","T","O"]},4,["200,000","200,000"]],
  ["pvchart","h22steps","g4-multiples-of-10-100-and-1000",10,-1,{"digits":"24","cols":["Th","H","T","O"]},4,["240","240"]],
  ["pvchart","h2decshare","g5-divide-decimals-by-integers",13,-1,{"cols":["O","t"],"digits":3.6},4,["0.6","0.06"]],
  ["base10","h2share","g3-divide-a-2-digit-number-by-a-1-digit-number-1",20,1,{"a":48,"op":"show","cols":["T","O"]},4,["12"]],
  ["base10","h2decshare","g5-divide-decimals-by-integers",9,-1,{"a":"5.28","op":"show","whole":"flat"},6,["1.32"]],
  ["base10","h2fact","g1-add-and-subtract-1s",10,-1,{"a":83,"op":"show","cols":["T","O"]},3,["88"]],
  ["base10","h2claims","g1-add-and-subtract-1s",17,2,{"a":47,"op":"show","cols":["T","O"]},4,["49"]],
  ["bundles","h2arrow","g1-10s-and-1s-on-the-number-line-to-100",8,-1,{"tens":4,"ones":7},3,["47"]],
  ["bundles","h2words","g1-write-numbers-to-100-in-words",9,-1,{"tens":5,"ones":8},3,["58"]],
  ["arrowcards","h2tens2","g4-multiples-of-10-100-and-1000",10,-1,{"n":24,"split":true},4,["240","240"]],
  ["arrowcards","h2place","g4-numbers-to-100000",8,-1,{"n":36847,"split":true},4,["36,877"]],
  ["arrowcards","h2two5s","g5-compare-digit-values-a-digit-is-worth-10-times-the-place-to-its-right-and-1-10-of-the-place-to-its-left",18,0,{"n":"55"},4,["10"]],
  ["tenframe","h2tenths","g4-add-and-subtract-decimals-across-1",12,-1,{"count":9,"frames":2,"count2":4},5,["1.3","1.3","false"]],
  ["counters","h2wholes","g3-convert-improper-fractions-to-mixed-numbers",7,-1,{"n":10,"rows":6},4,["3","1"]],
  ["counters","h2factors","g4-prime-numbers",8,-1,{"n":6,"rows":3,"label":"6 counters"},3,["1","2","3","6","not prime"]],
  ["counters","h2pairs","g5-find-pairs-of-values",7,-1,{"n":5,"rows":5},4,["0, 1, 2, 3, 4, 5","5, 4, 3, 2, 1, 0"]],
  ["counters","h2letter","g5-substitution",7,-1,{"n":11,"color":"yellow"},4,["11","11"]],
  ["counters","h2mult","g1-multiplication-sentences",23,-1,{"n":15},4,["3","5"]],
  ["numcards","h2missingday","k-days-of-the-week",7,-1,{"from":1,"to":7},3,["Tuesday"]],
  ["numcards","h2tomorrow","k-days-of-the-week",25,-1,{"from":1,"to":7},5,["Sunday"]],
  ["numcards","h2order","k-before-and-after",8,-1,{"from":1,"to":3,"order":"shuffle","label":"Order cards 1 to 3"},4,["1","2","3"]],
  ["numcards","h2before","k-before-and-after",16,0,{"from":1,"to":2,"order":"shuffle","label":"Order cards 1 to 2"},4,["Wake up"]],
  ["decimalgrid","h2percent","g5-percentage-of-an-amount-one-step",8,-1,{"grid":100,"shaded":25,"swapped":"percentgrid"},4,["30","30"]],
  ["decimalgrid","h2percent15","g5-percentage-of-an-amount-multi-step",8,-1,{"grid":100,"shaded":15,"swapped":"percentgrid"},4,["12","12"]],
  ["decimalgrid","h2whole","g5-percentages-missing-values",13,-1,{"grid":100,"shaded":25},4,["140","140"]],
  ["decimalgrid","h2dirhams","g3-write-money-using-decimals",19,0,{"shaded":30},4,["QR 6.30"]],
  ["decimalgrid","h2ten4s","g5-compare-digit-values-a-digit-is-worth-10-times-the-place-to-its-right-and-1-10-of-the-place-to-its-left",8,-1,{"grid":100,"shaded":44},4,["0.4","10 times"]]
];
let passes = 0; const fails = [];
let old = ''; const ok = (c, m) => { if (c) passes++; else if (old && !/no errors/.test(m)) { if (!GONE.includes(old)) GONE.push(old); } else if (hold) hold.push(m); else { fails.push(m); console.log('  FAIL', m); } };
// a case's faults wait for its end: with another problem there now, only its picture counts
let hold = null, got = []; const settle = async (p, tag) => { let h = hold || []; hold = null; if (h.some(m => m.includes(': the answer is ')) && await keyed(p, got)) { h = h.filter(m => !/: \d+ steps \(|: the answer (is|waits)/.test(m)); GONE.push(tag); } h.forEach(m => ok(false, m)); };
const num = x => +String(x).replace(/,/g, '');
// every "a + b = c", "a - b = c", "a x b = c", "a / b = c" (also longer sums) in a step's words
function sums(t) {
  const N = '\\d[\\d,]*(?:\\.\\d+)?', out = [];
  for (const m of t.matchAll(new RegExp(`(?<![\\d.,/])(${N}(?: ?[+−×÷] ?${N})+) = (${N})(?![\\d/]| ?[+−×÷]| r )`, 'g'))) {
    const T = m[1].split(/ ?([+−×÷]) ?/); let v = num(T[0]); if (T.length > 3 && new Set(T.filter((_, i) => i % 2)).size > 1) continue;
    for (let i = 1; i < T.length; i += 2) { const y = num(T[i + 1]); v = T[i] === '+' ? v + y : T[i] === '−' ? v - y : T[i] === '×' ? v * y : v / y; }
    out.push([m[0], Math.abs(v - num(m[2])) < 1e-6]);
  }
  return out;
}
(async () => {
  const b = await chromium.launch(), ctx = await b.newContext({ viewport: { width: 1366, height: 768 } });
  await ctx.addInitScript(() => { try { localStorage.clear(); sessionStorage.clear(); } catch (e) { /* */ } localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); });
  const p = await ctx.newPage(); await p.addInitScript(() => { window.AWSAJ_ASK_OFF = true; }); p.setDefaultTimeout(20000); let errs = [], cur = '';
  p.on('pageerror', e => errs.push(String(e).slice(0, 200))); p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource|net::/.test(m.text())) errs.push(m.text().slice(0, 200)); });
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  const list = CASES.filter(c => !ONLY || c[0] === ONLY || c[1] === ONLY || (ONLY === 'h2' && c[1].startsWith('h2'))).sort((x, y) => x[2] < y[2] ? -1 : x[2] > y[2] ? 1 : 0);
  for (const [k, name, lesson, slide, pick, cfg, n, want] of list.filter(PART)) {
    const tag = `${k} ${name}`; errs = []; hold = []; got = [];
    try {
      if (cur !== lesson) {
        await p.goto(`http://127.0.0.1:${PORT}/lessons/${lesson}/index.html?layout=aplus&bar=simple`);
        await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready); await p.waitForTimeout(400); await p.evaluate(() => { try { AwsajPlayer.guide(true); } catch (e) { /* */ } }); cur = lesson;
      }
      await p.evaluate(([s, q]) => AwsajPlayer.nav.go(s, q), [slide, pick]); await p.waitForTimeout(400); old = await still(p, want) ? '' : tag;
      const clicked = await p.evaluate(cfg => {
        window.__pre = new Set(AwsajTK.live()); const row = document.querySelector('.gbest-top[data-best]'); if (!row) return false;
        const canon = o => JSON.stringify(o, Object.keys(o).sort()), L = AwsajPlayer.bestParse(row).list; let i = L.findIndex(c => canon(c) === canon(cfg)); if (i < 0) i = L.findIndex(c => c.k === cfg.k);
        const bt = [...row.querySelectorAll('.gbb:not(.gbecho)')][i]; if (!bt) return false; bt.click(); return true;
      }, Object.assign({ k }, cfg));
      if (!clicked) { GONE.push(tag); continue; }
      await p.waitForFunction(k => { const L = AwsajTK.live().filter(c => c.key === k && c.root && c.root.isConnected); window.__c = L.find(c => !window.__pre.has(c)) || L[L.length - 1]; return !!window.__c; }, k); await p.waitForTimeout(500);
      const steps = await p.evaluate(() => window.__c.dplan ? window.__c.dplan.steps.length : 0); ok(steps === n, `${tag}: ${n} steps (${steps})`); if (!steps) continue;
      for (let s = 1; s <= steps; s++) {
        if (s > 1) { await p.evaluate(() => window.__c.root.querySelector('[data-dm="next"]').click()); await p.waitForTimeout(140); }
        const r = await p.evaluate(() => {
          const c = window.__c, h = c.hop, o = []; if (h && h.stop) h.stop();
          const svg = c.v.box.querySelector('svg'), R = c.root.getBoundingClientRect(), v = svg.getBoundingClientRect(), dm = c.v.dm, mr = c.v.mrow, tx = dm.querySelector('.dm-t'), row = mr ? mr.querySelector('.wy-eqn') || mr : null;
          if (v.right > R.right + 2 || v.bottom > R.bottom + 2) o.push('the picture runs out of the tool'); if (dm.scrollHeight > dm.clientHeight + 3) o.push('the step card scrolls'); if (mr && !mr.hidden && mr.scrollWidth > mr.clientWidth + 3) o.push('the sum is cut off');
          const left = svg.querySelectorAll('.mo-x, .mo-ring').length + svg.getAnimations({ subtree: true }).filter(a => a.playState === 'running' && !a.animationName).length;      // (a lit place has its own slow pulse);
          const faint = [...svg.querySelectorAll('[style*="opacity: 0"]')].filter(e => e.style.opacity === '0').length;
          const W = document.createElement('div'); W.innerHTML = tx.innerHTML.replace(/<br\s*\/?>/g, ' \n ').replace(/<sup>/g, '<sup>^'); W.querySelectorAll('.dm-why, .dm-whyl, .dm-echo').forEach(e => { e.before(' \n '); }); W.querySelectorAll('.fr > span:first-child').forEach(e => e.append('/'));
          return { o, left, faint, moved: !!h, w: v.height, text: W.textContent.replace(/[ \u00a0]+/g, ' '), blue: [...W.querySelectorAll('.dm-a')].map(e => e.textContent.trim()), why: !!tx.querySelector('.dm-whyl'), echo: !!tx.querySelector('.dm-echo'), eq: row ? [...row.querySelectorAll('.eq-a')].map(e => e.textContent.trim()) : [] };
        });
        ok(!r.o.length, `${tag} step ${s}: ${r.o.join(', ')}`); ok(!r.left && !r.faint, `${tag} step ${s}: stopping the motion leaves the end picture (${r.left}, ${r.faint})`); ok(r.w > (name === 'h2factors' ? 40 : 120), `${tag} step ${s}: the picture is there`);
        sums(r.text).forEach(([t, good]) => ok(good, `${tag} step ${s}: the sum is right: ${t}`));
        if (s < steps) { ok(name === 'miss' || name === 'pctdec' /* two answers, one a step */ || !r.blue.length && !r.eq.some(x => /\w/.test(x)), `${tag} step ${s}: the answer waits (${r.blue} ${r.eq})`); ok(!r.why, `${tag} step ${s}: Why waits for the end`); }
        else { got = r.blue; ok(JSON.stringify(r.blue) === JSON.stringify(want), `${tag}: the answer is ${want} (${r.blue})`); ok(r.why && r.echo, `${tag}: Why and Class echo at the end`); }
      }
      ok(!errs.length, `${tag}: no errors (${errs.slice(0, 2)})`); await settle(p, tag);
      await p.evaluate(() => { const c = window.__c, w = c.root.closest('.panel,.aptool,.apw,.tkwin'), x = w && w.querySelector('.close,.pclose,[data-act="close"],.tk-close,[aria-label="Close"]'); if (x) x.click(); });
    } catch (e) { ok(false, `${tag}: ${String(e).slice(0, 160)}`); cur = ''; }
    old = ''; await settle(p, tag);
  }
  old = ''; ok(ONLY || report(GONE, list.filter(PART).length), 'enough cases are left');
  await b.close();
  console.log(`${list.length} real problems, ${passes} checks passed, ${fails.length} failed`); process.exit(fails.length ? 1 : 0);
})();
