"""G1 · Recognize tens and ones (upgraded 24 Nov design, year batch yb02).
The first version of this lesson lives in lessons.py (dict G1, a lead-owned file). This file replaces it in place:
it takes G1 out of LESSONS and defines L with the same id, slug and title, so there is one lesson and the live URL stays.
Sources: WRM Y2 Autumn Block 1 Step 3 worksheet, answers, TA pre-teach and its Guide D teaching guide (Curriculum Hub).
Pictures are redrawn for SPED/ELL (no WRM crops): ten frames, base 10 rods and cubes, and bundles of 10 straws."""
import svg
import lessons as _ls
from lessons import BOX, yes_no, _gd
from defs._yb02 import eq, calc, picks, W, guides, DRAW
from defs._k_w09 import tfn, bundles
from defs._g1_add_sub import digit_chart

if _ls.G1 in _ls.LESSONS:                      # one lesson only: this file replaces lessons.G1
    _ls.LESSONS.remove(_ls.G1)

TO = eq("The number is {S}.")      # tens and ones are counted on the picture and said with the stem
B10 = lambda t, o: svg.base10(t, o, s=16)

L = dict(
    id="G1_Recognise_tens_and_ones", warm_h=30, check_h=46,
    tools=["bundles", "rod", "cube", "tenframe", "hundred"],
    grade="Grade 1",
    title=_ls.G1["title"],
    slug=_ls.G1["slug"],
    ican="I can count tens and ones and write the number.",
    ccss="1.NBT.B.2",
    wrm="WRM Year 2 · Autumn Block 1 · Step 3",
    warm_domains=["Add", "Length", "Place value", "Counting"],
    warm=[],
    prereq=[
        dict(q=f'Count the counters.<div class="vis">{svg.ten_frame(10)}</div>' + eq("{S}"), a="10 (one ten)", slide="How many? Is it one ten?"),
        dict(q='Count in tens.' + eq("10, 20, 30, {S}, {S}"), a="40, 50", slide="10, 20, 30, ___, ___"),
        dict(q=f'Circle the ten.<div class="vis">{svg.side_by_side(svg.cube(s=26), svg.rod(10, 14), gap=40)}</div>', a="the rod", slide="Circle the ten: the rod or the cube?"),
    ],
    intro=dict(
        vocab=[("ten", "10 ones together"), ("ones", "single ones"), ("digit", "0 to 9, one symbol in a number")],
        svg=B10(3, 2),
        rule="Count the tens first: 10, 20, 30. Then count on the ones: 31, 32. Write the tens digit, then the ones digit.",
        stem="There are ___ tens and ___ ones. The number is ___.",
    ),
    ido=[
        dict(prompt="Write the number.", svg=tfn(32, cell=30, per=4), work=TO, a="3 tens 2 ones · 32",
             notes="DO: Point to each full ten frame. SAY: 'A full ten frame is one ten. 10, 20, 30.' Then count on the ones: 31, 32. SAY: 'There are 3 tens and 2 ones. The number is 32.'"),
        dict(prompt="Write the number.", svg=B10(4, 7), work=TO, a="4 tens 7 ones · 47",
             notes="DO: Touch each rod: 10, 20, 30, 40. Then the cubes: 41 ... 47. SAY: 'Tens first, then ones.' Write 47, tens digit first. Watch for 74."),
    ],
    wedo=[
        dict(prompt="Write the number.", svg=tfn(37, cell=30, per=4), work=TO, a="3 tens 7 ones · 37",
             notes="ASK: 'How many full ten frames?' Choral: 10, 20, 30. Then count on the ones. Partners say the stem together."),
        dict(prompt="Write the number.", svg=B10(4, 8), work=TO, a="4 tens 8 ones · 48",
             notes="ASK: 'Where can you see a ten?' Students point to a rod. Count rods in tens, then cubes in ones."),
        dict(prompt="Count the straws.", svg=bundles(3, loose=6, s=0.85), work=TO, a="3 tens 6 ones · 36",
             notes="SAY: 'Each bundle has 10 straws. We do not untie it.' Count 10, 20, 30, then 31 ... 36. Watch for counting each bundle as 1."),
        dict(prompt="Count the straws.", svg=bundles(5, loose=2, s=0.8), work=TO, a="5 tens 2 ones · 52",
             notes="ASK: 'Do we count each straw? Or count in tens?' Cold call one student to say the stem."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the straws.", svg=bundles(6, loose=0, s=0.8, per=6), work=TO, a="6 tens 0 ones · 60"),
        dict(stars=1, prompt="Write the number.", svg=B10(7, 2), work=TO, a="7 tens 2 ones · 72"),
        dict(stars=1, prompt="Write the number.", svg=B10(3, 4), work=TO, a="3 tens 4 ones · 34"),
        dict(stars=2, prompt="Write the number.", svg=B10(8, 3), work=TO, a="8 tens 3 ones · 83"),
        dict(stars=2, prompt="Count the straws.", svg=bundles(9, loose=4, s=0.7, per=5), work=TO, a="9 tens 4 ones · 94"),
        dict(stars=2, prompt="Draw tens and ones to show 42.", work=DRAW, a="4 rods and 2 cubes"),
        dict(stars=3, prompt="Joud says there are 70 straws. Is Joud right? Circle.", svg=bundles(2, loose=5, s=0.85), work=yes_no() + eq("The number is {B}."),
             a="No. 2 tens and 5 ones = 25 straws"),
        dict(stars=3, wide=True, work_grid=True, prompt="Yousef needs 68 candles. Yousef has 4 boxes. Each box has 10 candles. How many more candles does Yousef need?",
             svg=bundles(4, loose=0, s=0.8), work=eq("Yousef needs {B} more candles."),
             a="2 more tens and 8 more ones = 28 candles"),
    ],
    exit=[
        dict(wide=True, prompt="Write the number.", svg=B10(4, 5), work=TO, a="4 tens 5 ones · 45"),
        dict(wide=True, prompt="Dawood says the number is 14. Is Dawood right? What is the number?", svg=B10(8, 6), work=yes_no() + eq("The number is {B}."), a="No. 86 (8 tens and 6 ones)"),
    ],
)

L["student_intro"] = "In this lesson we will count tens and ones. We will write the number."

L["warm4"] = [
    W(calc("7 + 3"), "10", "7 + 3 = ___", "Add", "fluency", calc=True),
    W(f'Circle the <b>longer</b> line.<div class="vis">{svg.two_lines(True)}</div>', "the top line", "Circle the longer line.", "Length", "last term"),
    W(f'Circle the number after 49.{picks(410, 50, 40)}', "50", "47, 48, 49 ... What comes after 49?", "Place value", "last month"),
    W('Count in 5s.' + eq("10, 15, {S}"), "20", "Count in 5s: 10, 15, ___", "Counting", "last week"),
]

L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 1 · Step 3 · Recognize tens and ones"
L["guide_url"] = "https://drive.google.com/file/d/1jux8bvrBt2vrl4-GgAJuokyju-T1PfZC/view"
L["guide"] = dict(_ls.G1["guide"])
L["guide"]["Warm-up"] = """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add (fluency), length (last term), count on (last month), count in 5s (last week).</p>"""
L["guide"]["Check"] = """<h4>Prerequisite check</h4><ul><li>A full ten frame is one ten: “How many? How do you know it is ten?”</li><li>Count in tens.</li><li>Find a ten: the rod, not the cube.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot see a full ten frame or a rod as one ten, stop. Compare a ten frame (counters lift out) with a rod (cannot be split) so “ten” becomes one unit.</div>"""
L["guide"]["Learn"] = """<h4>Teach 3 words only</h4><ul><li><b>ten</b> = 10 ones together</li><li><b>ones</b> = single ones</li><li><b>digit</b> = 0 to 9, one symbol in a number</li></ul>
<h4>Teacher words</h4><ul><li>“Where can you see the ten?”</li><li>“Do you need to count each one? Or count in tens?”</li><li>“Which digit shows the tens?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it: count the tens, then count on the ones. Choral, partner, on your own.</p>"""
L["guide"]["We Do"] = """<h4>Bundles of 10</h4><p>“Each bundle has 10 straws. We do not untie it.” Count 10, 20, 30, then the loose ones.</p>
<h4>Watch for</h4><ul><li><b>Counts each bundle as 1:</b> “A bundle is ten. Count in tens.”</li><li><b>Counts every straw one by one:</b> “Each bundle is a ten. 10, 20, 30, then the ones.”</li></ul>"""
L["guide"]["You Do"] = """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep rods, cubes and straw bundles on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read a base 10 or bundle picture and say “___ tens ___ ones, the number is ___”. Leave Joud and Yousef's candles (★★★) until the tens are secure.</p>"""
L["guide"]["Exit"] = """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 rods and 5 cubes: 4 tens, 5 ones, 45. Shows: counts value, writes in order.</li><li>Dawood says 14 for 8 tens and 6 ones: it is 86. Shows: value, not object count.</li></ul>
<h4>Show call</h4><p>5 bundles of 10 and 3 loose straws: “How many? Did you count in tens or in ones?” (53)</p>"""
L["guide"]["Sheet"] = """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“There are ___ tens and ___ ones. The number is ___.”</p><h4>Support</h4><p>Base 10, ten frames and straw bundles on the tables.</p>"""
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Let students point before they write.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: ten, ones, digit.",
    point="A ten is one unit worth 10 ones, so we count the tens in 10s and then count on the ones.",
    ell="Pre-teach 3 words. Hold up a rod: “one ten”. Hold up a cube: “one one”.",
    student="“There are ___ tens and ___ ones. The number is ___.” Rehearse: choral, partner, on your own.",
    tier2="Give rods and cubes and group the tens physically before any picture. Keep them on the table all lesson.")

BU = lambda t, o: {"k": "bundles", "tens": t, "ones": o}
HS = lambda n: {"k": "hundred", "end": 100, "hide": [n]}
guides(L, "prereq", [
    _gd(intro="In this problem we count a full ten frame.", steps=["Count the counters.", "The frame is full: 10.", "Write 10."],
        tools=[{"k": "tenframe", "count": 10}], point="A full ten frame is one ten.", say="“How do you know it is ten without counting?”",
        ell="Frame: “It is full. It is 10.”", tier2="Fill a real ten frame.", watch="Counting 9. Response: “Touch each one: 1 ... 10.”",
        stuck="Gate: if a full frame is not seen as one ten, compare a ten frame with a rod first."),
    _gd(intro="In this problem we count in tens.", steps=["Say 10, 20, 30.", "Add 10 more: 40, 50."], tools=[{"k": "hundred", "end": 100, "multiples": 10}],
        point="Count in tens.", say="“Add 10 each time.”", ell="Choral count with claps.", tier2="Touch one rod for each ten.",
        watch="Writing 31, 32. Response: “Count in tens, not ones.”"),
    _gd(intro="In this problem we find the ten.", steps=["The cube is 1.", "The rod is 10.", "Circle the rod."], tools=[{"k": "rod"}, {"k": "cube"}],
        point="A rod is one ten: 10 cubes joined.", say="“How many cubes make the rod?”", ell="Point and say “ten” and “one”.",
        tier2="Lay 10 cubes beside a rod.", watch="Circling the cube. Response: “Which is worth 10?”"),
])
guides(L, "ido", [
    _gd(intro="In this problem we count ten frames and ones.",
        steps=["Point to each full frame: 10, 20, 30.", "Count on the ones: 31, 32.", "Say: “3 tens and 2 ones.”", "Write 32."],
        tools=[{"k": "tenframe", "count": 32}, BU(3, 2)], point="Each full frame is a ten, so we count the frames in tens; the 3 in 32 means 3 tens.",
        say="“A full ten frame is one ten.”", student="“There are 3 tens and 2 ones. The number is 32.”", ell="Point as you say “ten” and “ones”.",
        tier2="Build 32 with real ten frames.", watch="Writing 23. Response: “Tens digit first. How many tens?”"),
    _gd(intro="In this problem we count rods and cubes.",
        steps=["Touch each rod: 10, 20, 30, 40.", "Count on the cubes: 41 ... 47.", "Write 47."],
        tools=[BU(4, 7), HS(47)], point="4 rods are 4 tens; the 4 is written first because it shows the tens.",
        say="“Tens first, then ones.”", student="“4 tens and 7 ones. The number is 47.”", ell="Frame: “There are ___ tens and ___ ones.”",
        tier2="Build 47 with rods and cubes.", watch="Writing 74. Response: “How many tens? Write that digit first.”"),
])
guides(L, "wedo", [
    _gd(intro="In this problem we count ten frames and ones.", steps=["Count the full frames: 10, 20, 30.", "Count on: 31 ... 37.", "Write 37."],
        tools=[{"k": "tenframe", "count": 37}], point="Full frames are tens.", say="“How many full ten frames?”", student="“3 tens and 7 ones. 37.”",
        ell="Choral count in tens.", tier2="Cover the ones first.", watch="Counting every counter. Response: “Count the full frames in tens.”"),
    _gd(intro="In this problem we count rods and cubes.", steps=["Count the rods in tens: 40.", "Count on the cubes: 41 ... 48.", "Write 48."],
        tools=[BU(4, 8)], point="Rods are tens, cubes are ones.", say="“Where can you see a ten?”", student="“4 tens and 8 ones. 48.”",
        ell="Point to a rod: “ten”.", tier2="Build it with base 10.", watch="Writing 12 (4 + 8). Response: “A rod is worth 10, not 1.”"),
    _gd(intro="In this problem we count bundles of straws.", steps=["Each bundle is 10.", "Count 10, 20, 30.", "Count on: 31 ... 36.", "Write 36."],
        tools=[BU(3, 6)], point="A bundle is a ten we do not untie.", say="“Do we untie the bundle?”", student="“3 tens and 6 ones. 36.”",
        ell="Teach “bundle” with real straws.", tier2="Use real bundles.", watch="Writing 9 (3 + 6). Response: “Each bundle is 10.”"),
    _gd(intro="In this problem we count bundles of straws.", steps=["Count the bundles in tens: 50.", "Count on: 51, 52.", "Write 52."],
        tools=[BU(5, 2)], point="Count in tens, then ones.", say="“Count in tens or ones?”", student="“5 tens and 2 ones. 52.”",
        ell="Frame: “There are ___ tens and ___ ones.”", tier2="Use real bundles.", watch="Writing 25. Response: “Tens digit first.”"),
])
guides(L, "youdo", [
    _gd(intro="In this problem we count bundles with no ones.", steps="1. Count the bundles in tens. 2. There are no ones: 0. 3. Write 60.",
        tools=[BU(6, 0)], point="0 ones: the 0 holds the ones place.", tell="“No loose straws means 0 ones.”", ell="Frame: “6 tens and 0 ones.”",
        tier2="Use real bundles.", watch="Writing 6. Response: “6 tens is 60. Write 0 ones.”"),
    _gd(intro="In this problem we count rods and cubes.", steps="1. Count the rods in tens. 2. Count on the cubes. 3. Write the number.",
        tools=[BU(7, 2)], point="Tens, then ones.", tell="“Tens digit first.”", ell="Frame: “___ tens and ___ ones.”", tier2="Build it with base 10.",
        watch="Writing 27. Response: “How many tens?”"),
    _gd(intro="In this problem we count rods and cubes.", steps="1. Count the rods: 30. 2. Count on: 31 ... 34. 3. Write 34.",
        tools=[BU(3, 4)], point="Tens, then ones.", tell="“Count in tens, then count on.”", ell="Choral count.", tier2="Build it with base 10.",
        watch="Writing 7. Response: “A rod is worth 10.”"),
    _gd(intro="In this problem we count 8 rods and 3 cubes.", steps="1. Count the rods: 10 ... 80. 2. Count on: 81, 82, 83. 3. Write 83.",
        tools=[BU(8, 3)], point="★★ Many tens: keep counting in tens.", tell="“Touch each rod as you count.”", ell="Frame: “8 tens and 3 ones.”",
        tier2="Count with a hundred square.", watch="Writing 38. Response: “Tens digit first.”"),
    _gd(intro="In this problem we count 9 bundles and 4 straws.", steps="1. Count the bundles: 10 ... 90. 2. Count on: 91 ... 94. 3. Write 94.",
        tools=[BU(9, 4)], point="★★ Many tens.", tell="“Count every bundle in tens.”", ell="Choral count in tens.", tier2="Use real bundles.",
        watch="Writing 13. Response: “Each bundle is 10.”"),
    _gd(intro="In this problem we draw 42.", steps="1. 42 is 4 tens and 2 ones. 2. Draw 4 rods. 3. Draw 2 cubes.",
        tools=[BU(4, 2)], point="★★ Show a number with tens and ones.", tell="“Draw a long stick for each ten.”", ell="Frame: “I drew 4 tens and 2 ones.”",
        tier2="Build it first, then draw.", watch="Drawing 42 cubes. Response: “Draw tens: 4 rods.”"),
    _gd(intro="In this problem we check what Joud says.", steps="1. Count the bundles: 10, 20. 2. Count on: 21 ... 25. 3. 25, not 70: No.",
        tools=[BU(2, 5)], point="★★★ Count the value, not the number of things.", tell="“Is each bundle worth 10?”", ell="Frame: “Joud is wrong because ___.”",
        tier2="Use real bundles.", watch="Agreeing with Joud. Response: “Count in tens: 10, 20, then the ones.”", reveals="Values tens and ones. Skip if overloaded."),
    _gd(intro="In this problem Yousef needs more candles.", steps="1. 68 is 6 tens and 8 ones. 2. Yousef has 4 tens. 3. Yousef needs 2 tens and 8 ones: 28.",
        tools=[BU(4, 0), HS(68)], point="★★★ Find the missing tens and ones.", tell="“How many tens is 68?”", ell="Frame: “Yousef needs ___ more.”",
        tier2="Build 68, then cover 4 tens.", watch="Writing 64. Response: “The boxes are tens, not ones.”", reveals="Uses place value in a story. Skip if overloaded."),
])
guides(L, "exit", [
    _gd(intro="In this problem we count rods and cubes.", steps=["Count the rods: 40.", "Count on: 45."], point="Read tens and ones.",
        reveals="45. Students who write 54 reverse the digits.", ell="Read aloud.", tier2="Read aloud.", watch="Writing 54. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we check Dawood's number.", steps=["Count the rods: 80.", "Count on: 86."], point="Value, not the number of pieces.",
        reveals="86. Students who write 14 count pieces.", ell="Read aloud.", tier2="Read aloud.", watch="Writing 14. Note it for tomorrow."),
])


# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def S_to(t, o, kind="rods"):
    """support card: build t tens and o ones, count the tens in 10s, then count on the ones."""
    n = 10 * t + o
    thing = {"rods": ("ten rods", "one cubes"), "frames": ("full ten frames", "counters on the last frame"), "straws": ("bundles of 10 straws", "loose straws")}[kind]
    tens = ", ".join(str(10 * i) for i in range(1, t + 1))
    on = f"Count on the ones: {n - o + 1} ... {n}." if o > 1 else (f"Count on the one: {n}." if o == 1 else "There are no ones: 0 ones.")
    return S([f"Build {n}: {t} {thing[0]} and {o} {thing[1]}.", f"Touch each ten and count in tens: {tens}.", on, f"Put the tens under T and the ones under O on a chart."],
             [f"Draw {t} long sticks and {o} small squares.", f"Write {10 * t} under the sticks and {o} under the squares.", f"Write {n}: tens digit {t}, ones digit {o}."],
             f"“Each ten is worth 10, so we count them in 10s. {t} tens and {o} ones is {n}.”",
             [BU(t, o), {"k": "pvchart", "cols": ["T", "O"], "digits": n}, {"k": "tenframe", "count": min(n, 10)} if n <= 20 else HS(n)])


SUPPORT = {
    "prereq": [
        S(["Fill a ten frame with counters.", "Count them: 10.", "No gaps: a full frame is 1 ten."], ["Draw a ten frame.", "Draw a dot in every square.", "Write 10."],
          "“A full frame always holds 10, so we can say ten at once.”", [{"k": "tenframe", "count": 10}]),
        S(["Lay out bundles of 10 straws one at a time.", "Count 10, 20, 30, 40, 50."], ["Draw a number line 0 to 60.", "Draw jumps of 10.", "Write 40 and 50."],
          "“Each bundle adds 1 ten.”", [{"k": "hundred", "end": 100, "multiples": 10}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "jumps": [[30, 40, "+10"], [40, 50, "+10"]]}]),
        S(["Lay 10 cubes next to a rod.", "Same length: the rod is 10 cubes.", "Hold up the rod: “one ten”."], ["Draw a rod with 10 squares.", "Draw 1 cube.", "Circle the rod."],
          "“The rod is 10 cubes joined, so it is worth 10.”", [{"k": "rod"}, {"k": "cube"}, BU(1, 0)]),
    ],
    "ido": [S_to(3, 2, "frames"), S_to(4, 7)],
    "wedo": [S_to(3, 7, "frames"), S_to(4, 8), S_to(3, 6, "straws"), S_to(5, 2, "straws")],
    "youdo": [S_to(6, 0, "straws"), S_to(7, 2), S_to(3, 4), S_to(8, 3), S_to(9, 4, "straws"), S_to(4, 2),
              S(["Build Joud's picture: 2 bundles and 5 straws.", "Count the bundles in tens: 10, 20.", "Count on: 21 ... 25.", "25 is not 70."],
                ["Draw 2 sticks and 5 dots.", "Write 20 + 5 = 25."], "“Each bundle is worth 10. 2 tens and 5 ones is 25.”", [BU(2, 5), {"k": "pvchart", "cols": ["T", "O"], "digits": 25}]),
              S(["Build 68: 6 rods and 8 cubes.", "Cover 4 rods: Yousef has these.", "Count what is left: 2 rods and 8 cubes, 28."],
                ["Draw a bar of 68.", "Split it: 40 and ?.", "Count on from 40 to 68: 2 tens and 8 ones."], "“Yousef has 4 tens. 68 needs 6 tens and 8 ones. 2 tens and 8 ones more.”",
                [BU(6, 8), {"k": "barmodel", "mode": "partwhole", "whole": 68, "parts": [40, "?"], "answer": 28}, {"k": "numberline", "from": 40, "to": 70, "jumps": [[40, 60, "+20"], [60, 68, "+8"]]}])],
    "exit": [S_to(4, 5), S_to(8, 6)],
}
for _sec, _lst in SUPPORT.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we add 7 and 3.", steps=["Start at 7.", "Count on 3: 8, 9, 10.", "Write 10."],
        point="7 and 3 is a number bond to 10: they fill a ten frame.", ell="Frame: “7 and 3 is ___.”", tier2="Fill a ten frame: 7 red, 3 yellow.",
        watch="Writing 9. Response: “Count on from 7.”", tools=[{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [7, 3]}],
        support=S(["Put 7 red counters on a ten frame.", "Add 3 yellow counters.", "The frame is full: 10."], ["Draw a ten frame.", "Draw 7 dots and 3 crosses.", "Write 7 + 3 = 10."],
                  "“7 and 3 fill the frame, so they make 10.”", [{"k": "tenframe", "count": 10}])),
    _gd(intro="In this box we find the longer line.", steps=["Look where the lines start.", "Look where they end.", "Circle the longer line."],
        point="Lines that start together: the one that goes further is longer.", ell="Frame: “The ___ line is longer.”", tier2="Lay 2 paper strips on the lines.",
        watch="Circling the bottom line. Response: “Which one goes further?”",
        tools=[{"k": "unitmeasure", "items": [{"name": "top", "len": 8, "color": "red"}, {"name": "bottom", "len": 5, "color": "blue"}]}],
        support=S(["Lay 2 paper strips on the lines.", "Line up the starts.", "The strip that sticks out is longer."], ["Count squares along each line.", "More squares: longer."],
                  "“Line up the starts, then look at the ends.”", [{"k": "unitmeasure", "items": [{"name": "top", "len": 8, "color": "red"}, {"name": "bottom", "len": 5, "color": "blue"}], "units": True}])),
    _gd(intro="In this box we find the number after 49.", steps=["Say 47, 48, 49.", "The next number is 50.", "Circle 50."],
        point="After 49 the ones are full: 9 ones and 1 more make a new ten, 50.", ell="Frame: “After 49 comes ___.”", tier2="Point along a hundred square.",
        watch="Circling 410. Response: “Say it: forty-nine, then fifty.”", tools=[{"k": "numbertrack", "from": 46, "to": 51, "hide": [50]}],
        support=S(["Build 49: 4 rods and 9 cubes.", "Add 1 cube: 10 cubes make a new rod.", "5 rods: 50."], ["Draw a number line 45 to 52.", "Jump 1 from 49.", "Write 50."],
                  "“9 ones and 1 more is a new ten: 50.”", [BU(4, 9), {"k": "hundred", "end": 100, "shade": [49, 50]}])),
    _gd(intro="In this box we count in 5s.", steps=["Say 5, 10, 15.", "5 more is 20.", "Write 20."],
        point="Counting in 5s adds 5 each time: 15 and 5 more is 20.", ell="Frame: “After 15 comes ___ in 5s.”", tier2="Count hands of 5 fingers.",
        watch="Writing 16. Response: “We jump 5 each time.”", tools=[{"k": "hundred", "multiples": 5, "window": [1, 30]}],
        support=S(["Hold up 4 hands of 5 fingers (2 children).", "Count each hand: 5, 10, 15, 20."], ["Draw 4 rows of 5 dots.", "Count each row: 5, 10, 15, 20."],
                  "“Each group is 5. 4 groups of 5 is 20.”", [{"k": "counters", "n": 20, "rows": 5}, {"k": "numberline", "from": 0, "to": 25, "jumps": [[15, 20, "+5"]]}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [7, 3]}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 10, "+3"]]}],
        [{"k": "unitmeasure", "items": [{"name": "top", "len": 8, "color": "red"}, {"name": "bottom", "len": 5, "color": "blue"}]}, {"k": "numrods", "rods": [8, 5]}, {"k": "cube", "towers": [8, 5]}],
        [{"k": "numbertrack", "from": 46, "to": 51, "hide": [50]}, {"k": "bundles", "tens": 4, "ones": 9}, {"k": "hundred", "end": 100, "shade": [49, 50]}],
        [{"k": "hundred", "multiples": 5, "window": [1, 30]}, {"k": "counters", "n": 20, "rows": 5}, {"k": "numberline", "from": 0, "to": 25, "jumps": [[15, 20, "+5"]]}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 10}, {"k": "counters", "n": 10, "rows": 5}, {"k": "rekenrek", "beads": 20, "show": 10}],
        [{"k": "bundles", "tens": 3, "ones": 0}, {"k": "base10", "a": 30, "b": 20, "op": "+", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "multiples": 10}],
        [{"k": "bundles", "tens": 1, "ones": 0}, {"k": "base10", "a": 10, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 10}],
    ],
    "ido": [
        [{"k": "bundles", "tens": 3, "ones": 2}, {"k": "base10", "a": 32, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 32}],
        [{"k": "bundles", "tens": 4, "ones": 7}, {"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 47}],
    ],
    "wedo": [
        [{"k": "bundles", "tens": 3, "ones": 7}, {"k": "base10", "a": 37, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 37}],
        [{"k": "bundles", "tens": 4, "ones": 8}, {"k": "base10", "a": 48, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 48}],
        [{"k": "bundles", "tens": 3, "ones": 6}, {"k": "base10", "a": 36, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 36}],
        [{"k": "bundles", "tens": 5, "ones": 2}, {"k": "base10", "a": 52, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 52}],
    ],
    "youdo": [
        [{"k": "bundles", "tens": 6, "ones": 0}, {"k": "base10", "a": 60, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 60}],
        [{"k": "bundles", "tens": 7, "ones": 2}, {"k": "base10", "a": 72, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 72}],
        [{"k": "bundles", "tens": 3, "ones": 4}, {"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 34}],
        [{"k": "bundles", "tens": 8, "ones": 3}, {"k": "base10", "a": 83, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 83}],
        [{"k": "bundles", "tens": 9, "ones": 4}, {"k": "base10", "a": 94, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 94}],
        [{"k": "bundles", "tens": 4, "ones": 2}, {"k": "base10", "a": 42, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 42}],
        [{"k": "bundles", "tens": 2, "ones": 5}, {"k": "base10", "a": 25, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 25}],
        [{"k": "bundles", "tens": 4, "ones": 0}, {"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 40}],
    ],
    "exit": [
        [{"k": "bundles", "tens": 4, "ones": 5}, {"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 45}],
        [{"k": "bundles", "tens": 8, "ones": 6}, {"k": "base10", "a": 86, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 86}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10}, {"k": "tenframe", "count": 7, "count2": 3}),
        ({"k": "unitmeasure", "items": [{"name": "top", "len": 8, "color": "red"}, {"name": "bottom", "len": 5, "color": "blue"}], "units": True}, {"k": "unitmeasure", "items": [{"name": "top", "len": 8, "color": "red"}, {"name": "bottom", "len": 5, "color": "blue"}]}),
        ({"k": "base10", "a": 49, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 46, "to": 51, "marks": [50]}),
        ({"k": "counters", "n": 20, "rows": 5}, {"k": "numberline", "from": 0, "to": 25, "jumps": [[15, 20, "+5"]]}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 10}, {"k": "dotcards", "n": 10, "layout": "frame"}),
        ({"k": "bundles", "tens": 3, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "jumps": [[30, 40, "+10"], [40, 50, "+10"]]}),
        ({"k": "base10", "a": 10, "op": "show", "cols": ["T", "O"]}, {"k": "rod"}),
    ],
    "ido": [
        ({"k": "tenframe", "count": 32}, {"k": "bundles", "tens": 3, "ones": 2}),
        ({"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 7}),
    ],
    "wedo": [
        ({"k": "tenframe", "count": 37}, {"k": "bundles", "tens": 3, "ones": 7}),
        ({"k": "base10", "a": 48, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 8}),
        ({"k": "bundles", "tens": 3, "ones": 6}, {"k": "pvchart", "cols": ["T", "O"], "digits": 36}),
        ({"k": "bundles", "tens": 5, "ones": 2}, {"k": "pvchart", "cols": ["T", "O"], "digits": 52}),
    ],
    "youdo": [
        ({"k": "bundles", "tens": 6, "ones": 0}, {"k": "pvchart", "cols": ["T", "O"], "digits": 60}),
        ({"k": "base10", "a": 72, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 7, "ones": 2}),
        ({"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 4}),
        ({"k": "base10", "a": 83, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 8, "ones": 3}),
        ({"k": "bundles", "tens": 9, "ones": 4}, {"k": "pvchart", "cols": ["T", "O"], "digits": 94}),
        ({"k": "base10", "a": 42, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 2}),
        ({"k": "bundles", "tens": 2, "ones": 5}, {"k": "pvchart", "cols": ["T", "O"], "digits": 25}),
        ({"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 68, "parts": [40, "?"], "answer": 28}),
    ],
    "exit": [
        ({"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 5}),
        ({"k": "base10", "a": 86, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 8, "ones": 6}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 7 + 3 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='point', prompt='Point to the longer line.', at='top', correct_when='Points to the top line', tool={'k': 'unitmeasure', 'items': [{'name': 'top', 'len': 8, 'color': 'red'}, {'name': 'bottom', 'len': 5, 'color': 'blue'}]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[410, 50, 40], answer=50, correct_when='Points to or taps 50: 50', tool={'k': 'numbertrack', 'from': 46, 'to': 51, 'hide': [50]}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[15, 20, 25], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'hundred', 'multiples': 5, 'window': [1, 30]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10 (one ten)', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}], correct_when='Says 40 and 50 (or holds up the cards): 40, 50', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
        dict(mode='point', prompt='Point to the ten.', correct_when='Points to the rod', tool={'k': 'bundles', 'tens': 1, 'ones': 0}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[31, 32, 33], answer=32, correct_when='Shows 32 (the number cards): 3 tens 2 ones · 32', tool={'k': 'bundles', 'tens': 3, 'ones': 2}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[46, 47, 48], answer=47, correct_when='Shows 47 (the number cards): 4 tens 7 ones · 47', tool={'k': 'bundles', 'tens': 4, 'ones': 7}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[36, 37, 38], answer=37, correct_when='Shows 37 (the number cards): 3 tens 7 ones · 37', tool={'k': 'bundles', 'tens': 3, 'ones': 7}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[47, 48, 49], answer=48, correct_when='Shows 48 (the number cards): 4 tens 8 ones · 48', tool={'k': 'bundles', 'tens': 4, 'ones': 8}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[35, 36, 37], answer=36, correct_when='Shows 36 (the number cards): 3 tens 6 ones · 36', tool={'k': 'bundles', 'tens': 3, 'ones': 6}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[51, 52, 53], answer=52, correct_when='Shows 52 (the number cards): 5 tens 2 ones · 52', tool={'k': 'bundles', 'tens': 5, 'ones': 2}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[59, 60, 61], answer=60, correct_when='Shows 60 (the number cards): 6 tens 0 ones · 60', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[71, 72, 73], answer=72, correct_when='Shows 72 (the number cards): 7 tens 2 ones · 72', tool={'k': 'bundles', 'tens': 7, 'ones': 2}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[33, 34, 35], answer=34, correct_when='Shows 34 (the number cards): 3 tens 4 ones · 34', tool={'k': 'bundles', 'tens': 3, 'ones': 4}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[82, 83, 84], answer=83, correct_when='Shows 83 (the number cards): 8 tens 3 ones · 83', tool={'k': 'bundles', 'tens': 8, 'ones': 3}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[93, 94, 95], answer=94, correct_when='Shows 94 (the number cards): 9 tens 4 ones · 94', tool={'k': 'bundles', 'tens': 9, 'ones': 4}),
        dict(mode='build', prompt='Use straw bundles to show 42.', correct_when='Builds it: 4 rods and 2 cubes', tool={'k': 'bundles', 'tens': 4, 'ones': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Joud right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 2 tens and 5 ones = 25 straws', tool={'k': 'bundles', 'tens': 2, 'ones': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[27, 28, 29], answer=28, correct_when='Shows 28 (the number cards): 2 more tens and 8 more ones = 28 candles', tool={'k': 'bundles', 'tens': 4, 'ones': 0}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 4 tens 5 ones · 45', tool={'k': 'bundles', 'tens': 4, 'ones': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[85, 86, 87], answer=86, correct_when='Shows 86 (the number cards): 86 (8 tens and 6 ones)', tool={'k': 'bundles', 'tens': 8, 'ones': 6}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402
_PV = lambda n: {"k": "pvchart", "cols": ["T", "O"], "digits": n}
# decision 7: a partly worked We Do 1 (the I Do 1 type): the full ten frames are counted in tens; students count on the ones and write 26
add_problem(L, "wedo", dict(prompt="Write the number.", svg=tfn(26, cell=30, per=4), work=eq("2 full ten frames: 10, 20.") + TO, a="2 tens 6 ones · 26",
                            notes="Partly worked: the 2 full ten frames are counted in tens. Students count on the ones and write 26."),
            dict(intro="In this problem we finish the last step.", point="The 2 full frames are 2 tens: 10, 20. Count on the ones: 21 ... 26. The number is 26.",
                 steps=["Read the first line: 10, 20.", "Count on the ones: 21, 22 ... 26.", "Students write 26."],
                 say="“The tens are counted: 10, 20. Count on the ones. What is the number?”", student="“There are 2 tens and 6 ones. The number is 26.”",
                 ell="Frame: “There are ___ tens and ___ ones.”", tier2="Build 26 with 2 real ten frames and 6 counters.",
                 watch="Writing 62. Response: “Tens digit first. How many tens?”",
                 stuck="Reteach the prerequisite: a full ten frame is 1 ten. Fill a frame, count it once, then say “10” for each full frame.",
                 tools=[{"k": "tenframe", "count": 26}, BU(2, 6)]),
            S_to(2, 6, "frames"),
            best=[{"k": "tenframe", "count": 26}, BU(2, 6), _PV(26)], tools=({"k": "tenframe", "count": 26}, BU(2, 6)),
            nopencil=dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[25, 26, 62], answer=26,
                          correct_when='Shows 26 (the number cards): 2 tens 6 ones · 26', tool=BU(2, 6)), at=0)
# decision 7: 3 ★ problems of one type in a row (write the number from rods and cubes, the I Do 2 type): 72, 34 and a new 56
move(L, "youdo", 0, 2)          # the bundles of 60 follow
add_problem(L, "youdo", dict(stars=1, prompt="Write the number.", svg=B10(5, 6), work=TO, a="5 tens 6 ones · 56"),
            dict(intro="In this problem we count rods and cubes.", steps="1. Count the rods: 10 ... 50. 2. Count on: 51 ... 56. 3. Write 56.",
                 point="Tens, then ones.", tell="“Tens digit first.”", ell="Frame: “___ tens and ___ ones.”", tier2="Build it with base 10.",
                 watch="Writing 65. Response: “How many tens? Write that digit first.”",
                 stuck="Reteach the prerequisite: a rod is 10 cubes. Lay 10 cubes next to a rod, then count rods in tens: 10, 20, 30.", tools=[BU(5, 6)]),
            S_to(5, 6), best=[BU(5, 6), _PV(56), HS(56)], tools=(BU(5, 6), _PV(56)),
            nopencil=dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[55, 56, 65], answer=56,
                          correct_when='Shows 56 (the number cards): 5 tens 6 ones · 56', tool=BU(5, 6)), at=2)
_R = "Reteach the prerequisite: a rod is 10 cubes. Lay 10 cubes next to a rod, then count rods in tens: 10, 20, 30."
_F = "Reteach the prerequisite: a full ten frame is 1 ten. Fill a frame, count it once, then say “10” for each full frame."
_B = "Reteach the prerequisite: a bundle is 10 straws. Untie one bundle and count it, then tie it again and count bundles in tens."
_D = "Reteach the prerequisite: the tens digit comes first. Put digit cards on a T | O chart: tens on the left."
fill_teacher(L, {
    "prereq": [(None, None), (None, "Reteach the prerequisite: count in tens on a hundred square. Point down the last column: 10, 20, 30."),
               (None, "Reteach the prerequisite: lay 10 cubes next to a rod. The same length: the rod is 10.")],
    "ido": [(None, _F), (None, _D)],
    "wedo": [(None, None), (None, _F), (None, _R), (None, _B), (None, _D)],
    "youdo": [(None, _D), (None, _R), (None, None), (None, "Reteach the prerequisite: 0 ones. Build 60 with 6 bundles and no loose straws: 6 tens and 0 ones."),
              (None, _R), (None, _B), (None, _R), (None, _B),
              (None, "Reteach the prerequisite: count on in tens from 40 to 60, then count on the ones to 68.")],
    "exit": [("“Read it yourself. Tens first, then ones.”", _D), ("“Read it yourself. Count the rods in tens.”", _R)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "write the number from rods and cubes" problems
for _p in L["wedo"][2:]: _p["extra"] = True        # taught on the slides; off the main sheet, so the ★ block fits
