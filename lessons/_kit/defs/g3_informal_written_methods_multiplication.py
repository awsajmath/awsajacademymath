"""G3 · Informal written methods for multiplication.
Sources: WRM Y4 Spring Block 1 Step 8 (teaching slides, worksheet Q1 to Q7, answers) and its Guide D teaching guide
(Curriculum Hub). Not yet the formal column method (Steps 9 and 10). Pictures are our own: the number in base 10 drawn once
for each group, number lines with one jump for each ten (10 × 3) and one for the ones, and a part-whole tree with
“× 3 =” under each part (defs/_yb04.py)."""
import svg
from lessons import BOX, choices, money_svg
from defs._yb04 import eqs, eq, b10_groups, finish, N, guide, warm_guide, gd, W, vis, fr, big, split_mult, jumpline, T


def b10_rows(tens, ones, times, s=12):
    """the number (tens rods and ones cubes) drawn `times` times, one box for each group."""
    return b10_groups(tens, ones, times, s=s)


def line_for(n, m, write=False, wrong_tens=None, last=None):
    """number line for n × m: one jump of 10 × m for each ten, then one jump for the ones.
    write=True: the end points are boxes to fill. wrong_tens: draw that many ten-jumps instead (a mistake to find)."""
    t, o = divmod(n, 10)
    k = t if wrong_tens is None else wrong_tens
    jumps = [(10 * m, f"10 × {m}")] * k + ([(o * m, f"{o} × {m}")] if o else [])
    return jumpline(0, jumps, W=560, fs=28, write=write, last=last)


PW = lambda n, m: f"{n} × {m} = {BOX} + {BOX} = {BOX}"

L = dict(
    id="G3_Informal_written_methods_for_multiplication", warm_h=30, check_h=48,
    tools=["bundles", "numberline", "partwhole", "pvchart"],
    grade="Grade 3",
    title="Informal written methods for multiplication",
    ican="I can multiply a 2-digit number by a 1-digit number: break apart, multiply each part, add the parts.",
    ccss="3.OA.B.5, 4.NBT.B.5",
    wrm="WRM Year 4 · Spring Block 1 · Step 8",
    warm4=[
        W(big("56 + 37 ="), "93", "56 + 37 = ___", "Add and subtract", "fluency", calc=True),
        W(f'Circle the greater fraction.{choices(["3/8", "5/8"])}', "5/8", "Circle the greater fraction: 3/8 or 5/8.", "Fractions", "last week"),
        W(f'Write the time.{vis(svg.clock(9, 20, r=70))}{fr(f"{BOX} : {BOX}")}', "9:20", "What time is it?", "Time", "last month"),
        W(f'Write the total.{vis(money_svg([], [50, 25, 10], grade="Grade 3"))}{fr(f"{BOX} dh")}', "85 dh",
          "A 50 dh coin, a 25 dh coin and a 10 dh coin. Total = ___ dh", "Money", "last term"),
    ],
    prereq=[
        dict(q=vis(eq(["24", "=", None, "+", "4"], fs=34, bw=70, bh=50)), a="20", slide="24 = ___ + 4"),
        dict(q=vis(eq(["20", "×", "3", "=", None], fs=34, bw=70, bh=50)), a="60", slide="20 × 3 = ___"),
        dict(q=vis(eq(["60", "+", "12", "=", None], fs=34, bw=70, bh=50)), a="72", slide="60 + 12 = ___"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into tens and ones"), ("multiply", "make equal groups: 24 × 3 is 3 groups of 24"),
               ("total", "all the parts added together")],
        svg=split_mult(24, 3, show=True),
        rule="Break apart the number into tens and ones. Multiply each part. Add the parts.",
        stem="___ × ___ = ___ + ___ = ___",
    ),
    ido=[
        dict(prompt="Find 24 × 3 with base 10.", svg=b10_rows(2, 4, 3),
             work=eqs("24 × 3 = [] + [] = []"), a="24 × 3 = 60 + 12 = 72 (6 tens and 12 ones)",
             notes="SAY: '24 × 3 is 3 groups of 24.' Show 24 three times. 'Count the tens: 2, 4, 6 tens. That is 60.' "
                   "'Count the ones: 4, 8, 12 ones.' 'Add the parts: 60 + 12 = 72.'"),
        dict(wide=True, prompt="Find 42 × 3 on the number line.", svg=line_for(42, 3, last="?"),
             work=fr(f"42 × 3 = {BOX}"), a="126 (30 + 30 + 30 + 30 + 6)",
             notes="SAY: '42 is 4 tens and 2 ones.' One jump of 10 × 3 = 30 for each ten: 30, 60, 90, 120. 'Then the ones: 2 × 3 = 6.' 120 + 6 = 126."),
    ],
    wedo=[
        dict(prompt="Find 23 × 4 with base 10.", svg=b10_rows(2, 3, 4),
             work=eqs("23 × 4 = [] + [] = []"), a="80 and 12. 23 × 4 = 80 + 12 = 92.",
             notes="Partners: A counts the tens (2, 4, 6, 8 tens = 80), B counts the ones (3, 6, 9, 12). Both say: '80 + 12 = 92.'"),
        dict(wide=True, prompt="Class 4 works out 34 × 6 on a number line. Complete.", svg=line_for(34, 6, last="?"),
             work=fr(f"34 × 6 = {BOX}"), a="204 (60 + 60 + 60 + 24)",
             notes="ASK: 'Why are there 3 jumps of 10 × 6?' (34 has 3 tens.) 'What is the last jump?' (4 × 6 = 24.) 180 + 24 = 204."),
        dict(wide=True, prompt="Amna works out 34 × 7. Is Amna correct?", svg=line_for(34, 7, wrong_tens=2),
             work=choices(["Yes", "No"]) + fr(f"34 × 7 = {BOX}"), a="No. 34 has 3 tens, so 3 jumps of 70. 70 + 70 + 70 + 28 = 238.",
             notes="ASK: 'How many tens in 34?' (3.) 'How many jumps of 10 × 7 did Amna make?' (2.) Add the missing jump: 210 + 28 = 238."),
        dict(calc=False, prompt="Saad breaks apart 43 × 5: 40 × 5 = 200, 3 × 5 = 15, total 215. Use Saad's method for 27 × 6.",
             work=eqs("27 × 6 = [] + [] = []"), a="27 × 6 = 120 + 42 = 162",
             notes="SAY: 'Saad breaks apart 43 into 40 and 3, multiplies each part, then adds.' Do 27 × 6 together: 120 + 42 = 162."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 32 × 3 with the part-whole model.", svg=split_mult(32, 3), work=eqs("32 × 3 = [] + [] = []"), a="90 + 6 = 96"),
        dict(stars=1, prompt="Find 13 × 4 with base 10.", svg=b10_rows(1, 3, 4),
             work=eqs("13 × 4 = [] + [] = []"), a="40 and 12. 13 × 4 = 40 + 12 = 52."),
        dict(calc=False, stars=1, prompt="Break apart 21. Multiply each part by 4. Add the parts.", work=eqs("21 × 4 = [] + [] = []"), a="21 × 4 = 80 + 4 = 84"),
        dict(stars=2, wide=True, prompt="Find 32 × 5 on the number line. Write the numbers.", svg=line_for(32, 5, write=True),
             work=fr(f"32 × 5 = {BOX}"), a="50, 100, 150, 160. 32 × 5 = 160."),
        dict(stars=2, prompt="Find 31 × 7 with the part-whole model.", svg=split_mult(31, 7), work=eqs("31 × 7 = [] + [] = []"), a="210 + 7 = 217"),
        dict(calc=False, stars=2, prompt="Break apart 36. Multiply each part by 3. Add the parts.",
             work=eqs("36 × 3 = [] + [] = []"), a="36 × 3 = 90 + 18 = 108"),
        dict(stars=3, multistep=True, prompt="There are 6 buses. Each bus has 35 seats. Find the seats.", work=eqs("35 × 6 = [] + [] = []") + fr(f"{BOX} seats"),
             a="35 × 6 = 180 + 30 = 210 seats"),
        dict(stars=3, prompt="Omar says 35 × 4 = 12 + 20 = 32. Is Omar correct?", work=choices(["Yes", "No"]) + eqs("35 × 4 = [] + [] = []"),
             a="No. 35 is 30 and 5. 30 × 4 = 120, 5 × 4 = 20. 35 × 4 = 140."),
    ],
    exit=[
        dict(prompt="Find 28 × 3. Break apart 28 first.", work=eqs("28 × 3 = [] + [] = []"), a="60 + 24 = 84"),
        dict(prompt="A box has 46 pens. Find the pens in 3 boxes.", work=eqs("46 × 3 = [] + [] = []") + fr(f"{BOX} pens"), a="46 × 3 = 120 + 18 = 138 pens"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 1 · Step 8 · Informal written methods for multiplication"
L["guide_url"] = "https://drive.google.com/file/d/1Ne0jV416ica40IH2hEvJRWDz4zC3jNDk/view"
L["student_intro"] = "In this lesson we will multiply a 2-digit number. We break it apart, multiply each part, then add the parts."
L["guide"] = guide(
    one="To multiply a 2-digit number by a 1-digit number, break it apart into tens and ones, multiply each part, then add the parts: “24 × 3 = 60 + 12 = 72.”",
    dnm="the tens digit is worth tens: 35 is 30 and 5, not 3 and 5. Always add the parts at the end.",
    model="Base 10 (the number once for each group), then a number line (one jump of 10 × 3 for each ten), then a part-whole tree.",
    avoid="The formal column method (Steps 9 and 10). “Multiply the 3 by 4” for the tens: say “30 × 4”.",
    strands=["add and subtract", "fractions", "time", "money"],
    checks=["Break apart 24: 24 = 20 + 4.", "Multiply a multiple of 10: 20 × 3 = 60.", "Add the parts: 60 + 12 = 72."],
    gate="if breaking apart or 20 × 3 = 60 are not secure, students will multiply tens as ones. Secure “2 tens × 3 = 6 tens = 60” with base 10 first.",
    vocab=[("partition", "split a number into tens and ones"), ("multiply", "make equal groups: 24 × 3 is 3 groups of 24"),
           ("total", "all the parts added together")],
    words=["“Break apart 24 into tens and ones.”", "“How many tens altogether? What are they worth?”", "“Now the ones. Then what do we do?”",
           "“Is it 3 × 8, or 30 × 8?”"],
    routine="Break apart, multiply each part, add the parts, check. Rehearse the stem: choral, partner, alone.",
    route=["Base 10: 24 three times. 6 tens = 60, 12 ones = 12, 60 + 12 = 72.", "Number line: 42 × 3, four jumps of 30, one jump of 6.",
           "Part-whole (Learn box and You Do): break apart, multiply each part, add."],
    ido_watch=["<b>Multiplies tens as ones:</b> “Is it 2 or 20? Show 20 with rods.”", "<b>Forgets to add the parts:</b> “You found both parts. Now add them.”"],
    talk="Partner A multiplies the tens, partner B multiplies the ones; together they add the parts and say the stem.",
    wedo_watch=["<b>Too few ten-jumps (Amna):</b> “How many tens in 34? Count the jumps.”", "<b>Adds instead of multiplies a part:</b> “× first, + at the end.”"],
    stuck="Use smaller numbers (13 × 2) with base 10, then come back.",
    indep="Check every student's first ★ problem within 2 minutes. Keep base 10 and a multiplication chart on the tables.",
    skip="Protect: one method (part-whole or base 10) done right, with the parts added. Leave the ★★★ problems until that is secure.",
    exits=["28 × 3 = 60 + 24 = 84. Shows: break apart, multiply each part, add.", "46 × 3 = 138 pens. Shows: the method in a word problem."],
    show="Show Amna's 35 × 8 with 35 split into 3 and 5. “Is this right? What should the parts be?” (30 and 5: 240 + 40 = 280.)",
    stems="“___ × ___ = ___ + ___ = ___.” “I break apart ___ into ___ and ___.” “I multiply each part, then add the parts.”",
    support="Base 10 (rods and cubes), a multiplication chart, and a part-whole mat.")
L["warm_guide"] = warm_guide(["add and subtract", "fractions", "time", "money"],
                             "Read the boxes aloud. Have a 100 square, fraction strips, a clock, and play dirham coins.")
L["learn_guide"] = gd(intro="In this lesson we will multiply a 2-digit number by a 1-digit number.",
                      point="24 × 3 is 3 groups of 24. Each group has 2 tens and 4 ones, so we multiply the tens and the ones, then add.",
                      ell="Pre-teach 3 words: break apart, multiply, total. Gesture: split hands apart for break apart, bring together for total.",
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
        N("In this problem we break apart 24.", "24 is 2 tens and 4 ones, so 24 = 20 + 4.",
          ["Say: “24 is 2 tens and 4 ones.”", "2 tens = 20.", "Write 20."],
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
        N("In this problem we find 24 × 3 with base 10.", "3 groups of 24: the tens make 6 tens = 60, the ones make 12. Add the parts: 72.",
          ["Show 24 three times.", "Count the tens: 6 tens = 60.", "Count the ones: 12.", "Add: 60 + 12 = 72."],
          "Point to the tens, then the ones. Frame: “6 tens is ___.”", "Build it with real rods and cubes.",
          "Writing 6 + 12 = 18. Response: “6 tens. What are 6 tens worth?”", tools=[BU(6, 12), PWT(24)],
          say="“3 groups of 24. Tens, then ones, then add.”", student="“24 × 3 = 60 + 12 = 72.”"),
        N("In this problem we find 42 × 3 on a number line.", "42 has 4 tens, so 4 jumps of 10 × 3 = 30. Then 2 × 3 = 6. 120 + 6 = 126.",
          ["Count the tens in 42: 4.", "Jump 30 four times: 30, 60, 90, 120.", "Jump the ones: 2 × 3 = 6.", "Land on 126."],
          "Frame: “4 jumps of 30 is ___.”", "Count the jumps with a finger.",
          "Making 3 ten-jumps. Response: “How many tens in 42?”", tools=[NL(42, 3)], student="“42 × 3 = 120 + 6 = 126.”"),
    ],
    "wedo": [
        N("In this problem we find 23 × 4 with base 10.", "4 groups of 23: 8 tens = 80 and 12 ones. 80 + 12 = 92.",
          ["Count the tens: 8 tens = 80.", "Count the ones: 12.", "Add: 92."],
          "Partners say the stem together.", "Build it with rods and cubes.",
          "Writing 8 + 12 = 20. Response: “What are 8 tens worth?”", tools=[BU(8, 12), PWT(23)]),
        N("In this problem we read Class 4's number line for 34 × 6.", "34 has 3 tens: 3 jumps of 60. Then 4 × 6 = 24. 180 + 24 = 204.",
          ["Count the jumps of 10 × 6: 3.", "60, 120, 180.", "Add the last jump: 24.", "Write 204."],
          "Frame: “There are ___ jumps of 60.”", "Count the jumps with a finger.",
          "Reading 4 jumps of 60. Response: “Count the tens in 34.”", tools=[NL(34, 6)]),
        N("In this problem we check Amna's number line for 34 × 7.", "34 has 3 tens, so there must be 3 jumps of 70. Amna made only 2. 210 + 28 = 238.",
          ["Count the tens in 34: 3.", "Count Amna's jumps of 70: 2.", "Add one more jump: 70, 140, 210.", "Add 28: 238."],
          "Frame: “Amna is not correct because ___.”", "Draw the missing jump.",
          "Agreeing with Amna. Response: “How many tens in 34? How many jumps?”", tools=[NL(34, 7)]),
        N("In this problem we use Saad's method for 27 × 6.", "Saad breaks apart, multiplies each part, then adds: 120 + 42 = 162.",
          ["Break apart 27: 20 and 7.", "20 × 6 = 120.", "7 × 6 = 42.", "Add: 162."],
          "Frame: “I break apart 27 into ___ and ___.”", "Use the multiplication chart for 7 × 6.",
          "Writing 2 × 6 = 12 for the tens. Response: “It is 20 × 6.”", tools=[PWT(27), {"k": "multchart", "col": 7, "row": 6}]),
    ],
    "youdo": [
        N("In this problem we find 32 × 3.", "Break apart 32 into 30 and 2. 90 + 6 = 96.",
          ["Write 30 × 3 = 90.", "Write 2 × 3 = 6.", "Add: 96."], "Frame: “30 × 3 = ___.”", "Use 3 rods three times.",
          "Writing 9 + 6. Response: “3 tens × 3 = 9 tens = 90.”", tell="“Multiply each part. Then add.”", tools=[PWT(32), BU(9, 6)]),
        N("In this problem we find 13 × 4 with base 10.", "4 groups of 13: 4 tens = 40, 12 ones. 40 + 12 = 52.",
          ["Count the tens: 4 tens = 40.", "Count the ones: 12.", "Add: 52."], "Frame: “4 tens is ___.”", "Build 13 four times.",
          "Writing 4 + 12 = 16. Response: “4 tens is 40.”", tell="“Count the tens first.”", tools=[BU(4, 12)]),
        N("In this problem we find 21 × 4 in steps.", "21 is 20 and 1. 80 + 4 = 84.",
          ["20 × 4 = 80.", "1 × 4 = 4.", "Add: 84."], "Frame: “20 × 4 = ___.”", "Use 2 rods four times.",
          "Writing 24 for 21 × 4. Response: “What is 20 × 4?”", tell="“The last line adds the two parts.”", tools=[PWT(21)]),
        N("In this problem we find 32 × 5 on a number line.", "3 tens: 3 jumps of 50. Then 2 × 5 = 10. 150 + 10 = 160.",
          ["Jump 50 three times: 50, 100, 150.", "Jump 10 more: 160.", "Write the numbers under the line."],
          "Frame: “3 jumps of 50 is ___.”", "Count in 50s with a finger on the line.",
          "Writing 15 or 105. Response: “Count on in 50s.”", tell="“Write a number under each jump.”", tools=[NL(32, 5)]),
        N("In this problem we find 31 × 7.", "Break apart 31: 30 and 1. 210 + 7 = 217.",
          ["30 × 7 = 210.", "1 × 7 = 7.", "Add: 217."], "Frame: “30 × 7 = ___.”", "3 tens × 7 = 21 tens.",
          "Writing 21 + 7 = 28. Response: “21 tens is 210.”", tell="“30 × 7 is 3 × 7 tens.”", tools=[PWT(31), {"k": "multchart", "col": 7, "row": 3}]),
        N("In this problem we find 36 × 3 in steps.", "Break apart 36: 30 and 6. 90 + 18 = 108.",
          ["30 × 3 = 90.", "6 × 3 = 18.", "Add: 108."], "Frame: “I break apart 36 into ___ and ___.”", "Use the multiplication chart for 6 × 3.",
          "Adding 90 + 18 = 98. Response: “Add the tens, then the ones.”", tell="“Check your adding at the end.”", tools=[PWT(36)]),
        N("In this problem we find the seats on 6 buses.", "6 buses × 35 seats. Break apart 35: 30 × 6 = 180, 5 × 6 = 30. 180 + 30 = 210.",
          ["Write 35 × 6.", "30 × 6 = 180.", "5 × 6 = 30.", "Add: 210 seats."],
          "Pre-teach “bus” and “seat”. Frame: “Each bus has ___ seats.”", "Draw 6 buses with 35 in each.",
          "Adding 35 + 6 = 41. Response: “6 groups of 35. Multiply.”", tell="“How many groups? How many in each?”",
          tools=[EG(6, 35), PWT(35)], reveals="Uses the method in a word problem."),
        N("In this problem we check Omar: 35 × 4 = 12 + 20 = 32.", "Omar multiplied 3 × 4. The 3 is 3 tens, so 30 × 4 = 120. 120 + 20 = 140.",
          ["Break apart 35: 30 and 5.", "30 × 4 = 120.", "5 × 4 = 20.", "Add: 140."],
          "Frame: “Omar is not correct because ___.”", "Show 35 with rods: 3 rods are 30.",
          "Agreeing with Omar. Response: “Is it 3 or 30?”", tell="“Look at what the tens digit is worth.”", tools=[PWT(35), BU(12, 20)],
          reveals="Sees the tens digit as tens."),
    ],
    "exit": [
        N("In this problem we find 28 × 3.", "Break apart 28: 60 + 24 = 84.", ["20 × 3 = 60.", "8 × 3 = 24.", "Add: 84."],
          "Read it aloud once.", "Allow base 10.", "Writing 6 + 24. Response: note who multiplies tens as ones.", tools=[PWT(28)],
          reveals="Break apart, multiply each part, add."),
        N("In this problem we find the pens in 3 boxes of 46.", "46 × 3 = 120 + 18 = 138.", ["40 × 3 = 120.", "6 × 3 = 18.", "Add: 138 pens."],
          "Point to “each box”.", "No adult prompting.", "Adding 46 + 3. Response: note it; reteach groups of tomorrow.",
          tools=[EG(3, 46), PWT(46)], reveals="Applies the method in context."),
    ],
})

# ---------- Visual / concrete support card for every problem (QA 27 Nov) ----------
from lessons import _gd as _gd0
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)


def PM(n, m, ideas=None):
    """support for n × m by breaking apart: base 10 groups, then the part-whole picture."""
    t, o = n // 10 * 10, n % 10
    return S([f"Build {n} with {t // 10} ten rods and {o} ones cubes.", f"Build it {m} times: {m} groups of {n}.",
              f"Push the rods together: {t // 10 * m} tens = {t * m}.", f"Push the cubes together: {o * m}.", f"Add the parts: {t * m} + {o * m} = {n * m}."],
             [f"Draw a part-whole model: {n} split into {t} and {o}.", f"Write × {m} under each part: {t * m} and {o * m}.", f"Add the parts: {n * m}."],
             f"“{n} is {t} and {o}. We multiply each part by {m}, then add the parts.”",
             ideas or f"Use a smaller number first: {10 + o} × {m}.", [BU(t // 10 * m, o * m), PWT(n)])


_SUP = {
    "prereq": [
        S(["Build 24 with 2 ten rods and 4 ones cubes.", "Put the rods on one side: 20.", "Put the cubes on the other side: 4."], ["Draw a part-whole model: 24 on top.", "Write 20 and 4 in the parts."],
          "“24 is 2 tens and 4 ones. 2 tens is 20.”", "Ask: what is the 2 worth?", [PWT(24), BU(2, 4)]),
        S(["Lay out 2 ten rods.", "Do it 3 times: 6 rods.", "Count in 10s: 60."], ["Draw 3 groups of 2 rods.", "Count the rods in 10s."],
          "“2 tens × 3 = 6 tens. 6 tens is 60.”", "Say 2 × 3 = 6 first, then 2 tens × 3 = 6 tens.", [EG(3, 20), BU(6, 0)]),
        S(["Make 60 with 6 rods and 12 with 1 rod and 2 cubes.", "Put them together: 7 rods and 2 cubes.", "Count: 72."], ["Draw a number line.", "Jump from 60 by 10 to 70.", "Jump 2 more to 72."],
          "“Add the tens, then the ones.”", "Use a 100 square: start at 60, count on 12.", [{"k": "numberline", "from": 60, "to": 80, "step": 2, "open": True, "jumps": [[60, 70, "+10"], [70, 72, "+2"]]}]),
    ],
    "ido": [PM(24, 3), S(["Make 4 jumps of 30 on a floor line: 30, 60, 90, 120.", "Make 1 small jump of 6: 126."], ["Draw the number line from 0.", "Draw 4 jumps of 30, one for each ten.", "Draw 1 jump of 6 for the ones."],
          "“42 has 4 tens, so 4 jumps of 10 × 3. Then 2 × 3 for the ones.”", "Count in 30s on fingers: 30, 60, 90, 120.", [NL(42, 3), PWT(42)])],
    "wedo": [PM(23, 4),
             S(["Make 3 jumps of 60 on a floor line: 60, 120, 180.", "Make 1 jump of 24: 204."], ["Draw the number line from 0.", "Draw 3 jumps of 60 and 1 jump of 24."],
               "“34 has 3 tens, so 3 jumps of 60. Then 4 × 6 = 24.”", "Count in 60s: 60, 120, 180.", [NL(34, 6), PWT(34)]),
             S(["Count the tens in 34 with rods: 3.", "Count Amna's jumps of 70: 2.", "Add 1 more jump of 70: 210. Then 28: 238."], ["Draw Amna's line.", "Draw the missing jump of 70 in a new color."],
               "“One jump of 70 for each ten. 34 has 3 tens.”", "Ask: how many tens? How many jumps?", [NL(34, 7), PWT(34)]),
             PM(27, 6, "Use the multiplication chart for 7 × 6.")],
    "youdo": [PM(32, 3), PM(13, 4), PM(21, 4),
              S(["Make 3 jumps of 50 on a floor line: 50, 100, 150.", "Make 1 jump of 10: 160."], ["Draw the number line from 0.", "Write 50, 100, 150, 160 under the jumps."],
                "“32 has 3 tens, so 3 jumps of 50. Then 2 × 5 = 10.”", "Count in 50s on fingers.", [NL(32, 5), PWT(32)]),
              PM(31, 7, "Use the multiplication chart for 3 × 7, then make it tens."), PM(36, 3),
              S(["Draw 6 buses. Write 35 in each.", "Break apart 35: 30 and 5.", "6 × 30 = 180. 6 × 5 = 30.", "Add: 210 seats."], ["Draw a bar with 6 equal parts of 35.", "Write 30 + 5 in each part.", "Add the 30s, then the 5s."],
                "“6 groups of 35. Multiply each part, then add.”", "Try 2 buses first: 35 + 35 = 70.", [EG(6, 35), PWT(35)]),
              S(["Build 35 with 3 rods and 5 cubes, 4 times.", "Count the rods: 12 tens = 120.", "Count the cubes: 20. Add: 140."], ["Draw 35 split into 30 and 5.", "Write 30 × 4 = 120 and 5 × 4 = 20."],
                "“The 3 in 35 is 3 tens, so 30 × 4, not 3 × 4.”", "Ask: is it 3 or 30?", [PWT(35), BU(12, 20)])],
    "exit": [PM(28, 3, "Exit ticket: support only after the student tries alone."), PM(46, 3, "Exit ticket: support only after the student tries alone.")],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = str(_p.get("guide", "")) + _gd0(support=_s)

# ---------- Warm-up teacher wording, tools and support for each of the 4 boxes (QA 27 Nov) ----------
L["warm4_guides"] = [
    _gd0(intro="In this box we add 56 + 37.", steps=["Add the tens: 50 + 30 = 80.", "Add the ones: 6 + 7 = 13.", "80 + 13 = 93."],
         point="13 ones is 1 ten and 3 ones, so the tens go up by 1.", ell="Frame: “56 + 37 = ___.”", tier2="Give base 10 blocks.",
         watch="Writing 813. Response: “13 ones is 1 ten and 3 ones.”", tools=[{"k": "column", "op": "+", "a": 56, "b": 37}],
         support=S(["Build 56 and 37 with rods and cubes.", "Put the cubes together: 13. Exchange 10 for 1 rod.", "Count: 9 tens, 3 ones."], ["Draw a number line.", "Jump 30 from 56 to 86.", "Jump 7 to 93."],
                   "“10 ones make 1 ten.”", "Make 56 + 4 = 60 first, then add 33.", [{"k": "numberline", "from": 50, "to": 100, "step": 10, "open": True, "jumps": [[56, 86, "+30"], [86, 93, "+7"]]}])),
    _gd0(intro="In this box we compare 3 eighths and 5 eighths.", steps=["Both are eighths: the parts are the same size.", "5 parts is more than 3 parts.", "Circle 5 eighths."],
         point="Same denominator: the parts are the same size, so more parts is greater.", ell="Frame: “5 eighths is greater than 3 eighths.”", tier2="Give an eighths strip.",
         watch="Circling 3 eighths. Response: “Same-size parts. Which has more parts?”", tools=[{"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "fractionbar", "den": 8, "shaded": 5}],
         support=S(["Take 2 eighths strips.", "Shade 3 parts on one and 5 on the other.", "Compare the shaded lengths."], ["Draw 2 bars in 8 parts.", "Shade 3 and 5 parts."],
                   "“The parts are the same size, so count the parts.”", "Use 8 counters: 3 red, 5 red.", [{"k": "fractionbar", "den": 8, "shaded": 5}])),
    _gd0(intro="In this box we read the time.", steps=["The short hand is just past 9: the hour is 9.", "The long hand is on 4: count in 5s, 20 minutes.", "Write 9:20."],
         point="The long hand counts minutes in 5s, one 5 for each number.", ell="Frame: “It is ___ : ___.”", tier2="Give a clock with hands.",
         watch="Writing 4:45 (hands swapped). Response: “The short hand shows the hour.”", tools=[{"k": "clock", "time": "9:20"}],
         support=S(["Set a play clock to 9:00.", "Move the long hand in 5s to 4: 5, 10, 15, 20."], ["Draw the clock face.", "Write 5, 10, 15, 20 next to the numbers 1 to 4."],
                   "“Short hand: hour. Long hand: minutes in 5s.”", "Count in 5s around the clock together.", [{"k": "clock", "time": "9:20"}])),
    _gd0(intro="In this box we find the total of the coins.", steps=["50 dh + 25 dh = 75 dh.", "75 dh + 10 dh = 85 dh.", "Write 85 dh."],
         point="Start with the biggest coin, then count on.", ell="Frame: “The total is ___ dh.”", tier2="Give play coins: 50 dh, 25 dh, 10 dh.",
         watch="Writing 3 (counting coins). Response: “Count the value on each coin.”", tools=[{"k": "coins", "coins": [50, 25, 10], "grade": "Grade 2", "total": False}],
         support=S(["Put down 50 dh, 25 dh and 10 dh coins.", "Count on: 50, 75, 85."], ["Draw the 3 coins.", "Write the running total under each: 50, 75, 85."],
                   "“Start with the biggest coin. Count on.”", "Check: 85 dh is less than QR 1 (100 dh).", [{"k": "coins", "coins": [50, 25, 10], "grade": "Grade 2", "total": False}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: 2-digit x 1-digit written methods (34 x 6) are Grade 4 (4.NBT.B.5)."

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
