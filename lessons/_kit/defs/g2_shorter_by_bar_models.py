"""G2 · Solve 'shorter by' problems using bar models. Custom CCSS lesson #20 (2.MD.B.5).
No White Rose step. Sources: the CCSS standard (add and subtract within 100 to solve word problems with lengths in the
same unit, using drawings such as drawings of rulers and equations with a symbol for the unknown), its EE M.EE.2.MD.5
("Increase or decrease length by adding or subtracting unit(s)."), MW4K "Length · 03 Measuring and Comparing Lengths"
(ideas only, redrawn). Pictures: comparison bars (shorter on top, the dashed gap is the difference, red ? = the
unknown) and two objects over one ruler."""
import re
from lessons import BOX, SBOX, choices, _gd, coins_svg
from defs._cc_b2 import (cmpb as cmp, measure_set, nl_arrow, frame, vis, pick, finish, sheet_guide, warm_guide)

PM = pick("+", "−")
UN = lambda u: "in" if u == "inches" else u
OP = lambda a, b, u: f'<p class="big">{a} {PM} {b} = ?</p>' + frame(f'? = {BOX} {UN(u)}')   # circle + or −
EQ = lambda e, u: f'<p class="big">{e}</p>' + frame(f'? = {BOX} {UN(u)}')
BAR = lambda a, b, d=None, u="": {"k": "barmodel", "mode": "compare", "bars": [{"label": a[0], "value": a[1]}, {"label": b[0], "value": b[1]}], "diff": "?", "unit": u, "answer": d}
NL = lambda a, b, j: {"k": "numberline", "from": a, "to": b, "step": 1, "labels": [a, b], "jumps": j}

# the shared nl_arrow clips its last label ("1000") at the right edge: widen the picture and write 1,000
NL1000 = re.sub(r'viewBox="0 0 (\d+) 80" width="\d+"', lambda m: f'viewBox="0 0 {int(m.group(1)) + 26} 80" width="{int(m.group(1)) + 26}"',
                nl_arrow(0, 1000, 100, 600, unit=34, label_every=5)).replace('>1000<', '>1,000<')

L = dict(
    id="G2_Solve_shorter_by_problems_bar_models", warm_h=30, check_h=46,
    tools=["numberline", "counters", "cube", "hundred"],
    grade="Grade 2",
    title="Solve 'shorter by' problems using bar models",
    ican="I can use a bar model to find how much shorter.",
    ccss="2.MD.B.5",
    wrm="Custom CCSS lesson · #20",
    student_intro="In this lesson we will draw bars to compare two lengths. We will find how much shorter one is.",
    warm4=[
        dict(q=f'Count the money.<div class="vis">{coins_svg([50, 25], grade="Grade 2")}</div><p class="frame">{BOX} dirhams</p>', a="75 dirhams", slide="Count the money: 50 dh, 25 dh. ___ dirhams", strand="Money", when="last term"),
        dict(q=f'<p class="big">10 × 6 = {SBOX}</p>', a="60", slide="10 × 6 = ___", strand="Multiply", when="last month", calc=True),
        dict(q=f'Write the number at the arrow.<div class="vis">{NL1000}</div><p class="big">{SBOX}</p>', a="600", slide="The number line goes from 0 to 1,000. Which number is the arrow at?", strand="Number line", when="last month"),
        dict(q=f'<p class="big">85 − 37 = {SBOX}</p>', a="48", slide="85 − 37 = ___", strand="Add and subtract", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'<p class="big">50 − 30 = {SBOX}</p>', a="20", slide="50 − 30 = ___", calc=True),
        dict(q=f'Circle the shorter length.{choices(["14 cm", "19 cm"])}', a="14 cm", slide="Which is shorter: 14 cm or 19 cm?"),
        dict(q=f'Find the gap.<div class="vis">{cmp("A", 6, "B", 10, W=170, h=40, lw=40, fs=24)}</div><p class="big">? = {SBOX}</p>', a="4", slide="Bar A is 6. Bar B is 10. How big is the gap?"),
    ],
    intro=dict(
        vocab=[("shorter", "has less length"), ("difference", "how much longer or shorter"), ("compare", "look at two lengths: which is longer, which is shorter")],
        svg=cmp("A", 21, "B", 30, diff=9),
        rule="Read, Circle, Draw, Write, Solve.<br>Draw a bar for each length.<br>The gap is the difference.",

        stem="The ___ is ___ cm shorter than the ___.",
    ),
    ido=[
        dict(prompt="The pencil is 18 cm. The crayon is 11 cm. Find how much shorter the crayon is.", svg=cmp("crayon", 11, "pencil", 18),
             work=EQ("18 − 11 = ?", "cm"), a="18 − 11 = ? · ? = 7 cm"),
        dict(prompt="The rope is 40 inches. The string is 12 inches shorter. Find the length of the string.",
             svg=cmp("string", "?", "rope", 40, diff=12, wa=28, wb=40), work=EQ("40 − 12 = ?", "inches"), a="40 − 12 = ? · ? = 28 inches"),
        dict(prompt="Find how much shorter the crayon is than the straw.", wide=True,
             svg=measure_set([("A", "straw", 8), ("B", "crayon", 3)], "in", n=9, ppu=40),
             work=EQ("8 − 3 = ?", "inches"), a="8 − 3 = ? · ? = 5 inches"),
    ],
    wedo=[
        dict(prompt="Hamad's ribbon is 27 cm. Mariam's ribbon is 43 cm. Find how much shorter Hamad's ribbon is.", svg=cmp("Hamad", 27, "Mariam", 43),
             work=OP(43, 27, "cm"), a="43 − 27 = ? · ? = 16 cm"),
        dict(prompt="Find how much shorter the eraser is than the pencil.", svg=measure_set([("A", "pencil", 7), ("B", "eraser", 3)], "in", n=8, ppu=40),
             work=OP(7, 3, "inches"), a="7 − 3 = ? · ? = 4 inches"),
        dict(prompt="The stick is 35 cm. The straw is 14 cm shorter. Find the length of the straw.",
             svg=cmp("straw", "?", "stick", 35, diff=14, wa=21, wb=35), work=OP(35, 14, "cm"), a="35 − 14 = ? · ? = 21 cm"),
        dict(prompt="The board is 90 cm. The strip is 55 cm. Write the lengths in the bars. Find how much shorter the strip is.",
             svg=cmp("strip", None, "board", None, wa=55, wb=90), work=OP(90, 55, "cm"), a="Bars: strip 55, board 90 · 90 − 55 = ? · ? = 35 cm"),
    ],
    youdo=[
        dict(stars=1, prompt="The eraser is 5 cm. The ruler is 12 cm. Find how much shorter the eraser is.", svg=cmp("eraser", 5, "ruler", 12),
             work=OP(12, 5, "cm"), a="12 − 5 = ? · ? = 7 cm"),
        dict(stars=1, prompt="Find how much shorter the crayon is than the ribbon.", svg=measure_set([("A", "ribbon", 6), ("B", "crayon", 4)], "in", n=7, ppu=40),
             work=OP(6, 4, "inches"), a="6 − 4 = ? · ? = 2 inches"),
        dict(stars=1, prompt="The blue ribbon is 40 cm. The green ribbon is 70 cm. Find how much shorter the blue ribbon is.", svg=cmp("blue", 40, "green", 70),
             work=OP(70, 40, "cm"), a="70 − 40 = ? · ? = 30 cm"),
        dict(stars=2, prompt="Sara's rope is 46 inches. Ali's rope is 83 inches. Find how much shorter Sara's rope is.", svg=cmp("Sara", 46, "Ali", 83),
             work=OP(83, 46, "inches"), a="83 − 46 = ? · ? = 37 inches"),
        dict(stars=2, prompt="The table is 64 inches. The bench is 25 inches shorter. Find the length of the bench.",
             svg=cmp("bench", "?", "table", 64, diff=25, wa=39, wb=64), work=OP(64, 25, "inches"), a="64 − 25 = ? · ? = 39 inches"),
        dict(stars=2, prompt="The poster is 75 cm. The card is 38 cm. Write the lengths in the bars. Find how much shorter the card is.",
             svg=cmp("card", None, "poster", None, wa=38, wb=75), work=OP(75, 38, "cm"), a="Bars: card 38, poster 75 · 75 − 38 = ? · ? = 37 cm"),
        dict(stars=3, prompt="The red ribbon is 52 cm. It is 16 cm shorter than the blue ribbon. Find the length of the blue ribbon.",
             svg=cmp("red", 52, "blue", "?", diff=16, wa=52, wb=68), work=OP(52, 16, "cm"), a="52 + 16 = ? · ? = 68 cm"),
        dict(stars=3, multistep=False, prompt="The crayon is 9 cm. The pencil is 19 cm. The marker is 14 cm. Find how much shorter the crayon is than the pencil.",
             svg=cmp("crayon", None, "pencil", None, wa=9, wb=19), work=OP(19, 9, "cm"), a="Bars: crayon 9, pencil 19 · 19 − 9 = ? · ? = 10 cm (the marker is not needed)"),
    ],
    exit=[
        dict(prompt="The white rope is 71 inches. The black rope is 36 inches. Find how much shorter the black rope is.",
             work=vis(cmp("black", 36, "white", 71)) + OP(71, 36, "inches"), a="71 − 36 = ? · ? = 35 inches"),
        dict(prompt="The stick is 58 cm. The straw is 24 cm shorter. Find the length of the straw.",
             svg=cmp("straw", "?", "stick", 58, diff=24, wa=34, wb=58), work=OP(58, 24, "cm"), a="58 − 24 = ? · ? = 34 cm"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 2.MD.B.5"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Draw two bars, find the dashed gap and write an equation with ?: longer − shorter = difference, or longer − difference = shorter: “The ___ is ___ cm shorter than the ___.”</p>
<div class="dnm"><b>Do not miss:</b> “shorter by” and “longer by” are the same gap; when the shorter length is the ?, subtract; when the longer length is the ?, add.</div>
<h4>Key model</h4><p>Comparison bars (shorter on top, longer below, dashed gap), and two objects over one ruler.</p>
<h4>Avoid</h4><p>“Shorter means subtract” as a key word (see the ★★★ red and blue ribbon). Mixed units in one problem.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: money, multiply by 10, number line to 1,000, subtract 2-digit numbers.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Subtract tens.</li><li>Find the shorter length.</li><li>Find the gap between two bars.</li></ul>
<div class="dnm"><b>Gate:</b> if the gap is not secure, build both bars with cubes and count the extra cubes.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>shorter</b> = has less length</li><li><b>difference</b> = how much longer or shorter</li><li><b>compare</b> = look at two lengths: which is longer, which is shorter</li></ul>
<h4>Teacher words</h4><ul><li>“Which bar is shorter? Where is the gap?”</li><li>“Is the ? the gap or a bar?”</li></ul>
<h4>Routine</h4><p>Read, draw two bars, put the ?, circle + or −, solve, check. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>The gap is the ?: subtract.</li><li>The shorter bar is the ?: subtract the gap from the longer bar.</li><li>Two objects on a ruler: subtract the lengths.</li></ol>
<h4>Watch for</h4><ul><li><b>Adds the two lengths</b>: “Is the ? the gap? Then subtract.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to the ?, B says “gap” or “bar” and circles + or −.</p>
<h4>Watch for</h4><ul><li><b>Puts the bigger number on the short bar</b>: “Which is shorter? Its bar is shorter.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Cubes and paper strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: find the gap with bars. Leave the ★★★ problems (the longer bar is the ?, extra numbers) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>71 − 36 = 35 inches. Shows: finds how much shorter.</li><li>58 − 24 = 34 cm. Shows: finds the shorter length.</li></ul>
<h4>Show call</h4><p>Show “The red ribbon is 16 cm shorter than the blue ribbon (52 cm)” with ? on red. Then swap the ? to blue. “What changes?”</p>""",
    "Sheet": sheet_guide("“The ___ is ___ cm shorter than the ___.” “The ? is the gap, so I subtract.”", "Cubes, paper strips, rulers, a number line to 100."),
}
L["warm_guide"] = warm_guide(["money", "multiply by 10", "number line to 1,000", "subtract 2-digit numbers"], "Give play coins for box 1, a 10s track for box 2 and base ten for box 4.")
L["learn_guide"] = _gd(
    intro="In this lesson we will draw bars to find how much shorter.",
    point="Two bars: the dashed gap is the difference, for “longer by” and “shorter by”.",
    ell="Pre-teach shorter, difference, compare with two paper strips. Frame: “The ___ is ___ cm shorter than the ___.”",
    student="“The ? is the gap, so I subtract.” Choral, partner, alone.",
    tier2="EE access (M.EE.2.MD.5, increase or decrease length by adding or subtracting units): build a cube train, take cubes off to make it shorter, count the cubes taken off.",
    watch="Students who subtract every time they read “shorter”. Response: “Where is the ?”")

finish(L, {
    "prereq": [
        dict(intro="We subtract tens.", point="50 is 5 tens and 30 is 3 tens: 5 tens − 3 tens = 2 tens = 20.",
             steps=["50 is 5 tens.", "Take away 3 tens.", "2 tens = 20."],
             ell="Frame: “50 − 30 = ___.”", tier2="Base ten: take away 3 rods.",
             watch="Writing 80. Response: “Take away, not add.”",
             stuck="Gate: if subtracting tens is not secure, use base ten every time."),
        dict(intro="We find the shorter length.", point="Same unit: the smaller number is shorter.",
             steps=["Both are in cm.", "14 is less than 19.", "Circle 14 cm."],
             ell="Frame: “___ is shorter.”", tier2="Show 14 and 19 on a ruler.",
             watch="Circling 19 cm. Response: “Which number is smaller?”"),
        dict(intro="We find the gap between two bars.", point="Both bars start at the same place, so the gap is the longer bar minus the shorter bar: 10 − 6 = 4.",
             steps=["Bar A is 6.", "Bar B is 10.", "Count on from 6 to 10: 4."],
             ell="Frame: “The gap is ___.”", tier2="Cube trains of 6 and 10; count the extra cubes.",
             watch="Writing 16 (adding). Response: “The gap is the extra bit only.”", tools=[BAR(("A", 6), ("B", 10), 4)]),
    ],
    "ido": [
        dict(intro="We compare a crayon and a pencil.", point="The gap is the difference: subtract.",
             steps=["Short bar: 11.", "Long bar: 18.", "The ? is the gap.", "18 − 11 = 7."],
             say="“Which is shorter? Where is the gap?”", student="“The crayon is 7 cm shorter than the pencil.”",
             ell="Pre-teach “shorter” with two strips. Frame: “The ___ is ___ cm shorter.”", tier2="Cube trains of 11 and 18 side by side.",
             watch="Writing 29 (adding). Response: “Is the ? a bar or the gap?”", tools=[BAR(("crayon", 11), ("pencil", 18), 7, "cm")]),
        dict(intro="We find the shorter length.", point="The short bar is the ?: 40 − 12 = 28.",
             steps=["Rope: 40.", "String is 12 shorter.", "40 − 12 = 28."],
             say="“Is the ? the gap or a bar?”", student="“The ? is the short bar. I subtract the gap.”",
             ell="Frame: “The string is ___ inches.”", tier2="Cube train of 40, take off 12.",
             watch="Writing 52 (adding). Response: “The string is shorter than the rope.”", tools=[BAR(("string", "?"), ("rope", 40), 28, "inches")]),
        dict(intro="We compare two objects on one ruler.", point="Read both lengths, then subtract.",
             steps=["Straw: 8 inches.", "Crayon: 3 inches.", "8 − 3 = 5."],
             say="“Count the inches from the crayon's end to the straw's end.”", student="“The crayon is 5 inches shorter.”",
             ell="Frame: “The ___ is ___ inches shorter than the ___.”", tier2="Count the inch spaces between the two red lines.",
             watch="Writing 3 (the crayon's length). Response: “How much shorter: the gap only.”", tools=[NL(0, 9, [[3, 8, "+5"]])]),
    ],
    "wedo": [
        dict(intro="We compare two ribbons.", point="Same start, so the dashed gap is how much shorter: 43 − 27 = 16.",
             steps=["Find the gap.", "Circle −.", "43 − 27 = 16."],
             ell="Partners: A points to the gap, B circles + or −.", tier2="Count on from 27 to 43 on a number line.",
             watch="Writing 70. Response: “The ? is the gap. Subtract.”", tools=[BAR(("Hamad", 27), ("Mariam", 43), 16, "cm")]),
        dict(intro="We compare two objects on a ruler.", point="Both objects start at 0, so the difference of the ends is how much shorter: 7 − 3 = 4.",
             steps=["Pencil: 7.", "Eraser: 3.", "7 − 3 = 4."],
             ell="Frame: “The eraser is ___ inches shorter.”", tier2="Count the spaces between the red lines.",
             watch="Writing 3. Response: “How much shorter, not how long.”", tools=[NL(0, 8, [[3, 7, "+4"]])]),
        dict(intro="We find the shorter straw.", point="The straw bar is the stick bar minus the gap, so subtract: 35 − 14 = 21.",
             steps=["Stick: 35.", "Straw is 14 shorter.", "Subtract: 35 − 14."],
             ell="Frame: “The straw is ___ cm.”", tier2="Base ten: 35, take away 14.",
             watch="Writing 49. Response: “The straw is shorter than 35.”", tools=[BAR(("straw", "?"), ("stick", 35), 21, "cm")]),
        dict(intro="We fill the bars, then compare.", point="The shorter object gets the shorter bar; the dashed gap is how much shorter: 90 − 55 = 35.",
             steps=["Write 55 in the strip bar.", "Write 90 in the board bar.", "Subtract."],
             ell="Frame: “The strip is ___ cm shorter.”", tier2="Number cards 55 and 90 to place.",
             watch="Writing 45. Response: “Count on from 55: +5 to 60, +30 to 90.”", tools=[BAR(("strip", 55), ("board", 90), 35, "cm")]),
    ],
    "youdo": [
        dict(intro="Compare the eraser and the ruler.", point="Same start, so the dashed gap is how much shorter: 12 − 5 = 7.",
             steps=["1. Find the gap.", "2. Circle −.", "3. Write cm."],
             tell="“The ? is the gap. Subtract.”", ell="Frame: “The eraser is ___ cm shorter.”",
             tier2="Cube trains of 5 and 12.", watch="Writing 17. Response: “Is the ? a bar?”", tools=[BAR(("eraser", 5), ("ruler", 12), 7, "cm")]),
        dict(intro="Compare two objects on a ruler.", point="Both objects start at 0, so the difference of the ends is how much shorter: 6 − 4 = 2.",
             steps=["1. Read each length.", "2. Circle −.", "3. Write in."],
             tell="“Read where each object ends.”", ell="Frame: “The crayon is ___ inches shorter.”",
             tier2="Count the spaces between the red lines.", watch="Writing 4. Response: “How much shorter?”", tools=[NL(0, 7, [[4, 6, "+2"]])]),
        dict(intro="Compare two ribbons.", point="Same start, so the dashed gap is how much shorter: 70 − 40 = 30.",
             steps=["1. Find the gap.", "2. Subtract tens.", "3. Write cm."],
             tell="“Count back in tens.”", ell="Frame: “The blue ribbon is ___ cm shorter.”",
             tier2="Base ten rods.", watch="Writing 110. Response: “Subtract to find the gap.”", tools=[BAR(("blue", 40), ("green", 70), 30, "cm")]),
        dict(intro="Compare two ropes.", point="Same start, so the dashed gap is how much shorter: 83 − 46 = 37.",
             steps=["1. Circle −.", "2. Subtract: 83 − 46.", "3. Check: 46 + 37 = 83."],
             tell="“Exchange a ten if you need to.”", ell="Frame: “Sara's rope is ___ inches shorter.”",
             tier2="Count on from 46: +4 to 50, +33 to 83.", watch="Writing 43 (6 − 3 and 8 − 4). Response: “Count on from 46 to check.”",
             tools=[BAR(("Sara", 46), ("Ali", 83), 37, "inches")]),
        dict(intro="Find the length of the bench.", point="The bench bar is the table bar minus the gap, so subtract: 64 − 25 = 39.",
             steps=["1. The bench is the ? bar.", "2. It is 25 shorter than 64.", "3. Subtract."],
             tell="“The bench is shorter than the table.”", ell="Frame: “The bench is ___ inches.”",
             tier2="Base ten: 64, take away 25.", watch="Writing 89. Response: “Shorter: the bench is less than 64.”", tools=[BAR(("bench", "?"), ("table", 64), 39, "inches")]),
        dict(intro="Fill the bars, then compare.", point="The shorter object gets the shorter bar; the dashed gap is how much shorter: 75 − 38 = 37.",
             steps=["1. Write 38 in the card bar.", "2. Write 75 in the poster bar.", "3. Subtract."],
             tell="“The shorter object gets the shorter bar.”", ell="Frame: “The card is ___ cm shorter.”",
             tier2="Number cards 38 and 75 to place.", watch="Writing 43. Response: “Exchange a ten: 75 is 6 tens 15 ones.”",
             tools=[BAR(("card", 38), ("poster", 75), 37, "cm")]),
        dict(intro="Find the blue ribbon.", point="Red is 16 shorter, so blue is red plus the gap: blue is the long bar, so add: 52 + 16 = 68.",
             steps=["1. Red is 52.", "2. Red is shorter, so blue is longer.", "3. Add: 52 + 16."],
             tell="“Careful: the ? is the long bar.”", ell="Frame: “The blue ribbon is ___ cm.”",
             tier2="Cube train of 52, add 16.", watch="Writing 36 (subtracting). Response: “Is blue longer or shorter than red?”",
             tools=[BAR(("red", 52), ("blue", "?"), 68, "cm")], reveals="Chooses the operation from the bars, not the word."),
        dict(intro="Compare the crayon and the pencil.", point="Only the crayon and the pencil are compared, so the marker is extra; the gap is 19 − 9 = 10.",
             steps=["1. Cross out the marker.", "2. Write 9 and 19 in the bars.", "3. Subtract."],
             tell="“Use only the crayon and the pencil.”", ell="Frame: “The crayon is ___ cm shorter.”",
             tier2="Cover the marker sentence.", watch="Using 14. Response: “Which two objects does the question name?”",
             tools=[BAR(("crayon", 9), ("pencil", 19), 10, "cm")], reveals="Picks the numbers the question needs."),
    ],
    "exit": [
        dict(intro="Compare two ropes.", point="Same start, so the dashed gap is how much shorter: 71 − 36 = 35.",
             ell="Read aloud. Point to “shorter”.", tier2="Allow cubes or a number line.",
             watch="Writing 107. Response: “The ? is the gap.”", reveals="Finds how much shorter.", tools=[BAR(("black", 36), ("white", 71), 35, "inches")]),
        dict(intro="Find the straw's length.", point="The straw bar is the stick bar minus the gap, so subtract: 58 − 24 = 34.",
             ell="Frame: “The straw is ___ cm.”", tier2="Allow base ten.",
             watch="Writing 82. Response: “The straw is shorter than the stick.”", reveals="Finds the shorter length.",
             tools=[BAR(("straw", "?"), ("stick", 58), 34, "cm")]),
    ],
})


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W, warm, NL, BUN, CMP, COL, EQ, MONEY, PV

_U = {"cm": "cm", "in": "inches"}


def _diff(sn, s, ln, l, u):
    d = l - s
    return S([f"Cut a strip of {s} {_U[u]} ({sn}) and a strip of {l} {_U[u]} ({ln}).", "Line up the ends on the left.", f"The {sn} is shorter. Measure the gap: {d} {_U[u]}."],
             [f"Draw a bar of {l} and a bar of {s} from the same start.", f"The gap is {l} − {s} = {d}."], "“How much shorter: find the gap. Subtract.”",
             [CMP(sn, s, ln, l, _U[u], answer=d), NL(0, l + 2 if l < 20 else (l // 10 + 1) * 10, 1 if l < 20 else 5, labels=[0, s, l], jumps=[[s, l, f"+{d}"]])])


def _less(ln, l, sn, by, u):
    s = l - by
    return S([f"Cut a strip of {l} {_U[u]} for the {ln}.", f"Cut off {by} {_U[u]}. The part left is the {sn}: {s}."],
             [f"Draw the {ln} bar: {l}. Draw the {sn} bar {by} shorter.", f"{l} − {by} = {s}."], "“Shorter than: take the extra part away. Subtract.”",
             [CMP(sn, "?", ln, l, _U[u], answer=s), COL("-", l, by)])


sup(L, {
    "prereq": [
        S(["Build 50 with 5 rods. Take away 3 rods: 20."], ["Jump back 3 tens from 50 on a number line: 40, 30, 20."], "“5 tens take away 3 tens is 2 tens.”",
          [BUN(50), NL(0, 50, 10, jumps=[[50, 20, "−30"]])]),
        S(["Cut strips of 14 cm and 19 cm. Line up the ends.", "14 cm does not reach as far: it is shorter."], ["Draw 2 bars from the same start. The 14 bar is shorter."],
          "“Line up the ends. The shorter one stops first.”", [CMP("14 cm", 14, "19 cm", 19, "cm", answer=5)]),
        S(["Make towers of 6 and 10 cubes. Stand them side by side.", "Count the cubes in the gap: 4."], ["Draw bars of 6 and 10. The gap is 10 − 6 = 4."],
          "“The gap is the difference.”", [CMP("A", 6, "B", 10, answer=4), NL(0, 10, jumps=[[6, 10, "+4"]])]),
    ],
    "ido": [_diff("crayon", 11, "pencil", 18, "cm"), _less("rope", 40, "string", 12, "in"), _diff("crayon", 3, "straw", 8, "in")],
    "wedo": [_diff("Hamad’s ribbon", 27, "Mariam’s ribbon", 43, "cm"), _diff("eraser", 3, "pencil", 7, "in"), _less("stick", 35, "straw", 14, "cm"),
             _diff("strip", 55, "board", 90, "cm")],
    "youdo": [_diff("eraser", 5, "ruler", 12, "cm"), _diff("crayon", 4, "ribbon", 6, "in"), _diff("blue ribbon", 40, "green ribbon", 70, "cm"),
              _diff("Sara’s rope", 46, "Ali’s rope", 83, "in"), _less("table", 64, "bench", 25, "in"), _diff("card", 38, "poster", 75, "cm"),
              S(["Cut a 52 cm strip for the red ribbon.", "The blue ribbon is 16 cm longer: add a 16 cm strip. Measure: 68 cm."],
                ["Draw the red bar: 52. Draw the blue bar: 52 and 16 more.", "52 + 16 = 68."], "“Red is shorter, so blue is longer. Add.”",
                [CMP("red", 52, "blue", "?", "cm", answer=68), COL("+", 52, 16)]),
              S(["Cut strips of 9, 19 and 14 cm.", "Only compare the crayon (9) and the pencil (19). Put the marker away.", "The gap is 10 cm."],
                ["Draw bars for the crayon and the pencil only. 19 − 9 = 10."], "“Use only the lengths the question asks about.”",
                [CMP("crayon", 9, "pencil", 19, "cm", answer=10), NL(0, 20, jumps=[[9, 19, "+10"]])])],
    "exit": [_diff("black rope", 36, "white rope", 71, "in"), _less("stick", 58, "straw", 24, "cm")],
})

warm(L, [
    W("In this box we count the money.", ["Start with 50.", "Count on 25: 75.", "Write 75 dirhams."], "Count the biggest coin first, then count on.",
      "Frame: “There are ___ dirhams.”", "Real coins. Touch each one as you count.", "Writing 2 (coins). Response: “Read the value on each coin.”", [MONEY(coins=[50, 25])],
      S(["Lay out 50 dh and 25 dh.", "Count on: 50, 75."], ["Draw the coins. Jump on a number line: 50, 75."], "“Big coin first. Count on.”",
        [MONEY(coins=[50, 25]), NL(0, 80, 5, labels=[0, 50, 75], marks=[50, 75])])),
    W("In this box we find 10 × 6.", ["6 groups of 10.", "Count in 10s: 10, 20 ... 60.", "Write 60."], "10 × 6 is 6 tens: 60.", "Frame: “6 tens is ___.”",
      "Give 6 rods of 10.", "Writing 16 (10 + 6). Response: “6 groups of 10. Count in 10s.”", [BUN(60), EQ(6, 10)],
      S(["Lay out 6 rods. Count in 10s: 60."], ["Draw 6 sticks. Write 10, 20 ... 60."], "“6 tens is 60.”", [BUN(60)])),
    W("In this box we read a number line to 1,000.", ["The line goes 0 to 1,000 in 100s.", "Count the jumps to the arrow: 100, 200 ... 600.", "Write 600."],
      "Count the gaps: 10 gaps, so each one is 100.", "Frame: “The arrow is at ___.”", "Jump a finger along the marks in 100s.",
      "Writing 6. Response: “Each mark is 100, not 1.”", [NL(0, 1000, 100, marks=[600]), PV(600)],
      S(["Lay 10 hundred flats in a row: 0 to 1,000.", "Count 6 flats: 600."], ["Draw the line. Write 100, 200 ... under the marks."], "“Each jump is 100.”",
        [NL(0, 1000, 100, marks=[600])])),
    W("In this box we subtract 37 from 85.", ["Ones: 5 take 7? Not enough.", "Exchange 1 ten: 15 − 7 = 8.", "Tens: 7 − 3 = 4. Write 48."],
      "When there are not enough ones, exchange 1 ten for 10 ones.", "Frame: “I exchange 1 ten for 10 ones.”", "Build 85 with base 10.",
      "Writing 52 (7 − 5). Response: “We take 7 from 5: not enough. Exchange.”", [COL("-", 85, 37)],
      S(["Build 85. Swap 1 rod for 10 cubes.", "Take away 3 rods and 7 cubes. 48 is left."], ["Draw 8 sticks and 5 dots. Cross out 1 stick, draw 10 dots."],
        "“Not enough ones: exchange a ten.”", [BUN(85), COL("-", 85, 37)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The compare bar model first, then the bar builder, then the number line or column.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "coins", "coins": [50, 25]}, {"k": "numberline", "from": 0, "to": 80, "step": 5, "labels": [0, 50, 75], "marks": [50, 75]}, {"k": "pvchart", "digits": 50}],
        [{"k": "bundles", "tens": 6, "ones": 0}, {"k": "equalgroups", "groups": 6, "each": 10, "total": "?", "answer": 60}, {"k": "base10", "a": 60, "op": "show"}],
        [{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [600]}, {"k": "pvchart", "digits": 600}, {"k": "base10", "a": 600, "op": "show"}],
        [{"k": "column", "op": "-", "a": 85, "b": 37}, {"k": "bundles", "tens": 8, "ones": 5}, {"k": "base10", "a": 85, "b": 37, "op": "-"}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all", "jumps": [[50, 20, "−30"]]}, {"k": "bundles", "tens": 5, "ones": 0}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "14 cm", "value": 14}, {"label": "19 cm", "value": 19}], "diff": "?", "unit": "cm", "answer": 5}, {"k": "barbuilder", "story": "Which is shorter: 14 cm or 19 cm?", "target": {"mode": "compare", "bars": [{"label": "14 cm", "value": 14}, {"label": "19 cm", "value": 19}], "diff": "?", "unit": "cm", "answer": 5}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": 6}, {"label": "B", "value": 10}], "diff": "?", "unit": "", "answer": 4}, {"k": "barbuilder", "story": "Bar A is 6. Bar B is 10. How big is the gap?", "target": {"mode": "compare", "bars": [{"label": "A", "value": 6}, {"label": "B", "value": 10}], "diff": "?", "unit": "", "answer": 4}}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[6, 10, "+4"]]}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "crayon", "value": 11}, {"label": "pencil", "value": 18}], "diff": "?", "unit": "cm", "answer": 7}, {"k": "barbuilder", "story": "The pencil is 18 cm. The crayon is 11 cm. Find how much shorter the crayon is.", "target": {"mode": "compare", "bars": [{"label": "crayon", "value": 11}, {"label": "pencil", "value": 18}], "diff": "?", "unit": "cm", "answer": 7}}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": [0, 11, 18], "jumps": [[11, 18, "+7"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "string", "value": "?"}, {"label": "rope", "value": 40}], "diff": "?", "unit": "inches", "answer": 28}, {"k": "barbuilder", "story": "The rope is 40 inches. The string is 12 inches shorter. Find the length of the string.", "target": {"mode": "compare", "bars": [{"label": "string", "value": "?"}, {"label": "rope", "value": 40}], "diff": "?", "unit": "inches", "answer": 28}}, {"k": "numberline", "from": 28, "to": 40, "step": 1, "labels": [28, 30, 40], "jumps": [[40, 30, "−10"], [30, 28, "−2"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "crayon", "value": 3}, {"label": "straw", "value": 8}], "diff": "?", "unit": "inches", "answer": 5}, {"k": "barbuilder", "story": "Find how much shorter the crayon is than the straw.", "target": {"mode": "compare", "bars": [{"label": "crayon", "value": 3}, {"label": "straw", "value": 8}], "diff": "?", "unit": "inches", "answer": 5}}, {"k": "numberline", "from": 0, "to": 9, "step": 1, "labels": [0, 9], "jumps": [[3, 8, "+5"]]}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Hamad", "value": 27}, {"label": "Mariam", "value": 43}], "diff": "?", "unit": "cm", "answer": 16}, {"k": "barbuilder", "story": "Hamad's ribbon is 27 cm. Mariam's ribbon is 43 cm. Find how much shorter Hamad's ribbon is.", "target": {"mode": "compare", "bars": [{"label": "Hamad", "value": 27}, {"label": "Mariam", "value": 43}], "diff": "?", "unit": "cm", "answer": 16}}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": [0, 27, 43], "jumps": [[27, 43, "+16"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "eraser", "value": 3}, {"label": "pencil", "value": 7}], "diff": "?", "unit": "inches", "answer": 4}, {"k": "barbuilder", "story": "Find how much shorter the eraser is than the pencil.", "target": {"mode": "compare", "bars": [{"label": "eraser", "value": 3}, {"label": "pencil", "value": 7}], "diff": "?", "unit": "inches", "answer": 4}}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": [0, 8], "jumps": [[3, 7, "+4"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "straw", "value": "?"}, {"label": "stick", "value": 35}], "diff": "?", "unit": "cm", "answer": 21}, {"k": "barbuilder", "story": "The stick is 35 cm. The straw is 14 cm shorter. Find the length of the straw.", "target": {"mode": "compare", "bars": [{"label": "straw", "value": "?"}, {"label": "stick", "value": 35}], "diff": "?", "unit": "cm", "answer": 21}}, {"k": "numberline", "from": 21, "to": 35, "step": 1, "labels": [21, 25, 35], "jumps": [[35, 25, "−10"], [25, 21, "−4"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "strip", "value": 55}, {"label": "board", "value": 90}], "diff": "?", "unit": "cm", "answer": 35}, {"k": "barbuilder", "story": "The board is 90 cm. The strip is 55 cm. Write the lengths in the bars. Find how much shorter the strip is.", "target": {"mode": "compare", "bars": [{"label": "strip", "value": 55}, {"label": "board", "value": 90}], "diff": "?", "unit": "cm", "answer": 35}}, {"k": "numberline", "from": 0, "to": 100, "step": 5, "labels": [0, 55, 90], "jumps": [[55, 90, "+35"]]}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "eraser", "value": 5}, {"label": "ruler", "value": 12}], "diff": "?", "unit": "cm", "answer": 7}, {"k": "barbuilder", "story": "The eraser is 5 cm. The ruler is 12 cm. Find how much shorter the eraser is.", "target": {"mode": "compare", "bars": [{"label": "eraser", "value": 5}, {"label": "ruler", "value": 12}], "diff": "?", "unit": "cm", "answer": 7}}, {"k": "numberline", "from": 0, "to": 14, "step": 1, "labels": [0, 5, 12], "jumps": [[5, 12, "+7"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "crayon", "value": 4}, {"label": "ribbon", "value": 6}], "diff": "?", "unit": "inches", "answer": 2}, {"k": "barbuilder", "story": "Find how much shorter the crayon is than the ribbon.", "target": {"mode": "compare", "bars": [{"label": "crayon", "value": 4}, {"label": "ribbon", "value": 6}], "diff": "?", "unit": "inches", "answer": 2}}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": [0, 7], "jumps": [[4, 6, "+2"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "blue", "value": 40}, {"label": "green", "value": 70}], "diff": "?", "unit": "cm", "answer": 30}, {"k": "barbuilder", "story": "The blue ribbon is 40 cm. The green ribbon is 70 cm. Find how much shorter the blue ribbon is.", "target": {"mode": "compare", "bars": [{"label": "blue", "value": 40}, {"label": "green", "value": 70}], "diff": "?", "unit": "cm", "answer": 30}}, {"k": "numberline", "from": 0, "to": 80, "step": 5, "labels": [0, 40, 70], "jumps": [[40, 70, "+30"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Sara", "value": 46}, {"label": "Ali", "value": 83}], "diff": "?", "unit": "inches", "answer": 37}, {"k": "barbuilder", "story": "Sara's rope is 46 inches. Ali's rope is 83 inches. Find how much shorter Sara's rope is.", "target": {"mode": "compare", "bars": [{"label": "Sara", "value": 46}, {"label": "Ali", "value": 83}], "diff": "?", "unit": "inches", "answer": 37}}, {"k": "numberline", "from": 0, "to": 90, "step": 5, "labels": [0, 46, 83], "jumps": [[46, 83, "+37"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "bench", "value": "?"}, {"label": "table", "value": 64}], "diff": "?", "unit": "inches", "answer": 39}, {"k": "barbuilder", "story": "The table is 64 inches. The bench is 25 inches shorter. Find the length of the bench.", "target": {"mode": "compare", "bars": [{"label": "bench", "value": "?"}, {"label": "table", "value": 64}], "diff": "?", "unit": "inches", "answer": 39}}, {"k": "numberline", "from": 39, "to": 64, "step": 1, "labels": [39, 44, 64], "jumps": [[64, 44, "−20"], [44, 39, "−5"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "card", "value": 38}, {"label": "poster", "value": 75}], "diff": "?", "unit": "cm", "answer": 37}, {"k": "barbuilder", "story": "The poster is 75 cm. The card is 38 cm. Write the lengths in the bars. Find how much shorter the card is.", "target": {"mode": "compare", "bars": [{"label": "card", "value": 38}, {"label": "poster", "value": 75}], "diff": "?", "unit": "cm", "answer": 37}}, {"k": "numberline", "from": 0, "to": 80, "step": 5, "labels": [0, 38, 75], "jumps": [[38, 75, "+37"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "red", "value": 52}, {"label": "blue", "value": "?"}], "diff": "?", "unit": "cm", "answer": 68}, {"k": "barbuilder", "story": "The red ribbon is 52 cm. It is 16 cm shorter than the blue ribbon. Find the length of the blue ribbon.", "target": {"mode": "compare", "bars": [{"label": "red", "value": 52}, {"label": "blue", "value": "?"}], "diff": "?", "unit": "cm", "answer": 68}}, {"k": "numberline", "from": 52, "to": 68, "step": 1, "labels": [52, 62, 68], "jumps": [[52, 62, "+10"], [62, 68, "+6"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "crayon", "value": 9}, {"label": "pencil", "value": 19}], "diff": "?", "unit": "cm", "answer": 10}, {"k": "barbuilder", "story": "The crayon is 9 cm. The pencil is 19 cm. The marker is 14 cm. Find how much shorter the crayon is than the pencil.", "target": {"mode": "compare", "bars": [{"label": "crayon", "value": 9}, {"label": "pencil", "value": 19}], "diff": "?", "unit": "cm", "answer": 10}}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[9, 19, "+10"]]}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "black", "value": 36}, {"label": "white", "value": 71}], "diff": "?", "unit": "inches", "answer": 35}, {"k": "barbuilder", "story": "The white rope is 71 inches. The black rope is 36 inches. Find how much shorter the black rope is.", "target": {"mode": "compare", "bars": [{"label": "black", "value": 36}, {"label": "white", "value": 71}], "diff": "?", "unit": "inches", "answer": 35}}, {"k": "numberline", "from": 0, "to": 80, "step": 5, "labels": [0, 36, 71], "jumps": [[36, 71, "+35"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "straw", "value": "?"}, {"label": "stick", "value": 58}], "diff": "?", "unit": "cm", "answer": 34}, {"k": "barbuilder", "story": "The stick is 58 cm. The straw is 24 cm shorter. Find the length of the straw.", "target": {"mode": "compare", "bars": [{"label": "straw", "value": "?"}, {"label": "stick", "value": 58}], "diff": "?", "unit": "cm", "answer": 34}}, {"k": "numberline", "from": 34, "to": 58, "step": 1, "labels": [34, 38, 58], "jumps": [[58, 38, "−20"], [38, 34, "−4"]]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "coins", "coins": [50, 25]}, {"k": "numberline", "from": 0, "to": 80, "step": 5, "labels": [0, 50, 75], "marks": [50, 75]}),
        ([{"k": "base10", "a": 60, "op": "show"}, {"k": "pvchart", "digits": 60}], {"k": "bundles", "tens": 6, "ones": 0}),
        ([{"k": "base10", "a": 600, "op": "show"}, {"k": "pvchart", "digits": 600}], {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [600]}),
        ([{"k": "base10", "a": 85, "b": 37, "op": "-"}, {"k": "pvchart", "digits": 85}], {"k": "bundles", "tens": 8, "ones": 5}),
    ],
    "prereq": [
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all", "jumps": [[50, 20, "−30"]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "14 cm", "value": 14}, {"label": "19 cm", "value": 19}], "diff": "?", "unit": "cm", "answer": 5}, [{"k": "barbuilder", "story": "Which is shorter: 14 cm or 19 cm?", "target": {"mode": "compare", "bars": [{"label": "14 cm", "value": 14}, {"label": "19 cm", "value": 19}], "diff": "?", "unit": "cm", "answer": 5}}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "14 cm", "value": 14}, {"label": "19 cm", "value": 19}], "diff": "?", "unit": "cm", "answer": 5}]),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": 6}, {"label": "B", "value": 10}], "diff": "?", "answer": 4}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[6, 10, "+4"]]}),
    ],
    "ido": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "crayon", "value": 11}, {"label": "pencil", "value": 18}], "diff": "?", "unit": "cm", "answer": 7}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": [0, 11, 18], "jumps": [[11, 18, "+7"]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "string", "value": "?"}, {"label": "rope", "value": 40}], "diff": "?", "unit": "inches", "answer": 28}, {"k": "column", "op": "-", "a": 40, "b": 12}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "crayon", "value": 3}, {"label": "straw", "value": 8}], "diff": "?", "unit": "inches", "answer": 5}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": [0, 3, 8], "jumps": [[3, 8, "+5"]]}),
    ],
    "wedo": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Hamad’s ribbon", "value": 27}, {"label": "Mariam’s ribbon", "value": 43}], "diff": "?", "unit": "cm", "answer": 16}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": [0, 27, 43], "jumps": [[27, 43, "+16"]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "eraser", "value": 3}, {"label": "pencil", "value": 7}], "diff": "?", "unit": "inches", "answer": 4}, {"k": "numberline", "from": 0, "to": 9, "step": 1, "labels": [0, 3, 7], "jumps": [[3, 7, "+4"]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "straw", "value": "?"}, {"label": "stick", "value": 35}], "diff": "?", "unit": "cm", "answer": 21}, {"k": "column", "op": "-", "a": 35, "b": 14}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "strip", "value": 55}, {"label": "board", "value": 90}], "diff": "?", "unit": "cm", "answer": 35}, {"k": "numberline", "from": 0, "to": 100, "step": 5, "labels": [0, 55, 90], "jumps": [[55, 90, "+35"]]}),
    ],
    "youdo": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "eraser", "value": 5}, {"label": "ruler", "value": 12}], "diff": "?", "unit": "cm", "answer": 7}, {"k": "numberline", "from": 0, "to": 14, "step": 1, "labels": [0, 5, 12], "jumps": [[5, 12, "+7"]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "crayon", "value": 4}, {"label": "ribbon", "value": 6}], "diff": "?", "unit": "inches", "answer": 2}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": [0, 4, 6], "jumps": [[4, 6, "+2"]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "blue ribbon", "value": 40}, {"label": "green ribbon", "value": 70}], "diff": "?", "unit": "cm", "answer": 30}, {"k": "numberline", "from": 0, "to": 80, "step": 5, "labels": [0, 40, 70], "jumps": [[40, 70, "+30"]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Sara’s rope", "value": 46}, {"label": "Ali’s rope", "value": 83}], "diff": "?", "unit": "inches", "answer": 37}, {"k": "numberline", "from": 0, "to": 90, "step": 5, "labels": [0, 46, 83], "jumps": [[46, 83, "+37"]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "bench", "value": "?"}, {"label": "table", "value": 64}], "diff": "?", "unit": "inches", "answer": 39}, {"k": "column", "op": "-", "a": 64, "b": 25}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "card", "value": 38}, {"label": "poster", "value": 75}], "diff": "?", "unit": "cm", "answer": 37}, {"k": "numberline", "from": 0, "to": 80, "step": 5, "labels": [0, 38, 75], "jumps": [[38, 75, "+37"]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "red", "value": 52}, {"label": "blue", "value": "?"}], "diff": "?", "unit": "cm", "answer": 68}, {"k": "column", "op": "+", "a": 52, "b": 16}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "crayon", "value": 9}, {"label": "pencil", "value": 19}], "diff": "?", "unit": "cm", "answer": 10}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[9, 19, "+10"]]}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "black rope", "value": 36}, {"label": "white rope", "value": 71}], "diff": "?", "unit": "inches", "answer": 35}, {"k": "numberline", "from": 0, "to": 80, "step": 5, "labels": [0, 36, 71], "jumps": [[36, 71, "+35"]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "straw", "value": "?"}, {"label": "stick", "value": 58}], "diff": "?", "unit": "cm", "answer": 34}, {"k": "column", "op": "-", "a": 58, "b": 24}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['65 dirhams', '75 dirhams', '85 dirhams'], answer='75 dirhams', correct_when='Points to or taps 75 dirhams: 75 dirhams', tool={'k': 'coins', 'coins': [50, 25]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 10 × 6 with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[500, 600, 700], answer=600, correct_when='Points to or taps 600: 600', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'labels': 'all', 'marks': [600]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 85 − 37 with your number cards.', choices=[47, 48, 49], answer=48, correct_when='Shows 48 (the number cards): 48', tool={'k': 'bundles', 'tens': 8, 'ones': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 50 − 30 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'labels': 'all', 'jumps': [[50, 20, '−30']]}),
        dict(mode='hold_up', card='word', prompt='Show the card: 14 cm or 19 cm?', choices=['14 cm', '19 cm'], answer='14 cm', correct_when='Shows 14 cm: 14 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '14 cm', 'value': 14}, {'label': '19 cm', 'value': 19}], 'diff': '?', 'unit': 'cm', 'answer': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'A', 'value': 6}, {'label': 'B', 'value': 10}], 'diff': '?', 'unit': '', 'answer': 4}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 18 − 11 on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 18 − 11 = ? · ? = 7 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'crayon', 'value': 11}, {'label': 'pencil', 'value': 18}], 'diff': '?', 'unit': 'cm', 'answer': 7}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 40 − 12 with your number cards.', choices=[27, 28, 29], answer=28, correct_when='Shows 28 (the number cards): 40 − 12 = ? · ? = 28 inches', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'string', 'value': '?'}, {'label': 'rope', 'value': 40}], 'diff': '?', 'unit': 'inches', 'answer': 28}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 8 − 3 on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 8 − 3 = ? · ? = 5 inches', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'crayon', 'value': 3}, {'label': 'straw', 'value': 8}], 'diff': '?', 'unit': 'inches', 'answer': 5}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 cm after the steps: 43 − 27 = ? · ? = 16 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Hamad', 'value': 27}, {'label': 'Mariam', 'value': 43}], 'diff': '?', 'unit': 'cm', 'answer': 16}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 inches after the steps: 7 − 3 = ? · ? = 4 inches', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'eraser', 'value': 3}, {'label': 'pencil', 'value': 7}], 'diff': '?', 'unit': 'inches', 'answer': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 21, 22], answer=21, correct_when='Shows 21 cm after the steps: 35 − 14 = ? · ? = 21 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'straw', 'value': '?'}, {'label': 'stick', 'value': 35}], 'diff': '?', 'unit': 'cm', 'answer': 21}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 cm after the steps: Bars: strip 55, board 90 · 90 − 55 = ? · ? = 35 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'strip', 'value': 55}, {'label': 'board', 'value': 90}], 'diff': '?', 'unit': 'cm', 'answer': 35}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 cm after the steps: 12 − 5 = ? · ? = 7 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'eraser', 'value': 5}, {'label': 'ruler', 'value': 12}], 'diff': '?', 'unit': 'cm', 'answer': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 inches after the steps: 6 − 4 = ? · ? = 2 inches', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'crayon', 'value': 4}, {'label': 'ribbon', 'value': 6}], 'diff': '?', 'unit': 'inches', 'answer': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 cm after the steps: 70 − 40 = ? · ? = 30 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'blue', 'value': 40}, {'label': 'green', 'value': 70}], 'diff': '?', 'unit': 'cm', 'answer': 30}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[36, 37, 38], answer=37, correct_when='Shows 37 inches after the steps: 83 − 46 = ? · ? = 37 inches', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Sara', 'value': 46}, {'label': 'Ali', 'value': 83}], 'diff': '?', 'unit': 'inches', 'answer': 37}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[38, 39, 40], answer=39, correct_when='Shows 39 inches after the steps: 64 − 25 = ? · ? = 39 inches', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'bench', 'value': '?'}, {'label': 'table', 'value': 64}], 'diff': '?', 'unit': 'inches', 'answer': 39}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[36, 37, 38], answer=37, correct_when='Shows 37 cm after the steps: Bars: card 38, poster 75 · 75 − 38 = ? · ? = 37 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'card', 'value': 38}, {'label': 'poster', 'value': 75}], 'diff': '?', 'unit': 'cm', 'answer': 37}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[67, 68, 69], answer=68, correct_when='Shows 68 cm after the steps: 52 + 16 = ? · ? = 68 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'red', 'value': 52}, {'label': 'blue', 'value': '?'}], 'diff': '?', 'unit': 'cm', 'answer': 68}),
        dict(mode='point', prompt='Point to how much shorter the crayon is than the pencil.', correct_when='Points to Bars: crayon 9, pencil 19 · 19 − 9 = ? · ? = 10 cm (the marker is not needed)', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'crayon', 'value': 9}, {'label': 'pencil', 'value': 19}], 'diff': '?', 'unit': 'cm', 'answer': 10}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 inches after the steps: 71 − 36 = ? · ? = 35 inches', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'black', 'value': 36}, {'label': 'white', 'value': 71}], 'diff': '?', 'unit': 'inches', 'answer': 35}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[33, 34, 35], answer=34, correct_when='Shows 34 cm after the steps: 58 − 24 = ? · ? = 34 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'straw', 'value': '?'}, {'label': 'stick', 'value': 58}], 'diff': '?', 'unit': 'cm', 'answer': 34}),
    ],
})

# ---------- rewrite-wordprob (Tim, 6 Dec, mockup rewrite-2): Read, Circle, Draw, Write, Solve with the schema name,
# one action per line, ending with a Why prompt answered by pointing; Learn words with a picture first ----------
import defs._wordprob as WP  # noqa: E402
WP.rcdws(L, {"ido": ["Compare"] * 3, "wedo": ["Compare"] * 4, "youdo": ["Compare"] * 8, "exit": ["Compare"] * 2})
WP.vpics(L)
