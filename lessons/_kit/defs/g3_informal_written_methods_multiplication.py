"""G3 · Informal written methods for multiplication.
Sources: WRM Y4 Spring Block 1 Step 8 (teaching slides, worksheet Q1 to Q7, answers) and its Guide D teaching guide
(Curriculum Hub). Not yet the formal column method (Steps 9 and 10). Pictures are our own: the number in base 10 drawn once
for each group, number lines with one jump for each ten (10 × 3) and one for the ones, and a part-whole tree with
“× 3 =” under each part (defs/_yb04.py)."""
import svg
from lessons import BOX, choices, money_svg
from defs._yb04 import finish, N, guide, warm_guide, gd, W, vis, fr, big, split_mult, jumpline, T


def b10_rows(tens, ones, times, s=12):
    """the number (tens rods and ones cubes) drawn `times` times, one row for each group."""
    return svg.stack(*[svg.base10(tens, ones, s=s) for _ in range(times)], gap=12)


def line_for(n, m, write=False, wrong_tens=None):
    """number line for n × m: one jump of 10 × m for each ten, then one jump for the ones.
    write=True: the end points are boxes to fill. wrong_tens: draw that many ten-jumps instead (a mistake to find)."""
    t, o = divmod(n, 10)
    k = t if wrong_tens is None else wrong_tens
    jumps = [(10 * m, f"10 × {m}")] * k + ([(o * m, f"{o} × {m}")] if o else [])
    return jumpline(0, jumps, W=620, fs=24, write=write)


PW = lambda n, m: f"{n} × {m} = {BOX} + {BOX} = {BOX}"

L = dict(
    id="G3_Informal_written_methods_for_multiplication", warm_h=30, check_h=48,
    tools=["bundles", "numberline", "partwhole", "pvchart"],
    grade="Grade 3",
    title="Informal written methods for multiplication",
    ican="I can multiply a 2-digit number by a 1-digit number: partition, multiply each part, add the parts.",
    ccss="3.OA.B.5, 4.NBT.B.5",
    wrm="WRM Year 4 · Spring Block 1 · Step 8",
    warm4=[
        W(big("56 + 37 ="), "93", "56 + 37 = ___", "Add and subtract", "fluency", calc=True),
        W(f'Complete.{big(f"1 = {BOX}/5")}', "5/5", "1 whole = ___ fifths", "Fractions", "last week"),
        W(f'Write the time.{vis(svg.clock(9, 20, r=70))}{fr(f"{BOX} : {BOX}")}', "9:20", "What time is it? (9:20)", "Time", "last month"),
        W(f'Write the total.{vis(money_svg([], [50, 25, 10], grade="Grade 3"))}{fr(f"QR {BOX}")}', "QR 0.85",
          "A 0.50 coin, a 0.25 coin and a 0.10 coin. Total = QR ___", "Money", "last term"),
    ],
    prereq=[
        dict(q=f'Partition 24.{vis(svg.part_whole(24, [None, None], r=34))}', a="20 and 4", slide="Partition 24 into tens and ones."),
        dict(q=big(f"20 × 3 = {BOX}"), a="60", slide="20 × 3 = ___"),
        dict(q=big(f"60 + 12 = {BOX}"), a="72", slide="60 + 12 = ___"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into tens and ones"), ("multiply", "make equal groups: 24 × 3 is 3 groups of 24"),
               ("total", "all the parts added together")],
        svg=split_mult(24, 3, show=True),
        rule="Partition the number into tens and ones. Multiply each part. Add the parts.",
        stem="___ × ___ = ___ + ___ = ___",
    ),
    ido=[
        dict(prompt="Work out 24 × 3 with base 10.", svg=b10_rows(2, 4, 3),
             work=fr(f"6 tens = {BOX}") + fr(f"12 ones = {BOX}") + fr(PW(24, 3)), a="6 tens = 60. 12 ones = 12. 24 × 3 = 60 + 12 = 72.",
             notes="SAY: '24 × 3 is 3 groups of 24.' Show 24 three times. 'Count the tens: 2, 4, 6 tens. That is 60.' "
                   "'Count the ones: 4, 8, 12 ones.' 'Add the parts: 60 + 12 = 72.'"),
        dict(wide=True, prompt="Work out 42 × 3 on the number line.", svg=line_for(42, 3),
             work=fr(f"42 × 3 = {BOX}"), a="126 (30 + 30 + 30 + 30 + 6)",
             notes="SAY: '42 is 4 tens and 2 ones.' One jump of 10 × 3 = 30 for each ten: 30, 60, 90, 120. 'Then the ones: 2 × 3 = 6.' 120 + 6 = 126."),
        dict(prompt="Work out 28 × 4 with a part-whole model.", svg=split_mult(28, 4),
             work=fr(PW(28, 4)), a="20 × 4 = 80. 8 × 4 = 32. 28 × 4 = 80 + 32 = 112.",
             notes="SAY: 'Partition 28: 20 and 8.' 'Multiply each part by 4: 20 × 4 = 80, 8 × 4 = 32.' 'Add the parts: 80 + 32 = 112.'"),
    ],
    wedo=[
        dict(prompt="Work out 23 × 4 with base 10.", svg=b10_rows(2, 3, 4, s=11),
             work=fr(f"8 tens = {BOX}") + fr(f"12 ones = {BOX}") + fr(PW(23, 4)), a="80 and 12. 23 × 4 = 80 + 12 = 92.",
             notes="Partners: A counts the tens (2, 4, 6, 8 tens = 80), B counts the ones (3, 6, 9, 12). Both say: '80 + 12 = 92.'"),
        dict(wide=True, prompt="Class 4 works out 34 × 6 on a number line. Complete.", svg=line_for(34, 6),
             work=fr(f"34 × 6 = {BOX}"), a="204 (60 + 60 + 60 + 24)",
             notes="ASK: 'Why are there 3 jumps of 10 × 6?' (34 has 3 tens.) 'What is the last jump?' (4 × 6 = 24.) 180 + 24 = 204."),
        dict(wide=True, prompt="Tiny works out 34 × 7. Is Tiny correct?", svg=line_for(34, 7, wrong_tens=2),
             work=choices(["Yes", "No"]) + fr(f"34 × 7 = {BOX}"), a="No. 34 has 3 tens, so 3 jumps of 70. 70 + 70 + 70 + 28 = 238.",
             notes="ASK: 'How many tens in 34?' (3.) 'How many jumps of 10 × 7 did Tiny make?' (2.) Add the missing jump: 210 + 28 = 238."),
        dict(calc=False, prompt="Sam partitions 43 × 5: 40 × 5 = 200, 3 × 5 = 15, total 215. Use Sam's method for 27 × 6.",
             work=fr(f"20 × 6 = {BOX}") + fr(f"7 × 6 = {BOX}") + fr(f"27 × 6 = {BOX}"), a="120, 42. 27 × 6 = 162.",
             notes="SAY: 'Sam partitions 43 into 40 and 3, multiplies each part, then adds.' Do 27 × 6 together: 120 + 42 = 162."),
    ],
    youdo=[
        dict(stars=1, prompt="Work out 32 × 3 with the part-whole model.", svg=split_mult(32, 3), work=fr(PW(32, 3)), a="90 + 6 = 96"),
        dict(stars=1, prompt="Work out 13 × 4 with base 10.", svg=b10_rows(1, 3, 4),
             work=fr(f"4 tens = {BOX}") + fr(f"12 ones = {BOX}") + fr(PW(13, 4)), a="40 and 12. 13 × 4 = 40 + 12 = 52."),
        dict(calc=False, stars=1, prompt="Complete.", work=fr(f"20 × 4 = {BOX}") + fr(f"1 × 4 = {BOX}") + fr(f"21 × 4 = {BOX}"), a="80, 4. 21 × 4 = 84."),
        dict(stars=2, wide=True, prompt="Work out 32 × 5 on the number line. Write the numbers.", svg=line_for(32, 5, write=True),
             work=fr(f"32 × 5 = {BOX}"), a="50, 100, 150, 160. 32 × 5 = 160."),
        dict(stars=2, prompt="Work out 31 × 7 with the part-whole model.", svg=split_mult(31, 7), work=fr(PW(31, 7)), a="210 + 7 = 217"),
        dict(calc=False, stars=2, prompt="Partition 36. Multiply each part by 3. Add the parts.",
             work=fr(f"30 × 3 = {BOX}") + fr(f"6 × 3 = {BOX}") + fr(f"36 × 3 = {BOX}"), a="90, 18. 36 × 3 = 108."),
        dict(stars=3, prompt="There are 6 buses. Each bus has 35 seats. Find the seats.", work=fr(PW(35, 6)) + fr(f"{BOX} seats"),
             a="35 × 6 = 180 + 30 = 210 seats"),
        dict(stars=3, prompt="Omar says 35 × 4 = 12 + 20 = 32. Is Omar correct?", work=choices(["Yes", "No"]) + fr(f"35 × 4 = {BOX} + {BOX} = {BOX}"),
             a="No. 35 is 30 and 5. 30 × 4 = 120, 5 × 4 = 20. 35 × 4 = 140."),
    ],
    exit=[
        dict(wide=True, prompt="Work out 28 × 3. Partition 28 first.", work=fr(PW(28, 3)), a="60 + 24 = 84"),
        dict(wide=True, prompt="A box has 46 pens. Find the pens in 3 boxes.", work=fr(PW(46, 3)) + fr(f"{BOX} pens"), a="46 × 3 = 120 + 18 = 138 pens"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 1 · Step 8 · Informal written methods for multiplication"
L["guide_url"] = "https://drive.google.com/file/d/1Ne0jV416ica40IH2hEvJRWDz4zC3jNDk/view"
L["student_intro"] = "In this lesson we will multiply a 2-digit number. We partition it, multiply each part, then add the parts."
L["guide"] = guide(
    one="To multiply a 2-digit number by a 1-digit number, partition it into tens and ones, multiply each part, then add the parts: “24 × 3 = 60 + 12 = 72.”",
    dnm="the tens digit is worth tens: 35 is 30 and 5, not 3 and 5. Always add the parts at the end.",
    model="Base 10 (the number once for each group), then a number line (one jump of 10 × 3 for each ten), then a part-whole tree.",
    avoid="The formal column method (Steps 9 and 10). “Multiply the 3 by 4” for the tens: say “30 × 4”.",
    strands=["add and subtract", "fractions", "time", "money"],
    checks=["Partition 24: 20 and 4.", "Multiply a multiple of 10: 20 × 3 = 60.", "Add the parts: 60 + 12 = 72."],
    gate="if partitioning or 20 × 3 = 60 are not secure, students will multiply tens as ones. Secure “2 tens × 3 = 6 tens = 60” with base 10 first.",
    vocab=[("partition", "split a number into tens and ones"), ("multiply", "make equal groups: 24 × 3 is 3 groups of 24"),
           ("total", "all the parts added together")],
    words=["“Partition 24 into tens and ones.”", "“How many tens altogether? What are they worth?”", "“Now the ones. Then what do we do?”",
           "“Is it 3 × 8, or 30 × 8?”"],
    routine="Partition, multiply each part, add the parts, check. Rehearse the stem: choral, partner, alone.",
    route=["Base 10: 24 three times. 6 tens = 60, 12 ones = 12, 60 + 12 = 72.", "Number line: 42 × 3, four jumps of 30, one jump of 6.",
           "Part-whole: 28 × 4 = 80 + 32 = 112."],
    ido_watch=["<b>Multiplies tens as ones:</b> “Is it 2 or 20? Show 20 with rods.”", "<b>Forgets to add the parts:</b> “You found both parts. Now add them.”"],
    talk="Partner A multiplies the tens, partner B multiplies the ones; together they add the parts and say the stem.",
    wedo_watch=["<b>Too few ten-jumps (Tiny):</b> “How many tens in 34? Count the jumps.”", "<b>Adds instead of multiplies a part:</b> “× first, + at the end.”"],
    stuck="Use smaller numbers (13 × 2) with base 10, then come back.",
    indep="Check every student's first ★ problem within 2 minutes. Keep base 10 and a multiplication chart on the tables.",
    skip="Protect: one method (part-whole or base 10) done right, with the parts added. Leave the ★★★ problems until that is secure.",
    exits=["28 × 3 = 60 + 24 = 84. Shows: partition, multiply each part, add.", "46 × 3 = 138 pens. Shows: the method in a word problem."],
    show="Show Tiny's 35 × 8 with 35 split into 3 and 5. “Is this right? What should the parts be?” (30 and 5: 240 + 40 = 280.)",
    stems="“___ × ___ = ___ + ___ = ___.” “I partition ___ into ___ and ___.” “I multiply each part, then add the parts.”",
    support="Base 10 (rods and cubes), a multiplication chart, and a part-whole mat.")
L["warm_guide"] = warm_guide(["add and subtract", "fractions", "time", "money"],
                             "Read the boxes aloud. Have a 100 square, fraction strips, a clock, and play dirham coins.")
L["learn_guide"] = gd(intro="In this lesson we will multiply a 2-digit number by a 1-digit number.",
                      point="24 × 3 is 3 groups of 24. Each group has 2 tens and 4 ones, so we multiply the tens and the ones, then add.",
                      ell="Pre-teach 3 words: partition, multiply, total. Gesture: split hands apart for partition, bring together for total.",
                      student="“___ × ___ = ___ + ___ = ___.” Rehearse: choral, partner, alone.",
                      tier2="Build 24 three times with base 10. Push the rods together, then the cubes together.")

BU = lambda t, o: {"k": "bundles", "tens": t, "ones": o}
NL = lambda n, m: {"k": "numberline", "from": 0, "to": n * m, "open": True,
                   "jumps": [[10 * m * i, 10 * m * (i + 1), f"10 × {m}"] for i in range(n // 10)] +
                            ([[n // 10 * 10 * m, n * m, f"{n % 10} × {m}"]] if n % 10 else [])}
PWT = lambda n: {"k": "partwhole", "whole": n, "parts": [n // 10 * 10, n % 10]}
EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e}

finish(L, {
    "prereq": [
        N("In this problem we partition 24.", "24 is 2 tens and 4 ones, so 24 = 20 + 4.",
          ["Say: “24 is 2 tens and 4 ones.”", "Write 20 in one part.", "Write 4 in the other part."],
          "Frame: “24 is ___ and ___.”", "Build 24 with 2 rods and 4 cubes.",
          "Writing 2 and 4. Response: “What is the 2 worth?”", tools=[PWT(24), BU(2, 4)]),
        N("In this problem we multiply 20 × 3.", "2 tens × 3 = 6 tens = 60.",
          ["Say: “2 tens × 3 = 6 tens.”", "6 tens = 60.", "Write 60."],
          "Frame: “___ tens × 3 = ___ tens.”", "Lay out 2 rods, 3 times. Count the rods.",
          "Writing 6. Response: “6 tens or 6 ones?”", tools=[BU(6, 0), EG(3, 20)],
          stuck="Gate: if this is not secure, practice “tens × 3” with rods first."),
        N("In this problem we add 60 + 12.", "Adding the parts gives the total: 60 + 12 = 72.",
          ["Add the tens: 60 + 10 = 70.", "Add the ones: 70 + 2 = 72."],
          "Frame: “60 + 12 = ___.”", "Use a 100 square: start at 60, count on 12.",
          "Writing 612. Response: “Add the parts. 60 and 12 more.”", tools=[{"k": "hundred", "shade": [60, 72]}]),
    ],
    "ido": [
        N("In this problem we work out 24 × 3 with base 10.", "3 groups of 24: the tens make 6 tens = 60, the ones make 12. Add the parts: 72.",
          ["Show 24 three times.", "Count the tens: 6 tens = 60.", "Count the ones: 12.", "Add: 60 + 12 = 72."],
          "Point to the tens, then the ones. Frame: “6 tens is ___.”", "Build it with real rods and cubes.",
          "Writing 6 + 12 = 18. Response: “6 tens. What are 6 tens worth?”", tools=[BU(6, 12), PWT(24)],
          say="“3 groups of 24. Tens, then ones, then add.”", student="“24 × 3 = 60 + 12 = 72.”"),
        N("In this problem we work out 42 × 3 on a number line.", "42 has 4 tens, so 4 jumps of 10 × 3 = 30. Then 2 × 3 = 6. 120 + 6 = 126.",
          ["Count the tens in 42: 4.", "Jump 30 four times: 30, 60, 90, 120.", "Jump the ones: 2 × 3 = 6.", "Land on 126."],
          "Frame: “4 jumps of 30 is ___.”", "Count the jumps with a finger.",
          "Making 3 ten-jumps. Response: “How many tens in 42?”", tools=[NL(42, 3)], student="“42 × 3 = 120 + 6 = 126.”"),
        N("In this problem we work out 28 × 4 with a part-whole model.", "Partition 28 into 20 and 8. Multiply each part by 4. Add: 80 + 32 = 112.",
          ["Partition 28: 20 and 8.", "20 × 4 = 80.", "8 × 4 = 32.", "Add: 80 + 32 = 112."],
          "Frame: “20 × 4 = ___. 8 × 4 = ___.”", "Use the multiplication chart for 8 × 4 (column 8, down to row 4).",
          "Forgetting to add. Response: “Two parts. Now find the total.”", tools=[PWT(28), {"k": "multchart", "col": 8, "row": 4}],
          student="“28 × 4 = 80 + 32 = 112.”"),
    ],
    "wedo": [
        N("In this problem we work out 23 × 4 with base 10.", "4 groups of 23: 8 tens = 80 and 12 ones. 80 + 12 = 92.",
          ["Count the tens: 8 tens = 80.", "Count the ones: 12.", "Add: 92."],
          "Partners say the stem together.", "Build it with rods and cubes.",
          "Writing 8 + 12 = 20. Response: “What are 8 tens worth?”", tools=[BU(8, 12), PWT(23)]),
        N("In this problem we read Class 4's number line for 34 × 6.", "34 has 3 tens: 3 jumps of 60. Then 4 × 6 = 24. 180 + 24 = 204.",
          ["Count the jumps of 10 × 6: 3.", "60, 120, 180.", "Add the last jump: 24.", "Write 204."],
          "Frame: “There are ___ jumps of 60.”", "Count the jumps with a finger.",
          "Reading 4 jumps of 60. Response: “Count the tens in 34.”", tools=[NL(34, 6)]),
        N("In this problem we check Tiny's number line for 34 × 7.", "34 has 3 tens, so there must be 3 jumps of 70. Tiny made only 2. 210 + 28 = 238.",
          ["Count the tens in 34: 3.", "Count Tiny's jumps of 70: 2.", "Add one more jump: 70, 140, 210.", "Add 28: 238."],
          "Frame: “Tiny is not correct because ___.”", "Draw the missing jump.",
          "Agreeing with Tiny. Response: “How many tens in 34? How many jumps?”", tools=[NL(34, 7)]),
        N("In this problem we use Sam's method for 27 × 6.", "Sam partitions, multiplies each part, then adds: 120 + 42 = 162.",
          ["Partition 27: 20 and 7.", "20 × 6 = 120.", "7 × 6 = 42.", "Add: 162."],
          "Frame: “I partition 27 into ___ and ___.”", "Use the multiplication chart for 7 × 6.",
          "Writing 2 × 6 = 12 for the tens. Response: “It is 20 × 6.”", tools=[PWT(27), {"k": "multchart", "col": 7, "row": 6}]),
    ],
    "youdo": [
        N("In this problem we work out 32 × 3.", "Partition 32 into 30 and 2. 90 + 6 = 96.",
          ["Write 30 × 3 = 90.", "Write 2 × 3 = 6.", "Add: 96."], "Frame: “30 × 3 = ___.”", "Use 3 rods three times.",
          "Writing 9 + 6. Response: “3 tens × 3 = 9 tens = 90.”", tell="“Multiply each part. Then add.”", tools=[PWT(32), BU(9, 6)]),
        N("In this problem we work out 13 × 4 with base 10.", "4 groups of 13: 4 tens = 40, 12 ones. 40 + 12 = 52.",
          ["Count the tens: 4 tens = 40.", "Count the ones: 12.", "Add: 52."], "Frame: “4 tens is ___.”", "Build 13 four times.",
          "Writing 4 + 12 = 16. Response: “4 tens is 40.”", tell="“Count the tens first.”", tools=[BU(4, 12)]),
        N("In this problem we work out 21 × 4 in steps.", "21 is 20 and 1. 80 + 4 = 84.",
          ["20 × 4 = 80.", "1 × 4 = 4.", "Add: 84."], "Frame: “20 × 4 = ___.”", "Use 2 rods four times.",
          "Writing 24 for 21 × 4. Response: “What is 20 × 4?”", tell="“The last line adds the two parts.”", tools=[PWT(21)]),
        N("In this problem we work out 32 × 5 on a number line.", "3 tens: 3 jumps of 50. Then 2 × 5 = 10. 150 + 10 = 160.",
          ["Jump 50 three times: 50, 100, 150.", "Jump 10 more: 160.", "Write the numbers under the line."],
          "Frame: “3 jumps of 50 is ___.”", "Count in 50s with a finger on the line.",
          "Writing 15 or 105. Response: “Count on in 50s.”", tell="“Write a number under each jump.”", tools=[NL(32, 5)]),
        N("In this problem we work out 31 × 7.", "Partition 31: 30 and 1. 210 + 7 = 217.",
          ["30 × 7 = 210.", "1 × 7 = 7.", "Add: 217."], "Frame: “30 × 7 = ___.”", "3 tens × 7 = 21 tens.",
          "Writing 21 + 7 = 28. Response: “21 tens is 210.”", tell="“30 × 7 is 3 × 7 tens.”", tools=[PWT(31), {"k": "multchart", "col": 7, "row": 3}]),
        N("In this problem we work out 36 × 3 in steps.", "Partition 36: 30 and 6. 90 + 18 = 108.",
          ["30 × 3 = 90.", "6 × 3 = 18.", "Add: 108."], "Frame: “I partition 36 into ___ and ___.”", "Use the multiplication chart for 6 × 3.",
          "Adding 90 + 18 = 98. Response: “Add the tens, then the ones.”", tell="“Check your adding at the end.”", tools=[PWT(36)]),
        N("In this problem we find the seats on 6 buses.", "6 buses × 35 seats. Partition 35: 30 × 6 = 180, 5 × 6 = 30. 180 + 30 = 210.",
          ["Write 35 × 6.", "30 × 6 = 180.", "5 × 6 = 30.", "Add: 210 seats."],
          "Pre-teach “bus” and “seat”. Frame: “Each bus has ___ seats.”", "Draw 6 buses with 35 in each.",
          "Adding 35 + 6 = 41. Response: “6 groups of 35. Multiply.”", tell="“How many groups? How many in each?”",
          tools=[EG(6, 35), PWT(35)], reveals="Uses the method in a word problem."),
        N("In this problem we check Omar: 35 × 4 = 12 + 20 = 32.", "Omar multiplied 3 × 4. The 3 is 3 tens, so 30 × 4 = 120. 120 + 20 = 140.",
          ["Partition 35: 30 and 5.", "30 × 4 = 120.", "5 × 4 = 20.", "Add: 140."],
          "Frame: “Omar is not correct because ___.”", "Show 35 with rods: 3 rods are 30.",
          "Agreeing with Omar. Response: “Is it 3 or 30?”", tell="“Look at what the tens digit is worth.”", tools=[PWT(35), BU(12, 20)],
          reveals="Sees the tens digit as tens."),
    ],
    "exit": [
        N("In this problem we work out 28 × 3.", "Partition 28: 60 + 24 = 84.", ["20 × 3 = 60.", "8 × 3 = 24.", "Add: 84."],
          "Read it aloud once.", "Allow base 10.", "Writing 6 + 24. Response: note who multiplies tens as ones.", tools=[PWT(28)],
          reveals="Partition, multiply each part, add."),
        N("In this problem we find the pens in 3 boxes of 46.", "46 × 3 = 120 + 18 = 138.", ["40 × 3 = 120.", "6 × 3 = 18.", "Add: 138 pens."],
          "Point to “each box”.", "No adult prompting.", "Adding 46 + 3. Response: note it; reteach groups of tomorrow.",
          tools=[EG(3, 46), PWT(46)], reveals="Applies the method in context."),
    ],
})
