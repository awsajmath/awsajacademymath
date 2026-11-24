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
        W(calc("4,385 − 1,142 ="), "3,243", "4,385 − 1,142 = ___", "Subtract", "last week", calc=True),
        W(f'Circle the greater number.{choices(["4,068", "4,608"])}', "4,608", "Which is greater: 4,068 or 4,608?", "Place value", "last month"),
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
        dict(prompt="Find 19 × 3. Partition 19 into 10 and 9.", svg=split_mult(19, 3, show=True),
             work=fr(f"19 × 3 = 30 + 27 = {BOX}"), a="57",
             notes="SAY: “Counting 19 jumps of 3 is slow. Partition 19 into 10 and 9.” 10 × 3 = 30. 9 × 3 = 27. 30 + 27 = 57."),
    ],
    wedo=[
        dict(prompt="Count in 3s. Complete the number line.", svg=jumps(3, 8, blanks=(5, 7, 8), unit=64), a="15, 21, 24",
             notes="ASK: “What is each jump?” +3. Count together from 0: 3, 6, 9, 12, 15 ... Partners check each box with 1 more jump of 3."),
        dict(prompt="Color the multiples of 3.", svg=hsq(upto=30, cell=40, write=True), a="3, 6, 9, 12, 15, 18, 21, 24, 27, 30",
             notes="Count in 3s and color each one. ASK: “What pattern do you see?” The colored squares make diagonal lines."),
        dict(prompt="Eva rolls a number. She multiplies it by 3. She gets 33. Find her number.",
             work=fr(f"{BOX} × 3 = 33") + fr(f"33 ÷ 3 = {BOX}"), a="11. 33 ÷ 3 = 11, so 11 × 3 = 33.",
             notes="SAY: “The number is missing. Divide is the inverse of multiply.” 33 ÷ 3 = 11. CHECK: 11 × 3 = 33. ✓"),
        dict(prompt="Hamad gets QR 3 each week. Find the total for 5 weeks.", svg=bar("QR 3", 5, whole=None, w=430, h=52),
             work=fr(f"5 × QR 3 = QR {BOX}"), a="5 × 3 = 15. QR 15.",
             notes="ASK: “How many equal parts?” 5. “What is in each part?” QR 3. Count in 3s: 3, 6, 9, 12, 15. QR 15."),
    ],
    youdo=[
        dict(stars=1, prompt="", work=calc("7 × 3 ="), calc=True, a="21"),
        dict(stars=1, prompt="Count in 3s. Complete.", svg=track(["21", "24", "", "30", "", "36"], w=76, h=56, fs=26), a="27 and 33"),
        dict(stars=1, prompt="Circle all the multiples of 3.", work=all_of(["9", "14", "15", "20", "27"]), a="9, 15 and 27"),
        dict(stars=2, prompt="Find 5 × 3 + 1 × 3. Circle the answer.", work=mc(["15", "16", "18", "21"]), a="c) 18 (6 groups of 3)"),
        dict(stars=2, prompt="Find 15 × 3. Partition 15 into 10 and 5.", svg=split_mult(15, 3),
             work=fr(f"15 × 3 = {BOX}"), a="10 × 3 = 30, 5 × 3 = 15. 30 + 15 = 45."),
        dict(stars=2, prompt="Circle True or False for each one.", work=tf_rows("8 × 3 = 24", "10 × 3 + 2 × 3 = 36", "21 × 3 = 60"),
             a="True. True (12 × 3 = 36). False (21 × 3 = 63)."),
        dict(stars=3, prompt="Tiny says: “16 is a multiple of 3. It ends in 6.” Is Tiny right? Explain why.",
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
    model="Number line with +3 jumps and equal groups of 3, then partition: 19 × 3 = 10 × 3 + 9 × 3.",
    avoid="Proving the digit-sum rule (only notice it: 12 → 1 + 2 = 3). “Lots of”: say “groups of”.",
    strands=["add (fluency)", "subtract 4-digit numbers", "compare numbers to 10,000", "time"],
    checks=["Count in 3s: 3, 6, 9, 12, 15.", "4 × 3 = 12.", "12 ÷ 3 = 4."],
    gate="if counting in 3s is not secure, stay here: count 0 to 36 in 3s on a number track, then build cube towers of 3 (TA pre-teach).",
    vocab=[("multiple", "a number in the 3 times table: 3, 6, 9 ..."), ("equal groups", "the same number in each group"),
           ("partition", "split a number into parts: 19 = 10 + 9")],
    words=["“Count in 3s. Each jump is 1 more group of 3.”", "“How many groups of 3? Say it as ___ × 3.”",
           "“Is there anything left over? No: it is a multiple of 3.”", "“Partition: 19 × 3 = 10 × 3 + 9 × 3.”"],
    routine="Read it, build it (groups of 3), count in 3s, say the stem, write the × fact.",
    route=["Count in 3s on the number line: 3, 6, 9 ... 36.", "Each jump is a group of 3: 4 groups of 3 = 12, 4 × 3 = 12.",
           "Use ÷ 3 to find a missing number: 33 ÷ 3 = 11.", "Partition to find 3 × a 2-digit number: 19 × 3 = 30 + 27 = 57.",
           "Then notice (do not prove): the digits of 12, 27, 66 add to 3, 9, 12."],
    ido_watch=["<b>Counts dots one by one:</b> “Count the groups. Each group is 3.”",
               "<b>Adds 3 nineteen times for 19 × 3:</b> “Partition: 10 × 3, then 9 × 3, then add.”"],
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
L["warm_guide"] = warm_guide(["add (fluency)", "subtract 4-digit numbers", "compare numbers to 10,000", "time"],
                             "Grid paper for boxes 1 and 2; a place value chart for box 3; a teaching clock for box 4.")
L["learn_guide"] = gd(intro="In this lesson we will count in 3s and find multiples of 3.",
                      point="Each jump of 3 is 1 more group of 3. The numbers we land on are the multiples of 3: equal groups of 3, none left over.",
                      ell="Pre-teach 3 words: multiple, equal groups, partition. Gesture: hop a hand along the line for each jump of 3.",
                      student="“___ groups of 3 is ___. ___ × 3 = ___.” Rehearse: choral, partner, alone.",
                      tier2="Build cube towers of 3. Line them up and count in 3s: 3, 6, 9, 12.")

NL = lambda a, b, **k: dict({"k": "numberline", "from": a, "to": b, "step": 3, "labels": "all"}, **k)
HS = lambda: {"k": "hundred", "multiples": 3, "window": [1, 30]}
EG = lambda g, t=None: {"k": "equalgroups", "groups": g, "each": 3, **({"total": t} if t else {})}
MC = lambda r: {"k": "multchart", "col": 3, "row": r}
BM = lambda **k: dict({"k": "barmodel"}, **k)

finish(L, {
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
          stuck="Gate: if counting in 3s is not secure, run the TA pre-teach first."),
    ],
    "ido": [
        N("In this problem we count 4 groups of 3.", "Each group is 3, so we count in 3s, not in 1s: 4 groups of 3 is 12.",
          ["Point to each group.", "Count in 3s: 3, 6, 9, 12.", "Say “4 groups of 3 is 12.”", "Write 4 × 3 = 12."],
          "Gesture: tap each group once. Frame: “___ groups of 3 is ___.”", "Build it with counters, then cover each group.",
          "Counting every dot: 1, 2, 3 ... Response: “Count the groups. Each group is 3.”", tools=[EG(4, 12), NL(0, 12)],
          say="“Any left over? No, so 12 is a multiple of 3.”", student="“4 groups of 3 is 12. 4 × 3 = 12.”"),
        N("In this problem we find 19 × 3 by partitioning.", "19 groups of 3 = 10 groups of 3 and 9 groups of 3: 30 + 27 = 57. Known facts make it quick.",
          ["Partition 19 into 10 and 9.", "10 × 3 = 30.", "9 × 3 = 27.", "Add: 30 + 27 = 57."],
          "Frame: “19 × 3 = 10 × 3 + 9 × 3.” Point to each part as you say it.", "Show 19 rows of 3 counters; cover 10 rows, then 9 rows.",
          "Adding 3 nineteen times and slipping. Response: “Partition: 10 × 3, then 9 × 3.”",
          tools=[{"k": "array", "rows": 19, "cols": 3, "split": 10}, BM(mode="partwhole", whole=57, parts=[30, 27])],
          student="“19 × 3 = 30 + 27 = 57.”"),
    ],
    "wedo": [
        N("In this problem we complete a number line in 3s.", "Each jump is +3, so the next box is 1 more group of 3.",
          ["Count in 3s from 0.", "Write 15 in the first box.", "Write 21, then 24."], "Choral count with a hop gesture.", "Use the number line tool.",
          "Writing 13 or 14 (counting in 1s). Response: “Each jump is 3. 12 and 3 more?”", tools=[NL(0, 24)]),
        N("In this problem we color the multiples of 3 to 30.", "Counting in 3s lands on every third number: the colored squares make a pattern.",
          ["Start at 3. Color it.", "Count on 3. Color 6.", "Keep going to 30.", "Look at the pattern."],
          "Frame: “___ is a multiple of 3.”", "Use a finger to hop 3 squares each time.",
          "Coloring numbers that end in 3, 6 or 9 (13, 16). Response: “Hop 3 squares from 12. Where do you land?”", tools=[HS()]),
        N("In this problem we find Eva's number.", "The number is missing. Divide is the inverse of × 3: 33 ÷ 3 = 11.",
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
          ["Read 21, 24.", "Add 3: 27.", "Read 30. Add 3: 33."], "Frame: “3 more than ___ is ___.”", "Hop on a number line.",
          "Writing 25 and 31. Response: “Each box is +3.”", tell="“Check: is each box 3 more?”", tools=[NL(21, 36)]),
        N("In this problem we circle all the multiples of 3.", "A multiple of 3 makes equal groups of 3 with none left over.",
          ["Count in 3s to 30.", "Circle each number you say.", "Check: 9, 15, 27."],
          "Teach “circle all”: more than 1 answer.", "Hundred square with the multiples of 3 colored.",
          "Circling only 1 number, or 14 and 20. Response: “Count in 3s. Do you say 14?”",
          tell="“There can be more than 1 answer.”", tools=[HS()]),
        N("In this problem we choose the answer to 5 × 3 + 1 × 3.", "5 groups of 3 and 1 more group of 3 make 6 groups of 3: 18.",
          ["5 × 3 = 15.", "1 × 3 = 3.", "15 + 3 = 18.", "Circle c."], "Read the 4 choices aloud.", "Build 5 towers of 3, then 1 more.",
          "Circling 16 (15 + 1). Response: “1 × 3 is 1 group of 3. How many is that?”", tell="“1 × 3 is 3, not 1.”",
          tools=[EG(6, 18), NL(0, 18)]),
        N("In this problem we find 15 × 3 by partitioning.", "15 = 10 + 5, so 15 × 3 = 10 × 3 + 5 × 3 = 30 + 15 = 45.",
          ["Partition 15: 10 and 5.", "10 × 3 = 30.", "5 × 3 = 15.", "30 + 15 = 45."],
          "Frame: “15 × 3 = 10 × 3 + 5 × 3.”", "Array of 15 rows of 3, split after 10 rows.",
          "Writing 18 (15 + 3) or 35. Response: “Find each part, then add.”", tell="“Fill both boxes, then add.”",
          tools=[{"k": "array", "rows": 15, "cols": 3, "split": 10}, BM(mode="partwhole", whole=45, parts=[30, 15])]),
        N("In this problem we check if each equation is true.", "Check each one with groups of 3: 10 × 3 + 2 × 3 is 12 groups of 3 = 36; 21 × 3 = 63, not 60.",
          ["Read one equation.", "Find the answer yourself.", "Same: True. Not the same: False."],
          "Teach True = right, False = not right. Frame: “It is false because ___.”", "One line at a time; cover the others.",
          "Calling 21 × 3 = 60 true. Response: “20 × 3 = 60. Then 1 more group of 3.”", tell="“Work out each one. Do not guess.”",
          tools=[MC(8), {"k": "array", "rows": 21, "cols": 3, "split": 20}]),
        N("In this problem we check Tiny and explain why.", "The last digit does not show a multiple of 3. Count in 3s: 15, 18. 16 is 5 groups of 3 and 1 left over.",
          ["Count in 3s: 12, 15, 18.", "Is 16 there? No.", "Write No.", "Explain: 16 is not in the count."],
          "Frame: “Tiny is not right because ___.”", "Group 16 counters in 3s. Look at the 1 left over.",
          "Agreeing with Tiny. Response: “Does 6 make 16 a multiple? Count in 3s.”", tell="“Check by counting in 3s.”",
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
})
