"""Grade 3 · Use factor pairs.
Sources: WRM Y4 Spring Block 1 (Multiplication and division B) Step 2 teaching slides, worksheet and its Guide D
teaching guide (Curriculum Hub). Split one factor into a factor pair (6 = 3 × 2, so 7 × 6 = 7 × 3 × 2), show it on a
split array, multiply in any order and do the easy part first. A factor pair multiplies (18 = 9 × 2); it never adds
(18 = 10 + 8 is Bilal's mistake). Pictures are our own: arrays of counters split by a dashed line, and the factor
rainbow from G3_Factor_pairs (in place of the WRM factor bug). CCSS test items (3.OA.A.4, 3.OA.B.5): the unknown in
any position (3 × ___ = 18, ___ ÷ 9 = 5, ___ ÷ 7 = 10) and "Do not work it out" property items
((3 × 6) × 8 = b × (6 × 8)). Test formats: True / False with "Explain", multiple choice. Year build yb72."""
from defs._yb72 import N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc
from defs._yb36 import array
from defs.g3_factor_pairs import rainbow

AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
MC = lambda c, r=None: {"k": "multchart", "col": c, **({"hit": [r, c]} if r else {})}
FP = lambda n: {"k": "factorpairs", "n": n}
CNT = lambda n, rows=None: {"k": "counters", "n": n, "color": "red", **({"rows": rows} if rows else {})}

WARM4 = [
    calc("4 × 9 =", "36", "Multiplication facts", "fluency"),
    Wm(wq("Write a factor pair of 12.") + big("{B} × {B} = 12"), "3 × 4 (or 2 × 6, 1 × 12)", "Write a factor pair of 12.",
       "Factor pairs", "last week"),
    calc("2 × 3 × 4 =", "24", "Multiply 3 numbers", "last month"),
    calc("46 + 38 =", "84", "Add 2-digit numbers", "last term"),
]

L = dict(
    id="G3_Use_factor_pairs", warm_h=30, check_h=46,
    tools=["array", "counters", "multchart"],
    grade="Grade 3",
    title="Use factor pairs",
    ican="I can use factor pairs to multiply.",
    ccss="3.OA.B.5, 4.OA.B.4",
    wrm="WRM Year 4 · Spring Block 1 · Step 2",
    prereq=[
        dict(q=big("18 = {B} × {B}"), a="2 × 9 (or 3 × 6, 1 × 18)", slide="Write a factor pair of 18: 18 = ___ × ___"),
        dict(q=big("7 × 2 = 2 × {B}"), a="7", slide="7 × 2 = 2 × ___"),
        calc("9 × 3 =", "27", "Multiplication facts", "check"),
    ],
    intro=dict(
        vocab=[("factor pair", "2 numbers that multiply to make a number"), ("split", "write a factor as a factor pair: 6 = 3 × 2"),
               ("any order", "we can multiply factors in any order")],
        svg=array(7, 6, split="v"),
        rule="Split 1 factor into a factor pair. Multiply in any order. Do the easy part first.",
        stem="I split ___ into ___ × ___. So ___ × ___ = ___ × ___ × ___.",
    ),
    ido=[
        dict(prompt="Find 7 × 6. Split the 6 into 3 × 2.", svg=array(7, 6, split="v"), a="7 × 6 = 7 × 3 × 2 = 21 × 2 = 42",
             notes="The dashed line cuts 7 × 6 into 2 groups of 7 × 3. 7 × 3 = 21. 21 × 2 = 42. Same counters, same total."),
        dict(prompt="Find 16 × 3. Use a factor pair of 16.", svg=rainbow(16), a="16 × 3 = 8 × 2 × 3 = 8 × 6 = 48",
             notes="16 = 8 × 2 (a factor pair). 8 × 2 × 3: do 2 × 3 = 6 first. 8 × 6 = 48. Not 10 + 6: they add, they do not multiply."),
        dict(prompt="Find 14 × 6. Split 14. Then change the order.", work=big("14 × 6 = 7 × 2 × 6") + big("= 7 × 12 = 84"),
             a="14 × 6 = 7 × 2 × 6 = 7 × 12 = 84", notes="14 = 7 × 2. Any order: 2 × 6 = 12 first. 7 × 12 = 84."),
    ],
    wedo=[
        dict(prompt="Use the array. Complete.", svg=array(4, 6, split="v"), work=frs("4 × 6 = 4 × 3 × {B}", "= {B} × 2 = {B}"),
             a="4 × 6 = 4 × 3 × 2 = 12 × 2 = 24"),
        dict(prompt="Use a factor pair of 6. Complete.", work=frs("13 × 6 = 13 × 3 × {B}", "= {B} × 2", "= {B}"),
             a="13 × 6 = 13 × 3 × 2 = 39 × 2 = 78"),
        dict(prompt="Bilal says 18 × 7 = 10 × 8 × 7. Circle True or False. Explain.", work=TF + fr("18 = {B} × {B}"),
             a="False. 10 and 8 add to 18; they are not a factor pair. 18 = 9 × 2, so 18 × 7 = 9 × 2 × 7 = 9 × 14 = 126."),
        dict(prompt="Do not work it out. 6 × 4 × 2 = 48. What is 2 × 6 × 4? Circle it.", work=mc(["24", "48", "96"]),
             a="b) 48 (the same factors in a different order)"),
    ],
    youdo=[
        dict(stars=1, prompt="Use the array. Complete.", svg=array(7, 9, r=13, gap=8),
             work=frs("7 × 9 = 7 × 3 × {B}", "= 21 × {B} = {B}"), a="7 × 9 = 7 × 3 × 3 = 21 × 3 = 63"),
        dict(stars=1, prompt="Split 12 into 2 × 6. Complete.", svg=rainbow(12), work=big("12 × 7 = 2 × 6 × 7") + fr("= 2 × {B} = {B}"),
             a="12 × 7 = 2 × 6 × 7 = 2 × 42 = 84"),
        dict(stars=1, prompt="Find the missing numbers.", work=frs("3 × {B} = 18", "{B} ÷ 9 = 5"), a="6; 45"),
        dict(stars=2, prompt="Split 16 into 8 × 2. Complete.", work=big("16 × 5 = 8 × 2 × 5") + fr("= 8 × {B} = {B}"),
             a="16 × 5 = 8 × 2 × 5 = 8 × 10 = 80"),
        dict(stars=2, prompt="Find the missing numbers.", work=frs("{B} ÷ 7 = 10", "4 × {B} = 32"), a="70; 8"),
        dict(stars=2, prompt="A box has 15 crayons. How many crayons are in 8 boxes? Use a factor pair of 8.",
             work=frs("15 × 8 = 15 × 2 × {B}", "= 30 × {B} = {B} crayons"), a="15 × 8 = 15 × 2 × 4 = 30 × 4 = 120 crayons"),
        dict(stars=3, prompt="Mo works out 6 × 2 × 3. Write 2 different multiplications Mo could do.", work=frs("{B} × {B}", "{B} × {B}"),
             a="12 × 3 and 6 × 6 (or 2 × 18), all 36"),
        dict(stars=3, prompt="Do not work it out. Find b.", work=big("(3 × 6) × 8 = b × (6 × 8)") + fr("b = {B}"), a="b = 3"),
    ],
    exit=[
        dict(prompt="Find 8 × 6. Split 6 into 3 × 2.", work=frs("8 × 3 = {B}", "{B} × 2 = {B}"), calc=False,
             a="8 × 3 = 24; 24 × 2 = 48, so 8 × 6 = 48"),
        dict(prompt="Find the missing numbers.", work=fr("3 × {B} = 21 &nbsp; &nbsp; {B} ÷ 6 = 4"), calc=False, a="7; 24"),
    ],
)
L["student_intro"] = "In this lesson we will use factor pairs to multiply. We split 1 factor and multiply in any order."
finish_warm(L, WARM4, "Give a multiplication chart for boxes 1 and 3, a factor rainbow of 12 for box 2 and base 10 for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 1 · Step 2 · Use factor pairs"
L["guide_url"] = "https://drive.google.com/file/d/1Ryzmv7_YemkLUTvaxwokq5WI0MJXJcpi/view"
L["guide"] = guide(
    one="We split one factor into a factor pair to make a multiplication easier, because we can multiply in any order: 7 × 6 = 7 × 3 × 2.",
    dnm="a factor pair multiplies (18 = 9 × 2); it never adds (18 = 10 + 8 is Bilal's mistake). Do the easy part first.",
    model="An array split by a dashed line (7 × 6 is 2 groups of 7 × 3), then a factor rainbow to pick the pair.",
    avoid="Breaking apart (18 = 10 + 8) instead of a factor pair; a chain that is not easier; the formal column method (later in the block).",
    strands=["multiplication facts (fluency)", "factor pairs (last week)", "multiply 3 numbers (last month)", "add 2-digit numbers (last term)"],
    checks=["A factor pair of 18: 2 × 9 or 3 × 6.", "7 × 2 = 2 × 7.", "9 × 3 = 27."],
    gate="students must give a factor pair (multiply), not a way to break apart (add). If they say 18 = 10 + 8, stop and re-teach factor pairs with an array.",
    vocab=[("factor pair", "2 numbers that multiply to make a number"), ("split", "write a factor as a factor pair: 6 = 3 × 2"),
           ("any order", "we can multiply factors in any order")],
    words=["“Which number can we split into a factor pair?”", "“Write it as 3 factors. Which part do we do first?”",
           "“We can multiply in any order. Which order is easiest?”", "“Do 10 and 8 multiply to 18, or add to 18?”"],
    routine="Read it, pick a factor, split it into a factor pair, say the chain, do the easy part first, finish.",
    route=["Split the array: 7 × 6 is 2 groups of 7 × 3.", "Write the chain: 7 × 6 = 7 × 3 × 2 = 21 × 2 = 42.",
           "Pick a pair from the rainbow: 16 × 3 = 8 × 2 × 3 = 8 × 6.", "Any order: 14 × 6 = 7 × 2 × 6 = 7 × 12.",
           "Check it is a factor pair, never a way to break apart (10 + 8).", "Missing numbers: 3 × ___ = 18 means 18 = 3 × 6."],
    ido_watch=["<b>Breaks apart:</b> “10 + 6 makes 16. Do they multiply to 16? Find a real pair.”",
               "<b>Thinks the total changes:</b> “Same counters, cut in 2. The total stays the same.”"],
    talk="Partner A picks the factor to split and says the pair. Partner B writes the chain and finds the easy part.",
    wedo_watch=["<b>Agrees with Bilal:</b> “10 × 8 = 80, not 18. Is 10 and 8 a factor pair of 18?”",
                "<b>Works out 2 × 6 × 4:</b> “Same factors, any order. It is 48.”"],
    stuck="Forced choice: “Split the 6 into 3 × 2 or 10 + 4?” Keep the split array in view.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud.",
    skip="Protect: split into a factor pair, write the chain, easy part first, the missing numbers. Leave the ★★★ problems until the method is secure.",
    exits=["8 × 6 = 8 × 3 × 2 = 24 × 2 = 48.", "3 × 7 = 21; 24 ÷ 6 = 4."],
    show="Show 12 × 7. “Which factor will you split, and why that pair? Show the chain.” (2 × 6 × 7 = 2 × 42 = 84)",
    stems="“I split ___ into ___ × ___.” “So ___ × ___ = ___ × ___ × ___.” “I can multiply in any order.” “I did the easy part first.”",
    support="Counters for arrays, the factor rainbow, a multiplication chart, the array tool.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: factor pair, split and any order.",
                      point="The dashed line cuts 7 × 6 into 2 equal groups of 7 × 3. 6 = 3 × 2, so 7 × 6 = 7 × 3 × 2: the same counters, so the same total.",
                      ell="Point to the dashed line: “split”. Point to each half: “7 × 3”. Students echo.",
                      student="“I split 6 into 3 × 2. So 7 × 6 = 7 × 3 × 2.” Choral, partner, alone.",
                      tier2="Build 7 × 6 with counters. Push the 2 halves apart. Count each half: 21 and 21.",
                      watch="Students who split 6 into 3 + 3 and write 7 × 3 × 3. Response: “3 + 3 adds. Which 2 numbers multiply to 6?”")

attach(L, {
    "prereq": [
        N("In this problem we find a factor pair.", "A factor pair multiplies to make the number: 2 × 9 = 18 and 3 × 6 = 18.",
          ["Think of a table with 18 in it.", "Write the 2 factors."], "Frame: “18 = ___ × ___.”", "Make an array of 18 counters.",
          "Writing 10 and 8. Response: “10 × 8 = 80. Which numbers multiply to 18?”", tools=[AR(3, 6)]),
        N("In this problem we change the order.", "7 rows of 2 is the same counters as 2 rows of 7, so 7 × 2 = 2 × 7.",
          ["Turn the array.", "Write 7."], "Frame: “7 × 2 is the same as 2 × ___.”", "Turn a 7 × 2 array round.",
          "Writing 14. Response: “The box is a factor, not the total.”", tools=[AR(7, 2)]),
        N("In this problem we use a known fact.", "9 × 3 = 27: 3 groups of 9.", ["Count in 9s 3 times.", "27."], "Frame: “9 × 3 = ___.”",
          "Multiplication chart.", "Writing 12 (added). Response: “Times, not plus.”", tools=[MC(9, 3)]),
    ],
    "ido": [
        N("In this problem we split an array.", "6 = 3 × 2, so the dashed line cuts 7 × 6 into 2 groups of 7 × 3. 7 × 3 = 21, 21 × 2 = 42.",
          ["Split 6 into 3 × 2.", "7 × 3 = 21.", "21 × 2 = 42."], "Frame: “I split 6 into 3 × 2.”",
          "Counters: build 7 × 6, push the halves apart.", "Thinking the total changes. Response: “Same counters, same total.”",
          say="“Same counters, easier steps.”", tools=[AR(7, 6)]),
        N("In this problem we pick a factor pair.", "The rainbow shows 16 = 8 × 2. 8 × 2 × 3: do 2 × 3 = 6 first, then 8 × 6 = 48.",
          ["Pick 8 × 2.", "Write 8 × 2 × 3.", "2 × 3 = 6.", "8 × 6 = 48."], "Frame: “16 = ___ × ___.”",
          "Forced choice: “8 × 2 or 10 + 6?”", "Writing 10 × 6 × 3. Response: “10 + 6 adds. Is it a factor pair?”", tools=[FP(16), MC(6, 8)]),
        N("In this problem we change the order.", "14 = 7 × 2. We can multiply in any order: 2 × 6 = 12, then 7 × 12 = 84.",
          ["14 = 7 × 2.", "Swap: 7 × 2 × 6.", "2 × 6 = 12.", "7 × 12 = 84."], "Frame: “I can multiply in any order.”",
          "Factor cards to move around.", "Doing 7 × 2 first, then stuck on 14 × 6. Response: “Which 2 are easy together?”", tools=[MC(12, 7)]),
    ],
    "wedo": [
        N("In this problem we use the array.", "The line cuts 4 × 6 into 2 groups of 4 × 3. 4 × 3 = 12, 12 × 2 = 24.",
          ["6 = 3 × 2.", "4 × 3 = 12.", "12 × 2 = 24."], "Frame: “4 × 6 = 4 × 3 × ___.”", "Cover 1 half of the array.",
          "Writing 4 × 3 × 3. Response: “3 × 3 = 9, not 6.”", tools=[AR(4, 6)]),
        N("In this problem we split the 6.", "6 = 3 × 2. 13 × 3 = 39, then double: 39 × 2 = 78.", ["13 × 3 = 39.", "39 × 2 = 78."],
          "Frame: “13 × 6 = 13 × 3 × 2.”", "Base 10 for 13 × 3, then double.", "Stopping at 39. Response: “There is still × 2.”", tools=[AR(13, 6)]),
        N("In this problem we check Bilal.", "10 + 8 = 18, but 10 × 8 = 80. A factor pair must multiply to 18: 9 × 2 or 3 × 6.",
          ["Check: 10 × 8 = 80.", "Circle False.", "Write a real pair: 9 × 2."], "Frame: “Bilal is wrong because 10 and 8 ___.”",
          "Forced choice: “add or multiply?”", "Circling True. Response: “What is 10 × 8?”", tools=[FP(18)]),
        N("In this problem we do not work it out.", "2 × 6 × 4 has the same factors as 6 × 4 × 2, just in a different order, so it is 48.",
          ["Look at the factors.", "Same factors, any order.", "48."], "Frame: “Same factors, so the answer is ___.”",
          "Cards 6, 4, 2 to move.", "Working it out from scratch. Response: “Do not work it out. Look at the factors.”", tools=[{"k": "numcards", "from": 2, "to": 6}]),
    ],
    "youdo": [
        N("In this problem we split the 9.", "9 = 3 × 3. 7 × 3 = 21, 21 × 3 = 63.", ["9 = 3 × 3.", "7 × 3 = 21.", "21 × 3 = 63."],
          "Frame: “7 × 9 = 7 × 3 × ___.”", "Ring 3 columns at a time in the array.", "Writing × 6. Response: “3 × 6 = 18, not 9.”",
          tell="“Check: do the 2 numbers multiply to 9?”", tools=[AR(7, 9)]),
        N("In this problem we split 12.", "12 = 2 × 6. 6 × 7 = 42, 2 × 42 = 84.", ["12 = 2 × 6.", "6 × 7 = 42.", "2 × 42 = 84."],
          "Frame: “12 × 7 = 2 × 6 × 7.”", "Multiplication chart for 6 × 7.", "Writing 2 × 42 = 44. Response: “Times 2 means double.”",
          tell="“Do 6 × 7 first. Then double.”", tools=[MC(7, 6)]),
        N("In this problem we find missing numbers.", "3 × 6 = 18, so the box is 6. 45 ÷ 9 = 5 because 5 × 9 = 45.",
          ["Read: 3 times what is 18?", "Read: what shared by 9 is 5?", "Use × facts."], "Frame: “3 × ___ = 18.”",
          "Array: 3 rows, count the columns to 18.", "Writing 15 (subtracted) or 4 (divided). Response: “Use a × fact. 5 × 9 = ?”",
          tell="“Use a times fact to check.”", tools=[MC(9, 5)]),
        N("In this problem we split 16.", "16 = 8 × 2. 2 × 5 = 10 first, then 8 × 10 = 80.", ["16 = 8 × 2.", "2 × 5 = 10.", "8 × 10 = 80."],
          "Frame: “16 × 5 = 8 × 2 × 5.”", "Cover 8 while doing 2 × 5.", "Doing 8 × 2 first and getting stuck. Response: “Which 2 make 10?”",
          tell="“Look for × 10. It is easy.”", tools=[FP(16), AR(8, 10)]),
        N("In this problem we find missing numbers.", "70 ÷ 7 = 10 because 10 × 7 = 70. 4 × 8 = 32.", ["Think: 10 × 7.", "Think: 4 × what = 32."],
          "Frame: “___ ÷ 7 = 10, because 10 × 7 = ___.”", "Multiplication chart.", "Writing 3 (70 − 7...). Response: “Check with ×.”",
          tell="“Check each one with a times fact.”", tools=[MC(7, 10)]),
        N("In this problem we find how many crayons.", "8 boxes of 15: 15 × 8. 8 = 2 × 4. 15 × 2 = 30, 30 × 4 = 120.",
          ["15 × 8.", "8 = 2 × 4.", "15 × 2 = 30.", "30 × 4 = 120."], "Point to “each box”. Frame: “There are ___ crayons.”",
          "Base 10: 15 twice is 30.", "Adding 15 + 8. Response: “8 boxes, each 15: multiply.”", tell="“8 equal boxes: multiply.”", tools=[{"k": "equalgroups", "groups": 8, "each": 15, "total": 120, "item": "crayons"}, FP(8)]),
        N("In this problem we find 2 ways.", "6 × 2 × 3: do 6 × 2 = 12, then 12 × 3. Or 2 × 3 = 6, then 6 × 6. Both are 36.",
          ["Pick 2 factors to do first.", "Write that ×.", "Pick 2 others."], "Frame: “Mo could do ___ × ___.”",
          "Factor cards 6, 2, 3.", "Writing the same one twice. Response: “Group different factors.”", tell="“Group 2 factors first, 2 ways.”", tools=[AR(6, 6), AR(12, 3)]),
        N("In this problem we do not work it out.", "Both sides have 3, 6 and 8: any order and any grouping gives the same product, so b = 3.",
          ["List the factors on each side.", "Find the one missing.", "b = 3."], "Frame: “b is ___ because ___.”",
          "Cards 3, 6, 8.", "Working out 144. Response: “Do not work it out. Which factor is missing?”", tell="“Match the factors on both sides.”", tools=[{"k": "numcards", "from": 3, "to": 8}]),
    ],
    "exit": [
        N("In this problem we use a factor pair.", "8 × 6 = 8 × 3 × 2 = 24 × 2 = 48.", ["Split 6.", "8 × 3.", "× 2."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 8 × 3 × 3. Note it.", reveals="Splits a factor into a factor pair.", tools=[AR(8, 6)]),
        N("In this problem we find missing numbers.", "3 × 7 = 21; 24 ÷ 6 = 4.", ["Use × facts."], "Read the question aloud.",
          "Read aloud.", "Writing 18 (21 − 3) or 4. Note it.", reveals="The unknown in any position.", tools=[MC(3, 7), MC(6, 4)]),
    ],
})

# Visual / concrete support card for every problem (26 Nov), added to each problem's guide.
from lessons import _gd as _gd0
S = lambda concrete, visual, say, ideas, tools: _gd0(support=dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools))
SPLIT = lambda r, c, at: {"k": "array", "rows": r, "cols": c, "split": at, "showTotal": True}
_SUP = {
    "prereq": [
        S(["Take 18 counters.", "Make equal rows: 2 rows of 9, or 3 rows of 6.", "The rows and the number in each row are a factor pair."], ["Draw an array of 18 dots.", "Write rows × columns."], "“A factor pair multiplies to make 18.”", "Try 10 and 8: 10 rows of 8 is 80, not 18.", [AR(2, 9), AR(3, 6)]),
        S(["Make 7 rows of 2 counters.", "Turn the tray: 2 rows of 7.", "Same counters."], ["Draw the 7 by 2 array.", "Draw it turned: 2 by 7."], "“Turn the array: the total stays the same.”", "Do it with 3 × 2 first.", [AR(7, 2), AR(2, 7)]),
        S(["Make 3 cups of 9 counters.", "Count in 9s: 9, 18, 27."], ["Draw 3 rows of 9 dots.", "Count in 9s."], "“9 × 3 is 3 groups of 9.”", "Use 10 × 3 = 30, take 3: 27.", [AR(3, 9)]),
    ],
    "ido": [
        S(["Make 7 rows of 6 counters.", "Put a pencil down the middle: 2 halves of 7 × 3.", "Count 1 half: 21. Double: 42."], ["Draw 7 rows of 6 dots.", "Draw the dashed line after 3 columns.", "Write 21 in each half."],
          "“6 = 3 × 2, so 7 × 6 is 2 lots of 7 × 3.”", "Push the 2 halves apart and back.", [SPLIT(7, 6, 3)]),
        S(["Make 16 counters in 2 rows of 8.", "Make 3 of these trays.", "Count: 8 × 6 = 48."], ["Draw the factor rainbow for 16.", "Circle 8 and 2.", "Write 8 × 2 × 3 = 8 × 6."], "“Pick a pair that makes the rest easy.”", "Check 10 + 6: it adds, so it is not a pair.", [FP(16), AR(8, 6)]),
        S(["Write cards 7, 2 and 6.", "Move 2 and 6 together: 12.", "7 × 12: 7 tens and 7 twos: 84."], ["Write 14 × 6 = 7 × 2 × 6.", "Ring 2 × 6.", "Write 7 × 12."], "“Any order: do the easy part first.”", "Use 7 × 10 = 70 and 7 × 2 = 14.", [SPLIT(7, 12, 10)]),
    ],
    "wedo": [
        S(["Make 4 rows of 6 counters.", "Split after 3 columns.", "Count 1 half: 12. Double: 24."], ["Draw the dashed line.", "Write 12 in each half."], "“4 × 6 is 2 lots of 4 × 3.”", "Count in 3s for 1 half.", [SPLIT(4, 6, 3)]),
        S(["Make 13 with base 10 blocks, 3 times: 39.", "Make it again: 39 + 39 = 78."], ["Draw 13 × 3 as 3 bars of 13.", "Double it."], "“× 6 is × 3, then × 2.”", "Do 13 × 3 as 10 × 3 + 3 × 3.", [SPLIT(13, 6, 3)]),
        S(["Take 18 counters.", "Try 10 rows of 8: you need 80 counters, not 18.", "Make 9 rows of 2: it works."], ["Draw the factor rainbow for 18.", "Is 10 on it? No."], "“A factor pair multiplies. 10 and 8 only add to 18.”", "Write 10 × 8 = 80 beside it.", [FP(18)]),
        S(["Write cards 6, 4 and 2.", "Move them into the order 2, 6, 4.", "Same cards: same answer."], ["Draw 6 × 4 × 2 as 2 arrays of 6 by 4."], "“Same factors in any order: the same product.”", "Turn the cards over: no working out.", [AR(6, 4)]),
    ],
    "youdo": [
        S(["Make 7 rows of 9 counters.", "Split into 3 parts of 7 × 3.", "21, 42, 63."], ["Draw 2 dashed lines: 3 columns each.", "Write 21 in each part."], "“9 = 3 × 3. So 7 × 9 is 3 lots of 7 × 3.”", "Count in 21s.", [SPLIT(7, 9, 3)]),
        S(["Make 6 rows of 7: 42.", "Make it again: 42 + 42 = 84."], ["Draw the rainbow for 12. Circle 2 and 6.", "Write 2 × 42."], "“Do 6 × 7 first, then double.”", "Use 10 × 7 and 2 × 7 to check.", [FP(12), AR(6, 7)]),
        S(["Make 3 rows. Add 1 counter to each row until there are 18: 6 in each.", "Make 5 cups of 9: 45."], ["Draw 3 rows and fill to 18.", "Draw 5 groups of 9."], "“Use a times fact for each box.”", "Say: 3 times what is 18?", [AR(3, 6), {"k": "equalgroups", "groups": 5, "each": 9, "total": 45}]),
        S(["Make 2 rows of 5 counters: 10.", "Make 8 of those: 80."], ["Write 16 × 5 = 8 × 2 × 5.", "Ring 2 × 5 = 10.", "Write 8 × 10."], "“2 × 5 makes 10. × 10 is easy.”", "Count in 10s 8 times.", [FP(16), AR(8, 10)]),
        S(["Make 10 cups of 7: 70.", "Make 4 rows: add 1 counter to each row until there are 32."], ["Draw 10 groups of 7.", "Draw 4 rows of 8 dots."], "“Check each box with a times fact.”", "Count in 7s 10 times.", [AR(10, 7), AR(4, 8)]),
        S(["Make 2 boxes of 15 crayons (counters): 30.", "Make 4 of those pairs: 30, 60, 90, 120."], ["Draw 8 boxes of 15.", "Ring them in pairs: 30 each.", "Count 4 pairs."], "“8 = 2 × 4. 2 boxes is 30, then 4 lots of 30.”", "Count in 30s: 30, 60, 90, 120.",
          [{"k": "equalgroups", "groups": 8, "each": 15, "total": 120, "item": "crayons"}]),
        S(["Write cards 6, 2 and 3.", "Group 6 and 2: 12. Then × 3.", "Group 2 and 3: 6. Then 6 × 6."], ["Draw 6 × 2 × 3 two ways.", "Ring 2 factors each time."], "“Any 2 factors first: the answer is the same.”", "Check both are 36.", [AR(12, 3), AR(6, 6)]),
        S(["Write cards 3, 6, 8 for the left side.", "Write cards b, 6, 8 for the right side.", "Match the cards: b is 3."], ["List the factors on each side.", "Cross out the matches."], "“Same factors on both sides. Find the one missing.”", "No working out: match the cards.", [{"k": "numcards", "from": 3, "to": 8}]),
    ],
    "exit": [
        S(["Make 8 rows of 6 counters.", "Split after 3 columns: 24 and 24."], ["Draw the dashed line.", "Write 24 in each half."], "“6 = 3 × 2.”", "Exit ticket: support only after the student tries alone.", [SPLIT(8, 6, 3)]),
        S(["Make 3 rows and fill to 21: 7 in each.", "Make 4 cups of 6: 24."], ["Draw 3 rows to 21.", "Draw 4 groups of 6."], "“Use a times fact for each box.”", "Exit ticket: support only after the student tries alone.", [AR(3, 7), {"k": "equalgroups", "groups": 4, "each": 6, "total": 24}]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = str(_p.get("guide", "")) + _s

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply 4 by 9.", steps=["Read 4 × 9.", "Use 4 × 10 = 40.", "Take away 4: 36."], point="9 is 1 less than 10, so 4 × 9 is 4 less than 4 × 10.",
       ell="Frame: “4 × 9 = ___.”", tier2="Multiplication chart.", watch="Writing 13 (adds). Response: “4 groups of 9.”", tools=[MC(9, 4), AR(4, 9)],
       support=dict(concrete=["Make 4 rows of 10 counters: 40.", "Take 1 counter off each row: 36."], visual=["Draw 4 rows of 9 dots.", "Count in 9s."], say="“4 tens is 40. 4 less is 36.”", ideas="Double 2 × 9 = 18.", tools=[AR(4, 9)])),
    gd(intro="In this box we find a factor pair of 12.", steps=["Think: which 2 numbers multiply to 12?", "3 × 4 = 12.", "Write 3 × 4 (or 2 × 6, 1 × 12)."], point="A factor pair multiplies to make the number.",
       ell="Frame: “___ × ___ = 12.”", tier2="12 counters to make arrays.", watch="Writing 10 and 2 (adds). Response: “10 × 2 = 20. Multiply to 12.”", tools=[FP(12)],
       support=dict(concrete=["Take 12 counters.", "Make equal rows: 3 rows of 4."], visual=["Draw an array of 12.", "Write rows × columns."], say="“Equal rows show a factor pair.”", ideas="Find all 3 pairs.", tools=[FP(12), AR(3, 4)])),
    gd(intro="In this box we multiply 3 numbers.", steps=["Do 2 × 3 = 6 first.", "Then 6 × 4 = 24.", "Write 24."], point="We multiply 2 numbers at a time, in any order.",
       ell="Frame: “2 × 3 × 4 = ___.”", tier2="Multiplication chart.", watch="Writing 9 (adds). Response: “Times, not plus.”", tools=[AR(6, 4)],
       support=dict(concrete=["Make 2 rows of 3 counters: 6.", "Make 4 of those: 24."], visual=["Draw 4 arrays of 2 by 3.", "Count in 6s."], say="“2 × 3 = 6. 6 × 4 = 24.”", ideas="Try 3 × 4 first: 12 × 2 = 24, the same.", tools=[AR(6, 4)])),
    gd(intro="In this box we add 46 and 38.", steps=["Ones: 6 + 8 = 14. Exchange 10 ones.", "Tens: 4 + 3 + 1 = 8.", "Write 84."], point="14 ones is 1 ten and 4 ones, so the tens go up by 1.",
       ell="Frame: “46 + 38 = ___.”", tier2="Base 10 blocks.", watch="Writing 714 (no exchange). Response: “14 ones: exchange 10 ones.”", tools=[{"k": "column", "op": "+", "a": 46, "b": 38}],
       support=dict(concrete=["Make 46 and 38 with base 10 blocks.", "Exchange 10 ones for 1 ten.", "Count: 8 tens, 4 ones."], visual=["Draw a number line.", "Jump 30 from 46 to 76, then 8 to 84."], say="“10 ones make 1 ten.”",
                    ideas="Round to check: 50 + 40 = 90, close.", tools=[{"k": "numberline", "from": 40, "to": 90, "step": 1, "labels": [40, 46, 76, 84, 90], "jumps": [[46, 76, "+30"], [76, 84, "+8"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 4, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9, "ask": [4]}, {"k": "multchart", "col": 9, "hit": [4, 9]}],
        [{"k": "factorpairs", "n": 12}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [3, 4]}],
        [{"k": "array", "rows": 6, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4, "ask": [6]}, {"k": "multchart", "col": 4, "hit": [6, 4]}],
        [{"k": "base10", "a": 46, "b": 38, "op": "+", "cols": ["T", "O"]}, {"k": "column", "op": "+", "a": 46, "b": 38}, {"k": "numberline", "from": 40, "to": 90, "step": 1, "labels": [40, 46, 76, 84, 90], "jumps": [[46, 76, "+30"], [76, 84, "+8"]]}],
    ],
    "prereq": [
        [{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 18}, {"k": "multchart", "col": 6, "hit": [3, 6]}],
        [{"k": "array", "rows": 7, "cols": 2, "showTotal": True}, {"k": "factorpairs", "n": 14}, {"k": "multchart", "col": 2, "hit": [7, 2]}],
        [{"k": "array", "rows": 3, "cols": 9, "showTotal": True}, {"k": "factorpairs", "n": 27}, {"k": "multchart", "col": 9, "hit": [3, 9]}],
    ],
    "ido": [
        [{"k": "array", "rows": 7, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 42}, {"k": "multchart", "col": 6, "hit": [7, 6]}],
        [{"k": "array", "rows": 8, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 16}, {"k": "multchart", "col": 6, "hit": [8, 6]}],
        [{"k": "array", "rows": 7, "cols": 12, "split": 10, "showTotal": True}, {"k": "factorpairs", "n": 84}, {"k": "multchart", "col": 12, "hit": [7, 12]}],
    ],
    "wedo": [
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 24}, {"k": "multchart", "col": 6, "hit": [4, 6]}],
        [{"k": "array", "rows": 13, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 78}, {"k": "countingstick", "step": 6}],
        [{"k": "areamodel", "a": 18, "b": 7, "split": [[10, 8], [7]]}, {"k": "array", "rows": 7, "cols": 18, "split": 10, "showTotal": True}, {"k": "factorpairs", "n": 18}],
        [{"k": "array", "rows": 6, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4, "ask": [6]}, {"k": "multchart", "col": 4, "hit": [6, 4]}],
    ],
    "youdo": [
        [{"k": "array", "rows": 7, "cols": 9, "showTotal": True}, {"k": "factorpairs", "n": 63}, {"k": "multchart", "col": 9, "hit": [7, 9]}],
        [{"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "factorpairs", "n": 12}, {"k": "multchart", "col": 7, "hit": [6, 7]}],
        [{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 18}, {"k": "multchart", "col": 9, "hit": [5, 9]}],
        [{"k": "array", "rows": 8, "cols": 10, "showTotal": True}, {"k": "factorpairs", "n": 16}, {"k": "multchart", "col": 10, "hit": [8, 10]}],
        [{"k": "array", "rows": 10, "cols": 7, "showTotal": True}, {"k": "factorpairs", "n": 70}, {"k": "multchart", "col": 7, "hit": [10, 7]}],
        [{"k": "factorpairs", "n": 8}, {"k": "equalgroups", "groups": 8, "each": 15, "total": 120, "item": "crayons"}, {"k": "barmodel", "mode": "group", "total": 120, "groups": 8, "each": 15}],
        [{"k": "array", "rows": 6, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 36}, {"k": "multchart", "col": 6, "hit": [6, 6]}],
        [{"k": "equationbalance", "left": "3 × 6 × 8", "right": "b × 6 × 8", "answer": 3}, {"k": "numcards", "from": 3, "to": 8}, {"k": "factorpairs", "n": 18}],
    ],
    "exit": [
        [{"k": "array", "rows": 8, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 48}, {"k": "multchart", "col": 6, "hit": [8, 6]}],
        [{"k": "array", "rows": 3, "cols": 7, "showTotal": True}, {"k": "factorpairs", "n": 21}, {"k": "multchart", "col": 3, "hit": [7, 3]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 4, "cols": 9, "showTotal": True}, {"k": "array", "rows": 4, "cols": 9, "showTotal": True}),
        ({"k": "factorpairs", "n": 12}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "array", "rows": 6, "cols": 4, "showTotal": True}, {"k": "array", "rows": 6, "cols": 4, "showTotal": True}),
        ({"k": "base10", "a": 46, "b": 38, "op": "+", "cols": ["T", "O"]}, {"k": "numberline", "from": 40, "to": 90, "step": 1, "labels": [40, 46, 76, 84, 90], "jumps": [[46, 76, "+30"], [76, 84, "+8"]]}),
    ],
    "prereq": [
        ({"k": "array", "rows": 2, "cols": 9, "showTotal": True}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}),
        ({"k": "array", "rows": 7, "cols": 2, "showTotal": True}, {"k": "array", "rows": 7, "cols": 2, "showTotal": True}),
        ({"k": "equalgroups", "groups": 3, "each": 9, "total": "?", "answer": 27}, {"k": "array", "rows": 3, "cols": 9, "showTotal": True}),
    ],
    "ido": [
        ({"k": "array", "rows": 7, "cols": 6, "showTotal": True}, {"k": "array", "rows": 7, "cols": 6, "showTotal": True}),
        ({"k": "factorpairs", "n": 16}, {"k": "array", "rows": 8, "cols": 6, "showTotal": True}),
        ({"k": "array", "rows": 7, "cols": 12, "split": 10, "showTotal": True}, {"k": "factorpairs", "n": 84}),
    ],
    "wedo": [
        ({"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 24}),
        ({"k": "array", "rows": 13, "cols": 6, "split": 3, "showTotal": True}, {"k": "factorpairs", "n": 78}),
        ({"k": "factorpairs", "n": 18}, {"k": "areamodel", "a": 18, "b": 7, "split": [[10, 8], [7]]}),
        ({"k": "numcards", "from": 2, "to": 6}, {"k": "array", "rows": 6, "cols": 4, "showTotal": True}),
    ],
    "youdo": [
        ({"k": "array", "rows": 7, "cols": 9, "showTotal": True}, {"k": "factorpairs", "n": 63}),
        ({"k": "factorpairs", "n": 12}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}),
        ({"k": "equalgroups", "groups": 5, "each": 9, "total": 45}, {"k": "equalgroups", "groups": 5, "each": 9, "total": 45}),
        ({"k": "array", "rows": 8, "cols": 10, "showTotal": True}, {"k": "factorpairs", "n": 16}),
        ({"k": "equalgroups", "groups": 10, "each": 7, "total": "?", "answer": 70}, {"k": "array", "rows": 10, "cols": 7, "showTotal": True}),
        ({"k": "equalgroups", "groups": 8, "each": 15, "total": 120, "item": "crayons"}, {"k": "factorpairs", "n": 8}),
        ({"k": "array", "rows": 12, "cols": 3, "showTotal": True}, {"k": "factorpairs", "n": 36}),
        ({"k": "numcards", "from": 3, "to": 8}, {"k": "equationbalance", "left": "3 × 6 × 8", "right": "b × 6 × 8", "answer": 3}),
    ],
    "exit": [
        ({"k": "array", "rows": 8, "cols": 6, "showTotal": True}, {"k": "factorpairs", "n": 48}),
        ({"k": "equalgroups", "groups": 4, "each": 6, "total": 24}, {"k": "equalgroups", "groups": 4, "each": 6, "total": 24}),
    ],
})

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('youdo', 0)], 46, 150)
