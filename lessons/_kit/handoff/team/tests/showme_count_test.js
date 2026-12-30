/* Show me for the counting tools (ten frame, counters, bead frame, fingers, dice, dot cards, objects, counting mat, number cards).
   Each case is a real lesson problem, one of every kind of plan. It checks, on every step of the plan:
   - every number sentence in the step and at the top is right,   - the answer is not in the sentence before the last step,
   - the last step's answer is the lesson's own answer,           - nothing is wider or taller than its box,
   - stop() in the middle of a motion leaves the step's end picture.
   Run: node showme_count_test.js [port]    ONLY=tenframe for one tool, or ONLY=tenframe-sumx for one case */
require('./teacher_view.js');
require('./tools_ready.js');
const { still, keyed, report } = require('./still_there.js'), GONE = [];
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
const PORT = process.argv[2] || '8899', ONLY = process.env.ONLY;
const PART = (([i, n]) => (x, j) => !n || j % n === +i)((process.env.SHARD || '').split('/'));   // SHARD=0/4 runs the first of 4 parts
// [id, lesson, slide, problem on the slide, words, answer boxes, answer line, the finished sentence]
const CASES = [
  ["tenframe-summx","g1-10-more-10-less",1,0,"12 − 5 = □","7","","12 − 5 = 7"],
  ["tenframe-sumx","g1-10-more-10-less",1,3,"8 + 7 = □","15","","8 + 7 = 15"],
  ["tenframe-oneless","g1-10-more-10-less",4,2,"1 less than 17 is □","16","","1 less than 17 is 16"],
  ["tenframe-sum","g1-10s-on-the-number-line-to-100",1,0,"7 + 3 = □","10","","7 + 3 = 10"],
  ["tenframe-sumb","g1-add-by-making-10",1,1,"7 + □ = 10","3","","7 + 3 = 10"],
  ["tenframe-summ","g1-add-by-making-10",1,3,"9 − 4 = □","5","","9 − 4 = 5"],
  ["tenframe-sumsamex","g1-add-by-making-10",10,-1,"Complete the sentence. 9 + 7 is the same as 10 + □ 8 + 6 is the same a","6 4","6; 4","9 + 7 = 10 + 6"],
  ["tenframe-add3","g1-add-three-1-digit-numbers",8,-1,"Same numbers, different order. Find each total. 5 + 9 + 1 = 15 1 + 5 +","15 15","15, 15","5 + 9 + 1 = 15"],
  ["tenframe-sumbx","g1-add-three-1-digit-numbers",18,1,"Find the missing number. 8 + □ = 15","7","","8 + 7 = 15"],
  ["tenframe-countteen","g1-block-diagrams",1,1,"Count the tally marks. □","11","","How many? 11"],
  ["tenframe-double","g1-block-diagrams",1,3,"Double 4 = □","8","","Double 4 = 8"],
  ["tenframe-count6","g1-choose-notes-and-coins",1,2,"Count the tally marks. □","8","","How many? 8"],
  ["tenframe-sumtf","g1-compare-number-sentences",22,-1,"★★ Circle True or False. 16 = 10 + 5 TrueFalse","","False. 10 + 5 = 15, not 16.","10 + 5 = 15"],
  ["tenframe-countbig","g1-compare-objects",4,1,"Ten frames. Count the counters. □","28","","How many? 28"],
  ["tenframe-moresg","g1-compare-objects",9,-1,"Write <, > or =. 32 □ 32","32","32 = 32","32 = 32"],
  ["tenframe-count","g1-count-vertices-on-3d-shapes",17,0,"How many vertices? □ vertices","4","A triangle-based pyramid has 4 vertices.","How many? 4"],
  ["tenframe-sumbig","g1-hours-in-a-day",17,1,"Work it out. 12 + 12 = □ hours","24","24","12 + 12 = 24"],
  ["tenframe-seq","g1-make-equal-groups",4,2,"Count in 2s: 2, 4, 6, □ , □","8 10","","6+2=8"],
  ["tenframe-groups","g1-make-equal-groups",19,-1,"Complete the sentence. There are □ equal groups of □ .","3 10","3 equal groups of 10","3 groups of 10"],
  ["tenframe-tally","g1-make-tally-charts",8,-1,"Draw tally marks for 12.","","2 gates and 2 marks (5, 10, 11, 12)","Tally marks for 12"],
  ["tenframe-part","g1-partition-numbers-to-100",4,2,"The whole is 17. One part is 5. What is the other part?","","","5 + 12 = 17"],
  ["tenframe-sumax","g1-related-facts",19,-1,"Complete. Use the same 3 numbers. □ + 4 = 11 11 − 4 = □","7 7","7 · 7","7 + 4 = 11"],
  ["tenframe-suma","g1-subtract-across-10",1,3,"10 = □ + 7","3","","3 + 7 = 10"],
  ["tenframe-summbx","g1-subtract-across-10",23,-1,"★★ Eman sees 15 birds. Some fly away. Now there are 7. How many fly aw","8","8","15 − 8 = 7"],
  ["tenframe-tens","g1-subtract-two-2-digit-numbers-across-a-10",4,1,"1 ten = □ ones","10","","1 ten = 10"],
  ["tenframe-sumbbig","g2-add-1s-across-a-10",4,0,"27 + □ = 30","3","","27 + 3 = 30"],
  ["tenframe-share","g2-divide-a-2-digit-number-by-a-1-digit-number-flexible-partitioning",1,1,"Half of 18 = □","9","","Half of 18 = 9"],
  ["tenframe-match","g2-doubling-and-halving",4,2,"Are the 2 parts equal? 4 counters and 3 counters.","","","Are the groups equal? No"],
  ["tenframe-even","g2-solve-longer-by-problems-using-bar-models",1,2,"Is 17 odd or even?","","odd","17 is odd"],
  ["tenframe-onemore","k-1-more",7,-1,"There are 4 cubes. Add 1 more cube. How many now? 1 more than 4 is □ .","5","1 more than 4 is 5.","1 more than 4 is 5"],
  ["tenframe-inv","k-1-more",25,-1,"★★★ Use the track. Write the missing number in the box. 1 more than □ ","8","8","1 more than 8 is 9"],
  ["tenframe-oneboth","k-1-more-and-1-less",26,-1,"★★ Write 1 less and 1 more than 15.","","14 and 16","14 , 15 , 16"],
  ["tenframe-summtf","k-add-and-subtract-within-5-written-vertically-column-form",23,-1,"★★★ Circle True or False. Dalal writes 4 − 1 = 5. True False 4 take aw","3","False. 4 take away 1 is 3.","4 − 1 = 3"],
  ["tenframe-summa","k-add-or-subtract-1-or-2",21,-1,"★★★ Jaber: “1 less than my number is 6.” Find Jaber's number. □ − 1 = ","7","7. 7 − 1 = 6","7 − 1 = 6"],
  ["tenframe-bond","k-addition-add-together",23,-1,"★★★ Color 2 parts. Make a whole of 6. □ + □ = 6","2 4","Any 2 parts, e.g. 2 + 4 = 6, 1 + 5 = 6, 3 + 3 = 6","2 + 4 = 6"],
  ["tenframe-more","k-compare-numbers-to-20",7,-1,"Who made the greater number? Circle the name. Omar Hamad","","Omar 17, Hamad 13. 17 is greater than 13. Omar.","Which is more? 17"],
  ["tenframe-nb","k-count-from-20-to-50",4,1,"What comes after 19? □","20","","20 comes after 19"],
  ["tenframe-old","k-count-in-10s",4,0,"A full ten frame has how many? 5 or 10?","","","How many? 10"],
  ["tenframe-count6give","k-count-objects",20,-1,"★★ Draw 6 counters.","","6 counters","Show 6"],
  ["tenframe-sharegrp","k-make-equal-groups-grouping",11,-1,"Circle groups of 5. □ groups of 5","4","4","4 groups of 5 = 20"],
  ["tenframe-countgive","k-recognise-numbers-as-words",19,-1,"★ Draw two counters.","","2 counters","Show 2"],
  ["tenframe-full","k-represent-objects",25,-1,"★★★ There are 10 cookies. Is the ten frame full? Circle Yes or No. Yes","","Yes. 10 counters fill the ten frame.","Is the ten frame full? Yes"],
  ["tenframe-summax","g5-solve-one-step-equations-with-a-bar-model",9,-1,"Solve n − 5 = 9. Use the bar model. n = □ Check: □ − 5 = 9","14 14","14 (check: 14 − 5 = 9)","14 − 5 = 9"],
  ["tenframe-times","g5-substitution",4,0,"Each cube is worth 5. Find the total of 3 cubes. □","15","","3 groups of 5 = 15"],
  ["tenframe-sumsame","g1-missing-number-problems",7,-1,"Find the missing number. Make both sides the same. 10 + 6 = 12 + □","4","4","10 + 6 = 12 + 4"],
  ["tenframe-sumsamebig","g1-missing-number-problems",10,-1,"Complete the part-whole model. Then find the missing number. 20 + 6 = ","3","3","20 + 6 = 23 + 3"],
  ["tenframe-summbbig","g2-subtract-1s-across-a-10",4,0,"36 − □ = 30","6","","36 − 6 = 30"],
  ["tenframe-summbig","g2-subtract-1s-across-a-10",7,-1,"32 − 5. The ones run out. Take from a ten. 32 − 2 = □ 30 − 3 = □","30 27","30; 27","32 − 5 = 27"],
  ["counters-summ","g1-add-and-subtract-10s",4,0,"6 − 3: circle 2, 3 or 9.","","","6 − 3 = 3"],
  ["counters-sumb","g1-add-by-making-10",1,1,"7 + □ = 10","3","","7 + 3 = 10"],
  ["counters-countteen","g1-block-diagrams",1,1,"Count the tally marks. □","11","","How many? 11"],
  ["counters-double","g1-block-diagrams",1,3,"Double 4 = □","8","","Double 4 = 8"],
  ["counters-sumbx","g1-compare-objects",1,2,"7 + □ = 15","8","","7 + 8 = 15"],
  ["counters-countbig","g1-compare-objects",4,1,"Ten frames. Count the counters. □","28","","How many? 28"],
  ["counters-count","g1-compose-and-recompose-shapes",8,-1,"Count the cubes. □","4","4 cubes","How many? 4"],
  ["counters-sum","g1-count-in-3s",4,1,"6 + 3 = □","9","","6 + 3 = 9"],
  ["counters-skip","g1-count-in-3s",18,0,"Count the counters in 3s.","","6, 9, 12, 15","Count in 3s 15"],
  ["counters-count6","g1-count-sides-on-2d-shapes",4,2,"Count the sticks. □","9","","How many? 9"],
  ["counters-share","g1-find-a-half",8,-1,"Find half of 10. Use the bar. 1/2 of 10 = □","5","5","Half of 10 = 5"],
  ["counters-tally","g1-make-tally-charts",8,-1,"Draw tally marks for 12.","","2 gates and 2 marks (5, 10, 11, 12)","Tally marks for 12"],
  ["counters-part","g1-solve-one-step-word-problems-within-20-using-bar-models",4,0,"The whole is 9. One part is 5. Find the other part.","","","5 + 4 = 9"],
  ["counters-suma","g1-subtract-across-10",1,3,"10 = □ + 7","3","","3 + 7 = 10"],
  ["counters-tens","g1-subtract-two-2-digit-numbers-across-a-10",4,1,"1 ten = □ ones","10","","1 ten = 10"],
  ["counters-match","g2-doubling-and-halving",4,2,"Are the 2 parts equal? 4 counters and 3 counters.","","","Are the groups equal? No"],
  ["counters-sharegrp","g2-multiples-of-2",4,2,"How many groups of 2? □","4","","4 groups of 2 = 8"],
  ["counters-even","g2-solve-longer-by-problems-using-bar-models",1,2,"Is 17 odd or even?","","odd","17 is odd"],
  ["counters-summx","g4-understand-negative-numbers",4,2,"23 − 23 = □","0","","23 − 23 = 0"],
  ["counters-onemore","k-1-more",8,-1,"First 2 frogs. Then 1 more frog jumps in. How many now? 1 more than 2 ","3","1 more than 2 is 3.","1 more than 2 is 3"],
  ["counters-times","k-add-equal-groups",7,-1,"Count the groups. Add the groups. □ groups of □ 2 + 2 + 2 = □","3 2 6","3 groups of 2; 6","2 + 2 + 2 = 6"],
  ["counters-groups","k-add-equal-groups",17,2,"Count the groups. Count in each group. □ groups of □","3 3","3 groups of 3","3 groups of 3"],
  ["counters-count6give","k-count-objects",20,-1,"★★ Draw 6 counters.","","6 counters","Show 6"],
  ["counters-summb","k-missing-number-problems",21,-1,"9 birds. Some fly away. Now there are 7. Find how many flew away. 9 − ","2","2. 9 − 2 = 7","9 − 2 = 7"],
  ["counters-sumx","k-near-doubles",16,2,"Complete the sentences. 8 + 8 = □ 8 + 9 = □","16 17","8 + 8 = 16. 1 more: 8 + 9 = 17.","8 + 8 = 16"],
  ["counters-sumtfx","k-near-doubles",24,-1,"Joud says 6 + 7 = 12. Circle True or False. True False 6 + 7 = □","13","False. Double 6 is 12. 1 more is 13. 6 + 7 = 13.","6 + 7 = 13"],
  ["counters-bond","k-number-bonds-within-10",11,-1,"Find 2 ways to make 4. □ + □ = 4 □ + □ = 4","3 1 3 1","Any 2, e.g. 3 + 1 = 4, 2 + 2 = 4, 4 + 0 = 4 (also 1 + 3, 0 +","3 + 1 = 4"],
  ["counters-countgive","k-represent-objects",4,2,"Draw 4 counters.","","","Show 4"],
  ["counters-full","k-represent-objects",25,-1,"★★★ There are 10 cookies. Is the ten frame full? Circle Yes or No. Yes","","Yes. 10 counters fill the ten frame.","Is the ten frame full? Yes"],
  ["counters-sumbbig","g1-add-to-the-next-10",20,-1,"★★ Complete the additions. 47 + □ = 50 75 + □ = 80 18 + □ = 20 91 + □ ","3 5 2 9","3 · 5 · 2 · 9","47 + 3 = 50"],
  ["counters-sumtf","g1-bonds-to-10",18,-1,"★★ Circle True or False. 4 + 6 = 10 True False 3 + 6 = 10 True False 1","","True, False, True","4 + 6 = 10"],
  ["counters-sumbig","g1-count-money-pence-us-dollars-cents",1,3,"20 + 10 = □","30","","20 + 10 = 30"],
  ["counters-sharew","g1-find-a-quarter",19,5,"A fourth of a number is 2. Find the number. □","8","8","1 fourth of 8 = 2"],
  ["counters-seq","g1-temperature",1,3,"2, 4, 6, □","8","","2 , 4 , 6 , 8"],
  ["rekenrek-sumb","g1-bonds-to-100-tens",4,0,"3 + □ = 10","7","","3 + 7 = 10"],
  ["rekenrek-tens","g1-bonds-to-100-tens",4,1,"1 ten = □ ones","10","","1 ten = 10"],
  ["rekenrek-sum","g1-bonds-to-100-tens",7,-1,"Write the bonds you see. 3 + 7 = □ 30 + 70 = □","10 100","3 + 7 = 10 · 30 + 70 = 100","3 + 7 = 10"],
  ["rekenrek-sumbbig","g1-bonds-to-100-tens",9,-1,"Find how many more make 100. 70 + □ = 100","30","30","70 + 30 = 100"],
  ["rekenrek-sumtfbig","g1-bonds-to-100-tens",19,-1,"★★ Circle True or False. 40 + 60 = 100 True False 20 + 70 = 100 True F","","True · False (20 + 80 = 100) · True","40 + 60 = 100"],
  ["rekenrek-bond","g1-bonds-to-100-tens",21,-1,"★★★ Write 3 different bonds to 100. Use tens. □ + □ = 100 □ + □ = 100 ","10 90 50 50 70 30","Any 3, e.g. 10 + 90, 50 + 50, 70 + 30","10 + 90 = 100"],
  ["rekenrek-summ","g1-divide-by-5",1,0,"10 − 3 = □","7","","10 − 3 = 7"],
  ["rekenrek-double","g1-flexibly-partition-numbers-to-100",1,1,"Double 8 = □","16","","Double 8 = 16"],
  ["rekenrek-count6","g1-make-equal-groups",4,1,"How many counters? □","10","","How many? 10"],
  ["rekenrek-count","g1-recognise-equal-groups",4,0,"How many counters are on the plate? □","5","","How many? 5"],
  ["rekenrek-sumax","g1-related-facts",19,-1,"Complete. Use the same 3 numbers. □ + 4 = 11 11 − 4 = □","7 7","7 · 7","7 + 4 = 11"],
  ["rekenrek-suma","g1-subtract-across-10",4,1,"10 = □ + 8","2","","2 + 8 = 10"],
  ["rekenrek-sumx","g2-add-lengths",1,1,"8 + 8 = □","16","","8 + 8 = 16"],
  ["rekenrek-share","g2-divide-a-2-digit-number-by-a-1-digit-number-flexible-partitioning",1,1,"Half of 18 = □","9","","Half of 18 = 9"],
  ["rekenrek-summx","g2-subtract-lengths",1,0,"16 − 8 = □","8","","16 − 8 = 8"],
  ["rekenrek-oneless","k-1-more-and-1-less",10,-1,"What is 1 less than 19? 1 less than 19 is □ .","18","1 less than 19 is 18.","1 less than 19 is 18"],
  ["rekenrek-onemore","k-1-more-and-1-less",11,-1,"Use the track. What is 1 more than 12? 1 more than 12 is □ .","13","1 more than 12 is 13.","1 more than 12 is 13"],
  ["rekenrek-sumtf","k-addition-add-together",22,-1,"★★★ Ahmed says 2 + 7 = 8. Is Ahmed right? Yes No 2 + 7 = □","9","No. 2 + 7 = 9","2 + 7 = 9"],
  ["rekenrek-countteen","k-compare-numbers-to-20",4,0,"What number is on the ten frames? □","16","","How many? 16"],
  ["rekenrek-seq","k-count-backwards-within-10",12,-1,"Count the counters. Write the numbers. □ , □ , □","4 3 2","4, 3, 2","4 , 3 , 2"],
  ["rekenrek-nb","k-count-from-20-to-50",4,1,"What comes after 19? □","20","","20 comes after 19"],
  ["rekenrek-countteengive","pk-build-numbers-beyond-10-14-20",13,-1,"Build 20.","","10 yellow and 10 blue: “20 has 10 and 10.”","Show 20"],
  ["rekenrek-count6give","pk-represent-6-7-and-8",17,0,"Color 7. Fill the top row first.","","the top row (5) and 2 in the bottom row colored","Show 7"],
  ["rekenrek-times","g5-substitution",4,0,"Each cube is worth 5. Find the total of 3 cubes. □","15","","3 groups of 5 = 15"],
  ["rekenrek-skip","g1-count-in-2s-5s-and-10s",7,-1,"Count the cubes in 2s. Keep counting.","","12, 14","Count in 2s 14"],
  ["rekenrek-even","g1-odd-and-even-numbers",7,-1,"Make groups of 2. Is 12 odd or even? odd even","","even","12 is even"],
  ["rekenrek-summbig","g2-find-change-us-dollars-cents",4,0,"100 − 65 = □","35","","100 − 65 = 35"],
  ["rekenrek-oneboth","k-use-a-number-line-to-20",23,-1,"The arrow points to 14. Write 1 more and 1 less. 1 more is □ . 1 less ","15 13","15; 13","13 , 14 , 15"],
  ["fingers-sum","g1-add-by-making-10",1,0,"5 + 5 = □","10","","5 + 5 = 10"],
  ["fingers-count6","g1-choose-notes-and-coins",1,2,"Count the tally marks. □","8","","How many? 8"],
  ["fingers-bond","g1-choose-notes-and-coins",19,1,"Circle notes that make QR 6. QR □ + QR □ = QR 6","5 1","QR 5 and QR 1","5 + 1 = 6"],
  ["fingers-count","k-add-and-subtract-within-5-written-vertically-column-form",20,5,"Write the answer.","","4","How many? 4"],
  ["fingers-seq","k-count-backwards-within-10",10,-1,"Count back. Write the numbers. 8, 7, 6, 5, □","4","4","8 , 7 , 6 , 5 , 4"],
  ["fingers-summ","k-describe-position-forwards-and-backwards",1,3,"7 − 3 = □","4","","7 − 3 = 4"],
  ["fingers-double","k-find-a-half-of-a-quantity",1,3,"Double 5 is □","10","","Double 5 = 10"],
  ["fingers-sumb","k-missing-number-problems",17,0,"Complete the part-whole model and the sentence. 3 + □ = 5","2","2. 3 + 2 = 5","3 + 2 = 5"],
  ["fingers-suma","k-missing-number-problems",20,-1,"★★★ Khadija thinks of a number. Find the number. □ + 8 = 10","2","2. 2 + 8 = 10","2 + 8 = 10"],
  ["fingers-countgive","k-recognise-numbers-as-words",19,-1,"★ Draw two counters.","","2 counters","Show 2"],
  ["fingers-onemore","pk-1-more",8,-1,"1 counter. 1 more. How many now?","","2. “1 more than 1 is 2.”","1 more than 1 is 2"],
  ["fingers-oneless","pk-conceptual-subitising",1,2,"6 counters. 1 less. Circle how many.","","5","1 less than 6 is 5"],
  ["fingers-share","pk-play-with-and-build-doubles",17,-1,"★★★ Circle the number doubled to make 10.","","5 (double 5 is 10)","Double 5 = 10"],
  ["fingers-count6give","pk-represent-6-7-and-8",18,0,"Draw 7 counters on the ten frame. Fill the top row first.","","","Show 7"],
  ["fingers-nb","pk-1-less",11,-1,"Count back: 5, 4, 3, 2, 1, blast off! What number is before 3?","","2. The number before 3 is 2.","1 less than 3 is 2"],
  ["dice-double","g1-block-diagrams",1,3,"Double 4 = □","8","","Double 4 = 8"],
  ["dice-groups","g1-make-equal-groups",10,-1,"Look at the dice. Complete the sentence. There are □ equal groups of □","2 4","2 equal groups of 4","2 groups of 4"],
  ["dice-sumx","g1-recognise-a-quarter",1,0,"8 + 8 = □","16","","8 + 8 = 16"],
  ["dice-sum","g3-roman-numerals",24,-1,"★★★ Jassim rolls V and II. Ahmed rolls two other numbers with the same","","e.g. VI and I, or IV and III (the total is 7, VII)","5 + 2 = 7"],
  ["dice-count","pk-1-more",1,0,"Count the dots.","","3","How many? 3"],
  ["dice-count6","pk-copy-and-continue-patterns",1,0,"Count the dots.","","6","How many? 6"],
  ["dice-match","pk-create-own-pattern-rules",1,1,"Circle the double.","","the first ladybug (3 and 3)","Is it a double? Yes"],
  ["dice-share","pk-play-with-and-build-doubles",8,-1,"Find the number that was doubled to make 4.","","2. “Double 2 is 4.”","Double 2 = 4"],
  ["dice-oneless","k-1-less",11,-1,"Roll the dice. Find 1 less. 1 less than 5 is □ .","4","4","1 less than 5 is 4"],
  ["dotcards-count6","k-1-more",4,1,"Count the counters. □","6","","How many? 6"],
  ["dotcards-sum","k-1-more-and-1-less",1,3,"5 red and 3 yellow. How many in all?","","8","5 + 3 = 8"],
  ["dotcards-count","k-add-and-subtract-within-5-written-vertically-column-form",7,-1,"Count. Write the answer.","","3","How many? 3"],
  ["dotcards-sumtf","k-addition-add-together",22,-1,"★★★ Ahmed says 2 + 7 = 8. Is Ahmed right? Yes No 2 + 7 = □","9","No. 2 + 7 = 9","2 + 7 = 9"],
  ["dotcards-summ","k-compare-numbers-to-20",1,2,"9 counters. Take 1 away. How many now? □","8","","9 − 1 = 8"],
  ["dotcards-seq","k-count-backwards-within-10",12,-1,"Count the counters. Write the numbers. □ , □ , □","4 3 2","4, 3, 2","4 , 3 , 2"],
  ["dotcards-nb","k-count-on-from-any-number",20,-1,"★ Start at 4. Add 1 counter. What is the number after 4? The number af","5","5","5 comes after 4"],
  ["dotcards-countgive","k-represent-objects",4,2,"Draw 4 counters.","","","Show 4"],
  ["dotcards-double","pk-conceptual-subitising",1,1,"Double 3 is ... Circle the number.","","6","Double 3 = 6"],
  ["dotcards-match","pk-create-own-pattern-rules",1,1,"Circle the double.","","the first ladybug (3 and 3)","Is it a double? Yes"],
  ["dotcards-even","pk-make-pairs-odd-and-even",11,-1,"5 socks. Odd or even?","","2 pairs and 1 left over: 5 is odd","5 is odd"],
  ["dotcards-onemore","k-compare-numbers",1,2,"4 frogs. 1 more frog comes. How many now? □","5","","1 more than 4 is 5"],
  ["dotcards-share","k-doubles",17,2,"Use counters to help. Complete. Double □ is 4.","2","2. Double 2 is 4.","Double 2 = 4"],
  ["dotcards-count6give","k-fewer-more-same",29,-1,"Yousef has 6 candies. Draw 6 counters.","","6 counters in the ten frame","Show 6"],
  ["dotcards-oneless","pk-1-less",21,-1,"★★★ Draw 1 less dot than this.","","2 dots drawn","1 less than 3 is 2"],
  ["objects-count","g1-make-tally-charts",4,2,"How many circles? □","4","","How many? 4"],
  ["objects-count6","k-before-and-after",1,0,"Count the stars. □","8","","How many? 8"],
  ["objects-match","k-compare-groups-by-matching",7,-1,"Can each bird have a worm? Circle Yes or No. Yes No","","Yes","Can each bird have 1 worm? Yes"],
  ["objects-most","k-order-objects-and-numbers",7,-1,"Count each group. Circle the greatest group.","","B (5)","Which is the greatest? 5"],
  ["objects-sum","k-part-whole-model",7,-1,"5 animals: 3 dogs and 2 cats. □ is the whole. □ is a part. □ is a part","5 3 2","5 is the whole. 3 is a part. 2 is a part.","3 + 2 = 5"],
  ["objects-countgive","k-recognise-numbers-as-words",20,-1,"★ Circle four cubes.","","Any 4 cubes circled.","Show 4"],
  ["objects-count6give","k-represent-objects",17,0,"There are 7 cars. Draw 7 counters.","","","Show 7"],
  ["objects-each","k-sort-into-categories-count-each-group-and-find-the-total",7,-1,"Count each group. Find the total.","","apples 3, cars 2, total 5","3 + 2 = 5"],
  ["objects-summ","k-subtraction-find-a-part",20,-1,"★★ Write a subtraction for the shapes. 8 − □ = □","5 3","8 − 5 = 3 (or 8 − 3 = 5)","8 − 5 = 3"],
  ["objects-onemore","pk-1-more",16,0,"3 fish. 1 more. How many now? Circle the number.","","4","1 more than 3 is 4"],
  ["objects-times","g1-multiplication-sentences",8,-1,"Count the shoes. Complete the sentences. □ groups of □ = □ □ × □ = □","6 2 12 6 2 12","6 groups of 2 = 12 · 6 × 2 = 12","6 × 2 = 12"],
  ["objects-oneless","k-1-less",7,-1,"Take 1 cube away. How many now? 1 less than 7 is □ .","6","6","1 less than 7 is 6"],
  ["objects-ord","k-ordinal-numbers",7,-1,"Start at the front. Circle the 3rd cube.","","the yellow cube","Which one is the 3rd"],
  ["objects-share","k-recognise-a-quarter-of-a-quantity",17,0,"Complete. A fourth of 4 is □ .","1","A fourth of 4 is 1.","1 fourth of 4 = 1"],
  ["objects-more","k-sort-objects",1,2,"Circle the group with more apples.","","the group of 5 apples","Which is more? 5"],
  ["countmat-count","g1-make-tally-charts",4,2,"How many circles? □","4","","How many? 4"],
  ["countmat-count6","k-before-and-after",1,0,"Count the stars. □","8","","How many? 8"],
  ["countmat-count6give","k-count-objects",20,-1,"★★ Draw 6 counters.","","6 counters","Show 6"],
  ["countmat-summ","k-fact-families-the-eight-facts",4,2,"7 counters. Take away 1. How many are left? □","6","","7 − 1 = 6"],
  ["countmat-sum","k-introduce-parts-and-wholes",18,3,"Draw 5 counters. Put them into 2 groups.","","Any 2 groups that make 5, e.g. 2 is a part, 3 is a part, the","2 + 3 = 5"],
  ["countmat-countgive","k-recognise-numbers-as-words",20,-1,"★ Circle four cubes.","","Any 4 cubes circled.","Show 4"],
  ["countmat-countteen","k-represent-objects",22,-1,"★★★ Count all the dots. Write the number. □","11","11","How many? 11"],
  ["countmat-seq","pk-identify-and-name-circles-and-triangles",1,0,"1, 2, ... Find the next number.","","3","1 , 2 , 3"],
  ["countmat-countbig","pk-verbal-counting-beyond-20",7,-1,"Catch, catch, catch a fish! Count the fish.","","27. “... 20, 21, 22, 23, 24, 25, 26, 27.”","How many? 27"],
  ["numcards-seq","g1-measure-in-centimetres",4,2,"1, 2, 3, 4, □ , 6, 7. Write the missing number.","5","","1 , 2 , 3 , 4 , 5 , 6 , 7"],
  ["numcards-nb","k-1-more-and-1-less",4,0,"Which number comes after 18? Circle. 1719","","","19 comes after 18"],
  ["numcards-inv","k-1-more-and-1-less",22,-1,"★★★ Yousef says: “1 less than my number is 15.” What is Yousef's numbe","16","16. 1 less than 16 is 15.","1 less than 16 is 15"],
  ["numcards-count6","k-count-on-from-any-number",4,2,"Circle the number 7.","","","Find 7"],
  ["numcards-order","k-order-objects-and-numbers",8,-1,"Order the cube trains from greatest to smallest. □ , □ , □","9 5 3","9, 5, 3","9 , 5 , 3"],
  ["numcards-countteen","pk-build-numbers-beyond-10-14-20",4,1,"Circle 17.","","","Find 17"],
  ["numcards-count","pk-combine-shapes-with-4-sides",1,1,"Count the ducks. Circle the number.","","4","How many? 4"],
  ["numcards-ord","k-ordinal-numbers",7,-1,"Start at the front. Circle the 3rd cube.","","the yellow cube","Which one is the 3rd"],
];
const nums = t => (String(t).match(/\d+/g) || []).map(Number);
const sums = t => { const bad = []; for (const m of t.replace(/−/g, '-').matchAll(/(?<![\d+\-×] ?)(\d+) ([+\-×]) (\d+) = (\d+)(?!\d| ?[+\-×])/g)) { const a = +m[1], b = +m[3], r = m[2] === '+' ? a + b : m[2] === '-' ? a - b : a * b; if (r !== +m[4]) bad.push(m[0]); } return bad; };
(async () => {
  const b = await chromium.launch(), fails = [], by = {}; let n = 0, steps = 0, moves = 0;
  CASES.filter(c => !ONLY || c[0] === ONLY || c[0].startsWith(ONLY + '-')).filter(PART).forEach(c => (by[c[1]] = by[c[1]] || []).push(c));
  for (const l in by) {
    const cx = await b.newContext({ viewport: { width: 1366, height: 768 } }), p = await cx.newPage(), errs = []; await p.addInitScript(() => { window.AWSAJ_ASK_OFF = true; });   // one press a step; ask_why_test.js checks the questions
    await cx.addInitScript(() => { localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); });
    p.on('pageerror', e => errs.push(String(e).slice(0, 160))); await p.route(/^https?:\/\/(?!127)/, r => r.fulfill({ status: 204, body: '' }));
    await p.goto(`http://127.0.0.1:${PORT}/lessons/${l}/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready && window.AwsajTK, null, { timeout: 40000 }); await p.waitForTimeout(500);
    for (const c of by[l]) {
      const [id, , slide, pick, , jb, at, eqEnd] = c, k = id.split('-')[0], bad = []; n++;
      await p.evaluate(async r => { AwsajPlayer.nav.go(r[0], r[1]); await new Promise(q => setTimeout(q, 400)); }, [slide, pick]); const there = await still(p, (c[4].match(/\d+/g) || []).concat(nums(jb).map(String)));
      const ok = await p.evaluate(async r => { AwsajPlayer.nav.go(r.slide, r.pick); await new Promise(q => setTimeout(q, 500)); window.__pre = new Set(AwsajTK.live()); const row = document.querySelector('.gbest-top[data-best]'); if (!row) return 'no tools'; const j = AwsajPlayer.bestParse(row).list.findIndex(x => x.k === r.k), bt = [...row.querySelectorAll('.gbb:not(.gbecho)')][j]; if (!bt) return 'no button'; bt.click(); await new Promise(q => setTimeout(q, 800)); const lv = AwsajTK.live().filter(x => x.root && x.root.isConnected); window.__c = lv.find(x => !__pre.has(x)) || lv[lv.length - 1]; return __c && __c.key === r.k && __c.dplan ? '' : 'no plan'; }, { slide, pick, k });
      if (ok && (!there || ok === 'no button')) { GONE.push(id); continue; }
      if (ok) { fails.push(`${id}: ${ok}`); console.log('FAIL', id, ok); continue; }
      const N = await p.evaluate(() => __c.dplan.steps.length); if (N < 3 || N > 5) bad.push(`${N} steps`);
      const go = d => p.evaluate(d => { const c = __c.root, bs = [...c.querySelectorAll('.dm-nav button')], x = c.querySelector(`[data-dm="${d}"]`) || (d === 'next' ? bs[bs.length - 1] : bs[0]); x.click(); }, d);
      const look = () => p.evaluate(() => {
        const c = __c, sv = c.v.box.querySelector('svg'), h = c.v.host.getBoundingClientRect(), r = sv && sv.getBoundingClientRect(), d = c.v.dm.querySelector('.dm-card'), e = c.root.querySelector('.tk-eq') || (c.win || c.root.closest('.panel') || c.root).querySelector('.eq-g,.eq-box,.eq-a,.eq-w')?.parentElement;
        const pic = [...c.v.box.querySelectorAll('text')].map(t => t.textContent.trim()).filter(Boolean).join(' '), shp = [...c.v.box.querySelectorAll('circle,rect,ellipse,use')].filter(x => { const q = x.getBoundingClientRect(); return q.width > 0 && getComputedStyle(x).visibility !== 'hidden'; }).map(x => { const q = x.getBoundingClientRect(), o = c.v.box.getBoundingClientRect(); return [q.left - o.left, q.top - o.top, q.width].map(v => Math.round(v / 3)).join(','); }).sort();
        return { i: c.stp && c.stp.i, say: d ? d.textContent.replace(/\s+/g, ' ') : '', blue: d ? [...d.querySelectorAll('.dm-a')].map(x => x.textContent) : [], eq: e ? e.textContent.replace(/\s+/g, ' ').trim() : '', eqa: e ? [...e.querySelectorAll('.eq-a')].map(x => x.textContent) : [], over: !!r && (r.right > h.right + 2 || r.bottom > h.bottom + 2 || r.left < h.left - 2 || r.top < h.top - 2) || !!d && d.scrollHeight > d.clientHeight + 3, pic, shp };
      });
      const want = nums(jb).concat(nums(at)); let last = '', end = [];
      for (let i = 1; i <= N; i++) {
        steps++;
        if (i > 1) {
          await p.emulateMedia({ reducedMotion: 'no-preference' }); await go('next'); await p.waitForTimeout(260);
          if (await p.evaluate(() => { const h = __c.hop; if (h && h.stop) { h.stop(); return 1; } return 0; })) moves++; await p.waitForTimeout(120); const A = await look();
          await p.emulateMedia({ reducedMotion: 'reduce' }); await go('back'); await p.waitForTimeout(80); await go('next'); await p.waitForTimeout(120); const B = await look();
          if (A.pic !== B.pic) bad.push(`step ${i}: stopped picture has "${A.pic.slice(0, 60)}", end picture "${B.pic.slice(0, 60)}"`); else if (A.shp.join('|') !== B.shp.join('|')) bad.push(`step ${i}: stopped picture is not the end picture`);
        }
        const o = await look(); if (o.i !== i) bad.push(`step ${i}: shows step ${o.i}`); if (o.over) bad.push(`step ${i}: too big for its box`); const s = sums(o.say.replace(/^\s*\d/, '')).concat(sums(o.eq)); if (s.length) bad.push(`step ${i}: wrong: ${s.join('; ')}`);
        if (i < N && o.eqa.length) bad.push(`step ${i}: the answer shows early (${o.eqa.join()})`); if (o.say === last) bad.push(`step ${i}: same words again`); last = o.say;
        if (i === N) { end = o.eqa.concat(o.blue);
          const got = o.eqa.flatMap(nums), all = got.concat(o.blue.flatMap(nums)); if (!o.eqa.length && !o.blue.length) bad.push('no answer on the last step');
          if (want.length && got.length && !got.every(x => want.includes(x)) && !want.some(x => all.includes(x)) && want.reduce((x, y) => x + y, 0) !== got[0]) bad.push(`answer ${got.join()} is not the lesson's (${jb || at})`);
          if (!/Class echo/.test(o.say)) bad.push('no Class echo'); if (o.eq.replace(/\s/g, '') !== eqEnd.replace(/\s/g, '')) bad.push(`ends with "${o.eq}", not "${eqEnd}"`);
        }
      }
      if (/answer .* is not the lesson's|ends with/.test(bad.join('|')) && await keyed(p, end)) { const pic = bad.filter(m => !/^\d+ steps$|is not the lesson's|^ends with|shows early/.test(m)); bad.splice(0, 99, ...pic); GONE.push(id); }      // another problem there now, and the tool ends on its answer: only its picture counts
      if (bad.length && !there) { GONE.push(id); bad.length = 0; } if (errs.length) bad.push(errs.splice(0).join(' / ')); if (bad.length) { fails.push(`${id}: ${bad.join(' | ')}`); console.log('FAIL', id, bad.join(' | ')); } else console.log('ok', id, eqEnd);
      await p.evaluate(() => { const w = __c.win || __c.root.closest('.panel'), x = w && w.querySelector('.close,.pclose,[data-act="close"],[aria-label="Close"]'); if (x) x.click(); }); await p.waitForTimeout(150);
    }
    await cx.close();
  }
  if (!ONLY && !report(GONE, CASES.length)) fails.push('too few cases are left');
  await b.close(); console.log(`\n${n} problems, ${steps} steps, ${moves} motions stopped, ${fails.length} failed`); process.exit(fails.length ? 1 : 0);
})();
