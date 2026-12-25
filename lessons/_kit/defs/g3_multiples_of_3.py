"""G3 · Multiples of 3 (support block).
Sources: WRM Y4 Autumn Block 4 Step 1 (teaching slides, worksheet Q1 to Q8, answers, true or false) and its Guide D
teaching guide (Curriculum Hub). Pictures are our own: number lines with +3 jumps, number tracks in 3s, equal groups of 3,
a hundred square to 30, a part-whole tree for 19 × 3 = 10 × 3 + 9 × 3, and bar models (QR 3 a week; 3 times as tall).
The digit-sum pattern is only noticed in the guide (not on the sheet). Built by year batch yb30 in the new design."""
import svg
from lessons import BOX, choices, yes_no, lines
from defs._yb04 import finish, N, guide, warm_guide, gd, W, vis, fr, big, split_mult, bars, arr_groups
from defs._g2_mult import jumps, hsq, bar
from defs._g2_w09 import track
from defs._yb30 import tf_rows, mc, calc, all_of

GRN = "#d6ecd0"
YEL = "#fde2a7"

L = dict(
    id="G3_Multiples_of_3", warm_h=30, check_h=48,
    tools=["numberline", "hundred", "equalgroups", "multchart", "barmodel"],
    grade="Grade 3",
    title="Multiples of 3",
    ican="I can count in 3s and find multiples of 3.",
    ccss="3.OA.C.7, 4.OA.B.4",
    wrm="WRM Year 4 · Autumn Block 4 · Step 1",
    student_intro="In this lesson we will count in 3s. We find multiples of 3: they make equal groups of 3 with none left over.",
    warm4=[
        W(calc("62 + 29 ="), "91", "62 + 29 = ___", "Add", "fluency", calc=True),
        W(calc("485 − 142 ="), "343", "485 − 142 = ___", "Subtract", "last week", calc=True),
        W(f'Circle the greater number.{choices(["468", "486"])}', "486", "Which is greater: 468 or 486?", "Place value", "last month"),   # off-grade audit 27 Nov: was 4,068 / 4,608 (4.NBT.A.2)
        W(f'Write the time.{vis(svg.clock(4, 25, r=70))}{fr(f"{BOX} : {BOX}")}', "4:25", "What time does the clock show?", "Time", "last term"),
    ],
    prereq=[
        dict(q=f'Count in 3s. Complete.{fr(f"3, 6, 9, {BOX}, 15")}', a="12", slide="3, 6, 9, ___, 15"),
        dict(q=calc("4 × 3 ="), a="12", slide="4 × 3 = ___", calc=True),
        dict(q=calc("12 ÷ 3 ="), a="4", slide="12 ÷ 3 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("multiple", "a number in the 3 times table: 3, 6, 9 ..."), ("equal groups", "the same number in each group"),
               ("partition", "split a number into parts: 19 = 10 + 9")],
        svg=jumps(3, 8, unit=64),
        rule="Count in 3s from 3. Each jump is 1 more group of 3. A multiple of 3 makes equal groups of 3 with none left over.",
        stem="___ groups of 3 is ___. ___ × 3 = ___.",
    ),
    ido=[
        dict(prompt="Count the groups of 3. Count in 3s.", svg=arr_groups(4, 1, 3, r=13, gap=32),
             work=fr(f"4 groups of 3 = {BOX}") + fr(f"4 × 3 = {BOX}"), a="12. 4 × 3 = 12.",
             notes="SAY: “Each group has 3. Count in 3s: 3, 6, 9, 12.” “4 groups of 3 is 12. 4 × 3 = 12.” ASK: “Any left over?” No: 12 is a multiple of 3."),
        dict(prompt="Find 19 × 3. Break apart 19 into 10 and 9.", svg=split_mult(19, 3, show=True),
             work=fr(f"19 × 3 = 30 + 27 = {BOX}"), a="57",
             notes="SAY: “Counting 19 jumps of 3 is slow. Break apart 19 into 10 and 9.” 10 × 3 = 30. 9 × 3 = 27. 30 + 27 = 57."),
    ],
    wedo=[
        dict(prompt="Count in 3s. Complete the number line.", svg=jumps(3, 8, blanks=(5, 7, 8), unit=64), a="15, 21, 24",
             notes="ASK: “What is each jump?” +3. Count together from 0: 3, 6, 9, 12, 15 ... Partners check each box with 1 more jump of 3."),
        dict(prompt="Color the multiples of 3.", svg=hsq(upto=30, cell=40, write=True), a="3, 6, 9, 12, 15, 18, 21, 24, 27, 30",
             notes="Count in 3s and color each one. ASK: “What pattern do you see?” The colored squares make diagonal lines."),
        dict(prompt="Eman rolls a number. She multiplies it by 3. She gets 33. Find her number.",
             work=fr(f"{BOX} × 3 = 33") + fr(f"33 ÷ 3 = {BOX}"), a="11. 33 ÷ 3 = 11, so 11 × 3 = 33.",
             notes="SAY: “The number is missing. Divide is the inverse of multiply.” 33 ÷ 3 = 11. CHECK: 11 × 3 = 33. ✓"),
        dict(prompt="Hamad gets QR 3 each week. Find the total for 5 weeks.", svg=bar("QR 3", 5, whole=None, w=430, h=52),
             work=fr(f"5 × QR 3 = QR {BOX}"), a="5 × 3 = 15. QR 15.",
             notes="ASK: “How many equal parts?” 5. “What is in each part?” QR 3. Count in 3s: 3, 6, 9, 12, 15. QR 15."),
    ],
    youdo=[
        dict(stars=1, prompt="", work=calc("7 × 3 ="), calc=True, a="21"),
        dict(stars=1, prompt="Count in 3s. Complete.", svg=track(["21", "24", "", "30", "", "36"], w=76, h=56, fs=26), a="27 and 33"),
        dict(stars=1, prompt="Circle all the multiples of 3.", work=all_of(["9", "14", "15", "20", "18"]), a="9, 15 and 18"),
        dict(stars=2, prompt="Find 5 × 3 + 1 × 3. Circle the answer.", work=mc(["15", "16", "18", "21"]), a="c) 18 (6 groups of 3)"),
        dict(stars=2, prompt="Find 15 × 3. Break apart 15 into 10 and 5.", svg=split_mult(15, 3),
             work=fr(f"15 × 3 = {BOX}"), a="10 × 3 = 30, 5 × 3 = 15. 30 + 15 = 45."),
        dict(stars=2, prompt="Circle True or False for each one.", work=tf_rows("8 × 3 = 24", "10 × 3 + 2 × 3 = 36", "21 × 3 = 60"),
             a="True. True (12 × 3 = 36). False (21 × 3 = 63)."),
        dict(stars=3, prompt="Bilal says: “16 is a multiple of 3. It ends in 6.” Is Bilal right? Explain why.",
             work=yes_no() + lines(1),
             a="No. Count in 3s: 15, 18. 16 is not there. 16 = 5 groups of 3 and 1 left over."),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="Omar builds a tower 7 cm tall. Mariam's tower is 3 times as tall. How much taller is Mariam's tower?",
             svg=bars([("Omar", [(7, "7 cm", GRN)]), ("Mariam", [(7, "7 cm", YEL), (7, "7 cm", YEL), (7, "7 cm", YEL)])], 14, h=50),
             a="Mariam: 7 × 3 = 21 cm. 21 − 7 = 14. Mariam's tower is 14 cm taller."),
    ],
    exit=[
        dict(wide=True, calc=False, prompt="Complete.", work=fr(f"4 × 3 + 1 × 3 = {BOX}"), a="15"),
        dict(wide=True, prompt="Is 27 a multiple of 3? Explain why.", work=yes_no() + fr(f"27 = {BOX} × 3"), a="Yes. 9 × 3 = 27, none left over."),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 4 · Step 1 · Multiples of 3"
L["guide_url"] = "https://drive.google.com/file/d/1XoyHvyT7uHuxLR4fzD-AWPmG1tNFm9_D/view"
L["guide"] = guide(
    one="A multiple of 3 is a number we land on when we count in 3s: it makes equal groups of 3 with none left over: “___ groups of 3 is ___. ___ × 3 = ___.”",
    dnm="the last digit does not show a multiple of 3 (13 and 16 are not; 9 and 27 are). Count in 3s or make groups of 3 to check.",
    model="Number line with +3 jumps and equal groups of 3, then break apart: 19 × 3 = 10 × 3 + 9 × 3.",
    avoid="Proving the digit-sum rule (only notice it: 12 → 1 + 2 = 3). “Lots of”: say “groups of”.",
    strands=["add (fluency)", "subtract 3-digit numbers", "compare numbers to 1,000", "time"],
    checks=["Count in 3s: 3, 6, 9, 12, 15.", "4 × 3 = 12.", "12 ÷ 3 = 4."],
    gate="if counting in 3s is not secure, stay here: count 0 to 36 in 3s on a number track, then build cube towers of 3 (instructional assistant pre-teach).",
    vocab=[("multiple", "a number in the 3 times table: 3, 6, 9 ..."), ("equal groups", "the same number in each group"),
           ("partition", "split a number into parts: 19 = 10 + 9")],
    words=["“Count in 3s. Each jump is 1 more group of 3.”", "“How many groups of 3? Say it as ___ × 3.”",
           "“Is there anything left over? No: it is a multiple of 3.”", "“Break apart: 19 × 3 = 10 × 3 + 9 × 3.”"],
    routine="Read it, build it (groups of 3), count in 3s, say the stem, write the × fact.",
    route=["Count in 3s on the number line: 3, 6, 9 ... 36.", "Each jump is a group of 3: 4 groups of 3 = 12, 4 × 3 = 12.",
           "Use ÷ 3 to find a missing number: 33 ÷ 3 = 11.", "Break apart to find 3 × a 2-digit number: 19 × 3 = 30 + 27 = 57.",
           "Then notice (do not prove): the digits of 12, 27, 66 add to 3, 9, 12."],
    ido_watch=["<b>Counts dots one by one:</b> “Count the groups. Each group is 3.”",
               "<b>Adds 3 nineteen times for 19 × 3:</b> “Break apart: 10 × 3, then 9 × 3, then add.”"],
    talk="Partner A counts in 3s and points to each jump; partner B says the stem “___ groups of 3 is ___.” Swap.",
    wedo_watch=["<b>Reads the track in 1s (writes 13, 14):</b> “Each box is +3. Say the jumps: 12, 15, 18.”",
                "<b>One early slip:</b> “Go back to a number you know: 12, 15, 18 ...”"],
    stuck="Give counters. Build groups of 3. Ask “Any left over?” Then say the × fact.",
    indep="Check every student's first ★ problem within 2 minutes. Keep a number line in 3s and counters on the tables.",
    skip="Protect: count in 3s, groups of 3, the × 3 fact. Leave the ★★★ explain and tower problems until counting in 3s is secure.",
    exits=["4 × 3 + 1 × 3 = 15. Shows: groups of 3 to a × 3 fact.",
           "27 is a multiple of 3 because 9 × 3 = 27. Shows: explains with groups of 3."],
    show="Show the track 27, 30, 33 ... 54. “Is this going up in 3s? How do you know?” (Yes: +3 each time.)",
    stems="“___ groups of 3 is ___.” “___ × 3 = ___.” “It is a multiple of 3 because there is none left over.”",
    support="Counters, cube towers of 3, a number line in 3s, a hundred square to 30.")
L["warm_guide"] = warm_guide(["add (fluency)", "subtract 3-digit numbers", "compare numbers to 1,000", "time"],
                             "Grid paper for boxes 1 and 2; a place value chart for box 3; a teaching clock for box 4.")
L["learn_guide"] = gd(intro="In this lesson we will count in 3s and find multiples of 3.",
                      point="Each jump of 3 is 1 more group of 3. The numbers we land on are the multiples of 3: equal groups of 3, none left over.",
                      ell="Pre-teach 3 words: multiple, equal groups, break apart. Gesture: jump a hand along the line for each jump of 3.",
                      student="“___ groups of 3 is ___. ___ × 3 = ___.” Rehearse: choral, partner, alone.",
                      tier2="Build cube towers of 3. Line them up and count in 3s: 3, 6, 9, 12.")

NL = lambda a, b, **k: dict({"k": "numberline", "from": a, "to": b, "step": 3, "labels": "all"}, **k)
HS = lambda: {"k": "hundred", "multiples": 3, "window": [1, 30]}
EG = lambda g, t=None: {"k": "equalgroups", "groups": g, "each": 3, **({"total": t} if t else {})}
MC = lambda r: {"k": "multchart", "col": 3, "row": r}
BM = lambda **k: dict({"k": "barmodel"}, **k)

_NOTES = {
    "prereq": [
        N("In this problem we count in 3s.", "Counting in 3s adds 1 more group of 3 each time: 9 + 3 = 12.",
          ["Read 3, 6, 9.", "Add 1 more group of 3.", "Write 12."], "Choral count in 3s with claps.", "Count on a number line in 3s.",
          "Writing 10 (counting in 1s). Response: “Each box is +3. 9 and 3 more?”", tools=[NL(0, 15)]),
        N("In this problem we find 4 × 3.", "4 × 3 is 4 groups of 3: 3, 6, 9, 12.",
          ["Make 4 groups of 3.", "Count in 3s: 3, 6, 9, 12.", "Write 12."], "Frame: “4 groups of 3 is ___.”", "Use 4 cube towers of 3.",
          "Writing 7 (4 + 3). Response: “× means groups of. 4 groups of 3.”", tools=[EG(4), MC(4)]),
        N("In this problem we find 12 ÷ 3.", "÷ 3 asks: how many groups of 3 make 12? Division is the inverse of × 3.",
          ["Count in 3s to 12.", "Count the jumps: 4.", "Write 4."], "Frame: “There are ___ groups of 3 in 12.”", "Group 12 counters in 3s.",
          "Writing 9 (12 − 3). Response: “How many groups of 3?”", tools=[EG(4, 12), NL(0, 12)],
          stuck="Gate: if counting in 3s is not secure, run the instructional assistant pre-teach first."),
    ],
    "ido": [
        N("In this problem we count 4 groups of 3.", "Each group is 3, so we count in 3s, not in 1s: 4 groups of 3 is 12.",
          ["Point to each group.", "Count in 3s: 3, 6, 9, 12.", "Say “4 groups of 3 is 12.”", "Write 4 × 3 = 12."],
          "Gesture: tap each group once. Frame: “___ groups of 3 is ___.”", "Build it with counters, then cover each group.",
          "Counting every dot: 1, 2, 3 ... Response: “Count the groups. Each group is 3.”", tools=[EG(4, 12), NL(0, 12)],
          say="“Any left over? No, so 12 is a multiple of 3.”", student="“4 groups of 3 is 12. 4 × 3 = 12.”"),
        N("In this problem we find 19 × 3 by breaking apart.", "19 groups of 3 = 10 groups of 3 and 9 groups of 3: 30 + 27 = 57. Known facts make it quick.",
          ["Break apart 19 into 10 and 9.", "10 × 3 = 30.", "9 × 3 = 27.", "Add: 30 + 27 = 57."],
          "Frame: “19 × 3 = 10 × 3 + 9 × 3.” Point to each part as you say it.", "Show 19 rows of 3 counters; cover 10 rows, then 9 rows.",
          "Adding 3 nineteen times and slipping. Response: “Break apart: 10 × 3, then 9 × 3.”",
          tools=[{"k": "array", "rows": 19, "cols": 3, "split": 10}, BM(mode="partwhole", whole=57, parts=[30, 27])],
          student="“19 × 3 = 30 + 27 = 57.”"),
    ],
    "wedo": [
        N("In this problem we complete a number line in 3s.", "Each jump is +3, so the next box is 1 more group of 3.",
          ["Count in 3s from 0.", "Write 15 in the first box.", "Write 21, then 24."], "Choral count with a jump gesture.", "Use the number line tool.",
          "Writing 13 or 14 (counting in 1s). Response: “Each jump is 3. 12 and 3 more?”", tools=[NL(0, 24)]),
        N("In this problem we color the multiples of 3 to 30.", "Counting in 3s lands on every third number: the colored squares make a pattern.",
          ["Start at 3. Color it.", "Count on 3. Color 6.", "Keep going to 30.", "Look at the pattern."],
          "Frame: “___ is a multiple of 3.”", "Use a finger to jump 3 squares each time.",
          "Coloring numbers that end in 3, 6 or 9 (13, 16). Response: “Jump 3 squares from 12. Where do you land?”", tools=[HS()]),
        N("In this problem we find Eman's number.", "The number is missing. Divide is the inverse of × 3: 33 ÷ 3 = 11.",
          ["The number × 3 = 33.", "Use the inverse: 33 ÷ 3.", "33 ÷ 3 = 11.", "Check: 11 × 3 = 33."],
          "Frame: “___ × 3 = 33. 33 ÷ 3 = ___.”", "Share 33 counters into groups of 3; count the groups.",
          "Writing 30 (33 − 3) or 99. Response: “How many groups of 3 make 33?”", tools=[EG(11, 33), MC(11)]),
        N("In this problem we find Hamad's total for 5 weeks.", "5 equal parts of QR 3: 5 groups of 3 is 15, so QR 15.",
          ["Count the parts: 5.", "Each part is QR 3.", "5 × 3 = 15.", "Write QR 15."],
          "Pre-teach “each week”. Frame: “5 groups of QR 3 is QR ___.”", "Count in 3s along the bar.",
          "Writing QR 8 (5 + 3). Response: “5 equal parts. Count in 3s.”",
          tools=[BM(mode="equal", groups=5, each=3, total="?", unit="QR", answer=15), {"k": "coins", "bills": [1, 1, 1], "price": "QR 3"}]),
    ],
    "youdo": [
        N("In this problem we find 7 × 3.", "7 groups of 3: count in 3s 7 times.", ["Count in 3s: 3, 6, 9, 12, 15, 18, 21.", "Write 21."],
          "Frame: “7 groups of 3 is ___.”", "Use a number line in 3s.", "Writing 10 (7 + 3). Response: “7 groups of 3.”",
          tell="“Count in 3s. Use your fingers for the groups.”", tools=[NL(0, 21), MC(7)]),
        N("In this problem we count in 3s on a track.", "Each box is 3 more: 24 + 3 = 27, 30 + 3 = 33.",
          ["Read 21, 24.", "Add 3: 27.", "Read 30. Add 3: 33."], "Frame: “3 more than ___ is ___.”", "Jump on a number line.",
          "Writing 25 and 31. Response: “Each box is +3.”", tell="“Check: is each box 3 more?”", tools=[NL(21, 36)]),
        N("In this problem we circle all the multiples of 3.", "A multiple of 3 makes equal groups of 3 with none left over.",
          ["Count in 3s to 30.", "Circle each number you say.", "Check: 9, 15, 18."],
          "Teach “circle all”: more than 1 answer.", "Hundred square with the multiples of 3 colored.",
          "Circling only 1 number, or 14 and 20. Response: “Count in 3s. Do you say 14?”",
          tell="“There can be more than 1 answer.”", tools=[HS()]),
        N("In this problem we choose the answer to 5 × 3 + 1 × 3.", "5 groups of 3 and 1 more group of 3 make 6 groups of 3: 18.",
          ["5 × 3 = 15.", "1 × 3 = 3.", "15 + 3 = 18.", "Circle c."], "Read the 4 choices aloud.", "Build 5 towers of 3, then 1 more.",
          "Circling 16 (15 + 1). Response: “1 × 3 is 1 group of 3. How many is that?”", tell="“1 × 3 is 3, not 1.”",
          tools=[EG(6, 18), NL(0, 18)]),
        N("In this problem we find 15 × 3 by breaking apart.", "15 = 10 + 5, so 15 × 3 = 10 × 3 + 5 × 3 = 30 + 15 = 45.",
          ["Break apart 15: 10 and 5.", "10 × 3 = 30.", "5 × 3 = 15.", "30 + 15 = 45."],
          "Frame: “15 × 3 = 10 × 3 + 5 × 3.”", "Array of 15 rows of 3, split after 10 rows.",
          "Writing 18 (15 + 3) or 35. Response: “Find each part, then add.”", tell="“Fill both boxes, then add.”",
          tools=[{"k": "array", "rows": 15, "cols": 3, "split": 10}, BM(mode="partwhole", whole=45, parts=[30, 15])]),
        N("In this problem we check if each equation is true.", "Check each one with groups of 3: 10 × 3 + 2 × 3 is 12 groups of 3 = 36; 21 × 3 = 63, not 60.",
          ["Read one equation.", "Find the answer yourself.", "Same: True. Not the same: False."],
          "Teach True = right, False = not right. Frame: “It is false because ___.”", "One line at a time; cover the others.",
          "Calling 21 × 3 = 60 true. Response: “20 × 3 = 60. Then 1 more group of 3.”", tell="“Work out each one. Do not guess.”",
          tools=[MC(8), {"k": "array", "rows": 21, "cols": 3, "split": 20}]),
        N("In this problem we check Bilal and explain why.", "The last digit does not show a multiple of 3. Count in 3s: 15, 18. 16 is 5 groups of 3 and 1 left over.",
          ["Count in 3s: 12, 15, 18.", "Is 16 there? No.", "Write No.", "Explain: 16 is not in the count."],
          "Frame: “Bilal is not right because ___.”", "Group 16 counters in 3s. Look at the 1 left over.",
          "Agreeing with Bilal. Response: “Does 6 make 16 a multiple? Count in 3s.”", tell="“Check by counting in 3s.”",
          tools=[EG(5, 16), NL(0, 18)], reveals="Does not judge by the last digit."),
        N("In this problem we compare two towers.", "Two steps: 3 times as tall is 7 × 3 = 21 cm. Then 21 − 7 = 14 cm taller.",
          ["Mariam: 3 parts of 7 cm.", "7 × 3 = 21 cm.", "Find the difference: 21 − 7.", "Write 14 cm taller."],
          "Pre-teach “3 times as tall” with cube towers. Frame: “___ is ___ cm taller.”", "Build 7 cubes and 3 towers of 7 cubes.",
          "Stopping at 21. Response: “How much TALLER? Compare the bars.”", tell="“There are 2 steps. Use the grid.”",
          tools=[BM(mode="compare", bars=[{"label": "Omar", "value": 7}, {"label": "Mariam", "value": 21}], diff="?", unit="cm", answer=14)],
          reveals="Uses × 3 in a 2-step problem."),
    ],
    "exit": [
        N("In this problem we find 4 × 3 + 1 × 3.", "4 groups of 3 and 1 more group of 3 is 5 groups of 3: 15.",
          ["4 × 3 = 12.", "1 × 3 = 3.", "12 + 3 = 15."], "Read it aloud once.", "Allow a number line.",
          "Writing 13. Response: note it; reteach 1 × 3 = 3.", tools=[NL(0, 18)], reveals="Groups of 3 to a × 3 fact."),
        N("In this problem we explain if 27 is a multiple of 3.", "27 = 9 × 3: 9 groups of 3, none left over.",
          ["Count in 3s to 27.", "Count the groups: 9.", "Write Yes and 9."], "Point to the box.", "No adult prompting.",
          "Saying No because 27 ends in 7. Response: note it; reteach with counters.", tools=[EG(9, 27)], reveals="Explains with groups of 3."),
    ],
}

# Visual / concrete support card for every problem (26 Nov), in the order of the lists above.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
EX = "Exit ticket: support only after the student tries alone."
TOW = "Build cube towers of 3 and line them up."
_SUP = {
    "prereq": [
        S(["Make cube towers of 3.", "Add 1 tower at a time. Count: 3, 6, 9, 12."], ["Draw a number line.", "Jump 3 each time."], "“Each jump is 1 more group of 3.”", TOW, [NL(0, 15)]),
        S(["Make 4 towers of 3 cubes.", "Count in 3s: 3, 6, 9, 12."], ["Draw 4 circles with 3 dots each."], "“4 × 3 is 4 groups of 3.”", TOW, [EG(4, 12)]),
        S(["Take 12 counters.", "Make groups of 3.", "Count the groups: 4."], ["Draw 12 dots.", "Ring groups of 3.", "Count the rings."], "“How many groups of 3 make 12?”", "Count in 3s on fingers to 12.", [EG(4, 12), NL(0, 12)]),
    ],
    "ido": [
        S(["Make 4 groups of 3 counters.", "Tap each group: 3, 6, 9, 12."], ["Draw 4 circles with 3 dots.", "Write 3, 6, 9, 12 under the circles."], "“Count the groups in 3s, not the dots in 1s.”", TOW, [EG(4, 12)]),
        S(["Make 10 towers of 3: 30.", "Make 9 towers of 3: 27.", "Put them together: 57."], ["Draw an array, 19 rows of 3.", "Draw a line after 10 rows.", "Find each part, then add."],
          "“19 is 10 and 9. 10 × 3 and 9 × 3.”", "Do 10 × 3 first. Then 9 × 3 = 30 − 3.", [{"k": "array", "rows": 19, "cols": 3, "split": 10}]),
    ],
    "wedo": [
        S(["Make cube towers of 3.", "Add 1 tower for each jump.", "Count: 15, 18, 21, 24."], ["Draw the jumps of 3.", "Write the number under each jump."], "“+ 3 each jump.”", TOW, [NL(0, 24)]),
        S(["Put a counter on 3 on a hundred square.", "Jump 3 squares. Put a counter on 6.", "Keep going to 30."], ["Color every third square."], "“Count in 3s. Color the numbers you say.”",
          "Say the 3s aloud as you jump.", [HS()]),
        S(["Take 33 counters.", "Make groups of 3.", "Count the groups: 11."], ["Draw a bar of 33.", "Split it into parts of 3.", "Count the parts."], "“÷ undoes ×. 33 ÷ 3 = 11.”",
          "Try 30 ÷ 3 = 10 first, then 1 more group.", [EG(11, 33), BM(mode="group", total=33, each=3, groups="?", answer=11)]),
        S(["Put out QR 3 for each week, 5 times.", "Count the notes in 3s: 3, 6, 9, 12, 15."], ["Draw 5 boxes. Write QR 3 in each.", "Count in 3s."], "“5 weeks of QR 3 is 5 × 3.”",
          "Use real play notes.", [BM(mode="equal", groups=5, each=3, total="?", unit="QR", answer=15)]),
    ],
    "youdo": [
        S(["Make 7 towers of 3 cubes.", "Count in 3s: 21."], ["Draw 7 circles with 3 dots."], "“7 groups of 3.”", TOW, [EG(7, 21), NL(0, 21)]),
        S(["Make towers of 3 from 21.", "Add 1 tower at a time: 24, 27, 30, 33, 36."], ["Draw jumps of 3 from 21.", "Write each number."], "“Each box is 3 more.”", "Count on 3 fingers from 24.", [NL(21, 36)]),
        S(["Take each number of counters.", "Make groups of 3.", "None left over: circle it."], ["Color the 3s on a hundred square.", "Circle the colored numbers."], "“A multiple of 3 has no counters left over.”",
          "Try 14: 4 groups and 2 left over.", [HS()]),
        S(["Make 5 towers of 3 cubes.", "Add 1 more tower.", "Count: 18."], ["Draw 5 circles of 3 dots, then 1 more."], "“5 groups and 1 more group is 6 groups of 3.”", TOW, [EG(6, 18)]),
        S(["Make 10 towers of 3: 30.", "Make 5 towers of 3: 15.", "Put them together: 45."], ["Draw an array, 15 rows of 3.", "Draw a line after 10 rows."], "“15 is 10 and 5.”",
          "Do 10 × 3 first.", [{"k": "array", "rows": 15, "cols": 3, "split": 10}]),
        S(["Make 8 towers of 3: 24.", "Make 12 towers of 3: 36.", "Make 21 towers of 3: 63, not 60."], ["Draw 20 rows of 3, then 1 more row."], "“Work out each one. Same answer: True.”",
          "Do 1 line at a time.", [MC(8), {"k": "array", "rows": 21, "cols": 3, "split": 20}]),
        S(["Take 16 counters.", "Make groups of 3.", "1 is left over: not a multiple."], ["Draw a number line in 3s.", "Mark 16: it is between 15 and 18."], "“The last digit does not tell us. Count in 3s.”",
          "Ask: “Is 6 a multiple of 3? Is 16?”", [EG(5, 16), NL(0, 18)]),
        S(["Build a tower of 7 cubes.", "Build 3 towers of 7 and stack them: 21.", "Stand them side by side: 14 more."], ["Draw the 2 bars.", "Mark the extra part: 14."],
          "“3 times as tall is 3 × 7. Then find how much taller.”", "Do step 1, then check the bar, then step 2.",
          [BM(mode="compare", bars=[{"label": "Omar", "value": 7}, {"label": "Mariam", "value": 21}], diff="?", unit="cm", answer=14)]),
    ],
    "exit": [
        S(["Make 4 towers of 3, then 1 more.", "Count: 15."], ["Draw 5 circles of 3 dots."], "“4 groups and 1 more group of 3.”", EX, [EG(5, 15)]),
        S(["Take 27 counters.", "Make groups of 3: 9 groups, none left over."], ["Jump in 3s on a number line to 27."], "“None left over means a multiple of 3.”", EX, [EG(9, 27)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
_NOTES["prereq"][0]["support"]["tools"] = [NL(0, 15)]
finish(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we add.", steps=["Add the tens: 60 + 20 = 80.", "Add the ones: 2 + 9 = 11.", "80 + 11 = 91."], point="Add tens and ones; 11 ones is 1 ten and 1 one.",
       ell="Frame: “62 + 29 = ___.”", tier2="Give base 10 blocks.", watch="Writing 81 (forgets the ten). Response: “2 + 9 = 11: 1 more ten.”",
       tools=[{"k": "column", "op": "+", "a": 62, "b": 29}, {"k": "numberline", "from": 60, "to": 95, "step": 5, "jumps": [[62, 82, "+20"], [82, 91, "+9"]]}],
       support=S(["Make 62 and 29 with base 10.", "Put the ones together: 11. Exchange 10 ones for 1 ten.", "Count: 91."], ["Draw a number line.", "Jump 20 from 62, then 9."],
                 "“10 ones make 1 ten.”", "Try 62 + 30 − 1.", [{"k": "column", "op": "+", "a": 62, "b": 29}])),
    gd(intro="In this box we subtract.", steps=["Write 485 − 142 in columns.", "5 − 2 = 3, 8 − 4 = 4, 4 − 1 = 3.", "Write 343."], point="No exchange: each top digit is bigger.",
       ell="Frame: “485 − 142 = ___.”", tier2="Give base 10 blocks.", watch="Adding (627). Response: “Read the sign: −.”",
       tools=[{"k": "column", "op": "-", "a": 485, "b": 142}],
       support=S(["Make 485 with base 10.", "Take away 1 hundred, 4 tens, 2 ones.", "Count: 343."], ["Draw a number line.", "Jump back 100, 40, then 2."], "“Take away each place: hundreds, tens, ones.”",
                 "Try 485 − 100 first.", [{"k": "column", "op": "-", "a": 485, "b": 142}])),
    gd(intro="In this box we compare 2 numbers.", steps=["Hundreds: 4 and 4, the same.", "Tens: 6 and 8.", "8 tens is more: 486."], point="Compare from the greatest place: the first digit that is different decides.",
       ell="Frame: “486 is greater than 468.”", tier2="Give a place value chart.", watch="Circling 468 (sees the 8 at the end). Response: “Look at the tens first.”",
       tools=[{"k": "compare", "a": 468, "b": 486}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 486}],
       support=S(["Build both numbers with place value counters.", "Compare the tens: 6 and 8."], ["Write both numbers in a place value chart.", "Circle the first digits that are different."],
                 "“Same hundreds. More tens is greater.”", "Cover the ones with a card.", [{"k": "compare", "a": 468, "b": 486}])),
    gd(intro="In this box we read the time.", steps=["The short hand is just past 4.", "The long hand is on 5: 25 minutes.", "Write 4 : 25."], point="The hour hand shows the hour; count the minute hand in 5s.",
       ell="Frame: “It is ___ : ___.”", tier2="Give a clock to move the hands.", watch="Writing 5:20 (reads the hands the wrong way). Response: “The short hand is the hour.”",
       tools=[{"k": "clock", "time": "4:25"}],
       support=S(["Set a clock to 4:25.", "Count the minutes in 5s: 5 ... 25."], ["Draw a clock.", "Write 5, 10, 15 ... by each number."], "“Short hand: hour. Long hand: minutes.”",
                 "Color the hour hand red.", [{"k": "clock", "time": "4:25"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "base10", "a": 62, "b": 29, "op": "+", "cols": ["T", "O"]}, {"k": "column", "op": "+", "a": 62, "b": 29}, {"k": "numberline", "from": 60, "to": 95, "step": 5, "jumps": [[62, 82, "+20"], [82, 91, "+9"]]}],
        [{"k": "base10", "a": 485, "b": 142, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": 485, "b": 142}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 485}],
        [{"k": "compare", "a": 468, "b": 486}, {"k": "numberline", "from": 460, "to": 490, "step": 10, "labels": "ends", "marks": [468, 486]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 468}],
        [{"k": "clock", "time": "4:25"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 25, "show": "?", "answer": 25}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [5]}],
    ],
    "prereq": [
        [{"k": "countingstick", "step": 3}, {"k": "numberline", "from": 0, "to": 15, "step": 3, "labels": "all"}, {"k": "hundred", "end": 100, "multiples": 3}],
        [{"k": "equalgroups", "groups": 4, "each": 3}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3}],
        [{"k": "barmodel", "mode": "group", "total": 12, "groups": 4, "each": 3}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [4, 3]}],
    ],
    "ido": [
        [{"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3}],
        [{"k": "array", "rows": 19, "cols": 3, "split": 10}, {"k": "countingstick", "step": 3}, {"k": "equalgroups", "groups": 19, "each": 3, "total": "?", "answer": 57}],
    ],
    "wedo": [
        [{"k": "countingstick", "step": 3}, {"k": "numberline", "from": 0, "to": 24, "step": 3, "labels": "all"}, {"k": "hundred", "end": 100, "multiples": 3}],
        [{"k": "countingstick", "step": 3}, {"k": "hundred", "multiples": 3, "window": [1, 30]}],
        [{"k": "barmodel", "mode": "group", "total": 33, "each": 3, "groups": "?", "answer": 11}, {"k": "barbuilder", "story": "Eman rolls a number. She multiplies it by 3. She gets 33. Find her number.", "target": {"mode": "group", "total": 33, "each": 3, "groups": "?", "answer": 11}}, {"k": "array", "rows": 11, "cols": 3, "showTotal": True}],
        [{"k": "barmodel", "mode": "equal", "groups": 5, "each": 3, "total": "?", "unit": "QR", "answer": 15}, {"k": "barbuilder", "story": "Hamad gets QR 3 each week. Find the total for 5 weeks.", "target": {"mode": "equal", "groups": 5, "each": 3, "total": "?", "unit": "QR", "answer": 15}}, {"k": "array", "rows": 5, "cols": 3, "showTotal": True}],
    ],
    "youdo": [
        [{"k": "countingstick", "step": 3}, {"k": "numberline", "from": 0, "to": 21, "step": 3, "labels": "all"}, {"k": "hundred", "end": 100, "multiples": 3}],
        [{"k": "numberline", "from": 21, "to": 36, "step": 3, "labels": "all"}, {"k": "hundred", "end": 100, "multiples": 3}, {"k": "countingstick", "step": 3}],
        [{"k": "countingstick", "step": 3}, {"k": "hundred", "multiples": 3, "window": [1, 30]}],
        [{"k": "equalgroups", "groups": 6, "each": 3, "total": 18}, {"k": "array", "rows": 6, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3}],
        [{"k": "array", "rows": 15, "cols": 3, "split": 10}, {"k": "countingstick", "step": 3}, {"k": "equalgroups", "groups": 15, "each": 3, "total": "?", "answer": 45}],
        [{"k": "array", "rows": 21, "cols": 3, "split": 20}, {"k": "countingstick", "step": 3}, {"k": "multchart", "col": 3, "row": 8}],
        [{"k": "equalgroups", "groups": 5, "each": 3, "total": 16}, {"k": "array", "rows": 5, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Omar", "value": 7}, {"label": "Mariam", "value": 21}], "diff": "?", "unit": "cm", "answer": 14}, {"k": "barbuilder", "story": "Omar builds a tower 7 cm tall. Mariam's tower is 3 times as tall. How much taller is Mariam's tower?", "target": {"mode": "compare", "bars": [{"label": "Omar", "value": 7}, {"label": "Mariam", "value": 21}], "diff": "?", "unit": "cm", "answer": 14}}, {"k": "column", "op": "-", "a": 21, "b": 7, "mode": "steps"}],
    ],
    "exit": [
        [{"k": "countingstick", "step": 3}, {"k": "numberline", "from": 0, "to": 18, "step": 3, "labels": "all"}, {"k": "hundred", "end": 100, "multiples": 3}],
        [{"k": "equalgroups", "groups": 9, "each": 3, "total": 27}, {"k": "array", "rows": 9, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "column", "op": "+", "a": 62, "b": 29}, {"k": "numberline", "from": 60, "to": 95, "step": 5, "jumps": [[62, 82, "+20"], [82, 91, "+9"]]}),
        ({"k": "column", "op": "-", "a": 485, "b": 142}, {"k": "base10", "a": 485, "b": 142, "op": "-", "cols": ["H", "T", "O"]}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 486}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 486}),
        ({"k": "clock", "time": "4:25"}, {"k": "clock", "time": "4:25"}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 15, "step": 3, "labels": "all"}, {"k": "numberline", "from": 0, "to": 15, "step": 3, "labels": "all"}),
        ({"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "equalgroups", "groups": 4, "each": 3}),
        ({"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12}),
    ],
    "ido": [
        ({"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12}),
        ({"k": "array", "rows": 19, "cols": 3, "split": 10}, {"k": "array", "rows": 19, "cols": 3, "split": 10}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 0, "to": 24, "step": 3, "labels": "all"}, {"k": "countingstick", "step": 3}),
        ({"k": "hundred", "multiples": 3, "window": [1, 30]}, {"k": "countingstick", "step": 3}),
        ({"k": "equalgroups", "groups": 11, "each": 3, "total": 33}, {"k": "barmodel", "mode": "group", "total": 33, "each": 3, "groups": "?", "answer": 11}),
        ({"k": "coins", "bills": [1, 1, 1], "price": "QR 3"}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 3, "total": "?", "unit": "QR", "answer": 15}),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 7, "each": 3, "total": 21}, {"k": "equalgroups", "groups": 7, "each": 3, "total": 21}),
        ({"k": "numberline", "from": 21, "to": 36, "step": 3, "labels": "all"}, {"k": "hundred", "end": 100, "multiples": 3}),
        ({"k": "hundred", "multiples": 3, "window": [1, 30]}, {"k": "countingstick", "step": 3}),
        ({"k": "equalgroups", "groups": 6, "each": 3, "total": 18}, {"k": "equalgroups", "groups": 6, "each": 3, "total": 18}),
        ({"k": "array", "rows": 15, "cols": 3, "split": 10}, {"k": "array", "rows": 15, "cols": 3, "split": 10}),
        ({"k": "multchart", "col": 3, "row": 8}, {"k": "array", "rows": 21, "cols": 3, "split": 20}),
        ({"k": "equalgroups", "groups": 5, "each": 3, "total": 16}, {"k": "numberline", "from": 0, "to": 18, "step": 3, "labels": "all"}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Omar", "value": 7}, {"label": "Mariam", "value": 21}], "diff": "?", "unit": "cm", "answer": 14}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Omar", "value": 7}, {"label": "Mariam", "value": 21}], "diff": "?", "unit": "cm", "answer": 14}),
    ],
    "exit": [
        ({"k": "equalgroups", "groups": 5, "each": 3, "total": 15}, {"k": "equalgroups", "groups": 5, "each": 3, "total": 15}),
        ({"k": "equalgroups", "groups": 9, "each": 3, "total": 27}, {"k": "array", "rows": 9, "cols": 3, "showTotal": True}),
    ],
})

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)

# ---------- L3 word problems (Tim, 11 Dec): Read, Circle, Draw, Write, Solve; a Times as many bar for step 1 ----------
import defs._wordprob as WP  # noqa: E402
WP.rcdws(L, {}, {("youdo", 7): dict(steps=WP.two("g3", "7 cm and 3 times", "Times as many", "7 × 3 = 21", "Compare", "21 − 7 = 14", "Point to the gap."))})
WP.put_pic(L["youdo"][7], WP.bar_svg("Times as many", 3, 7, "?", ("Omar", "Mariam")))
