"""Grade 5 · Long division with remainders.
Sources: WRM Y6 Autumn Block 2 Step 12 teaching slides, worksheet, answers, true or false, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). The same long division cycle (Divide, Multiply, Subtract, Bring down) as Step 11, but
the last subtraction leaves a remainder: write it as "r", check it is less than the divisor, then decide what it
means in the story (round up: another table is needed; round down: only full bags count). Pictures are our own: long
division on squared paper (from the Step 11 lesson), counters in equal groups with the remainder outside, multiples
tracks. CCSS test item (5.NBT.B.6, NBT Q7) practised again: 2,924 ÷ 68 = 43 with the bracket. Test formats: circle all
that apply, multiple choice, True / False with "Explain", multi-step word problems with a working grid, QR money.
Year build yb74."""
from defs._yb74 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, groups, pick)
from defs.g5_introduction_to_long_division import ldiv, mtrack, mlist

for a_, b_, q_, r_ in [(359, 16, 22, 7), (215, 14, 15, 5), (200, 14, 14, 4), (764, 14, 54, 8), (835, 17, 49, 2), (380, 15, 25, 5),
                       (1840, 18, 102, 4), (760, 15, 50, 10), (946, 15, 63, 1), (2924, 68, 43, 0), (404, 12, 33, 8),
                       (650, 24, 27, 2), (650, 15, 43, 5), (1571, 32, 49, 3), (834, 18, 46, 6), (500, 18, 27, 14), (13, 4, 3, 1)]:
    assert a_ == b_ * q_ + r_ and r_ < b_, (a_, b_, q_, r_)

COL = lambda a, b: {"k": "column", "op": "÷", "a": a, "b": b, "mode": "steps"}

WARM4 = [
    calc("9 × 12 =", "108", "Multiplication facts", "fluency"),
    calc("936 ÷ 4 =", "234", "Short division", "last week"),
    Wm(wq("Write the value of the 4 in 2,048,300.") + big("{B}"), "40,000", "The value of the 4 in 2,048,300 is ___.",
       "Place value", "last month"),
    Wm(wq("A rectangle is 12 cm long and 7 cm wide. Find the perimeter.") + big("Perimeter = {B} cm"), "38 cm",
       "A rectangle is 12 cm by 7 cm. Find the perimeter.", "Perimeter", "last term"),
]

from defs._yb56 import big_pic  # noqa: E402  picture fixes (G5): the exit long-division grid prints large

L = dict(
    id="G5_Long_division_with_remainders", warm_h=30, check_h=46,
    tools=["column", "counters", "multchart", "grid"],
    grade="Grade 5",
    title="Long division with remainders",
    ican="I can use long division when there is a remainder, and say what the remainder means.",
    ccss="5.NBT.B.6",
    wrm="WRM Year 6 · Autumn Block 2 · Step 12",
    prereq=[
        dict(q=wq("Complete the multiples of 16.", mtrack(16, 8, blanks=(3, 4, 5, 6, 7, 8), per=4)), a="48, 64, 80, 96, 112, 128",
             slide="Multiples of 16: 16, 32, ___, ___, ___, ___, ___, ___"),
        dict(q=wq("Put 13 counters in groups of 4.", groups(13, 4)) + big("13 ÷ 4 = {B} r {B}"), a="3 r 1",
             slide="13 counters in groups of 4: 13 ÷ 4 = ___ r ___"),
        dict(q=wq("Estimate 834 ÷ 18.") + big("800 ÷ 20 = {B}"), a="40", slide="Estimate 834 ÷ 18: 800 ÷ 20 = ___"),
    ],
    intro=dict(
        vocab=[("remainder", "what is left over after we divide"), ("divisor", "the number we divide by"),
               ("round", "round up: 1 more group is needed; round down: only full groups count")],
        svg=ldiv(359, 16),
        rule="Divide, Multiply, Subtract, Bring down. The last number left is the remainder. It must be less than the divisor.",
        stem="___ cannot be divided by ___, so there is a remainder of ___.",
    ),
    ido=[
        dict(prompt="Find 359 ÷ 16. Use the multiples of 16.", svg=ldiv(359, 16, mult=6), a="22 r 7",
             notes="35 ÷ 16 = 2, 3 left. Bring down 9: 39. 39 ÷ 16 = 2, 7 left. 7 is less than 16. 22 r 7."),
        dict(prompt="215 people come to a party. 1 table seats 14 people. How many tables are needed?",
             svg=ldiv(215, 14), a="15 r 5, so 16 tables",
             notes="215 ÷ 14 = 15 r 5. 5 people still need a seat, so round up: 16 tables."),
        dict(prompt="A teacher has 200 stickers. They put 14 stickers in each bag. How many full bags can they make?",
             svg=ldiv(200, 14), a="14 r 4, so 14 full bags",
             notes="200 ÷ 14 = 14 r 4. 4 stickers cannot fill a bag, so round down: 14 full bags."),
    ],
    wedo=[
        dict(prompt="Divide 764 ÷ 14. Multiples of 14: " + mlist(14, 6) + ".", svg=ldiv(764, 14, show="none"), a="54 r 8",
             notes="76 ÷ 14 = 5, 6 left. Bring down 4: 64. 64 ÷ 14 = 4, 8 left. 54 r 8."),
        dict(prompt="Reem says 835 ÷ 17 = 48 r 19. Circle True or False. Explain.", work=TF + fr("19 is " + pick("greater than", "less than") + " 17."),
             a="False: 19 is greater than 17, so divide once more. 835 ÷ 17 = 49 r 2."),
        dict(prompt="380 cupcakes go in boxes. 1 box holds 15. How many boxes are needed for all the cupcakes? Circle it.",
             work=mc(["25", "25 r 5", "26"]), a="c) 26 (380 ÷ 15 = 25 r 5: round up)"),
        dict(prompt="Divide 1,840 ÷ 18. Multiples of 18: " + mlist(18, 5) + ".", svg=ldiv(1840, 18, show="none"), a="102 r 4",
             notes="18 ÷ 18 = 1, 0 left. Bring down 4: 4 ÷ 18 = 0, write 0. Bring down 0: 40 ÷ 18 = 2, 4 left. 102 r 4."),
    ],
    youdo=[
        dict(stars=1, prompt="Divide 760 ÷ 15. Multiples of 15: " + mlist(15, 5) + ".", svg=ldiv(760, 15, show="none"), a="50 r 10"),
        dict(stars=1, prompt="Divide 946 ÷ 15. Multiples of 15: " + mlist(15, 6) + ".", svg=ldiv(946, 15, show="none"), a="63 r 1"),
        dict(stars=1, prompt="We divide by 12. Circle all the remainders that are possible.", work=mc(["5", "11", "12", "15"]),
             a="a) 5 and b) 11 (a remainder must be less than 12)"),
        dict(stars=2, prompt="Divide 2,924 ÷ 68. Use long division. Multiples of 68: " + mlist(68, 5) + ".",
             svg=ldiv(2924, 68, show="none", rbox=True), a="43 r 0 (it divides exactly)"),
        dict(stars=2, prompt="380 students and 24 teachers come to a meal. 1 table seats 12 people. How many tables are needed?",
             work=fr("{B} tables"), a="34 tables (404 ÷ 12 = 33 r 8: round up)", multistep=True),
        dict(stars=2, prompt="A shop has 650 balloons. It puts 24 balloons in each bag. How many full bags can it make?",
             work=fr("{B} full bags"), a="27 full bags (650 ÷ 24 = 27 r 2: round down)", multistep=True),
        dict(stars=3, prompt="Balloons come in packs of 15. 1 pack costs QR 12. Mona needs 650 balloons. How much does Mona pay?",
             work=fr("QR {B}"), a="QR 528 (650 ÷ 15 = 43 r 5, so 44 packs; 44 × 12 = 528)", multistep=True),
        dict(stars=3, prompt="1,571 ÷ ★ = 49 r 3. Find the value of ★.", work=fr("★ = {B}"),
             a="32 (1,571 − 3 = 1,568; 1,568 ÷ 49 = 32)", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Divide 834 ÷ 18. Use long division.", svg=big_pic(ldiv(834, 18, show="none", rbox=True), 5.5), a="46 r 6"),
        dict(wide=True, prompt="A baker has 500 cookies. 1 box holds 18 cookies. How many boxes are needed for all the cookies?",
             work=fr("{B} boxes"), multistep=True, a="28 boxes (500 ÷ 18 = 27 r 14: round up)"),
    ],
)
L["student_intro"] = "In this lesson we will use long division when there is a remainder. Then we say what the remainder means."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, the multiples of 13 for box 2, a place value chart for box 3 and squared paper for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 2 · Step 12 · Long division with remainders"
L["guide_url"] = "https://drive.google.com/file/d/1VppzeAUhnef2Q7n9kBPNXFAVqW6KRlPV/view"
L["guide"] = guide(
    one="We use long division when it does not divide exactly: the number left at the end is the remainder, it is less than the divisor, and the story tells us to round up, round down or keep it.",
    dnm="the remainder must be less than the divisor. In a story, ask “What happens to the ones left over?” before you write the answer.",
    model="Long division on squared paper with the multiples of the divisor; counters in equal groups with the remainder outside the loops.",
    avoid="Writing a remainder bigger than the divisor; always rounding down by habit; dropping the remainder in a story.",
    strands=["multiplication facts (fluency)", "short division (last week)", "place value (last month)", "perimeter (last term)"],
    checks=["Multiples of 16: 48, 64, 80, 96, 112, 128.", "13 ÷ 4 = 3 r 1.", "834 ÷ 18 is about 800 ÷ 20 = 40."],
    gate="if long division with no remainder (for example 598 ÷ 13) is not fluent, stop. Do one together with the multiples list before adding remainders.",
    vocab=[("remainder", "what is left over after we divide"), ("divisor", "the number we divide by"),
           ("round", "round up: 1 more group is needed; round down: only full groups count")],
    words=["“Divide, multiply, subtract, bring down. What is left at the end?”", "“Is the remainder smaller than the number we divided by?”",
           "“What does the remainder mean in this problem?”", "“Do we round up, round down, or keep it?”"],
    routine="Estimate, list the multiples, D, M, S, B, write the remainder, check it is less than the divisor, read the question again, decide.",
    route=["List the multiples of 16.", "359 ÷ 16: the last row is 7, not 0. Write 22 r 7.", "Check: 7 is less than 16.",
           "Tables: 215 ÷ 14 = 15 r 5. 5 people need a seat: 16 tables.", "Bags: 200 ÷ 14 = 14 r 4. 4 stickers do not fill a bag: 14 bags.",
           "Check: 16 × 22 + 7 = 359."],
    ido_watch=["<b>Remainder too big:</b> “Is 19 bigger than 17? Then 1 more group fits. Divide again.”",
               "<b>Always rounds down:</b> “The 5 people left over: do they need a table?”"],
    talk="Partner A divides. Partner B says “The remainder is ___. It means ___.” Swap for each problem.",
    wedo_watch=["<b>Agrees with Reem:</b> “Compare 19 and 17. Can 17 go in once more?”", "<b>Picks 25 r 5:</b> “Can you buy 25 r 5 boxes? Every cupcake needs a box.”"],
    stuck="Give a forced choice: “Do the people left over need a table, yes or no?” Show the remainder as counters outside the groups.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Word problems have a grid to work on.",
    skip="Protect: divide with a remainder and check it is less than the divisor (★). Leave the balloons cost and ★ problem (★★★) until the method is secure.",
    exits=["834 ÷ 18 = 46 r 6.", "500 ÷ 18 = 27 r 14, so 28 boxes."],
    show="Show 835 ÷ 17 = 48 r 19. “Why can this not be correct?” (19 is greater than 17: divide once more.)",
    stems="“___ cannot be divided by ___, so there is a remainder of ___.” “The remainder is less than the divisor, so I stop.” “I need 1 more ___ for the ones left over.” “Only full ___ count, so I round down.”",
    support="Squared paper, the multiples track, counters, the column method tool (÷).",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: remainder, divisor and round.",
                      point="359 ÷ 16: after the last subtraction 7 is left. 7 is less than 16, so no more 16s fit: 7 is the remainder. 22 r 7.",
                      ell="Point to the 7: “remainder”. Point to 16: “divisor”. Students echo “7 is less than 16.”",
                      student="“39 cannot be divided by 16 exactly, so there is a remainder of 7.” Choral, partner, alone.",
                      tier2="Counters: share 13 into groups of 4. 3 groups, 1 left outside. That 1 is the remainder.",
                      watch="Students who write r 23 (bigger than 16). Response: “Can 16 go in once more? Then divide again.”")

attach(L, {
    "prereq": [
        N("In this problem we list multiples of 16.", "Add 16 each time: 32 + 16 = 48, then 64, 80, 96, 112, 128. This is the times table of 16.",
          ["Start at 32.", "Add 10, then 6.", "Keep adding 16."], "Frame: “The next multiple is ___.”", "Number line: jump 10, then 6.",
          "Adding 10 only. Response: “Add 16: 10 and 6.”", tools=[{"k": "numberline", "from": 0, "to": 130, "step": 2, "labels": [0, 16, 32, 48, 64, 80, 96, 112, 128]}]),
        N("In this problem we find a remainder.", "13 counters in groups of 4: 3 full groups use 12. 1 counter is left over. 13 ÷ 4 = 3 r 1.",
          ["Loop groups of 4.", "Count the groups: 3.", "Count what is left: 1."], "Frame: “13 ÷ 4 = 3 r 1. 1 is left over.”",
          "Real counters on the desk.", "Making a group of 1. Response: “A group needs 4. Is 1 a full group?”", tools=[{"k": "counters", "n": 13, "rows": 4}, {"k": "equalgroups", "groups": 3, "each": 4, "total": 13, "remainder": 1}]),
        N("In this problem we estimate.", "834 is about 800. 18 is about 20. 800 ÷ 20 = 40, so the answer is about 40.",
          ["Round each number.", "80 ÷ 2 = 40.", "So about 40."], "Frame: “834 ÷ 18 is about ___.”", "800 is 80 tens and 20 is 2 tens: 80 tens ÷ 2 tens = 40.",
          "Writing 400. Response: “800 ÷ 20: how many 20s in 800?”", tools=[{"k": "column", "op": "÷", "a": 800, "b": 20}, {"k": "numberline", "from": 0, "to": 800, "step": 20, "labels": [0, 200, 400, 600, 800]}]),
    ],
    "ido": [
        N("In this problem we find a remainder with long division.", "35 ÷ 16 = 2, 3 left. Bring down 9: 39. 39 ÷ 16 = 2, 7 left. No digits left, 7 is less than 16: 22 r 7.",
          ["D: 35 ÷ 16 = 2.", "M: 32. S: 3.", "B: 39. D: 2.", "M: 32. S: 7.", "7 is less than 16: r 7."],
          "Frame: “39 cannot be divided by 16 exactly, so there is a remainder of 7.”", "Multiples track: point to the biggest that fits.",
          "Writing 22 r 23. Response: “Can 16 go in once more?”", say="“What is left at the end? Is it less than 16?”", tools=[COL(359, 16)]),
        N("In this problem we round up.", "215 ÷ 14 = 15 r 5. 15 tables seat 210 people. 5 people still need a seat, so we need 1 more table: 16.",
          ["Divide: 15 r 5.", "Ask: what are the 5?", "5 people need a table.", "Round up: 16."], "Frame: “I need 1 more table for the 5 people left over.”",
          "Draw 15 tables and 5 stick people.", "Answering 15 r 5. Response: “Can we have 15 r 5 tables?”", say="“What does the 5 mean in this story?”",
          tools=[COL(215, 14)]),
        N("In this problem we round down.", "200 ÷ 14 = 14 r 4. 4 stickers cannot fill a bag of 14, so only 14 bags are full.",
          ["Divide: 14 r 4.", "Ask: what are the 4?", "4 stickers do not fill a bag.", "Round down: 14."], "Frame: “Only full bags count, so I round down.”",
          "Counters: show the 4 left outside the bags.", "Answering 15. Response: “Is the 15th bag full?”", tools=[COL(200, 14)]),
    ],
    "wedo": [
        N("In this problem we divide 764 by 14.", "76 ÷ 14 = 5, 6 left. Bring down 4: 64. 64 ÷ 14 = 4, 8 left. 8 is less than 14: 54 r 8.",
          ["D: 76 ÷ 14 = 5.", "M: 70. S: 6.", "B: 64. D: 4.", "M: 56. S: 8."], "Frame: “The remainder is 8. 8 is less than 14.”",
          "Multiples list on a card.", "Picking 14 × 6 = 84 for 76. Response: “Is 84 more than 76? Use the one before.”", tools=[COL(764, 14)]),
        N("In this problem we test Reem's remainder.", "A remainder of 19 means one more group of 17 fits (19 − 17 = 2). So 835 ÷ 17 = 49 r 2. Reem is wrong.",
          ["Compare 19 and 17.", "19 is greater: 1 more group.", "49 r 2: circle False."], "Frame: “Reem is wrong because 19 is greater than 17.”",
          "Counters: 19 counters make 1 group of 17 and 2 left.", "Circling True. Response: “Can 17 go into 19?”", tools=[COL(835, 17)]),
        N("In this problem we choose how many boxes.", "380 ÷ 15 = 25 r 5. 5 cupcakes still need a box, so 26 boxes.",
          ["Divide: 25 r 5.", "Every cupcake needs a box.", "Round up: 26."], "Frame: “I need 1 more box for the ___ cupcakes left over.”",
          "Forced choice: “Do the 5 cupcakes need a box, yes or no?”", "Circling 25 r 5. Response: “Can you buy 25 r 5 boxes?”", tools=[COL(380, 15)]),
        N("In this problem we divide 1,840 by 18.", "18 ÷ 18 = 1, 0 left. Bring down 4: 4 is too small, write 0. Bring down 0: 40 ÷ 18 = 2, 4 left. 102 r 4.",
          ["D: 18 ÷ 18 = 1.", "B: 4. 4 ÷ 18 = 0: write 0.", "B: 40. D: 2.", "M: 36. S: 4."], "Frame: “4 cannot be divided by 18, so I write 0.”",
          "Squared paper: 1 digit in each square.", "Writing 12 r 4. Response: “What did you write above the 4?”", tools=[COL(1840, 18)]),
    ],
    "youdo": [
        N("In this problem we divide 760 by 15.", "76 ÷ 15 = 5, 1 left. Bring down 0: 10. 10 ÷ 15 = 0, write 0. 10 is left: 50 r 10.",
          ["D: 76 ÷ 15 = 5.", "M: 75. S: 1.", "B: 10. D: 0.", "r 10."], "Frame: “10 cannot be divided by 15, so there is a remainder of 10.”",
          "Multiples track.", "Writing 5 r 10. Response: “You brought down the 0. Write 0 above it.”", tell="“Write a digit above every digit you bring down.”",
          tools=[COL(760, 15)]),
        N("In this problem we divide 946 by 15.", "94 ÷ 15 = 6, 4 left. Bring down 6: 46. 46 ÷ 15 = 3, 1 left. 63 r 1.",
          ["D: 94 ÷ 15 = 6.", "M: 90. S: 4.", "B: 46. D: 3.", "M: 45. S: 1."], "Frame: “The remainder is ___.”",
          "Multiples track.", "Remainder 16 from picking 15 × 2. Response: “Is 16 less than 15? Use 1 more group.”", tell="“Check: is the remainder less than 15?”",
          tools=[COL(946, 15)]),
        N("In this problem we circle all possible remainders.", "A remainder is always less than the divisor. Less than 12: 5 and 11. 12 and 15 would make 1 more group.",
          ["Compare each with 12.", "Less than 12: possible.", "Circle all that are possible."], "Frame: “___ is less than 12, so it is possible.”",
          "Counters: 12 counters make 1 more group.", "Circling 12. Response: “12 left makes 1 more group of 12.”", tell="“The remainder is less than the divisor.”", tools=[{"k": "equalgroups", "groups": 2, "each": 12, "total": 29, "remainder": 5}, {"k": "counters", "n": 15, "rows": 12}]),
        N("In this problem we divide 2,924 by 68.", "292 ÷ 68 = 4, 20 left. Bring down 4: 204. 68 × 3 = 204. 0 left: no remainder, 43.",
          ["D: 292 ÷ 68 = 4.", "M: 272. S: 20.", "B: 204. D: 3.", "M: 204. S: 0."], "Frame: “There is 0 left, so it divides exactly.”",
          "Multiples list of 68.", "Writing 4 above the 2 (thousands). Response: “Which digits did you divide into? 292. Write it above the last one.”",
          tell="“Some divisions have no remainder. Write r 0.”", tools=[COL(2924, 68)]),
        N("In this problem we find the tables needed.", "380 + 24 = 404 people. 404 ÷ 12 = 33 r 8. 8 people need a seat: round up, 34 tables.",
          ["Add: 404 people.", "Divide: 33 r 8.", "Round up: 34."], "Frame: “I need 1 more table for the 8 people left over.”",
          "Grid: step 1 on the left, step 2 on the right.", "Forgetting the teachers. Response: “Who comes to the meal? Add them all.”",
          tell="“2 steps: add, then divide. Then think about the remainder.”", tools=[COL(404, 12)], reveals="Plans a multi-step problem."),
        N("In this problem we find full bags.", "650 ÷ 24 = 27 r 2. 2 balloons cannot fill a bag, so 27 full bags.",
          ["Divide: 27 r 2.", "Ask: is the last bag full?", "Round down: 27."], "Frame: “Only full bags count, so I round down.”",
          "Forced choice: “Is a bag of 2 full, yes or no?”", "Answering 28. Response: “The question says full bags.”", tell="“Read the question again: full bags.”",
          tools=[COL(650, 24)]),
        N("In this problem we find a cost.", "650 ÷ 15 = 43 r 5. Mona needs 5 more balloons, so 44 packs. 44 × QR 12 = QR 528.",
          ["Divide: 43 r 5.", "Round up: 44 packs.", "Multiply: 44 × 12 = 528."], "Frame: “Mona buys ___ packs. Mona pays QR ___.”",
          "Grid: divide on the left, multiply on the right.", "Using 43 packs. Response: “Does Mona have 650 balloons with 43 packs?”",
          tell="“3 steps: divide, round, multiply.”", tools=[COL(650, 15)], reveals="Interprets a remainder in a 2-step problem."),
        N("In this problem we find a missing divisor.", "Take away the remainder: 1,571 − 3 = 1,568. 1,568 is 49 groups, so 1,568 ÷ 49 = 32. ★ = 32.",
          ["1,571 − 3 = 1,568.", "1,568 ÷ 49 = 32.", "Check: 32 × 49 + 3 = 1,571."], "Frame: “★ × 49 + 3 = 1,571.”",
          "Try a value: 30 × 49 = 1,470, too small.", "Dividing 1,571 by 49. Response: “Take the remainder away first.”",
          tell="“Take away the remainder first.”", tools=[COL(1568, 49)], reveals="Reasons back from a remainder."),
    ],
    "exit": [
        N("In this problem we divide 834 by 18.", "83 ÷ 18 = 4, 11 left. Bring down 4: 114. 114 ÷ 18 = 6, 6 left. 46 r 6.",
          ["D, M, S.", "B: 114.", "D, M, S: r 6."], "Read the question aloud.", "Read aloud; no prompting.", "A remainder of 24. Note it.",
          reveals="Long division with a remainder less than the divisor.", tools=[COL(834, 18)]),
        N("In this problem we decide what the remainder means.", "500 ÷ 18 = 27 r 14. 14 cookies still need a box, so 28 boxes.",
          ["Divide: 27 r 14.", "Round up: 28."], "Read the question aloud.", "Read aloud.", "Writing 27. Note it.",
          reveals="Interprets the remainder (round up).", tools=[COL(500, 18)]),
    ],
})


# ---------- 26 Nov additions (qw6): support card on every problem, warm-up guides with tools ----------
from lessons import _gd


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def _cards(kind, cards):
    assert len(cards) == len(L[kind]), (kind, len(cards), len(L[kind]))
    for p, c in zip(L[kind], cards):
        p["guide"] = p.get("guide", "") + c


def LD(a, b, ctx=None, item="counters"):
    """support: long division a ÷ b as sharing place value counters / repeated groups."""
    q, r = divmod(a, b)
    mult = [b * k for k in range(1, 6)]
    conc = [f"Make {a:,} with place value counters.", f"Make groups of {b}: start with the biggest place, exchange what is left for the next place.",
            f"Count the groups: {q}. Counters left: {r}" + (f", less than {b}." if r else ".")]
    if ctx: conc.append(ctx)
    return _sup(conc, [f"Multiples strip: {', '.join(str(m) for m in mult)}.", f"Bar model: {a:,} split into {q} groups of {b}" + (f" and {r} left." if r else ".")],
                f"“How many groups of {b} fit in {a:,}? What is left must be less than {b}.”",
                [COL(a, b), {"k": "equalgroups", "groups": q, "each": b, "total": a, "remainder": r, "item": item}])


_cards("prereq", [
    _sup(["Build towers of 16 cubes (a ten rod and 6 cubes).", "Add one tower at a time and count: 16, 32, 48 ... 128."], ["Number line in jumps of 16 from 0 to 128."],
         "“Each jump adds 16: 1 ten and 6 ones.”", [{"k": "numberline", "from": 0, "to": 130, "step": 2, "labels": [0, 16, 32, 48, 64, 80, 96, 112, 128]}]),
    _sup(["Take 13 counters.", "Put them in groups of 4: 3 groups.", "1 is left. It cannot make a group of 4."], ["Draw 3 rings of 4 and 1 dot outside."],
         "“The remainder is what is left. It is less than 4.”", [{"k": "equalgroups", "groups": 3, "each": 4, "total": 13, "remainder": 1}]),
    _sup(["Put 834 on a number line between 800 and 900: closer to 800.", "18 is close to 20.", "800 is 40 groups of 20."],
         ["Number line 0 to 800 in jumps of 200: 10, 20, 30, 40 groups of 20."], "“About 40 groups. The real answer is near 40.”",
         [{"k": "numberline", "from": 0, "to": 800, "step": 20, "labels": [0, 200, 400, 600, 800]}]),
])
_cards("ido", [LD(359, 16), LD(215, 14, "5 people are left: they need 1 more table. 16 tables.", "people"),
               LD(200, 14, "4 stickers are left: not a full bag. 14 full bags.", "stickers")])
_cards("wedo", [LD(764, 14), LD(835, 17, "Reem's 19 left makes 1 more group of 17 and 2 left: 49 r 2."), LD(380, 15, "5 cupcakes are left: 1 more box. 26 boxes.", "cupcakes"),
                LD(1840, 18, "After 18 hundreds, 4 tens will not make a group of 18: write 0 tens, exchange for 40 ones.")])
_cards("youdo", [LD(760, 15), LD(946, 15),
                 _sup(["Take 12 counters: they make 1 full group of 12.", "15 counters make 1 group and 3 left.", "Only 0 to 11 can be left over."],
                      ["Number line 0 to 24 with a ring at 12 and 24: a remainder stops before 12."], "“If 12 or more are left, we can make another group.”",
                      [{"k": "counters", "n": 15, "rows": 12}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 12, 24], "marks": [5, 11, 12, 15]}]),
                 LD(2924, 68), LD(404, 12, "First 380 + 24 = 404 people. 8 people are left: 1 more table. 34 tables.", "people"),
                 LD(650, 24, "2 balloons are left: not a full bag. 27 full bags.", "balloons"),
                 LD(650, 15, "5 balloons short: buy 1 more pack, 44 packs. Then 44 × QR 12 = QR 528.", "balloons"),
                 _sup(["Take away the 3 left over: 1,571 − 3 = 1,568.", "1,568 is shared into 49 equal groups.", "Make 49 groups with counters (or 49 × 30 = 1,470, 49 × 2 = 98): 32 in each."],
                      ["Bar of 1,568 in 49 equal parts: 32 each."], "“Without the remainder, the groups are exact.”",
                      [COL(1568, 49), {"k": "column", "op": "-", "a": "1,571", "b": 3}])])
_cards("exit", [LD(834, 18), LD(500, 18, "14 cookies are left: 1 more box. 28 boxes.", "cookies")])

L["warm4_guides"] = [
    _gd(intro="In this box we use a times fact.", steps=["9 × 12 is 9 × 10 and 9 × 2.", "90 + 18 = 108."], point="12 groups of 9 split into 10 groups and 2 groups.",
        ell="Frame: “9 times 12 is ___.”", tier2="Multiplication chart: row 9, column 12.", watch="Writing 98.", tools=[{"k": "multchart", "row": 9, "col": 12}],
        support=dict(concrete=["Make 9 rows of 12 counters.", "Split after 10 columns.", "90 + 18 = 108."], visual=["Array 9 by 12 split into 10 and 2."],
                     say="“10 nines and 2 nines.”", tools=[{"k": "array", "rows": 9, "cols": 12, "split": 10, "showTotal": True}])),
    _gd(intro="In this box we divide a 3-digit number by 4.", steps=["9 hundreds ÷ 4 = 2 r 1: exchange 1 hundred for 10 tens.", "13 tens ÷ 4 = 3 r 1: exchange for 10 ones.", "16 ones ÷ 4 = 4.", "234."],
        point="We share each place value into 4 groups and exchange what is left.", ell="Frame: “___ shared into 4 is ___.”",
        tier2="Place value counters in 4 groups.", watch="Writing 2,034 or 204.", tools=[{"k": "column", "op": "÷", "a": 936, "b": 4, "layout": "short"}],
        support=dict(concrete=["Make 936 with counters: 9 hundreds, 3 tens, 6 ones.", "Share into 4 groups, hundreds first.", "Exchange what is left for the next place."],
                     visual=["Bar of 936 in 4 equal parts: 234 each."], say="“Share, exchange, share again.”",
                     tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 936}, {"k": "barmodel", "mode": "share", "total": 936, "groups": 4, "each": "?", "answer": 234}])),
    _gd(intro="In this box we find the value of a digit.", steps=["Find the 4 in 2,048,300.", "It is in the ten thousands column.", "4 ten thousands = 40,000."],
        point="A digit's value depends on its place: 4 in the ten thousands place is 40,000.", ell="Frame: “The 4 is worth ___.”",
        tier2="Place value chart with the number in it.", watch="Writing 4 or 4,000.", tools=[{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "2,048,300"}],
        support=dict(concrete=["Put 2,048,300 in a place value chart with counters.", "Point to the column with 4 counters: ten thousands.", "4 × 10,000 = 40,000."],
                     visual=["Label each column above the digits."], say="“Read the column name. 4 ten thousands.”",
                     tools=[{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "2,048,300", "show": "number"}])),
    _gd(intro="In this box we find the perimeter of a rectangle.", steps=["Add all 4 sides: 12 + 7 + 12 + 7.", "= 38 cm."], point="Perimeter is the distance all the way around: 2 long sides and 2 short sides.",
        ell="Frame: “The perimeter is ___ cm.”", tier2="Trace around the rectangle with a finger.", watch="Writing 84 (the area) or 19 (only 2 sides).",
        tools=[{"k": "grid", "cols": 14, "rows": 9}],
        support=dict(concrete=["Make the rectangle with a string on a geoboard (12 by 7).", "Straighten the string along a ruler: 38 cm."], visual=["Bar: 12 | 7 | 12 | 7 = 38."],
                     say="“All the way around.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 7, 12, 7], "answer": 38}, {"k": "grid", "cols": 14, "rows": 9}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# column equalgroups areamodel numberline counters (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "row": 9, "col": 12}, {"k": "array", "rows": 9, "cols": 12, "split": 10, "showTotal": True}, {"k": "areamodel", "a": 9, "b": 12, "split": "place"}],
        [{"k": "column", "op": "÷", "a": 936, "b": 4, "layout": "short"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 936}, {"k": "base10", "a": 936, "op": "show"}],
        [{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "2,048,300"}, {"k": "arrowcards", "n": "2,048,300"}, {"k": "numberline", "from": 2000000, "to": 3000000, "step": 100000, "labels": "ends", "marks": [2048300]}],
        [{"k": "grid", "cols": 14, "rows": 9}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 7, 12, 7], "answer": 38}, {"k": "array", "rows": 9, "cols": 14, "showTotal": True}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 130, "step": 2, "labels": [0, 16, 32, 48, 64, 80, 96, 112, 128]}, {"k": "countingstick", "step": 16, "from": 0, "ask": 3}, {"k": "functionmachine", "input": 1, "rules": ["× 16"], "output": "?"}],
        [{"k": "column", "op": "÷", "a": "13", "b": "4", "mode": "steps"}, {"k": "equalgroups", "groups": 3, "each": 4, "total": 13, "remainder": 1}, {"k": "counters", "n": 13, "rows": 4}],
        [{"k": "column", "op": "÷", "a": 800, "b": 20}, {"k": "numberline", "from": 0, "to": 800, "step": 20, "labels": [0, 200, 400, 600, 800]}, {"k": "pvchart", "digits": "800", "cols": ["H", "T", "O"]}],
    ],
    "ido": [
        [{"k": "column", "op": "÷", "a": 359, "b": 16, "mode": "steps"}, {"k": "equalgroups", "groups": 22, "each": 16, "total": 359, "remainder": 7, "item": "counters"}, {"k": "pvchart", "digits": "359", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 215, "b": 14, "mode": "steps"}, {"k": "equalgroups", "groups": 15, "each": 14, "total": 215, "remainder": 5, "item": "people"}, {"k": "pvchart", "digits": "215", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 200, "b": 14, "mode": "steps"}, {"k": "equalgroups", "groups": 14, "each": 14, "total": 200, "remainder": 4, "item": "stickers"}, {"k": "pvchart", "digits": "200", "cols": ["H", "T", "O"]}],
    ],
    "wedo": [
        [{"k": "column", "op": "÷", "a": 764, "b": 14, "mode": "steps"}, {"k": "equalgroups", "groups": 54, "each": 14, "total": 764, "remainder": 8, "item": "counters"}, {"k": "pvchart", "digits": "764", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 835, "b": 17, "mode": "steps"}, {"k": "equalgroups", "groups": 49, "each": 17, "total": 835, "remainder": 2, "item": "counters"}, {"k": "pvchart", "digits": "835", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 380, "b": 15, "mode": "steps"}, {"k": "equalgroups", "groups": 25, "each": 15, "total": 380, "remainder": 5, "item": "cupcakes"}, {"k": "pvchart", "digits": "380", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 1840, "b": 18, "mode": "steps"}, {"k": "equalgroups", "groups": 102, "each": 18, "total": 1840, "remainder": 4, "item": "counters"}, {"k": "pvchart", "digits": "1840", "cols": ["Th", "H", "T", "O"]}],
    ],
    "youdo": [
        [{"k": "column", "op": "÷", "a": 760, "b": 15, "mode": "steps"}, {"k": "equalgroups", "groups": 50, "each": 15, "total": 760, "remainder": 10, "item": "counters"}, {"k": "pvchart", "digits": "760", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 946, "b": 15, "mode": "steps"}, {"k": "equalgroups", "groups": 63, "each": 15, "total": 946, "remainder": 1, "item": "counters"}, {"k": "pvchart", "digits": "946", "cols": ["H", "T", "O"]}],
        [{"k": "equalgroups", "groups": 2, "each": 12, "total": 29, "remainder": 5}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 12, 24], "marks": [5, 11, 12, 15]}, {"k": "counters", "n": 15, "rows": 12}],
        [{"k": "column", "op": "÷", "a": 2924, "b": 68, "mode": "steps"}, {"k": "equalgroups", "groups": 43, "each": 68, "total": 2924, "remainder": 0, "item": "counters"}, {"k": "pvchart", "digits": "2924", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 404, "b": 12, "mode": "steps"}, {"k": "equalgroups", "groups": 33, "each": 12, "total": 404, "remainder": 8, "item": "people"}, {"k": "pvchart", "digits": "404", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 650, "b": 24, "mode": "steps"}, {"k": "equalgroups", "groups": 27, "each": 24, "total": 650, "remainder": 2, "item": "balloons"}, {"k": "pvchart", "digits": "650", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 650, "b": 15, "mode": "steps"}, {"k": "equalgroups", "groups": 43, "each": 15, "total": 650, "remainder": 5, "item": "balloons"}, {"k": "pvchart", "digits": "650", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 1568, "b": 49, "mode": "steps"}, {"k": "pvchart", "digits": "1568", "cols": ["Th", "H", "T", "O"]}],
    ],
    "exit": [
        [{"k": "column", "op": "÷", "a": 834, "b": 18, "mode": "steps"}, {"k": "equalgroups", "groups": 46, "each": 18, "total": 834, "remainder": 6, "item": "counters"}, {"k": "pvchart", "digits": "834", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 500, "b": 18, "mode": "steps"}, {"k": "equalgroups", "groups": 27, "each": 18, "total": 500, "remainder": 14, "item": "cookies"}, {"k": "pvchart", "digits": "500", "cols": ["H", "T", "O"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 12, "split": 10, "showTotal": True}, {"k": "multchart", "row": 9, "col": 12}),
        ({"k": "barmodel", "mode": "share", "total": 936, "groups": 4, "each": "?", "answer": 234}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 936}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "2,048,300", "show": "number"}, {"k": "numberline", "from": 2000000, "to": 3000000, "step": 100000, "labels": "ends", "marks": [2048300]}),
        ({"k": "grid", "cols": 14, "rows": 9}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 7, 12, 7], "answer": 38}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 130, "step": 2, "labels": [0, 16, 32, 48, 64, 80, 96, 112, 128]}, {"k": "ruletable", "rule": "× 16", "inputs": [1, 2, 3, 4, 5, 6, 7, 8]}),
        ({"k": "sharemat", "total": 12, "groups": 3, "mode": "share"}, {"k": "equalgroups", "groups": 3, "each": 4, "total": 13, "remainder": 1}),
        ({"k": "pvchart", "digits": "800", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 0, "to": 800, "step": 20, "labels": [0, 200, 400, 600, 800]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "359", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 359, "b": 16, "mode": "steps"}),
        ({"k": "pvchart", "digits": "215", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 215, "b": 14, "mode": "steps"}),
        ({"k": "pvchart", "digits": "200", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 200, "b": 14, "mode": "steps"}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "764", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 764, "b": 14, "mode": "steps"}),
        ({"k": "pvchart", "digits": "835", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 835, "b": 17, "mode": "steps"}),
        ({"k": "pvchart", "digits": "380", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 380, "b": 15, "mode": "steps"}),
        ({"k": "pvchart", "digits": "1840", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": 1840, "b": 18, "mode": "steps"}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "760", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 760, "b": 15, "mode": "steps"}),
        ({"k": "pvchart", "digits": "946", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 946, "b": 15, "mode": "steps"}),
        ({"k": "counters", "n": 15, "rows": 12}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 12, 24], "marks": [5, 11, 12, 15]}),
        ({"k": "pvchart", "digits": "2924", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": 2924, "b": 68, "mode": "steps"}),
        ({"k": "pvchart", "digits": "404", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 404, "b": 12, "mode": "steps"}),
        ({"k": "pvchart", "digits": "650", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 650, "b": 24, "mode": "steps"}),
        ({"k": "pvchart", "digits": "650", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 650, "b": 15, "mode": "steps"}),
        ({"k": "pvchart", "digits": "1568", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": 1568, "b": 49, "mode": "steps"}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "834", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 834, "b": 18, "mode": "steps"}),
        ({"k": "pvchart", "digits": "500", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 500, "b": 18, "mode": "steps"}),
    ],
})
