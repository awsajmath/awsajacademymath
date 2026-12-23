"""G1 · The 2 times-table (support block; WRM Year 2 content).
Sources: WRM Y2 Spring Block 2 Step 9 worksheet, answers, TA pre-teach and its Guide D teaching guide (Curriculum Hub).
Pictures are redrawn for SPED/ELL: plates of 2, pairs of shoes in rings, arrays with 2 in each column, a number line
in 2s and a bar model for "twice as many". We write groups first: 5 × 2 is 5 groups of 2."""
import svg
from lessons import _gd
from defs._yb02 import eq, calc, picks, W, guides, plates, pairs_of, array, line2s, bars, GRN, RED, YEL

L = dict(
    id="G1_The_2_times_table", warm_h=30, check_h=46,
    tools=["equalgroups", "numberline", "array", "multchart", "counters"],
    grade="Grade 1",
    title="The 2 times-table",
    ican="I can count in 2s to find facts in the 2 times-table.",
    ccss="2.OA.C.3, 3.OA.C.7",
    wrm="WRM Year 2 · Spring Block 2 · Step 9",
    warm_domains=["Add", "Place value", "Shapes", "Length"],
    warm=[],
    prereq=[
        dict(q='Count in 2s.' + eq("2, 4, 6, {S}"), a="8", slide="Count in 2s: 2, 4, 6, ___"),
        dict(q=f'Count the groups of 2.<div class="vis">{plates(4, 2, r=10)}</div>' + eq("{S} groups of 2"), a="4", slide="How many groups of 2?"),
        dict(q='Write 2 + 2 + 2 with ×.' + eq("{S} × {S}"), a="3 × 2", slide="Write 2 + 2 + 2 with ×: ___ × ___"),
    ],
    intro=dict(
        vocab=[("times table", "count in equal steps: 2, 4, 6"), ("array", "rows go across, columns go down"), ("even", "makes pairs with none left")],
        svg=line2s(20, hops=10, unit=30),
        rule="5 × 2 is 5 groups of 2. Count in 2s: 2, 4, 6, 8, 10. Every answer in the 2 times-table is even.",
        stem="___ groups of 2. ___ × 2 = ___.",
    ),
    ido=[
        dict(prompt="Write the fact.", svg=plates(3, 2, r=17), work=eq("{B} × 2 = {B}"), a="3 × 2 = 6",
             notes="DO: Touch each plate and count in 2s: 2, 4, 6. SAY: '3 groups of 2 is 6. We write 3 × 2 = 6.' ASK: 'Is 6 even? Does it make pairs?'"),
        dict(prompt="Each column has 2. Write the fact.", svg=array(2, 4, r=17, gap=46), work=eq("{B} × 2 = {B}"), a="4 × 2 = 8",
             notes="THINK ALOUD: 'Each column going down has 2. 4 columns. Count in 2s: 2, 4, 6, 8. 4 × 2 = 8.' Then: 'It is also 2 rows of 4: 2 × 4 = 8. Same total.'"),
    ],
    wedo=[
        dict(prompt="Count the shoes. Write the fact.", svg=pairs_of(7, kind="shoe", s=1.0, per_row=7), work=eq("{B} × 2 = {B}"), a="7 × 2 = 14",
             notes="ASK: 'How many pairs?' Count in 2s together, one finger for each pair: 2, 4 ... 14. Choral: '7 groups of 2 is 14.'"),
        dict(prompt="Count in 2s. Complete the number line.", svg=line2s(16, blanks=(6, 8, 10, 14, 16), unit=36), a="6, 8, 10, 14, 16",
             notes="DO: Jump with a finger: one jump of 2 for each fact. ASK: 'What do you notice?' (All even: they end in 0, 2, 4, 6 or 8.)"),
        dict(prompt="Each column has 2. Write the fact.", svg=array(2, 5, r=16, gap=44, color=GRN), work=eq("{B} × 2 = {B}"), a="5 × 2 = 10",
             notes="Partners: A touches each column and counts in 2s, B writes. Swap for the next problem."),
        dict(prompt="Count in 2s. Find the missing number.", work=eq("{B} × 2 = 18"), a="9",
             notes="ASK: 'How many 2s make 18?' Count in 2s with fingers up: 2, 4 ... 18. Count the fingers: 9."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the fact.", svg=plates(5, 2, r=15, color=RED), work=eq("{B} × 2 = {B}"), a="5 × 2 = 10"),
        dict(stars=1, prompt="Each column has 2. Write the fact.", svg=array(2, 3, r=17, gap=46, color=YEL), work=eq("3 × 2 = {B}"), a="6"),
        dict(stars=1, prompt="Work it out.", work=calc("8 × 2"), a="16", calc=True),
        dict(stars=2, prompt="Work it out.", work=calc("10 × 2"), a="20", calc=True),
        dict(stars=2, prompt="Find the missing number.", work=eq("{B} × 2 = 8"), a="4"),
        dict(stars=2, prompt="Circle the numbers in the 2 times-table.", work=picks(7, 12, 15, 16, 20), a="12, 16, 20"),
        dict(stars=3, prompt="Omar has 8 stickers. Sara has 2 times as many. Find how many stickers Sara has.",
             svg=bars([[8], [8, 8]], unit=24, names=["Omar", "Sara"], nw=96, h=56, fs=26), work=eq("Sara has {B} stickers."), a="16"),
        dict(stars=3, prompt="Is 11 × 2 odd or even? Circle it.", work=picks("odd", "even") + eq("11 × 2 = {B}"), a="even · 22"),
    ],
    exit=[
        dict(wide=True, prompt="Count in 2s. Complete.", work=eq("6 × 2 = {B}"), a="12"),
        dict(wide=True, prompt="Find the missing number.", work=eq("{B} × 2 = 14"), a="7"),
    ],
)
for p in L["youdo"]:
    p.pop("q", None)
for _k, _i in (("ido", 0), ("ido", 1), ("wedo", 0), ("wedo", 1), ("wedo", 2), ("youdo", 0), ("youdo", 1), ("youdo", 5), ("youdo", 6)):
    L[_k][_i]["wide"] = True

L["student_intro"] = "In this lesson we will count in 2s to find facts in the 2 times-table."

L["warm4"] = [
    W(calc("5 + 6"), "11", "5 + 6 = ___", "Add", "fluency", calc=True),
    W(f'Circle the <b>triangle</b>.<div class="vis">{svg.shapes_row()}</div>', "the triangle", "Circle the triangle.", "Shapes", "last term"),
    W(f'Circle the <b>longer</b> line.<div class="vis">{svg.two_lines(True)}</div>', "the top line", "Circle the longer line.", "Length", "last month"),
    W(calc("58 + 10"), "68", "58 + 10 = ___", "Add", "last week", calc=True),
]

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 2 · Step 9 · The 2 times-table"
L["guide_url"] = "https://drive.google.com/file/d/1NpQ0pHJkU4aVY9eZ9v_vXYoRNOR-ZQUq/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>5 × 2 means 5 groups of 2, so we find facts in the 2 times-table by counting in 2s, and every answer is even: “5 groups of 2. 5 × 2 = 10.”</p>
<div class="dnm"><b>Do not miss:</b> × is not +. 4 × 2 is 4 groups of 2 = 8, not 6.</div>
<h4>Key model</h4><p>Equal groups of 2 (plates, pairs of shoes), an array with 2 in each column, a number line in 2s.</p>
<h4>Avoid</h4><p>Chanting with no model. Adding 2 once instead of counting in 2s. Accepting an odd answer.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add (fluency), shapes, length, add 10.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in 2s.</li><li>See groups of 2.</li><li>Repeated addition to ×: 3 × 2.</li></ul>
<div class="dnm"><b>Gate:</b> if counting in 2s is not secure, stay there: count pairs of cubes on a number line first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>times table</b> = count in equal steps: 2, 4, 6</li><li><b>array</b> = rows go across, columns go down</li><li><b>even</b> = makes pairs with none left</li></ul>
<h4>Teacher words</h4><ul><li>“How many groups of 2? Write ___ × 2.”</li><li>“Count in 2s to check: 2, 4, 6, 8.”</li><li>“Is the answer even? How do you know?”</li></ul>
<h4>Routine</h4><p>Group it, count in 2s, say it, write it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Plates of 2: 3 × 2 = 6.</li><li>An array with 2 in each column: 4 × 2 = 8 (and 2 rows of 4: same total).</li></ol>
<h4>Watch for</h4><ul><li><b>4 × 2 = 6:</b> “4 groups of 2. Count: 2, 4, 6, 8.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A touches each group and counts in 2s, B writes the fact; swap.</p>
<h4>Watch for</h4><ul><li><b>Miscounts the array:</b> “Touch each column: 2, 4, 6.”</li><li><b>Odd answer:</b> “Can it make pairs with none left?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and a number line in 2s on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: equal groups, count in 2s, write ___ × 2. Leave “2 times as many” and odd/even (★★★) until the facts are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>6 × 2 = 12. Shows: finds a fact by counting in 2s.</li><li>___ × 2 = 14 (7). Shows: counts how many 2s make a number.</li></ul>
<h4>Show call</h4><p>Show the number line to 24. “Which numbers are in the 2 times-table? What do they all have in common?” (All even.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ groups of 2. ___ × 2 = ___.”</p><h4>Support</h4><p>Counters, plates and a number line in 2s.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow cubes and a hundred square.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: times table, array, even.",
    point="Each fact in the 2 times-table is a number of groups of 2, so we count in 2s. Pairs never leave one over, so every answer is even.",
    ell="Pre-teach 3 words. Show pairs of shoes for “even”. Sweep across for rows, down for columns.",
    student="“___ groups of 2. ___ × 2 = ___.” Rehearse: choral, partner, on your own.",
    tier2="Build each fact with pairs of cubes. Start with 2 × 2 and 5 × 2.")

EG = lambda g: {"k": "equalgroups", "groups": g, "each": 2, "total": 2 * g}
NL = lambda n: {"k": "numberline", "from": 0, "to": max(10, 2 * n), "step": 1, "labels": list(range(0, max(10, 2 * n) + 1, 2)),
                "jumps": [[2 * i, 2 * i + 2, "+2"] for i in range(n)]}
guides(L, "prereq", [
    _gd(intro="In this problem we count in 2s.", steps=["Say 2, 4, 6.", "Add 2 more.", "Write 8."],
        tools=[NL(4)], point="Count in 2s.", say="“Add 2 each time.”", ell="Clap on each number.", tier2="Jump on a number line.",
        watch="Writing 7. Response: “Add 2, not 1.”", stuck="Gate: if counting in 2s is shaky, count pairs of cubes first."),
    _gd(intro="In this problem we count groups of 2.", steps=["Touch each plate.", "Count the plates: 4."],
        tools=[EG(4)], point="See groups of 2.", say="“How many plates?”", ell="Frame: “___ groups of 2.”", tier2="Use real plates.",
        watch="Writing 8. Response: “Count the plates, not the counters.”"),
    _gd(intro="In this problem we write 2 + 2 + 2 with ×.", steps=["Count the 2s: 3.", "Write 3 × 2."],
        tools=[EG(3)], point="Repeated addition to ×.", say="“How many 2s?”", ell="Touch each 2.", tier2="Build 3 pairs of cubes.",
        watch="Writing 2 × 2. Response: “Count the 2s again.”"),
])
guides(L, "ido", [
    _gd(intro="In this problem we write a fact for 3 groups of 2.",
        steps=["Touch each plate: 3 groups.", "Count in 2s: 2, 4, 6.", "Write 3 × 2 = 6."],
        tools=[EG(3), NL(3)], point="3 × 2 is 3 groups of 2, so we count in 2s three times.", say="“3 groups of 2 is 6.”",
        student="“There are 3 groups of 2. 3 × 2 = 6.”", ell="Point to each plate as you count.", tier2="Use real plates.",
        watch="Writing 5 (3 + 2). Response: “× is groups of. Count in 2s.”"),
    _gd(intro="In this problem we read an array.",
        steps=["Each column has 2.", "Count the columns: 4.", "Count in 2s: 2, 4, 6, 8.", "Write 4 × 2 = 8."],
        tools=[{"k": "array", "rows": 2, "cols": 4, "showTotal": True}], point="An array shows groups of 2 in its columns; 2 rows of 4 is the same total.",
        say="“Touch each column: 2, 4, 6, 8.”", student="“4 × 2 = 8. 2 × 4 = 8 too.”", ell="Gesture: down for column, across for row.",
        tier2="Build the array with counters.", watch="Writing 6. Response: “Touch every column as you count.”"),
])
guides(L, "wedo", [
    _gd(intro="In this problem we count shoes in pairs.", steps=["Count the pairs: 7.", "Count in 2s: 2, 4 ... 14.", "Write 7 × 2 = 14."],
        tools=[EG(7), NL(7)], point="A pair is a group of 2.", say="“One finger for each pair.”", student="“7 groups of 2 is 14.”",
        ell="Teach “pair” with real shoes.", tier2="Count in 2s on a number line.", watch="Writing 9 (7 + 2). Response: “7 groups of 2.”"),
    _gd(intro="In this problem we count in 2s on a number line.", steps=["Start at 0.", "Jump 2 each time.", "Fill each box.", "Notice: all even."],
        tools=[NL(8)], point="The 2 times-table numbers are even.", say="“What do you notice about the numbers?”",
        student="“They end in 0, 2, 4, 6 or 8.”", ell="Frame: “They are all ___.”", tier2="Jump with a finger.", watch="Writing 11. Response: “Jump 2, not 1.”"),
    _gd(intro="In this problem we read an array.", steps=["Each column has 2.", "Count the columns: 5.", "Count in 2s to 10.", "Write 5 × 2 = 10."],
        tools=[{"k": "array", "rows": 2, "cols": 5, "showTotal": True}], point="Each column has 2, so each column is a group of 2: 4 columns is 4 × 2.", say="“Touch each column.”",
        student="“5 × 2 = 10.”", ell="Gesture: down for column.", tier2="Cover all but one column.", watch="Writing 7. Response: “Count in 2s, not add.”"),
    _gd(intro="In this problem we find how many 2s make 18.", steps=["Count in 2s to 18.", "Put up a finger for each 2.", "Count the fingers: 9."],
        tools=[NL(9), {"k": "multchart", "col": 2}], point="Count in 2s to 18 and count the steps: 9 groups of 2 make 18.", say="“How many 2s make 18?”",
        student="“9 groups of 2 is 18.”", ell="Frame: “___ groups of 2 is 18.”", tier2="Use 18 counters in pairs.", watch="Writing 16. Response: “How many 2s, not the last number.”"),
])
guides(L, "youdo", [
    _gd(intro="In this problem we write a fact for 5 groups of 2.", steps=["1. Count the plates.", "2. Count in 2s.", "3. Write ___ × 2 = ___."],
        tools=[EG(5)], point="Each plate is a group of 2, so count in 2s: 5 groups is 5 × 2 = 10.", tell="“Count the plates first.”", ell="Frame: “___ groups of 2.”",
        tier2="Use real plates.", watch="Writing 7. Response: “Count in 2s: 2, 4, 6, 8, 10.”"),
    _gd(intro="In this problem we read an array.", steps=["1. Touch each column.", "2. Count in 2s.", "3. Write the total."],
        tools=[{"k": "array", "rows": 2, "cols": 3, "showTotal": True}], point="3 columns of 2 are 3 groups of 2, so 3 × 2 = 6.", tell="“Touch every column.”",
        ell="Gesture: down for column.", tier2="Build it with counters.", watch="Writing 5. Response: “Count in 2s.”"),
    _gd(intro="In this problem we find 8 × 2.", steps=["1. 8 groups of 2.", "2. Count in 2s with 8 fingers.", "3. Write 16."],
        tools=[NL(8)], point="8 × 2 is 8 groups of 2: count in 2s 8 times, 1 finger for each group, to 16.", tell="“Stop when 8 fingers are up.”", ell="Frame: “8 groups of 2 is ___.”",
        tier2="Use the number line.", watch="Writing 10 (8 + 2). Response: “8 groups of 2.”"),
    _gd(intro="In this problem we find 10 × 2.", steps=["1. 10 groups of 2.", "2. Count in 2s 10 times.", "3. Write 20."],
        tools=[NL(10)], point="★★ 10 groups of 2 is 20, because 10 twos are the same as 2 tens.", tell="“Use all 10 fingers.”", ell="Frame: “10 groups of 2 is ___.”",
        tier2="Use 10 pairs of cubes.", watch="Writing 12. Response: “× is groups of, not add.”"),
    _gd(intro="In this problem we find how many 2s make 8.", steps=["1. Count in 2s to 8.", "2. Count the fingers.", "3. Write 4."],
        tools=[NL(4)], point="★★ Count in 2s to 8 and count the steps: 4 groups of 2 make 8.", tell="“How many 2s, not the last number.”", ell="Frame: “___ groups of 2 is 8.”",
        tier2="Use 8 counters in pairs.", watch="Writing 6. Response: “Count the 2s again.”"),
    _gd(intro="In this problem we find numbers in the 2 times-table.", steps=["1. Count in 2s.", "2. Circle the numbers you say.", "3. Check: they are even."],
        tools=[{"k": "hundred", "end": 20, "multiples": 2}], point="★★ The 2 times-table numbers are even.", tell="“Even numbers end in 0, 2, 4, 6 or 8.”",
        ell="Frame: “___ is even.”", tier2="Use a hundred square with the 2s shaded.", watch="Circling 15. Response: “Does 15 make pairs?”"),
    _gd(intro="In this problem we find 2 times as many.", steps=["1. Omar has 8.", "2. Sara has 2 bars of 8.", "3. 8 + 8 = 16."],
        tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "Omar", "value": 8}, {"label": "Sara", "value": 16}]}],
        point="★★★ 2 times as many is 2 equal bars.", tell="“Whose bar is longer?”", ell="Frame: “Sara has ___ stickers.”",
        tier2="Build 2 towers of 8.", watch="Writing 10 (8 + 2). Response: “2 times as many: 2 bars of 8.”", reveals="Uses × in a story. Skip if overloaded."),
    _gd(intro="In this problem we decide odd or even.", steps=["1. 11 × 2 = 22.", "2. 22 makes pairs.", "3. Circle even."],
        tools=[EG(11)], point="★★★ Groups of 2 always make pairs, so the answer is even.", tell="“Can it make pairs with none left?”",
        ell="Frame: “It is even because ___.”", tier2="Build it with pairs of cubes.", watch="Circling odd because 7 is odd. Response: “Look at the answer, 14.”",
        reveals="Knows why 2× facts are even. Skip if overloaded."),
])
guides(L, "exit", [
    _gd(intro="In this problem we find 6 × 2.", steps=["Count in 2s 6 times.", "Write 12."],
        point="6 × 2 is 6 groups of 2, so count in 2s 6 times: 12.", reveals="12. Students who write 8 are adding.", ell="Read aloud.", tier2="Read aloud.",
        watch="Writing 8. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we find how many 2s make 14.", steps=["Count in 2s to 14.", "Count the 2s: 7."],
        point="Count in 2s to 14 and count the steps: 7 groups of 2 make 14.", reveals="7.", ell="Read aloud.", tier2="Read aloud.", watch="Writing 12. Note it for tomorrow."),
])


# ---- 27 Nov (content gaps): Visual / concrete support and tools on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, HUND, EQG, ARR, MULT, SH2, UM, BARCMP  # noqa: E402
_J2 = lambda n: NL(0, max(n, 4), *[[i, i + 2, "+2"] for i in range(0, n, 2)], labels=list(range(0, max(n, 4) + 1, 2)))


def _t2(g, thing="cubes", say=None, arr=False):
    return S([f"Make {g} pairs of {thing}.", f"Count in 2s: {', '.join(str(2 * i) for i in range(1, g + 1))}.", f"{g} groups of 2 is {2 * g}."],
             ([f"Draw an array: 2 rows of {g}.", f"Each column has 2. Count the columns in 2s: {2 * g}."] if arr else [f"Draw {g} rings with 2 dots in each.", f"Jump in 2s on a number line to {2 * g}."]),
             say or f"“{g} × 2 = {2 * g}. {g} groups of 2.”", ([ARR(2, g)] if arr else [EQG(g, 2, total=2 * g)]) + [_J2(2 * g), MULT(2, g)])


def _miss(t, say=None):
    g = t // 2
    return S([f"Count out {t} cubes.", "Put them in pairs.", f"Count the pairs: {g}."], [f"Draw jumps of 2 from 0 to {t}.", f"Count the jumps: {g}."],
             say or f"“{g} groups of 2 make {t}. {g} × 2 = {t}.”", [_J2(t), EQG(g, 2, total=t), MULT(2, g)])


add_support(L, {
    "prereq": [
        S(["Put out pairs of socks (or cubes).", "Count each pair: 2, 4, 6, 8."], ["Draw jumps of 2 on a number line.", "Fill in 8."], "“2 more each time.”", [_J2(8), HUND([2, 4, 6, 8])]),
        S(["Put 8 counters in rings of 2.", "Count the rings: 4."], ["Draw the rings.", "Count them: 4 groups of 2."], "“4 groups of 2.”", [EQG(4, 2, total=8)]),
        S(["Make 3 pairs of cubes.", "2 + 2 + 2: 3 groups of 2."], ["Draw 3 rings with 2 dots.", "Write 3 × 2."], "“3 groups of 2 is 3 × 2.”", [EQG(3, 2, total=6), _J2(6)]),
    ],
    "ido": [
        _t2(3),
        _t2(4, arr=True),
    ],
    "wedo": [
        _t2(7, "shoes (cubes)", "“7 pairs of shoes: 7 × 2 = 14.”"),
        S(["Make a floor number line.", "Jump 2 at a time. Say each number.", "Fill the gaps: 6, 8, 10, 14, 16."], ["Draw jumps of 2 from 0 to 16."], "“2 more each time.”", [_J2(16), HUND([2, 4, 6, 8, 10, 12, 14, 16])]),
        _t2(5, arr=True),
        _miss(18),
    ],
    "youdo": [
        _t2(5),
        _t2(3, arr=True),
        _t2(8),
        _t2(10),
        _miss(8),
        S(["Make each number with cubes in pairs: 7, 12, 15, 16, 20.", "Which make pairs with none left over?"], ["Shade the 2s on a hundred square.", "Circle 12, 16 and 20."],
          "“The 2 times-table numbers are even.”", [HUND([12, 16, 20], end=20, multiples=2), _J2(20)]),
        S(["Make Omar's 8 cubes.", "2 times as many: make 8 and 8 more.", "Count: 16."], ["Draw 2 bars: Omar 8, Sara 8 and 8.", "8 × 2 = 16."], "“2 times as many: double 8.”",
          [BARCMP("Sara", 16, "Omar", 8, diff=8), EQG(2, 8, total=16)]),
        S(["Make 11 pairs of cubes: 22.", "Every cube has a partner: even."], ["Draw 11 rings of 2.", "No dot is left over."], "“Groups of 2 always make an even number.”", [EQG(11, 2, total=22), _J2(22)]),
    ],
    "exit": [
        _t2(6),
        _miss(14),
    ],
})

warm_guides(L, [
    W("In this box we add 5 and 6.", ["Show 6 on a ten frame.", "Move 4 from the 5 to fill it.", "10 and 1 is 11."], "Make 10 first: 5 is 4 and 1.",
      "Frame: “5 + 6 = ___.”", "Use two ten frames.", "Writing 10 or 12. Response: “Fill the frame. How many are left?”", [TF(6, 5)],
      S(["Put 6 and 5 counters on two ten frames.", "Move 4 to fill the first frame.", "10 and 1 is 11."], ["Draw a number line 0 to 20.", "Jump 4 to 10, then 1 more."],
        "“Make 10. 10 and 1 is 11.”", [TF(6, 5), NL(0, 20, [6, 10, "+4"], [10, 11, "+1"])])),
    W("In this box we find the triangle.", ["Count the sides of each shape.", "The triangle has 3.", "Circle it."], "A triangle has 3 sides.",
      "Frame: “It has 3 sides.”", "Trace each side with a finger.", "Circling the square. Response: “Count the sides: 1, 2, 3, 4.”", [SH2(["circle", "square", "triangle"], show=["sides"])],
      S(["Give card shapes.", "Lay a straw on each side. Find the one with 3."], ["Mark each side on the picture.", "Count the marks."], "“3 sides: the triangle.”",
        [SH2(["circle", "square", "triangle"], show=["sides"])])),
    W("In this box we find the longer line.", ["Line up the starts.", "See which one goes further.", "Circle the top line."], "Longer means it has more length.",
      "Frame: “The top line is longer.”", "Make 2 cube trains.", "Circling the thicker line. Response: “Which one goes further?”", [UM([("top", 9, "red"), ("bottom", 5, "blue")])],
      S(["Make 2 cube trains like the lines.", "Line up the ends. Which one sticks out?"], ["Draw both lines from one start line."], "“The one that goes further is longer.”",
        [UM([("top", 9, "red"), ("bottom", 5, "blue")])])),
    W("In this box we add 10 to 58.", ["58 is 5 tens and 8 ones.", "Add 1 ten: 6 tens.", "Write 68."], "10 more: the tens digit goes up 1.",
      "Frame: “58 + 10 = ___.”", "Build 58 and add 1 rod.", "Writing 59 (1 more). Response: “10 more is 1 more ten.”", [BUN(58), HUND([58, 68])],
      S(["Build 58 with rods and cubes.", "Add 1 rod. Count: 68."], ["Find 58 on a hundred square.", "Go down 1 row: 68."], "“10 more: 1 more ten.”", [BUN(68), HUND([58, 68])])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Times tables are Grade 3 (3.OA.C.7)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 + 6 with your number cards.', choices=[10, 11, 12], answer=11, correct_when='Shows 11 (the number cards): 11', tool={'k': 'tenframe', 'count': 6, 'frames': 2, 'count2': 5}),
        dict(mode='point', prompt='Point to the triangle.', correct_when='Points to the triangle', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'show': ['sides']}),
        dict(mode='point', prompt='Point to the longer line.', at='top', correct_when='Points to the top line', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'items': [{'name': 'top', 'len': 9, 'color': 'red'}, {'name': 'bottom', 'len': 5, 'color': 'blue'}]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 58 + 10 with your number cards.', choices=[67, 68, 69], answer=68, correct_when='Shows 68 (the number cards): 68', tool={'k': 'bundles', 'tens': 5, 'ones': 8}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the next number on your fingers or a card.', choices=[6, 8, 10], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': [0, 2, 4, 6, 8, 10], 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2']]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 × 2', tool={'k': 'equalgroups', 'groups': 3, 'each': 2, 'total': 6}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ × 2 = ...', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 × 2 = ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 3, 2 and 6 (or holds up the cards): 3 × 2 = 6', tool={'k': 'equalgroups', 'groups': 3, 'each': 2, 'total': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ × 2 = ...', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 × 2 = ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 4, 2 and 8 (or holds up the cards): 4 × 2 = 8', tool={'k': 'array', 'rows': 2, 'cols': 4, 'showTotal': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ × 2 = ...', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': '7 × 2 = ___.', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}], correct_when='Says 7, 2 and 14 (or holds up the cards): 7 × 2 = 14', tool={'k': 'equalgroups', 'groups': 7, 'each': 2, 'total': 14}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'Show the 3rd missing number.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': 'Show the 4th missing number.', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}, {'prompt': 'Show the 5th missing number.', 'choices': [15, 16, 17], 'answer': 16, 'card': 'number'}], correct_when='Says 6, 8, 10, 14 and 16 (or holds up the cards): 6, 8, 10, 14, 16', tool={'k': 'numberline', 'from': 0, 'to': 16, 'step': 1, 'labels': [0, 2, 4, 6, 8, 10, 12, 14, 16], 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2'], [8, 10, '+2'], [10, 12, '+2'], [12, 14, '+2'], [14, 16, '+2']]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ × 2 = ...', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 × 2 = ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 5, 2 and 10 (or holds up the cards): 5 × 2 = 10', tool={'k': 'array', 'rows': 2, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the next number on your fingers or a card.', choices=[7, 9, 11], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'numberline', 'from': 0, 'to': 18, 'step': 1, 'labels': [0, 2, 4, 6, 8, 10, 12, 14, 16, 18], 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2'], [8, 10, '+2'], [10, 12, '+2'], [12, 14, '+2'], [14, 16, '+2'], [16, 18, '+2']]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ × 2 = ...', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 × 2 = ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 5, 2 and 10 (or holds up the cards): 5 × 2 = 10', tool={'k': 'equalgroups', 'groups': 5, 'each': 2, 'total': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 3 × 2 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'array', 'rows': 2, 'cols': 3, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'numberline', 'from': 0, 'to': 16, 'step': 1, 'labels': [0, 2, 4, 6, 8, 10, 12, 14, 16], 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2'], [8, 10, '+2'], [10, 12, '+2'], [12, 14, '+2'], [14, 16, '+2']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[19, 20, 21], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 1, 'labels': [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20], 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2'], [8, 10, '+2'], [10, 12, '+2'], [12, 14, '+2'], [14, 16, '+2'], [16, 18, '+2'], [18, 20, '+2']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': [0, 2, 4, 6, 8, 10], 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2']]}),
        dict(mode='tap', card='number', prompt='Point to the numbers in the 2 times-table.', choices=[7, 12, 15, 16, 20], answers=[12, 16, 20], correct_when='Points to 12, 16, 20', tool={'k': 'hundred', 'end': 20, 'multiples': 2}),
        dict(mode='hold_up', card='number', prompt='Show how many stickers with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Omar', 'value': 8}, {'label': 'Sara', 'value': 16}]}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['odd', 'even'], answer='even', correct_when='Shows even: even · 22', tool={'k': 'equalgroups', 'groups': 11, 'each': 2, 'total': 22}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 2 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'equalgroups', 'groups': 6, 'each': 2, 'total': 12}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'numberline', 'from': 0, 'to': 14, 'labels': [0, 2, 4, 6, 8, 10, 12, 14], 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2'], [8, 10, '+2'], [10, 12, '+2'], [12, 14, '+2']]}),
    ],
})
