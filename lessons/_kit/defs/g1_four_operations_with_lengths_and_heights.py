"""G1 · Four operations with lengths and heights. WRM Y2 Spring Block 3 (Length and height) Step 5. Support block.
Sources: the step's teaching slides (ribbon cut into 2 pieces, cylinders 7 cm and 3 cm, a tower of 3 cubes of 5 cm,
double and half, a wall of 12 cm shared into 6 blocks) and worksheet (bricks, pencils, cards half and 3 cm taller,
a teddy on 2 cubes, two ribbons total 1 m), plus its Guide D teaching guide. Pictures (defs/_yb32.py, svg.py):
bar models (part, part, whole), comparison bars (the gap is the difference), cube towers.
Test formats: choose the operation (multiple choice), true or false, 2-step word problems with a working grid."""
from lessons import BOX, choices
from defs._yb04 import finish, N, guide, warm_guide, gd, W, fr, big, vis
from defs._g2_w09 import cmp
from defs._yb15 import track
from defs._yb32 import lines_abc, towers, nobreak
import svg

TF = choices(["True", "False"])
OPS = lambda: choices(["add +", "subtract −", "double", "half"])
BAR = lambda w, p: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": p, "unit": "cm"}
CMPT = lambda a, b: {"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": a}, {"label": "B", "value": b}], "diff": "?", "unit": "cm"}
CU = lambda n: {"k": "cube", "count": n}

L = dict(
    id="G1_Four_operations_with_lengths_and_heights", warm_h=30, check_h=46,
    tools=["barmodel", "ruler", "cube", "numberline"],
    grade="Grade 1",
    title="Four operations with lengths and heights",
    ican="I can add, subtract, double and halve lengths. I write cm on my answer.",
    ccss="1.MD.A.1, 2.MD.B.5",
    wrm="WRM Year 2 · Spring Block 3 · Step 5",
    student_intro="In this lesson we will add, subtract, double and halve lengths. The answer keeps the unit cm.",
    warm4=[
        W(big("Double 6 ="), "12", "Double 6 = ___", "Doubles", "fluency", calc=True),
        W(f'Circle the shortest line.{vis(lines_abc([6, 3, 8], unit=30))}{choices(["A", "B", "C"])}', "B",
          "Which line is the shortest?", "Order lengths", "last week"),
        W(f'Count in 5s.{vis(track(["5", "10", "15", ""], w=74, h=60, fs=28))}', "20", "Count in 5s: 5, 10, 15, ___",
          "Count in 5s", "last month"),
        W(big("37 − 12 ="), "25", "37 − 12 = ___", "Subtract", "last term", calc=True),
    ],
    prereq=[
        dict(q=big("50 + 30 ="), a="80", slide="50 + 30 = ___", calc=True),
        dict(q=big("6 ÷ 2 ="), a="3", slide="Half of 6: 6 ÷ 2 = ___", calc=True),
        dict(q=big("3 × 5 ="), a="15", slide="3 × 5 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("altogether", "all the lengths together"), ("difference", "how much longer: subtract"), ("half", "2 equal parts: share by 2")],
        svg=svg.bar_model([50, 30], whole="?", unit=4.6, h=56, fs=26),
        rule="Read the words. Put together: add. Compare: find the gap, subtract. Double: × 2. Half: ÷ 2. Write cm.",
        stem="It says ___, so I ___. The answer is ___ cm.",
    ),
    ido=[
        dict(prompt="A ribbon is cut into 2 pieces: 50 cm and 30 cm. How long was the ribbon?", wide=True,
             svg=svg.bar_model([50, 30], whole="?", unit=4.6, h=56, fs=26), work=fr(f"50 + 30 = {BOX} cm"), a="80 cm",
             notes="SAY: “The 2 pieces make the whole ribbon. Join the parts: add.” 50 + 30 = 80 cm. “Write cm.”"),
        dict(prompt="Tower A is 7 cm tall. Tower B is 3 cm tall. How much taller is A?", wide=True,
             svg=cmp("B", "3 cm", "A", "7 cm", diff="?", W=380, wa=3, wb=7, lw=40), work=fr(f"7 − 3 = {BOX} cm"), a="4 cm",
             notes="Point to the gap. SAY: “How much taller means the difference. We subtract.” 7 − 3 = 4 cm."),
        dict(prompt="A tower has 3 cubes. Each cube is 5 cm tall. How tall is the tower?", wide=True,
             svg=towers([3], letters=" ", unit=50, w=90, lab=None), work=fr(f"5 + 5 + 5 = {BOX} cm") + fr(f"3 × 5 = {BOX} cm"), a="15 cm",
             notes="Count in 5s up the tower: 5, 10, 15. SAY: “3 equal parts of 5 cm: 3 × 5 = 15 cm.”"),
    ],
    wedo=[
        dict(prompt="Brick A is 10 cm long. Brick B is 6 cm long. How much longer is A?", wide=True,
             svg=cmp("B", "6 cm", "A", "10 cm", diff="?", W=380, wa=6, wb=10, lw=40), work=fr(f"{BOX} cm"), a="4 cm",
             notes="Partners find the gap: 10 − 6 = 4 cm."),
        dict(prompt="Dawood's card is 12 cm tall. Majid's card is half as tall. How tall is Majid's card?", work=fr(f"{BOX} cm"), a="6 cm",
             notes="Fold a 12 cm strip in half. Half of 12 is 6. SAY: “Half: 2 equal parts.”"),
        dict(prompt="A plant is 8 cm tall. It grows to double the height. How tall is it now?", work=fr(f"{BOX} cm"), a="16 cm",
             notes="Double means 2 times: 8 + 8 = 16 cm."),
        dict(prompt="A wall is 12 cm tall. It has 6 equal blocks. How tall is each block?", svg=towers([6], letters=" ", unit=26, w=80),
             work=fr(f"12 ÷ 6 = {BOX} cm"), a="2 cm",
             notes="Share 12 cm into 6 equal parts: 2 cm each. Check: 2 + 2 + 2 + 2 + 2 + 2 = 12."),
    ],
    youdo=[
        dict(stars=1, prompt="A rope is 20 cm and 40 cm. Find the length altogether.", wide=True,
             svg=svg.bar_model([20, 40], whole="?", unit=5, h=54, fs=26), work=fr(f"20 + 40 = {BOX} cm"), a="60 cm"),
        dict(stars=1, prompt="Pencil A is 15 cm. Pencil B is 9 cm. Find the difference.", wide=True,
             svg=cmp("B", "9 cm", "A", "15 cm", diff="?", W=380, wa=9, wb=15, lw=40), work=fr(f"15 − 9 = {BOX} cm"), a="6 cm"),
        dict(stars=1, prompt="Double 7 cm.", work=big(f"Double 7 cm = {BOX} cm"), a="14 cm", calc=False),
        dict(stars=2, prompt="Find half of 18 cm.", work=big(f"Half of 18 cm = {BOX} cm"), a="9 cm", calc=False),
        dict(stars=2, prompt="Ali's stick is 12 cm. Sara's stick is 20 cm. How much longer is Sara's stick? Circle what you do.",
             work=OPS() + fr(f"{BOX} cm"), a="subtract: 20 − 12 = 8 cm"),
        dict(stars=2, prompt="True or false?", work=big("4 cubes of 5 cm make 20 cm.") + TF, a="True: 5 + 5 + 5 + 5 = 20"),
        dict(stars=3, work=True, multistep=True,
             prompt="Dawood's card is 12 cm tall. Majid's card is half as tall as Dawood's. Amal's card is 3 cm taller than Dawood's. What is the difference between Majid's card and Amal's card?",
             a="Majid 6 cm · Amal 15 cm · 15 − 6 = 9 cm"),
        dict(stars=3, work=True, multistep=True,
             prompt="Two ribbons are 1 m long altogether. One ribbon is 38 cm. How long is the other ribbon?",
             a="1 m = 100 cm · 100 − 38 = 62 cm"),
    ],
    exit=[
        dict(wide=True, prompt="A ribbon is 45 cm. Another is 30 cm. Find the length altogether.", work=fr(f"45 + 30 = {BOX} cm"), a="75 cm"),
        dict(wide=True, prompt="Tower A is 20 cm. Tower B is 14 cm. How much taller is A?", work=fr(f"{BOX} cm"), a="6 cm"),
    ],
)
nobreak(L)

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 3 · Step 5 · Four operations with lengths and heights"
L["guide_url"] = "https://drive.google.com/file/d/1Adk41R1dqRW83mUaWQ4rIGvXF-Vv2VW1/view"
L["guide"] = guide(
    one="Lengths and heights can be added, subtracted, doubled, halved, multiplied and divided like numbers; the unit stays the same: “It says ___, so I ___. The answer is ___ cm.”",
    dnm="choose the operation from the bar, not from one word (Put together, Compare; double; half; each equal part: divide) and write cm on every answer.",
    model="A bar model: the whole on top, the parts below; comparison bars where the gap is the difference; cube towers for equal parts.",
    avoid="Column methods. Mixing m and cm without changing (1 m = 100 cm).",
    strands=["doubles", "order lengths", "count in 5s", "subtract"],
    checks=["50 + 30 = 80.", "Half of 6 = 3.", "3 × 5 = 15."],
    gate="if doubling and halving small numbers is not secure, build 6 cubes, copy it (double), split it in 2 (half) first.",
    vocab=[("altogether", "all the parts together"), ("difference", "how much longer: subtract"), ("half", "2 equal parts")],
    words=["“What does the question ask? Find the key word.”", "“Draw a bar. What do we know? What is missing?”",
           "“It says difference, so I subtract.”", "“Write cm on your answer.”"],
    routine="Read it, underline the key word, draw a bar, choose the operation, work it out, write cm. Choral, partner, alone.",
    route=["Ribbon 50 cm + 30 cm: join the parts.", "Towers 7 cm and 3 cm: the gap is the difference.", "Tower of 3 cubes of 5 cm: 3 × 5."],
    ido_watch=["<b>Adds for “how much taller”</b>: “Point to the gap. That is what we find.”", "<b>Drops the cm</b>: “cm in, cm out.”"],
    talk="Partner A finds the key word and says the operation, partner B works it out and says the stem.",
    wedo_watch=["<b>Half and double mixed up</b>: “Is Majid's card bigger or smaller than Dawood's?”", "<b>Divide shown as subtract</b> (12 − 6): “6 equal blocks.”"],
    stuck="Act it out: paper strips for parts, cubes for towers. Then draw the bar.",
    indep="Check every student's first ★ problem within 2 minutes. Rulers, cubes and paper strips on the tables.",
    skip="Protect: one-step add and subtract with cm. Leave the 2-step card and ribbon problems until one step is secure.",
    exits=["45 + 30 = 75 cm. Shows: adds for altogether.", "20 − 14 = 6 cm. Shows: subtracts for how much taller."],
    show="“Asma says the difference between 9 cm and 5 cm is 14 cm.” What went wrong? (She added. 9 − 5 = 4 cm.)",
    stems="“It says ___, so I ___.” · “The answer is ___ cm.”",
    support="Paper strips, cubes, rulers, a key word card (altogether +, difference −, double × 2, half ÷ 2).")
L["warm_guide"] = warm_guide(["doubles", "order lengths", "count in 5s", "subtract"],
                             "Read the boxes aloud. Have cubes and a number line to 50 on the table.")
L["learn_guide"] = gd(intro="In this lesson we will add, subtract, double and halve lengths.",
    point="A length is a number with a unit. We use the same operations as with numbers, and the unit stays cm.",
    ell="Pre-teach altogether, difference, half with strips: join two strips (altogether), hold two side by side (difference), fold one (half).",
    student="“It says ___, so I ___. The answer is ___ cm.” Choral, partner, alone.",
    tier2="Act out each word with paper strips before the bar model.",
    watch="Students who add every time. Response: “Read the key word. Is it altogether or difference?”")

finish(L, {
    "prereq": [
        N("In this problem we add 50 and 30.", "5 tens and 3 tens are 8 tens: 80.", ["5 tens + 3 tens.", "8 tens.", "Write 80."], "Frame: “50 add 30 is ___.”",
          "Count rods: 5 and 3.", "Writing 53. Response: “Tens add tens.”", tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10}],
          stuck="Gate: if adding tens is not secure, use rods first."),
        N("In this problem we find half of 6: 6 ÷ 2.", "Half means 2 equal parts: 6 shared into 2 is 3 each.", ["6 cubes.", "Share into 2 groups.", "3 in each."],
          "Frame: “Half of 6 is ___.”", "Share 6 cubes onto 2 plates.", "Writing 12 (doubles). Response: “Half is smaller.”", tools=[CU(6)]),
        N("In this problem we find 3 × 5.", "3 groups of 5: 5, 10, 15.", ["Count in 5s 3 times.", "5, 10, 15.", "Write 15."], "Frame: “3 fives are ___.”",
          "3 towers of 5 cubes.", "Writing 8 (adds). Response: “3 groups of 5.”", tools=[CU(15)]),
    ],
    "ido": [
        N("In this problem we find how long the ribbon was.", "The 2 pieces are the parts; the whole ribbon is both together: 50 + 30 = 80 cm.",
          ["The pieces are the parts.", "Join them: add.", "50 + 30 = 80.", "Write 80 cm."], "Act out cutting a strip. Frame: “The ribbon was ___ cm.”",
          "Two paper strips joined end to end.", "Subtracting (20). Response: “Was the ribbon longer or shorter before?”", tools=[BAR("?", [50, 30])],
          say="“Join the parts.”", student="“It says the whole ribbon, so I add. The answer is 80 cm.”"),
        N("In this problem we find how much taller tower A is.", "Line the towers up: the gap above B is the difference: 7 − 3 = 4 cm.",
          ["Find the gap.", "Compare: find the gap, subtract.", "7 − 3 = 4.", "Write 4 cm."], "Frame: “A is ___ cm taller.”",
          "Cube towers of 7 and 3 side by side.", "Adding (10). Response: “Point to the gap.”", tools=[CMPT(7, 3)], student="“It says how much taller, so I subtract.”"),
        N("In this problem we find the height of a tower of 3 cubes.", "3 equal cubes of 5 cm: 5 + 5 + 5 = 3 × 5 = 15 cm.",
          ["Each cube is 5 cm.", "Count in 5s: 5, 10, 15.", "Write 15 cm."], "Frame: “3 cubes of 5 cm is ___ cm.”", "Point and count in 5s.",
          "Writing 8 (3 + 5). Response: “Count in 5s.”", tools=[CU(3)]),
    ],
    "wedo": [
        N("In this problem we find how much longer brick A is.", "The gap is the difference: 10 − 6 = 4 cm.", ["Find the gap.", "10 − 6 = 4.", "Write 4 cm."],
          "Partners say the stem.", "Cube trains of 10 and 6.", "Writing 16. Response: “Longer by how much? Subtract.”", tools=[CMPT(10, 6)]),
        N("In this problem we find half of 12 cm.", "Half as tall: 2 equal parts of 12: 6 cm.", ["Half means ÷ 2.", "12 ÷ 2 = 6.", "Write 6 cm."],
          "Fold a strip. Frame: “Half of 12 is ___.”", "Fold a 12 cm strip.", "Writing 24 (doubles). Response: “Half is smaller.”", tools=[CU(12)]),
        N("In this problem we double 8 cm.", "Double means 2 times: 8 + 8 = 16 cm.", ["Double: × 2.", "8 + 8 = 16.", "Write 16 cm."],
          "Frame: “Double 8 is ___.”", "Two towers of 8.", "Writing 4 (halves). Response: “Double is bigger.”", tools=[CU(16)]),
        N("In this problem we share 12 cm into 6 equal blocks.", "Each equal part: 12 ÷ 6 = 2 cm.", ["6 equal blocks.", "12 ÷ 6 = 2.", "Write 2 cm."],
          "Frame: “Each block is ___ cm.”", "Share 12 cubes into 6 piles.", "Writing 6 (12 − 6). Response: “6 equal blocks: share.”", tools=[CU(12)]),
    ],
    "youdo": [
        N("In this problem we add 20 cm and 40 cm.", "Altogether: join the parts: 60 cm.", ["1. Put together: add.", "2. 20 + 40 = 60.", "3. Write 60 cm."],
          "Frame: “Altogether it is ___ cm.”", "Rods: 2 and 4.", "Writing 20. Response: “Join, do not take away.”", tell="“Look for the key word.”", tools=[BAR("?", [20, 40])]),
        N("In this problem we find the difference between 15 cm and 9 cm.", "The gap is 15 − 9 = 6 cm.", ["1. Difference: subtract.", "2. 15 − 9 = 6.", "3. Write 6 cm."],
          "Frame: “The difference is ___ cm.”", "Count on from 9 to 15.", "Writing 24. Response: “Difference means the gap.”", tell="“Write cm.”", tools=[CMPT(15, 9)]),
        N("In this problem we double 7 cm.", "7 + 7 = 14 cm.", ["1. Double: 2 times.", "2. 7 + 7 = 14.", "3. Write 14 cm."], "Frame: “Double 7 is ___.”",
          "Two towers of 7.", "Writing 9 (7 + 2). Response: “Double: add it again.”", tell="“Double means 2 of them.”", tools=[CU(14)]),
        N("In this problem we find half of 18 cm.", "18 shared into 2: 9 cm.", ["1. Half: 2 equal parts.", "2. 18 ÷ 2 = 9.", "3. Write 9 cm."], "Frame: “Half of 18 is ___.”",
          "Share 18 cubes.", "Writing 36. Response: “Half is smaller.”", tell="“Half: share into 2.”", tools=[CU(18)]),
        N("In this problem we choose the operation and solve.", "How much longer is a difference, so subtract: 20 − 12 = 8 cm.", ["1. Find the key words.", "2. Circle subtract.", "3. 20 − 12 = 8 cm."],
          "Frame: “It says how much longer, so I subtract.”", "Cube trains of 12 and 20.", "Circling add. Response: “Longer by how much?”",
          tell="“Choose first. Then work it out.”", tools=[CMPT(20, 12)], reveals="Chooses the operation from the words."),
        N("In this problem we decide true or false: 4 cubes of 5 cm make 20 cm.", "5 + 5 + 5 + 5 = 20. True.", ["1. Count in 5s 4 times.", "2. 20.", "3. Circle True."],
          "Frame: “It is true because ___.”", "4 towers of 5 cubes.", "Circling False (4 + 5 = 9). Response: “4 groups of 5.”", tell="“Work it out first.”", tools=[CU(20)]),
        N("In this problem we solve a 2-step card problem.", "Majid: half of 12 = 6 cm. Amal: 12 + 3 = 15 cm. Difference: 15 − 6 = 9 cm.",
          ["1. Majid: half of 12 = 6.", "2. Amal: 12 + 3 = 15.", "3. 15 − 6 = 9 cm."], "Read one sentence at a time. Draw each card.",
          "Draw 3 bars on the grid.", "Stopping after one step. Response: “Find Majid and Amal, then the difference.”",
          tell="“Find each card. Then the difference.”", tools=[CMPT(15, 6)], reveals="Solves a multi-step length problem."),
        N("In this problem we find the other ribbon.", "1 m = 100 cm. 100 − 38 = 62 cm.", ["1. 1 m = 100 cm.", "2. 100 − 38 = 62.", "3. Write 62 cm."],
          "Frame: “The other ribbon is ___ cm.”", "Bar: whole 100, part 38.", "Writing 1 − 38. Response: “Change 1 m to cm first.”",
          tell="“Change 1 m to cm first.”", tools=[BAR(100, [38, "?"])], reveals="Converts, then finds a missing part."),
    ],
    "exit": [
        N("In this problem we find the length altogether.", "45 + 30 = 75 cm.", ["Put together: add.", "75 cm."], "Read the prompt aloud once.", "No help: this is the check.",
          "Subtracting. Note it.", tools=[BAR("?", [45, 30])], reveals="Adds lengths."),
        N("In this problem we find how much taller A is.", "20 − 14 = 6 cm.", ["Taller: subtract.", "6 cm."], "Frame: “A is ___ cm taller.”", "Cubes allowed.",
          "Adding (34). Note it.", tools=[CMPT(20, 14)], reveals="Subtracts to find a difference."),
    ],
})


# ---- 27 Nov (content gaps): Visual / concrete support on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, HUND, EQG, COL, BARPW, BARCMP, RULER, UM  # noqa: E402
_CUBES = lambda n, each=5: {"k": "unitmeasure", "mode": "height", "unit": "cubes", "items": [{"name": "tower", "len": n, "color": "blue"}]}


def _cmp(a, av, b, bv, word="longer"):
    return S([f"Make cube trains of {av} and {bv} (1 cube is 1 cm).", "Line up the ends.", f"Count the extra cubes: {av - bv}."], [f"Draw 2 bars: {av} and {bv}.", f"The gap is {av - bv} cm."],
             f"“How much {word}? Find the difference: {av} − {bv} = {av - bv}.”", [BARCMP(a, av, b, bv, unit="cm"), NL(0, max(av, 10) + 2, [bv, av, f"+{av - bv}"])])


def _join(a, b):
    return S([f"Cut strips of {a} cm and {b} cm (or use rods of 10).", "Lay them end to end.", f"Measure the whole: {a + b} cm."], ["Draw 2 bars end to end.", f"The whole bar is {a} + {b} = {a + b}."],
             "“Put together: add the parts.”", [BARPW("?", [a, b], "cm"), BUN(a + b)])


add_support(L, {
    "prereq": [
        S(["Put out 5 rods and 3 rods.", "Count in 10s: 80."], ["Draw a number line in 10s.", "Start at 50. Jump 3 tens: 80."], "“5 tens and 3 tens is 8 tens.”",
          [BUN(80), NL(0, 100, [50, 80, "+30"], step=10, labels="all")]),
        S(["Make a train of 6 cubes.", "Break it into 2 equal trains: 3 and 3."], ["Draw 6 cubes. Split them into 2 equal groups."], "“Half of 6 is 3.”", [EQG(2, 3, total=6)]),
        S(["Make 3 trains of 5 cubes.", "Count in 5s: 5, 10, 15."], ["Draw 3 groups of 5.", "Count in 5s."], "“3 groups of 5 is 15.”", [EQG(3, 5, total=15)]),
    ],
    "ido": [
        _join(50, 30),
        S(["Build towers of 7 and 3 cubes (1 cube is 1 cm).", "Stand them side by side.", "Count the extra cubes on A: 4."], ["Draw 2 towers on one base line.", "The gap at the top is 4."],
          "“How much taller? Find the difference.”", [BARCMP("A", 7, "B", 3, unit="cm"), UM([("A", 7, "red"), ("B", 3, "blue")], mode="height")]),
        S(["Stack 3 blocks. Say 5 cm for each.", "Count in 5s: 5, 10, 15."], ["Draw 3 boxes in a tower. Write 5 cm in each.", "5 + 5 + 5 = 15."], "“3 groups of 5 cm is 15 cm.”",
          [EQG(3, 5, total=15), NL(0, 15, [0, 5, "5"], [5, 10, "5"], [10, 15, "5"], step=5, labels="all")]),
    ],
    "wedo": [
        _cmp("A", 10, "B", 6),
        S(["Make a train of 12 cubes (Dawood).", "Break it into 2 equal trains: 6 and 6.", "Majid's card is 1 of them: 6 cm."], ["Draw a bar of 12 in 2 equal parts.", "1 part is 6."],
          "“Half as tall: share into 2 equal parts.”", [EQG(2, 6, total=12), {"k": "barmodel", "mode": "share", "total": 12, "groups": 2, "each": 6}]),
        S(["Make a train of 8 cubes.", "Make another 8. Join them: 16."], ["Draw a bar of 8. Draw another 8 next to it.", "8 + 8 = 16."], "“Double means 2 of the same.”", [TF(8, 8), EQG(2, 8, total=16)]),
        S(["Make a train of 12 cubes.", "Share it into 6 equal blocks.", "Each block is 2 cubes: 2 cm."], ["Draw a bar of 12 in 6 equal parts.", "Count each part: 2."], "“12 shared into 6 equal parts: 2 each.”",
          [{"k": "barmodel", "mode": "share", "total": 12, "groups": 6, "each": 2}, EQG(6, 2, total=12)]),
    ],
    "youdo": [
        _join(20, 40),
        _cmp("A", 15, "B", 9),
        S(["Make a train of 7 cubes.", "Make another 7. Join them: 14."], ["Draw 2 bars of 7 end to end.", "7 + 7 = 14."], "“Double 7 cm is 14 cm.”", [TF(7, 7), EQG(2, 7, total=14)]),
        S(["Make a train of 18 cubes.", "Break it into 2 equal trains: 9 and 9."], ["Draw a bar of 18 in 2 equal parts.", "1 part is 9."], "“Half of 18 cm is 9 cm.”",
          [EQG(2, 9, total=18), {"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": 9}]),
        _cmp("Sara", 20, "Ali", 12),
        S(["Stack 4 blocks. Say 5 cm for each.", "Count in 5s: 5, 10, 15, 20."], ["Draw 4 boxes in a tower. Write 5 cm in each.", "5 + 5 + 5 + 5 = 20."], "“4 groups of 5 is 20. True.”",
          [EQG(4, 5, total=20), NL(0, 20, [0, 5, "5"], [5, 10, "5"], [10, 15, "5"], [15, 20, "5"], step=5, labels="all")]),
        S(["Make Dawood's card: 12 cubes.", "Majid: half of 12 is 6. Amal: 12 and 3 more is 15.", "Line up Majid and Amal: 9 extra."], ["Draw 3 bars: Dawood 12, Majid 6, Amal 15.", "Find the gap between Majid and Amal."],
          "“Find each card first. Then the difference.”", [BARCMP("Amal", 15, "Majid", 6, unit="cm"), NL(0, 16, [6, 15, "+9"])]),
        S(["Lay out a meter stick: 100 cm.", "Put a 38 cm strip at one end.", "Measure the rest: 62 cm."], ["Draw a bar of 100 cm.", "Mark 38. The other part is 100 − 38."],
          "“1 m is 100 cm. Take away the part you know.”", [BARPW(100, [38, "?"], "cm"), COL("-", 100, 38)]),
    ],
    "exit": [
        _join(45, 30),
        _cmp("A", 20, "B", 14, "taller"),
    ],
})

warm_guides(L, [
    W("In this box we double 6.", ["Double means 2 of the same.", "6 + 6.", "Write 12."], "Double 6 is 6 + 6 = 12.",
      "Frame: “Double 6 is ___.”", "Put 6 counters on each ten frame.", "Writing 66 or 8. Response: “Show 6 and 6 more. Count them.”", [TF(6, 6)],
      S(["Put 6 counters on each ten frame.", "Move 4 to fill the first frame: 10 and 2."], ["Draw 2 groups of 6 dots.", "Count: 12."], "“6 and 6 is 12.”", [TF(6, 6), EQG(2, 6, total=12)])),
    W("In this box we find the shortest line.", ["Look at where each line ends.", "Line B stops first.", "Circle B."], "Shortest means it has the least length.",
      "Frame: “Line B is the shortest.”", "Make cube trains of 6, 3 and 8.", "Circling C (the longest). Response: “Shortest means the least long.”",
      [UM([("A", 6, "red"), ("B", 3, "blue"), ("C", 8, "green")])],
      S(["Make cube trains of 6, 3 and 8.", "Line up the ends. Which stops first?"], ["Draw the 3 lines from one start line.", "The shortest stops first."], "“Shortest: B.”",
        [UM([("A", 6, "red"), ("B", 3, "blue"), ("C", 8, "green")])])),
    W("In this box we count in 5s.", ["Say 5, 10, 15.", "Add 5 each time.", "Next is 20."], "Counting in 5s: 5 more each time.",
      "Frame: “After 15 comes ___.”", "Count fingers on hands: 5 each.", "Writing 16. Response: “We count in 5s.”", [NL(0, 20, [0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], step=5, labels="all")],
      S(["Hold up hands one at a time.", "Count 5 fingers each: 5, 10, 15, 20."], ["Draw a number line in 5s.", "Jump 5 each time."], "“5 more each time.”", [HUND([5, 10, 15, 20])])),
    W("In this box we subtract 12 from 37.", ["Ones: 7 − 2 = 5.", "Tens: 3 − 1 = 2.", "Write 25."], "Subtract the ones, then the tens.",
      "Frame: “37 − 12 = ___.”", "Build 37 with rods and cubes.", "Writing 49 (added). Response: “Take away. The answer is less.”", [COL("-", 37, 12), BUN(37)],
      S(["Build 37 with rods and cubes.", "Take away 2 cubes, then 1 rod.", "Count: 25."], ["Draw 3 sticks and 7 dots.", "Cross out 2 dots and 1 stick. 25 left."], "“Ones first, then tens.”",
        [BUN(37), COL("-", 37, 12)])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Word problems with lengths in standard units are Grade 2 (2.MD.B.5)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'tenframe', 'count': 6, 'frames': 2, 'count2': 6}),
        dict(mode='point', prompt='Point to the shortest line.', at=2, correct_when='Points to B', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'items': [{'name': 'A', 'len': 6, 'color': 'red'}, {'name': 'B', 'len': 3, 'color': 'blue'}, {'name': 'C', 'len': 8, 'color': 'green'}]}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[15, 20, 25], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 37 − 12 with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): 25', tool={'k': 'bundles', 'tens': 3, 'ones': 7}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 50 + 30 with your number cards.', choices=[79, 80, 81], answer=80, correct_when='Shows 80 (the number cards): 80', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 6 ÷ 2 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'cube', 'count': 6}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 5 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'cube', 'count': 15}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 50 + 30 with your number cards.', choices=[79, 80, 81], answer=80, correct_when='Shows 80 (the number cards): 80 cm', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [50, 30], 'unit': 'cm'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 7 − 3 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'A', 'value': 7}, {'label': 'B', 'value': 3}], 'diff': '?', 'unit': 'cm'}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='5 + 5 + 5 = ___ cm, 3 × 5 = ___ cm', correct_when='Says 15 cm (or holds up the cards): 15 cm', tool={'k': 'cube', 'count': 3}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'A', 'value': 10}, {'label': 'B', 'value': 6}], 'diff': '?', 'unit': 'cm'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 cm', tool={'k': 'cube', 'count': 12}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16 cm', tool={'k': 'cube', 'count': 16}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 12 ÷ 6 on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 cm', tool={'k': 'cube', 'count': 12}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 20 + 40 with your number cards.', choices=[59, 60, 61], answer=60, correct_when='Shows 60 (the number cards): 60 cm', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [20, 40], 'unit': 'cm'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 15 − 9 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'A', 'value': 15}, {'label': 'B', 'value': 9}], 'diff': '?', 'unit': 'cm'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14 cm', tool={'k': 'cube', 'count': 14}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9 cm', tool={'k': 'cube', 'count': 18}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 after the steps: subtract: 20 − 12 = 8 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'A', 'value': 20}, {'label': 'B', 'value': 12}], 'diff': '?', 'unit': 'cm'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True: 5 + 5 + 5 + 5 = 20', tool={'k': 'cube', 'count': 20}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Majid ___ cm.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'Amal ___ cm.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': '___ − ... = ... cm.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': '15 − ___ = ... cm.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '15 − 6 = ___ cm.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}], correct_when='Says 6, 15, 15, 6 and 9 (or holds up the cards): Majid 6 cm · Amal 15 cm · 15 − 6 = 9 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'A', 'value': 15}, {'label': 'B', 'value': 6}], 'diff': '?', 'unit': 'cm'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ m = ... cm.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 m = ___ cm.', 'choices': [99, 100, 101], 'answer': 100, 'card': 'number'}, {'prompt': '___ − ... = ... cm.', 'choices': [99, 100, 101], 'answer': 100, 'card': 'number'}, {'prompt': '100 − ___ = ... cm.', 'choices': [37, 38, 39], 'answer': 38, 'card': 'number'}, {'prompt': '100 − 38 = ___ cm.', 'choices': [61, 62, 63], 'answer': 62, 'card': 'number'}], correct_when='Says 1, 100, 100, 38 and 62 (or holds up the cards): 1 m = 100 cm · 100 − 38 = 62 cm', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 100, 'parts': [38, '?'], 'unit': 'cm'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 + 30 with your number cards.', choices=[74, 75, 76], answer=75, correct_when='Shows 75 (the number cards): 75 cm', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [45, 30], 'unit': 'cm'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'A', 'value': 20}, {'label': 'B', 'value': 14}], 'diff': '?', 'unit': 'cm'}),
    ],
})

# ---------- L3 word problems (Tim, 11 Dec): Read, Circle, Draw, Write, Solve; G1 reads as a class echo; no key-word
# rules: the bar shows what to do ----------
import defs._wordprob as WP  # noqa: E402
_g = "g1"
WP.rcdws(L, {}, {
    ("ido", 0): dict(steps=WP.R(_g, "50 cm and 30 cm", "Draw a Put together bar.", "Write 50 + 30 = ?", "Solve: 50 + 30 = 80.",
                                "Check: 80 − 30 = 50.", "Why? Point to the whole.")),
    ("wedo", 1): dict(steps=WP.R(_g, "12 cm and half", "Draw a Times as many bar.", "Write 12 ÷ 2 = ?", "Solve: 12 ÷ 2 = 6.",
                                 "Check: 6 + 6 = 12.", "Why? Point to one bar.")),
    ("wedo", 2): dict(steps=WP.R(_g, "8 cm and double", "Draw a Times as many bar.", "Write 8 × 2 = ?", "Solve: 8 + 8 = 16.",
                                 "Check: 16 ÷ 2 = 8.", "Why? Point to one bar.")),
    ("youdo", 7): dict(steps=WP.mis(_g, 38, 100, "Put together", "1 m and 38 cm", ["1 m is 100 cm."])),
})
WP.learn(L, _g, "Read, Circle, Draw, Write, Solve.<br>? on the whole: add. Find the gap: subtract.<br>Double: × 2. Half: ÷ 2. Write cm.")
WP.vpics(L)
