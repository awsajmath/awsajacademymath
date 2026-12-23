"""Grade 2 · Represent numbers to 100.
Sources: WRM Y3 Autumn Block 1 (Place value) Step 1 teaching slides, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). A 2-digit number is a number of tens and a number of ones; 10 ones make 1 ten. Read numbers from
a bead string and base 10 (any layout), exchange 1 ten for 10 ones (41 = 3 tens and 11 ones), and record with lines
and dots (a line is a ten, a dot is a one). Place value counters are not used (WRM: they hide that a ten is 10 ones).
Test format added (CCSS G2 NBT test Q3): count tens rods and say how many groups of 100 (10 tens = 100).
Also practised: circle all that apply, multiple choice, True / False with Explain. Pictures are our own. Year build yb77."""
from defs._k_w09 import trk
from defs._yb77 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, beads, tens_rods, ld,
                        drawbox, lettered, hrods)
from defs._yb18 import W
from lessons import yes_no
import svg as _svg_mod

TO = "{B} tens and {B} ones"
NUM = "The number is {B}."

WARM4 = [
    calc("6 + 4 =", "10", "Addition facts", "fluency"),
    Wm(wq("Count in 2s.", trk([2, 4, 6, None], cell=78, h=66, fs=32)), "8", "Count in 2s: 2, 4, 6, ___", "Counting", "last term"),
    calc("15 − 5 =", "10", "Subtraction", "last term"),
    Wm(wq("Count in 5s.", trk([5, 10, 15, None], cell=78, h=66, fs=32)), "20", "Count in 5s: 5, 10, 15, ___", "Counting", "earlier grade"),
]

L = dict(
    id="G2_Represent_numbers_to_100", warm_h=30, check_h=48,
    tools=["rod", "cube", "pvchart", "hundred", "numberline"],
    grade="Grade 2",
    title="Represent numbers to 100",
    ican="I can show a number to 100 as tens and ones.",
    ccss="2.NBT.A.1",
    wrm="WRM Year 3 · Autumn Block 1 · Step 1",
    prereq=[
        dict(q=wq("10 ones make how many tens?", tens_rods(0, 10, s=22), "{B} ten"), a="1", slide="10 ones = ___ ten"),
        dict(q=wq("How many cubes?", tens_rods(1, 4, s=20), "{B}"), a="14", slide="1 ten and 4 ones. How many cubes?"),
        dict(q=wq("Count in 10s.", trk([40, 50, 60, None], cell=78, h=66, fs=32)), a="70", slide="40, 50, 60, ___"),
    ],
    intro=dict(
        vocab=[("tens", "groups of 10"), ("ones", "single objects"), ("exchange", "swap 10 ones for 1 ten")],
        svg=tens_rods(4, 2, s=24),
        rule="Count the tens first: 10, 20, 30, 40. Then the ones: 41, 42. 4 tens and 2 ones make 42.",
        stem="There are ___ tens and ___ ones. The number is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Count the beads.", svg=beads(23, r=14), work=frs(TO, NUM), a="2 tens and 3 ones. 23.",
             notes="Each color is a ten. Count the tens: 10, 20. Then the ones: 21, 22, 23."),
        dict(wide=True, prompt="Count the tens and ones.", svg=tens_rods(4, 2, s=24), work=frs(TO, NUM), a="4 tens and 2 ones. 42.",
             notes="A rod is a ten. 10, 20, 30, 40, then 41, 42. The 4 is the tens digit."),
    ],
    wedo=[
        dict(wide=True, prompt="Circle all the pictures that show 32.", svg=lettered([hrods(3, 2, s=20), hrods(2, 3, s=20), ld(3, 2, h=104, gap=36, r=10)], gap=60),
             work=choices(["A", "B", "C"]), a="A and C",
             notes="A: 3 tens 2 ones. B: 2 tens 3 ones is 23. C: 3 lines and 2 dots is 32. Count tens and ones, not the shape of the picture."),
        dict(wide=True, prompt="Exchange 1 ten for 10 ones. Complete.", svg=tens_rods(4, 1, s=20), work=frs("41 = 4 tens and {B} one", "41 = 3 tens and {B} ones"),
             a="1; 11", notes="Break 1 rod into 10 cubes. 3 tens are left. 1 one + 10 ones = 11 ones. Still 41."),
        dict(wide=True, prompt="Draw 43 with lines and dots.", svg=W(_svg_mod.side_by_side(tens_rods(4, 3, s=22), drawbox(640, 240, "a line = 1 ten · a dot = 1 one"), gap=30)), work=fr(TO),
             a="4 lines and 3 dots. 4 tens and 3 ones.", notes="4 lines for the tens, 3 dots for the ones. Do not draw the cubes in each ten."),
        dict(wide=True, prompt="Khadija says: “This shows 34.” Is Khadija right? Circle Yes or No.", svg=ld(4, 3, h=120), work=yes_no() + fr(NUM),
             a="No. 4 tens and 3 ones is 43.", notes="Count the lines first: 4 tens is 40. 3 dots: 43. Khadija swapped the digits."),
        # partly worked (decision 7): the tens and ones line is written; students finish the last step. Moved to We Do 1 at the end of the file.
        dict(prompt="Count the tens and ones.", svg=tens_rods(3, 5, s=20), work=frs("3 tens and 5 ones", NUM), a="35",
             notes="Partly worked: the first line is done. Students write the number."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the tens and ones.", svg=tens_rods(5, 6, s=20), work=fr(NUM), a="56"),
        dict(stars=1, prompt="Count the beads.", svg=beads(37, r=12, per=20), work=frs(TO, NUM), a="3 tens and 7 ones. 37."),
        dict(stars=1, prompt="Write the number.", svg=ld(6, 4, h=120), work=fr(NUM), a="64"),
        dict(stars=2, prompt="Draw 50 with lines and dots.", svg=drawbox(600, 300), work=fr(TO), a="5 lines, 0 dots. 5 tens and 0 ones."),
        dict(stars=2, wide=True, prompt="Exchange 1 ten for 10 ones. Complete.", svg=tens_rods(4, 7, s=20), work=frs("47 = 4 tens and {B} ones", "47 = 3 tens and {B} ones"), a="7; 17"),
        dict(stars=2, prompt="Which number is 8 tens and 5 ones? Circle it.", work=mc(["58", "85", "805"]), a="b) 85"),
        dict(stars=3, wide=True, prompt="10 tens make 100. Count the tens. How many groups of 100?", svg=tens_rods(10, 0, s=19),
             work=frs("There are {B} tens.", "{B} tens = {B} group of 100"), a="10 tens; 10 tens = 1 group of 100 (100)."),
        dict(stars=3, prompt="Use the cards 7, 0 and 2. Make the smallest 2-digit number.", work=choices([7, 0, 2]) + fr(NUM),
             a="20. 0 tens is not a 2-digit number, so 2 goes in the tens."),
    ],
    exit=[
        dict(wide=True, prompt="Draw 52 with lines and dots.", svg=drawbox(800, 240), work=fr(TO), a="5 lines, 2 dots. 5 tens and 2 ones."),
        dict(wide=True, prompt="A bead string has 6 tens and 7 ones. Write the number.", work=fr(NUM), a="67"),
    ],
)
L["student_intro"] = "In this lesson we will show numbers to 100 as tens and ones. 10 ones make 1 ten."
finish_warm(L, WARM4, "Count on from 6 with fingers for box 1; pairs of cubes for box 2; count back on a number line for box 3; count in 5s with hands for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 1 · Step 1 · Represent numbers to 100"
L["guide_url"] = ""
L["guide"] = guide(
    one="A 2-digit number is a number of tens and a number of ones, and 10 ones make 1 ten: “There are ___ tens and ___ ones. The number is ___.”",
    dnm="count a ten as 10, not 1. The first digit is the tens: 4 tens and 3 ones is 43, not 34. A line is a ten, a dot is a one.",
    model="Bead strings and base 10 (a rod is 10 cubes long), then lines and dots to record.",
    avoid="Place value counters (they hide that a ten is 10 ones). Numbers past 100.",
    strands=["addition facts (fluency)", "counting in 2s (last term)", "subtraction (last term)", "counting in 5s (earlier grade)"],
    checks=["40, 50, 60, 70.", "10 ones = 1 ten.", "1 ten and 4 ones is 14."],
    gate="if “10 ones = 1 ten” is not secure, stop here. Make a ten from 10 cubes and put it beside a rod: the same length.",
    vocab=[("tens", "groups of 10"), ("ones", "single objects"), ("exchange", "swap 10 ones for 1 ten")],
    words=["“How many ones make 1 ten?”", "“How many tens? How many ones?”", "“Is it quicker to count in ones or in tens?”", "“How else can you show this number?”"],
    routine="See it, touch it (tens first, then ones), say it with the stem, write it.",
    route=["Recap: 10 ones = 1 ten; count in 10s.", "Bead string: 23 (2 tens, 3 ones).", "Base 10: 42.", "We Do 1, partly worked: 3 tens and 5 ones is written; students write 35.", "Which pictures show 32? Count tens and ones in any layout.",
           "Exchange: 41 = 3 tens and 11 ones.", "Record with lines and dots."],
    ido_watch=["<b>Counts a rod as 1:</b> “How many cubes long is a rod? Count with me: it is 10.”", "<b>Says “four two”:</b> “Say it: 4 tens and 2 ones. Forty-two.”"],
    talk="Partner A builds a number with rods and cubes. Partner B says the stem: “___ tens and ___ ones. The number is ___.” Swap.",
    wedo_watch=["<b>Picks B for 32:</b> “Count the tens in B. 2 tens is 20.”", "<b>Says Yes to Khadija:</b> “Which digit tells the tens? Count the lines.”"],
    stuck="Use a smaller number (23) with real rods and cubes. Cover the ones, count the tens, then show the ones.",
    indep="Check every child's first ★ problem within 2 minutes. Rods and cubes on every table. Read each question aloud.",
    skip="Protect: read and write numbers as tens and ones; lines and dots. Leave digit cards (★★★) until the core is secure.",
    exits=["52: 5 lines, 2 dots; 5 tens and 2 ones.", "6 tens and 7 ones is 67."],
    show="Show Khadija's picture of 43 read as “34”. “Is Khadija right? How do you know?” (No: 4 tens and 3 ones is 43.)",
    stems="“There are ___ tens and ___ ones.” “The number is ___.” “Ten ones are equal to one ten.” “A line is a ten; a dot is a one.”",
    support="Base 10 rods and cubes, bead strings, straws in bundles of 10, a hundred square.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: tens, ones and exchange.",
                      point="A rod is 10 cubes joined, so we count rods in 10s: 10, 20, 30, 40. Then we count on the ones: 41, 42. 4 tens and 2 ones make 42.",
                      ell="Hold up a rod: “ten.” A cube: “one.” Swap 10 cubes for a rod: “exchange.” Students echo.",
                      student="“There are 4 tens and 2 ones. The number is 42.” Choral, partner, alone.",
                      tier2="Lay 10 cubes next to a rod: the same length. Then build 42.",
                      watch="Children who count each rod as 1. Response: “Count the cubes in a rod. It is 10.”")

R = lambda t, o: {"k": "bundles", "tens": t, "ones": o}
HS = {"k": "hundred"}
PVC = lambda d: {"k": "pvchart", "cols": ["T", "O"], "digits": d}
attach(L, {
    "prereq": [
        N("In this problem we exchange 10 ones.", "10 single cubes join to make 1 rod: 1 ten.", ["Count 10 cubes.", "Join them.", "Write 1."],
          "Frame: “10 ones make 1 ten.”", "Join 10 real cubes and lay them by a rod.", "Writing 10. Response: “How many rods do 10 cubes make?”", tools=[R(1, 0)],
          stuck="Gate: if this is not secure, build a ten from 10 cubes before the lesson."),
        N("In this problem we count a ten and 4 ones.", "The rod is 10; count on 4: 11, 12, 13, 14.", ["Say 10 for the rod.", "Count on the cubes.", "Write 14."],
          "Frame: “1 ten and 4 ones is 14.”", "Real rod and cubes.", "Writing 5 (rod counted as 1). Response: “The rod is 10.”", tools=[PVC("14")]),
        N("In this problem we count in 10s.", "Each step adds 1 ten: 60, then 70.", ["Say 40, 50, 60.", "Add 1 more ten.", "Write 70."], "Frame: “After 60 comes 70.”",
          "Hundred square: go down 1 row.", "Writing 61. Response: “We count in 10s.”", tools=[HS]),
    ],
    "ido": [
        N("In this problem we count a bead string.", "Each color is a group of 10 beads, so we count the colors in 10s: 10, 20. Then the ones: 21, 22, 23.",
          ["Count the tens: 10, 20.", "Count on the ones: 21, 22, 23.", "Say: “2 tens and 3 ones. The number is 23.”"],
          "Point to a color group: “ten.” Frame: “There are 2 tens and 3 ones.”", "A real bead string; slide each ten across.",
          "Counting every bead from 1. Response: “Is it quicker to count in tens?”", say="“How many tens? How many ones?”", tools=[R(2, 3)]),
        N("In this problem we read base 10.", "A rod is 10 cubes long, so 4 rods are 40. 2 more cubes make 42. The tens digit is 4.",
          ["Touch each rod: 10, 20, 30, 40.", "Touch each cube: 41, 42.", "Write 42: 4 tens, 2 ones."],
          "Frame: “4 tens and 2 ones. The number is 42.”", "Build it with real rods and cubes.", "Writing 24. Response: “Which digit is the tens? How many rods?”",
          tools=[PVC("42")]),
    ],
    "wedo": [
        N("In this problem we find all the pictures of 32.", "The layout can change; the number depends on how many tens and ones. A and C show 3 tens and 2 ones.",
          ["Count tens and ones in A: 32.", "In B: 2 tens, 3 ones, 23.", "In C: 3 lines, 2 dots, 32.", "Circle A and C."],
          "Teach “circle all”: there may be more than 1. Frame: “A shows 3 tens and 2 ones.”", "Build 32 with rods; hold it next to each picture.",
          "Circling B. Response: “How many tens in B?”", tools=[PVC("32")]),
        N("In this problem we exchange 1 ten for 10 ones.", "We can break 1 ten into 10 ones. 41 is still 41: 3 tens and 11 ones.",
          ["41 = 4 tens and 1 one.", "Break 1 rod into 10 cubes.", "3 tens are left.", "1 + 10 = 11 ones."],
          "Frame: “41 is 3 tens and 11 ones.”", "Swap a real rod for 10 cubes.", "Writing 3 tens and 1 one. Response: “Where did the 10 cubes go?”", tools=[R(4, 1)]),
        N("In this problem we draw 43 with lines and dots.", "A line stands for 1 ten, so we do not draw its 10 cubes. 4 lines, 3 dots.",
          ["Draw 4 lines.", "Draw 3 dots.", "Say: “4 tens and 3 ones.”"], "Frame: “The line is a ten; the dot is a one.”", "Build 43 first, then draw it. No cubes? Use the picture of 43 on the slide.",
          "Drawing 43 dots or 3 lines and 4 dots. Response: “How many tens in 43?”",
          say="“Look at the rods. 4 tens: draw 4 lines. 3 ones: draw 3 dots.”", stuck="Reteach the prerequisite: 1 rod is 1 ten. Lay a pencil line on each rod in the picture, then a dot on each cube.", tools=[PVC("43")]),
        N("In this problem we check Khadija.", "4 lines are 4 tens, 40. 3 dots: 43. Khadija swapped the tens and ones.", ["Count the lines: 4 tens.", "Count the dots: 3 ones.", "Circle No.", "Write 43."],
          "Frame: “Khadija is wrong because there are 4 tens.”", "Build both 34 and 43 with rods.", "Circling Yes. Response: “The tens digit comes first.”",
          say="“Is Khadija right? Count the lines. How many tens?”", stuck="Reteach the prerequisite: the first digit is the tens. Build 34 and 43 with rods side by side.", tools=[PVC("43")]),
        N("In this problem we finish the last step.", "The first line is done: 3 tens and 5 ones. Students finish the last step and write the number, 35.",
          ["Read the first line together: 3 tens and 5 ones.", "Touch the rods: 10, 20, 30. Count on the cubes: 31 to 35.", "Students write 35 in the box."],
          "Frame: “3 tens and 5 ones. The number is ___.”", "Real rods and cubes: build 35 first.", "Writing 53. Response: “Which digit is the tens? How many rods?”",
          say="“The first line is done. 3 tens and 5 ones. What is the number?”",
          stuck="Reteach the prerequisite: count in 10s (10, 20, 30), then count on in ones. Use the rods on the slide.", tools=[PVC("35")]),
    ],
    "youdo": [
        N("In this problem we read base 10.", "5 rods are 50; 6 cubes: 56.", ["Count the rods in 10s.", "Count on the cubes.", "Write 56."], "Frame: “5 tens and 6 ones is 56.”",
          "Real rods and cubes.", "Writing 65. Response: “Tens first.”", tell="“Count the rods in 10s first.”", tools=[PVC("56")]),
        N("In this problem we count a bead string.", "3 color groups: 30. 7 more: 37.", ["Count the tens: 10, 20, 30.", "Count on: 31 to 37.", "Write 3, 7 and 37."],
          "Frame: “3 tens and 7 ones.”", "A real bead string.", "Counting from 1 and losing count. Response: “Count the tens first.”",
          tell="“Each color is 10.”", tools=[R(3, 7)]),
        N("In this problem we read lines and dots.", "6 lines are 6 tens, 60. 4 dots: 64.", ["Count the lines.", "Count the dots.", "Write 64."], "Frame: “6 tens and 4 ones.”",
          "Build it with rods.", "Writing 46. Response: “Lines are tens.”", tell="“Lines are tens. Dots are ones.”", tools=[PVC("64")]),
        N("In this problem we draw 50.", "★★ 50 is 5 tens and 0 ones: 5 lines, no dots.", ["Draw 5 lines.", "No dots.", "Write 5 and 0."], "Frame: “5 tens and 0 ones.”",
          "Build 50 with rods.", "Drawing 5 dots. Response: “How many tens in 50?”", tell="“0 ones means no dots.”", tools=[PVC("50")]),
        N("In this problem we exchange 1 ten.", "★★ 47 = 4 tens and 7 ones = 3 tens and 17 ones.", ["4 tens and 7 ones.", "Break 1 ten: 3 tens.", "7 + 10 = 17 ones."],
          "Frame: “47 is 3 tens and 17 ones.”", "Swap a rod for 10 cubes.", "Writing 7 in the second line. Response: “Add the 10 new ones.”",
          tell="“The number stays 47.”", tools=[R(4, 7)]),
        N("In this problem we choose 8 tens and 5 ones.", "★★ 8 tens is 80; 5 more is 85.", ["8 tens: 80.", "5 ones: 85.", "Circle b)."], "Frame: “8 tens and 5 ones is 85.”",
          "Place value chart: 8 in tens, 5 in ones.", "Circling 58. Response: “Which digit shows the tens?”", tell="“The tens digit comes first.”", tools=[PVC("85")]),
        N("In this problem we count 10 tens. This is an assessment question.", "★★★ 10 tens make 100, so the 10 rods make 1 group of 100.",
          ["Count the rods in 10s: 10 to 100.", "Write 10 tens.", "Write 10 tens = 1 group of 100.", "Say: “10 tens make 100.”"],
          "Frame: “10 tens make 100.”", "Lay 10 rods on a hundred flat.", "Writing 10 for the total. Response: “Count in 10s: what do you reach?”",
          tell="“Count the rods in 10s.”", reveals="Sees 10 tens as 100. Skip if overloaded.", tools=[HS]),
        N("In this problem we make the smallest 2-digit number.", "★★★ 0 cannot be the tens digit (02 is just 2). The smallest tens digit is 2, then 0 ones: 20.",
          ["Try the smallest digit in the tens: 0? No.", "Next smallest: 2.", "Put 0 in the ones: 20.", "Explain with tens and ones."],
          "Frame: “20 is smallest because ___.”", "Digit cards on a T O chart.", "Writing 02. Response: “Is 02 a 2-digit number?”",
          tell="“The tens digit cannot be 0.”", reveals="Reasons about zero in the tens. Skip if overloaded.", tools=[PVC("20")]),
    ],
    "exit": [
        N("In this problem we draw 52.", "5 lines, 2 dots: 5 tens and 2 ones.", ["Draw 5 lines.", "Draw 2 dots.", "Write 5 and 2."], "Read the question aloud.",
          "Read aloud; no prompting.", "Drawing 52 dots. Note it.", reveals="Represents and records a number."),
        N("In this problem we read 6 tens and 7 ones.", "60 and 7 is 67.", ["6 tens: 60.", "7 ones: 67."], "Read the question aloud.", "Read aloud.",
          "Writing 76. Note it.", reveals="Reads tens and ones."),
    ],
})


# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides (def-only)
from lessons import _gd as _gd_s


class _Gs(str):
    pass


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _G(**kw):
    g = _Gs(_gd_s(**kw)); g.kw = kw
    return g


def _add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide")
            kw = dict(getattr(g, "kw", None) or {})
            if kw:
                kw["support"] = s
                p["guide"] = _G(**kw)
            else:                                   # an older note string: add the card after it
                assert g, (L["id"], sec, "no guide")
                p["guide"] = str(g) + _gd_s(support=s)


def _to(n, extra=None, say=None):
    """support card: n as tens and ones."""
    t, o = divmod(n, 10)
    return _S([f"Build {n}: {t} rods and {o} cubes." if o else f"Build {n}: {t} rods, no cubes.", f"Touch each rod and count in 10s to {t * 10}.",
               f"Count on the cubes to {n}." if o else "There are no cubes: 0 ones."],
              [f"Draw {t} lines and {o} dots." if o else f"Draw {t} lines.", f"Write {t} in the tens and {o} in the ones: {n}."],
              say or f"“{t} tens and {o} ones. The number is {n}.”", [R(t, o), PVC(str(n))], extra)


L["warm4_guides"] = [
    _G(intro="In this box we add 6 and 4.", steps=["Show 6 on a ten frame.", "Add 4: the frame is full.", "Write 10."],
       point="6 and 4 is a bond to 10: the 4 fill the empty spaces.", ell="Frame: “6 + 4 = ___.”", tier2="Ten frame and counters.",
       watch="Writing 64. Response: “6, then 4 more. How many?”", tools=[{"k": "tenframe", "count": 6, "count2": 4}],
       support=_S(["Put 6 counters on a ten frame.", "Add 4 more: full, 10."], ["Draw a ten frame: 6 dots, then 4."], "“A full frame is 10.”", [{"k": "tenframe", "count": 6, "count2": 4}])),
    _G(intro="In this box we count in 2s.", steps=["Read 2, 4, 6.", "Add 2 more.", "Write 8."],
       point="Each step adds 2, so 6 and 2 more is 8.", ell="Frame: “After 6 comes ___.”", tier2="Pairs of cubes.",
       watch="Writing 7. Response: “We count in 2s: jump 2.”", tools=[{"k": "numberline", "from": 0, "to": 10, "step": 2, "labels": "all"}],
       support=_S(["Make pairs of cubes.", "Count the pairs in 2s: 2, 4, 6, 8."], ["Draw a line 0 to 10. Jump 2 each time."], "“Each jump is 2.”",
                  [{"k": "numberline", "from": 0, "to": 10, "step": 2, "labels": "all"}, {"k": "counters", "n": 8, "rows": 2}])),
    _G(intro="In this box we take 5 from 15.", steps=["15 is 10 and 5.", "Take away the 5.", "10 is left."],
       point="15 is 1 ten and 5 ones; taking the 5 ones leaves the ten.", ell="Frame: “15 − 5 = ___.”", tier2="A rod and 5 cubes.",
       watch="Writing 20. Response: “Take away: smaller.”", tools=[{"k": "tenframe", "count": 10, "count2": 5}],
       support=_S(["Show 15: a rod and 5 cubes.", "Take the 5 cubes away: the rod is left, 10."], ["Draw a line 10 to 15. Jump back 5."], "“Take the ones away: 1 ten is left.”",
                  [R(1, 5), {"k": "numberline", "from": 8, "to": 16, "step": 1, "jumps": [[15, 10, "−5"]]}])),
    _G(intro="In this box we count in 5s.", steps=["Read 5, 10, 15.", "Add 5 more.", "Write 20."],
       point="Each step adds 5: 15 and 5 is 20.", ell="Frame: “After 15 comes ___.”", tier2="Hands: 5 fingers each.",
       watch="Writing 16. Response: “We count in 5s.”", tools=[{"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": "all"}],
       support=_S(["Hold up hands of 5 fingers: 5, 10, 15, 20."], ["Draw a line 0 to 25. Jump 5 each time."], "“Each hand is 5.”", [{"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": "all"}])),
]

_add_support(L, {
    "prereq": [_S(["Line up 10 cubes.", "Join them into a stick.", "Lay it by a rod: the same. 1 ten."], ["Draw 10 dots in a row.", "Ring them: 1 ten."], "“10 ones make 1 ten.”", [R(0, 10), R(1, 0)]),
               _to(14), _S(["Lay 4 rods: 40.", "Add rods one at a time: 50, 60, 70."], ["Draw a line 40 to 70. Jump 10."], "“Each rod is 10 more.”", [R(7, 0)])],
    "ido": [_to(23, "Slide the beads: each color group is 10."), _to(42)],
    "wedo": [_S(["Build 32: 3 rods, 2 cubes.", "Hold it next to A, B and C.", "Count tens and ones in each picture."], ["Write the tens and ones under each picture: A 3, 2; B 2, 3; C 3, 2."],
                "“The picture can look different. Count the tens and ones.”", [R(3, 2), PVC("32")]),
             _S(["Build 41: 4 rods, 1 cube.", "Swap 1 rod for 10 cubes.", "Now 3 rods and 11 cubes: still 41."], ["Draw 4 lines and 1 dot.", "Cross out 1 line. Draw 10 more dots: 3 lines, 11 dots."],
                "“The number stays the same. We only swap a ten for 10 ones.”", [R(4, 1), R(3, 11)]),
             _to(43, say="“A line is a ten. A dot is a one.”"), _to(43, say="“4 lines are 4 tens: 43, not 34.”"),
             _to(35, say="“3 tens and 5 ones. The number is 35.”")],
    "youdo": [_to(56), _to(37, "Slide the beads: each color group is 10."), _to(64), _to(50, say="“5 tens and 0 ones. No dots.”"),
              _S(["Build 47: 4 rods, 7 cubes.", "Swap 1 rod for 10 cubes.", "Now 3 rods and 17 cubes: still 47."], ["Draw 4 lines and 7 dots.", "Cross out 1 line. Draw 10 more dots."],
                 "“10 ones were 1 ten. 7 + 10 = 17 ones.”", [R(4, 7), R(3, 17)]),
              _to(85), _S(["Lay 10 rods on a hundred flat.", "They cover it: 10 tens = 100."], ["Draw 10 lines in a square.", "Count in 10s to 100."], "“10 tens make 1 hundred.”",
                          [R(10, 0), {"k": "hundred"}]),
              _S(["Put the cards 7, 0, 2 on a T | O chart.", "Try 0 in the tens: 02 is just 2. No.", "Try 2 in the tens, 0 in the ones: 20."], ["Draw T | O. Write 2 and 0."],
                 "“The tens digit cannot be 0 in a 2-digit number.”", [PVC("20")])],
    "exit": [_to(52), _to(67)],
})
# the sheet places the full-width check first: keep the letters in order (A = count in 10s)
L["prereq"].insert(0, L["prereq"].pop(2))

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Tens bundles first, then base-ten blocks, then the place value chart.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 6, "count2": 4}, {"k": "partwhole", "whole": "?", "parts": [6, 4], "answer": 10}, {"k": "rekenrek", "beads": 20, "show": 10}],
        [{"k": "numberline", "from": 0, "to": 10, "step": 2, "labels": "all"}, {"k": "counters", "n": 8, "rows": 2}, {"k": "hundred", "multiples": 2, "window": [1, 20]}],
        [{"k": "tenframe", "count": 10, "count2": 5}, {"k": "bundles", "tens": 1, "ones": 5}, {"k": "numberline", "from": 8, "to": 16, "step": 1, "jumps": [[15, 10, "−5"]]}],
        [{"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": "all"}, {"k": "hundred", "multiples": 5, "window": [1, 30]}],
    ],
    "prereq": [
        [{"k": "bundles", "tens": 7, "ones": 0}, {"k": "base10", "a": 70, "op": "show"}, {"k": "pvchart", "digits": 70}],
        [{"k": "bundles", "tens": 1, "ones": 0}, {"k": "base10", "a": 10, "op": "show"}, {"k": "pvchart", "digits": 10}],
        [{"k": "bundles", "tens": 1, "ones": 4}, {"k": "base10", "a": 14, "op": "show"}, {"k": "pvchart", "cols": ["T", "O"], "digits": "14"}],
    ],
    "ido": [
        [{"k": "bundles", "tens": 2, "ones": 3}, {"k": "base10", "a": 23, "op": "show"}, {"k": "pvchart", "cols": ["T", "O"], "digits": "23"}],
        [{"k": "bundles", "tens": 4, "ones": 2}, {"k": "base10", "a": 42, "op": "show"}, {"k": "pvchart", "cols": ["T", "O"], "digits": "42"}],
    ],
    "wedo": [
        [{"k": "bundles", "tens": 3, "ones": 2}, {"k": "base10", "a": 32, "op": "show"}, {"k": "pvchart", "cols": ["T", "O"], "digits": "32"}],
        [{"k": "bundles", "tens": 4, "ones": 1}, {"k": "base10", "a": 41, "op": "show"}, {"k": "pvchart", "digits": 41}],
        [{"k": "bundles", "tens": 4, "ones": 3}, {"k": "base10", "a": 43, "op": "show"}, {"k": "pvchart", "cols": ["T", "O"], "digits": "43"}],
        [{"k": "bundles", "tens": 4, "ones": 3}, {"k": "base10", "a": 43, "op": "show"}, {"k": "pvchart", "cols": ["T", "O"], "digits": "43"}],
        [{"k": "bundles", "tens": 3, "ones": 5}, {"k": "base10", "a": 35, "op": "show"}, {"k": "pvchart", "cols": ["T", "O"], "digits": "35"}],
    ],
    "youdo": [
        [{"k": "bundles", "tens": 5, "ones": 6}, {"k": "base10", "a": 56, "op": "show"}, {"k": "pvchart", "cols": ["T", "O"], "digits": "56"}],
        [{"k": "bundles", "tens": 3, "ones": 7}, {"k": "base10", "a": 37, "op": "show"}, {"k": "pvchart", "cols": ["T", "O"], "digits": "37"}],
        [{"k": "bundles", "tens": 6, "ones": 4}, {"k": "base10", "a": 64, "op": "show"}, {"k": "pvchart", "cols": ["T", "O"], "digits": "64"}],
        [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "base10", "a": 50, "op": "show"}, {"k": "pvchart", "cols": ["T", "O"], "digits": "50"}],
        [{"k": "bundles", "tens": 4, "ones": 7}, {"k": "base10", "a": 47, "op": "show"}, {"k": "pvchart", "digits": 47}],
        [{"k": "bundles", "tens": 8, "ones": 5}, {"k": "base10", "a": 85, "op": "show"}, {"k": "pvchart", "cols": ["T", "O"], "digits": "85"}],
        [{"k": "bundles", "tens": 10, "ones": 0}, {"k": "base10", "a": 100, "op": "show"}, {"k": "pvchart", "digits": 100}],
        [{"k": "bundles", "tens": 2, "ones": 0}, {"k": "base10", "a": 20, "op": "show"}, {"k": "pvchart", "cols": ["T", "O"], "digits": "20"}],
    ],
    "exit": [
        [{"k": "bundles", "tens": 5, "ones": 2}, {"k": "base10", "a": 52, "op": "show"}, {"k": "pvchart", "cols": ["T", "O"], "digits": "52"}],
        [{"k": "bundles", "tens": 6, "ones": 7}, {"k": "base10", "a": 67, "op": "show"}, {"k": "pvchart", "cols": ["T", "O"], "digits": "67"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 6, "count2": 4}, {"k": "partwhole", "whole": "?", "parts": [6, 4], "answer": 10}),
        ({"k": "cube", "towers": [4, 4]}, {"k": "numberline", "from": 0, "to": 10, "step": 2, "labels": "all"}),
        ([{"k": "base10", "a": 15, "op": "show"}, {"k": "bundles", "tens": 1, "ones": 5}], {"k": "numberline", "from": 8, "to": 16, "step": 1, "jumps": [[15, 10, "−5"]]}),
        ({"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": "all"}, {"k": "hundred", "multiples": 5, "window": [1, 30]}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 70, "op": "show"}, {"k": "pvchart", "digits": 70}], {"k": "bundles", "tens": 7, "ones": 0}),
        ([{"k": "base10", "a": 10, "op": "show"}, {"k": "pvchart", "digits": 10}], {"k": "bundles", "tens": 0, "ones": 10}),
        ([{"k": "base10", "a": 14, "op": "show"}, {"k": "pvchart", "digits": 14}], {"k": "bundles", "tens": 1, "ones": 4}),
    ],
    "ido": [
        ([{"k": "base10", "a": 23, "op": "show"}, {"k": "pvchart", "digits": 23}], {"k": "bundles", "tens": 2, "ones": 3}),
        ([{"k": "base10", "a": 42, "op": "show"}, {"k": "pvchart", "digits": 42}], {"k": "bundles", "tens": 4, "ones": 2}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 32, "op": "show"}, {"k": "pvchart", "digits": 32}], {"k": "bundles", "tens": 3, "ones": 2}),
        ([{"k": "base10", "a": 41, "op": "show"}, {"k": "pvchart", "digits": 41}], {"k": "bundles", "tens": 4, "ones": 1}),
        ([{"k": "base10", "a": 43, "op": "show"}, {"k": "pvchart", "digits": 43}], {"k": "bundles", "tens": 4, "ones": 3}),
        ([{"k": "base10", "a": 43, "op": "show"}, {"k": "pvchart", "digits": 43}], {"k": "bundles", "tens": 4, "ones": 3}),
        ([{"k": "base10", "a": 35, "op": "show"}, {"k": "pvchart", "digits": 35}], {"k": "bundles", "tens": 3, "ones": 5}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 56, "op": "show"}, {"k": "pvchart", "digits": 56}], {"k": "bundles", "tens": 5, "ones": 6}),
        ([{"k": "base10", "a": 37, "op": "show"}, {"k": "pvchart", "digits": 37}], {"k": "bundles", "tens": 3, "ones": 7}),
        ([{"k": "base10", "a": 64, "op": "show"}, {"k": "pvchart", "digits": 64}], {"k": "bundles", "tens": 6, "ones": 4}),
        ([{"k": "base10", "a": 50, "op": "show"}, {"k": "pvchart", "digits": 50}], {"k": "bundles", "tens": 5, "ones": 0}),
        ([{"k": "base10", "a": 47, "op": "show"}, {"k": "pvchart", "digits": 47}], {"k": "bundles", "tens": 4, "ones": 7}),
        ([{"k": "base10", "a": 85, "op": "show"}, {"k": "pvchart", "digits": 85}], {"k": "bundles", "tens": 8, "ones": 5}),
        ([{"k": "base10", "a": 100, "op": "show"}, {"k": "pvchart", "digits": 100}], {"k": "bundles", "tens": 10, "ones": 0}),
        ({"k": "pvchart", "cols": ["T", "O"], "digits": "20"}, {"k": "bundles", "tens": 2, "ones": 0}),
    ],
    "exit": [
        ([{"k": "base10", "a": 52, "op": "show"}, {"k": "pvchart", "digits": 52}], {"k": "bundles", "tens": 5, "ones": 2}),
        ([{"k": "base10", "a": 67, "op": "show"}, {"k": "pvchart", "digits": 67}], {"k": "bundles", "tens": 6, "ones": 7}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 6 + 4 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 6, 'count2': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 2, 'labels': 'all'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 15 − 5 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10, 'count2': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'numberline', 'from': 0, 'to': 25, 'step': 5, 'labels': 'all'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'bundles', 'tens': 7, 'ones': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1', tool={'k': 'bundles', 'tens': 1, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show how many cubes with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'bundles', 'tens': 1, 'ones': 4}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me the answer, then show each number with your cards.', frame='___ tens and ___ ones.', correct_when='Says 2 tens and 3 ones (or holds up the number cards): 2 tens and 3 ones. 23.', tool={'k': 'bundles', 'tens': 2, 'ones': 3}),
        dict(mode='say', prompt='Tell me the answer, then show each number with your cards.', frame='___ tens and ___ ones.', correct_when='Says 4 tens and 2 ones (or holds up the number cards): 4 tens and 2 ones. 42.', tool={'k': 'bundles', 'tens': 4, 'ones': 2}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to all the pictures that show 32.', correct_when='Points to A and C', tool={'k': 'bundles', 'tens': 3, 'ones': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 and ___.', 'choices': [10, 11, 12], 'answer': 11, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 1; 11', tool={'k': 'bundles', 'tens': 4, 'ones': 1}),
        dict(mode='say', prompt='Tell me the answer, then show each number with your cards.', frame='___ lines and ___ dots.', correct_when='Says 4 lines and 3 dots (or holds up the number cards): 4 lines and 3 dots. 4 tens and 3 ones.', tool={'k': 'bundles', 'tens': 4, 'ones': 3}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Khadija right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 4 tens and 3 ones is 43.', tool={'k': 'bundles', 'tens': 4, 'ones': 3}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[34, 35, 53], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'bundles', 'tens': 3, 'ones': 5}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[55, 56, 57], answer=56, correct_when='Shows 56 (the number cards): 56', tool={'k': 'bundles', 'tens': 5, 'ones': 6}),
        dict(mode='say', prompt='Tell me the answer, then show each number with your cards.', frame='___ tens and ___ ones.', correct_when='Says 3 tens and 7 ones (or holds up the number cards): 3 tens and 7 ones. 37.', tool={'k': 'bundles', 'tens': 3, 'ones': 7}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[63, 64, 65], answer=64, correct_when='Shows 64 (the number cards): 64', tool={'k': 'bundles', 'tens': 6, 'ones': 4}),
        dict(mode='say', prompt='Tell me the answer, then show each number with your cards.', frame='___ lines, ___ dots.', correct_when='Says 5 lines, 0 dots (or holds up the number cards): 5 lines, 0 dots. 5 tens and 0 ones.', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': '7 and ___.', 'choices': [16, 17, 18], 'answer': 17, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 7; 17', tool={'k': 'bundles', 'tens': 4, 'ones': 7}),
        dict(mode='tap', card='number', prompt='Point to the right answer.', choices=[58, 85, 805], answer=85, correct_when='Points to or taps 85: b) 85', tool={'k': 'bundles', 'tens': 8, 'ones': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show how many groups of 100 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 tens (fingers or the 10 card): 10 tens; 10 tens = 1 group of 100 (100).', tool={'k': 'bundles', 'tens': 10, 'ones': 0}),
        dict(mode='build', prompt='Use bundles of tens to show the smallest 2-digit number.', correct_when='Builds it: 20. 0 tens is not a 2-digit number, so 2 goes in the tens.', tool={'k': 'bundles', 'tens': 2, 'ones': 0}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me the answer, then show each number with your cards.', frame='___ lines, ___ dots.', correct_when='Says 5 lines, 2 dots (or holds up the number cards): 5 lines, 2 dots. 5 tens and 2 ones.', tool={'k': 'bundles', 'tens': 5, 'ones': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[66, 67, 68], answer=67, correct_when='Shows 67 (the number cards): 67', tool={'k': 'bundles', 'tens': 6, 'ones': 7}),
    ],
})

# teacher wording (Tim, 4 Dec): what to say and an "If stuck" line naming the prerequisite to reteach, on every problem
from defs._cpvfix import fill_teacher  # noqa: E402
fill_teacher(L, {
    "prereq": [("“Count in 10s with me: 40, 50, 60. What comes next?”", "Reteach the prerequisite: count in 10s to 100. Point to each row of a hundred square: 10, 20, 30."),
               ("“Count the cubes. 10 ones make how many tens?”", None),
               ("“The rod is 10. Count on the cubes: 11, 12, 13, 14.”", "Reteach the prerequisite: count on from 10. Hold a rod, say “10”, then count on each cube.")],
    "ido": [(None, "Reteach the prerequisite: 10 ones make 1 ten. Count one color of beads: 10. Then count the colors in 10s."),
            ("“Touch each rod: 10, 20, 30, 40. Now the cubes: 41, 42.”", "Reteach the prerequisite: a rod is 10 cubes. Lay 10 cubes next to a rod: the same length.")],
    "wedo": [("“Count the tens and ones in A. Now in B. Now in C.”", "Reteach the prerequisite: read tens and ones in one picture. Build 32 with rods and hold it next to each picture."),
             ("“Break 1 ten into 10 ones. How many tens now? How many ones now?”", "Reteach the prerequisite: 10 ones make 1 ten. Swap a real rod for 10 cubes and count them."),
             (None, None), (None, None), (None, None)],
    "youdo": [(None, "Reteach the prerequisite: count rods in 10s. Touch each rod: 10, 20, 30, 40, 50."),
              (None, "Reteach the prerequisite: each color group is 10. Slide one group and count it: 10."),
              (None, "Reteach the prerequisite: a line is a ten. Lay a rod on each line, then a cube on each dot."),
              (None, "Reteach the prerequisite: 0 ones means no ones. Build 50 with 5 rods, no cubes."),
              (None, "Reteach the prerequisite: 10 ones make 1 ten. Swap a real rod for 10 cubes."),
              (None, "Reteach the prerequisite: the first digit is the tens. Write 8 and 5 on a T | O chart."),
              (None, "Reteach the prerequisite: count in 10s to 100. Lay 10 rods on a hundred flat."),
              (None, "Reteach the prerequisite: the tens digit. Put digit cards on a T | O chart and read each number.")],
    "exit": [("“Read it yourself. Draw the tens as lines and the ones as dots.”", "Reteach the prerequisite: a line is a ten, a dot is a one. Build 52 first, then draw it."),
             ("“Read it yourself. Write the number.”", "Reteach the prerequisite: the tens digit comes first. Build 6 tens and 7 ones and say the number.")],
})

# decision 7 (4 Dec): the partly worked problem (written last in every list above) is We Do 1
from defs._cpvfix import move  # noqa: E402
move(L, "wedo", len(L["wedo"]) - 1, 0)
# decision 7: the main sheet's You Do is the 3 ★ problems of one type (read tens and ones); ★★ and ★★★ go to Extra Practice
for _p in L["youdo"][3:]: _p["extra"] = True
for _p in L["wedo"][2:]: _p["extra"] = True          # taught on the slides; on the Extra Practice sheet, so the ★ block fits
