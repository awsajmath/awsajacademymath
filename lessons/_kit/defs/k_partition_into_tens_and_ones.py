"""Kindergarten · Break apart into tens and ones.
Sources: WRM Y1 Spring Block 3 (Place value within 50) Step 5 teaching slides, worksheet, answers, instructional assistant pre-teach and its
Guide D teaching guide (Curriculum Hub). A 2-digit number splits by VALUE into its tens and its ones in a part-whole
model: 47 is 40 and 7 (not 4 and 7); the parts can be drawn either way round and the whole stays the same. No addition
sentence yet. Assessment format added (CCSS K NBT assessment Q1): 1 ten rod and some cubes, "___ ten ___ ones".
Pictures are our own (ten rods and cubes, big part-whole models in different directions). Year build yb43 (24 Nov)."""
import svg
from defs._k_w09 import trk
from defs._k_w10 import pwm
from defs._yb43 import (N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, nc, W, calc, mc, choices, tens_ones, rods, group,
                        pick)
from defs._yb40 import turn


def P(whole, a, b, orient="down", r=50):
    """a big part-whole model; None = an empty circle to write in."""
    return pwm(whole, a, b, orient=orient, r=r, fs=40, write=None in (whole, a, b))


def TO(t, o, s=18):
    return nc(tens_ones(t, o, s=s))


def both(t, o, whole, a, b, orient="down"):
    """tens and ones on top, the part-whole model below (picture big on top)."""
    return W(svg.side_by_side(TO(t, o), P(whole, a, b, orient, r=58), gap=50))


DRAW = W(svg._svg(300, 220, '<rect x="4" y="4" width="292" height="212" rx="12" fill="white" stroke="#222" stroke-width="2.4"/>'))
TEN1 = fr("{B} ten {B} ones")

WARM4 = [
    Wm(wq("Count the apples.", nc(group("apple", 6, s=58, per=6)), "{B}"), "6", "Count the apples.", "Counting", "last week"),
    Wm(wq("What comes after 19?", trk([17, 18, 19, None], cell=64, h=60, fs=30)), "20", "17, 18, 19, ___", "Counting", "last week"),
    Wm(wq("Circle the turn.", turn("up", 0.25, s=150)) + f'<p class="frame">{pick("quarter turn", "half turn")}</p>', "quarter turn",
       "Is it a quarter turn or a half turn?", "Position", "last week"),
    calc("4 + 3 =", "7", "Addition", "last month"),
]

L = dict(
    id="K_Partition_into_tens_and_ones", warm_h=30, check_h=48,
    tools=["bundles", "partwhole", "pvchart", "rod", "cube"],
    grade="Kindergarten",
    title="Break apart into tens and ones",
    ican="I can break apart a number into tens and ones.",
    ccss="K.NBT.A.1, 1.NBT.B.2",
    wrm="WRM Year 1 · Spring Block 3 · Step 5",
    prereq=[
        dict(q=wq("Write the number.", TO(2, 4, s=16), "{B}"), a="24", slide="2 tens and 4 ones. Write the number."),
        dict(q=wq("Find the missing part.", P(10, 6, None, r=38)), a="4", slide="10 is the whole. 6 is a part. Find the other part."),
        dict(q=wq("How many ones in 1 ten?", nc(rods(1, s=18)), "{B}"), a="10", slide="How many ones make 1 ten?"),
    ],
    intro=dict(
        vocab=[("partition", "split into parts"), ("tens", "the ten rods"), ("ones", "the single cubes")],
        svg=svg.side_by_side(TO(4, 7, s=18), P(47, 40, 7, r=40), gap=40),
        rule="Break apart 47 into tens and ones. 4 tens is 40. 7 ones is 7. 47 is the whole. 40 and 7 are the parts.",
        stem="___ is the whole. ___ is a part and ___ is a part.",
    ),
    ido=[
        dict(wide=True, prompt="Break apart 47 into tens and ones. Write the parts.", svg=both(4, 7, 47, None, None),
             work=fr("{B} is a part and {B} is a part."), a="40 and 7",
             notes="Move the 4 tens to one part: 40. Move the 7 ones to the other part: 7. 47 is the whole."),
        dict(wide=True, prompt="The parts are 1 and 30. Find the whole.", svg=both(3, 1, None, 1, 30), work=fr("{B} is the whole."), a="31",
             notes="The tens part is on the right this time. 30 and 1 make 31. Find the whole first, wherever it is."),
    ],
    wedo=[
        dict(wide=True, prompt="How many tens? How many ones?", svg=TO(1, 6, s=26), work=TEN1, a="1 ten 6 ones (16)",
             notes="This is an assessment question. 1 rod is 1 ten. Count the cubes: 6 ones."),
        dict(wide=True, prompt="Break apart 35 into tens and ones.", svg=both(3, 5, 35, None, None, orient="up"), a="30 and 5",
             notes="The whole is at the bottom this time. 3 tens is 30. 5 ones is 5."),
        dict(wide=True, prompt="Talal says: “The parts of 32 are 3 and 2.” Circle True or False.", svg=P(32, 3, 2, orient="right", r=40),
             work=TF + fr("The parts are {B} and {B}."), a="False. 30 and 2.",
             notes="3 tens is worth 30, not 3. The parts are 30 and 2."),
        dict(wide=True, prompt="Break apart 50 into tens and ones.", svg=both(5, 0, 50, None, None), a="50 and 0",
             notes="5 tens is 50. There are no ones: 0. The parts are 50 and 0."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Break apart 28 into tens and ones.", svg=both(2, 8, 28, None, None), a="20 and 8"),
        dict(stars=1, wide=True, prompt="How many tens? How many ones?", svg=TO(1, 4, s=26), work=TEN1, a="1 ten 4 ones (14)"),
        dict(stars=1, wide=True, prompt="Break apart 41 into tens and ones.", svg=both(4, 1, 41, None, None, orient="up"), a="40 and 1"),
        dict(stars=2, prompt="Find the missing part.", svg=P(23, 20, None), a="3"),
        dict(stars=2, prompt="Circle the parts of 36.", work=mc(["3 and 6", "30 and 6", "60 and 3"]), a="b) 30 and 6"),
        dict(stars=3, prompt="Noor says: “28 is 2 and 8.” Rami says: “28 is 20 and 8.” Who is right?", work=mc(["Noor", "Rami", "both"]),
             a="b) Rami"),
        dict(stars=3, wide=True, prompt="Draw tens and ones to show 26. Write the parts.", svg=W(svg.side_by_side(DRAW, P(26, None, None), gap=40)),
             a="2 rods and 6 cubes; 20 and 6"),
    ],
    exit=[
        dict(wide=True, prompt="Break apart 35 into tens and ones.", svg=P(35, None, None), work=fr("{B} tens and {B} ones"), a="30 and 5; 3 tens and 5 ones"),
        dict(wide=True, prompt="Find the whole.", svg=P(None, 4, 30), a="34"),
    ],
)
L["student_intro"] = "In this lesson we will break apart numbers into tens and ones. 47 is 40 and 7."
finish_warm(L, WARM4, "Touch each apple once; point along a number track; turn your arm a quarter turn; count on 3 from 4 with cubes.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 3 · Step 5 · Break apart into tens and ones"
L["guide_url"] = "https://drive.google.com/file/d/1zMoCH2bBV6SDQMN_kqMXgyMuND8YGlds/view"
L["guide"] = guide(
    one="A 2-digit number splits into its tens and its ones in a part-whole model, and the whole stays the same whichever way around the parts are: “___ is the whole. ___ is a part and ___ is a part.”",
    dnm="break apart by VALUE: 35 is 30 and 5, not 3 and 5. Find the whole first: it is not always at the top.",
    model="Base 10 (ten rods and cubes) moved into a part-whole model.",
    avoid="Writing an addition sentence (30 + 5 = 35): not needed yet. “The tens always go on the left.”",
    strands=["counting (last week)", "counting (last week)", "position (last week)", "addition (last month)"],
    checks=["2 tens and 4 ones: 24.", "10 is the whole, 6 is a part: the other part is 4.", "1 ten is 10 ones."],
    gate="if a child counts a ten rod as 1 (reads 24 as “two and four”), stop. Count one rod in ones to 10, build 24 again, then go on.",
    vocab=[("partition", "split into parts"), ("tens", "the ten rods"), ("ones", "the single cubes")],
    words=["“How many tens? How many ones? What is the number?”", "“What is the whole? What are the parts?”",
           "“Is this part 3 or 30? Count the tens in 10s.”", "“Does it matter which way around the parts are?”"],
    routine="Build it, split it (tens to one part, ones to the other), say the stems, write the parts.",
    route=["Build 47 with base 10 in the whole.", "Say: 4 tens, 7 ones.", "Move the tens to one part: 40. Move the ones to the other part: 7.",
           "Say: “47 is the whole. 40 is a part and 7 is a part.”", "Swap the parts: the whole is still 47. Show the whole at the bottom too.", "We Do 1, partly worked: the tens part of 26, 20, is written; students write the ones part, 6.",
           "Then numbers alone (no base 10), still no + sign."],
    ido_watch=["<b>Writes 4 and 7 for 47:</b> “Count the tens: 10, 20, 30, 40. The tens part is 40.”",
               "<b>Reads the left part as the tens:</b> “Find the whole first. Which part is the tens?”"],
    talk="Partner A builds a number with rods and cubes. Partner B moves the tens and the ones into the parts and says “___ is the whole. ___ is a part and ___ is a part.” Swap.",
    wedo_watch=["<b>Agrees with Talal (32 is 3 and 2):</b> “3 tens is worth 30. Write 30.”",
                "<b>Leaves a part empty for 50:</b> “There are no ones. Write 0.”"],
    stuck="Use a smaller number first (12: 10 and 2, as in the instructional assistant pre-teach), then go back to the lesson number.",
    indep="Check every student's first ★ problem within 2 minutes. Keep rods, cubes and a part-whole mat on the tables. Read each question aloud.",
    skip="Protect: build, break apart by value, say the stems. Leave Noor and Rami and the drawing problem (★★★) until value is secure.",
    exits=["35: 30 and 5, 3 tens and 5 ones. Breaks apart by value.", "4 and 30: the whole is 34. Finds the whole when the parts are swapped."],
    show="Show a part-whole model with parts 4 and 30. “What is the whole? How do you know?” (34, whichever way around.)",
    stems="“There are ___ tens. There are ___ ones. The number is ___.” “___ is the whole. ___ is a part and ___ is a part.”",
    support="Ten rods and cubes, a part-whole mat, ten frames.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: break apart, tens, ones.",
                      point="Break apart means split into parts. A ten rod is worth 10, so 4 rods make the part 40, not 4. The parts together are the whole.",
                      ell="Hold a rod: “ten.” Hold a cube: “one.” Pull them apart into 2 circles: “partition.” Students echo.",
                      student="“47 is the whole. 40 is a part and 7 is a part.” Rehearse: choral, partner, on your own.",
                      tier2="Build the number in the whole circle of a mat. Slide the rods to one part and the cubes to the other.")

BU = lambda t, o: {"k": "bundles", "tens": t, "ones": o}
PWT = lambda w, a, b: {"k": "partwhole", "whole": w, "parts": [a, b]}
attach(L, {
    "prereq": [
        N("In this problem we read 2 tens and 4 ones.", "Tens first: 10, 20. Then count on the ones: 21 to 24.", ["Count the rods: 10, 20.", "Count on: 21, 22, 23, 24.", "Write 24."],
          "Frame: “2 tens and 4 ones is 24.”", "Lay real rods and cubes on the picture.", "Writing 6. Response: “Each rod is 10.”", tools=[BU(2, 4)]),
        N("In this problem we find a missing part of 10.", "6 and the missing part make 10: 4.", ["The whole is 10.", "One part is 6.", "Count on from 6 to 10: 4."],
          "Frame: “6 and 4 make 10.”", "10 counters: move 6 to one part.", "Writing 16. Response: “The parts make the whole: 10.”", tools=[PWT(10, 6, 4)]),
        N("In this problem we count the ones in 1 ten.", "A ten rod is 10 ones stuck together.", ["Count the cubes in the rod.", "Write 10."],
          "Frame: “1 ten is 10 ones.”", "Build a rod from 10 cubes.", "Writing 1. Response: “Count the cubes in the rod.”", tools=[BU(1, 0)],
          stuck="Gate: if a rod is counted as 1, count it in ones to 10 before breaking apart."),
    ],
    "ido": [
        N("In this problem we break apart 47.", "Each rod is worth 10, so the 4 rods make the part 40; the 7 cubes make the part 7. Together they are the whole, 47.",
          ["Build 47: 4 rods, 7 cubes.", "Move the tens to one part: 40.", "Move the ones to the other part: 7.", "Say the stem."],
          "Point: whole, part, part. Frame: “47 is the whole. 40 is a part and 7 is a part.”", "Build 47 on a part-whole mat and slide the pieces.",
          "Writing 4 and 7. Response: “Count the tens: 10, 20, 30, 40.”", say="“What is the whole? What are the parts?”",
          student="“There are 4 tens. There are 7 ones. 47 is the whole. 40 is a part and 7 is a part.”", tools=[BU(4, 7), PWT(47, 40, 7)]),
        N("In this problem the parts are 1 and 30.", "The tens part is on the right this time. 30 and 1 make 31: the whole stays the same whichever way around.",
          ["Find the whole circle.", "Which part is the tens? 30.", "30 and 1 make 31.", "Write 31."],
          "Frame: “31 is the whole.”", "Build 30 and 1 with rods and cubes. Push them together.",
          "Writing 13. Response: “Find the tens part. 30 is 3 tens.”", tools=[BU(3, 1), PWT(31, 1, 30)]),
    ],
    "wedo": [
        N("In this problem we count 1 ten and 6 ones. This is an assessment question.", "A teen number is 1 ten and some ones: 1 rod and 6 cubes is 16.",
          ["Count the rods: 1 ten.", "Count the cubes: 6 ones.", "Write 1 and 6."], "Frame: “1 ten 6 ones.”",
          "Lay a real rod and 6 cubes on the picture.", "Writing 7. Response: “The rod is 1 ten.”", tools=[BU(1, 6)]),
        N("In this problem we break apart 35. The whole is at the bottom.", "The whole can be at the top or the bottom. 3 tens is 30 and 5 ones is 5.",
          ["Find the whole: 35.", "Tens part: 30.", "Ones part: 5."], "Frame: “35 is the whole. 30 is a part and 5 is a part.”",
          "Turn a part-whole mat upside down and build 35.", "Writing 3 and 5. Response: “3 tens is 30.”", tools=[BU(3, 5), PWT(35, 30, 5)]),
        N("In this problem Talal says the parts of 32 are 3 and 2.", "3 tens is worth 30, not 3, so Talal is wrong. The parts are 30 and 2.",
          ["3 and 2 make 5, not 32.", "Circle False.", "Write 30 and 2."], "Frame: “Talal is wrong. The parts are 30 and 2.”",
          "Build 32 with rods and cubes. Count the tens in 10s.", "Circling True. Response: “Do 3 and 2 make 32?”", tools=[BU(3, 2), PWT(32, 30, 2)]),
        N("In this problem we break apart 50.", "5 tens is 50 and there are no ones, so the ones part is 0.",
          ["Count the rods: 10, 20, 30, 40, 50.", "Tens part: 50.", "Ones part: 0."], "Frame: “50 is a part and 0 is a part.”",
          "Build 50 with 5 rods: no cubes.", "Leaving the ones part empty. Response: “How many ones? 0.”", tools=[BU(5, 0), PWT(50, 50, 0)]),
    ],
    "youdo": [
        N("In this problem we break apart 28.", "2 tens is 20, 8 ones is 8.", ["Count the rods: 10, 20.", "Write 20 in one part.", "Write 8 in the other part."],
          "Frame: “20 is a part and 8 is a part.”", "Rods and cubes on a mat.", "Writing 2 and 8. Response: “Count the rods in 10s.”",
          tell="“Write what the rods are worth.”", tools=[BU(2, 8), PWT(28, 20, 8)]),
        N("In this problem we count 1 ten and 4 ones. This is an assessment question.", "1 rod is 1 ten; 4 cubes are 4 ones: 14.",
          ["Count the rods: 1.", "Count the cubes: 4.", "Write 1 and 4."], "Frame: “1 ten 4 ones.”", "A real rod and 4 cubes.",
          "Writing 10 and 4. Response: “How many rods? 1 ten.”", tell="“Count the rods, then the cubes.”", tools=[BU(1, 4)]),
        N("In this problem we break apart 41. The whole is at the bottom.", "4 tens is 40, 1 one is 1.", ["Find the whole: 41.", "Tens part: 40.", "Ones part: 1."],
          "Frame: “40 is a part and 1 is a part.”", "Turn the mat; build 41.", "Writing 4 and 1. Response: “4 tens is 40.”",
          tell="“The whole is at the bottom. Find it first.”", tools=[BU(4, 1), PWT(41, 40, 1)]),
        N("In this problem 23 is the whole and 20 is a part.", "★★ 20 is 2 tens; the other part is the ones: 3.", ["23 is 2 tens and 3 ones.", "20 is the tens part.", "Write 3."],
          "Frame: “20 is a part and 3 is a part.”", "Build 23; take away the 2 rods.", "Writing 2. Response: “2 is not a part. What is left: 3.”",
          tell="“What is left after the tens?”", tools=[BU(2, 3), PWT(23, 20, 3)]),
        N("In this problem we circle the parts of 36.", "★★ 36 is 3 tens and 6 ones: 30 and 6.", ["3 tens is 30.", "6 ones is 6.", "Circle b."],
          "Read the 3 choices aloud.", "Build 36 with rods and cubes.", "Circling a (3 and 6). Response: “3 tens is worth 30.”",
          tell="“Think: what are the tens worth?”", tools=[BU(3, 6)]),
        N("In this problem Noor and Rami break apart 28.", "★★★ 2 tens is worth 20, so Rami is right: 28 is 20 and 8.", ["Build 28.", "2 rods are 20.", "Circle Rami."],
          "Frame: “Rami is right because 2 tens is 20.”", "Build 28 with rods and cubes.", "Circling Noor. Response: “Do 2 and 8 make 28?”",
          tell="“Check: do the parts make the whole?”", reveals="Digit vs value. Skip if overloaded.", tools=[BU(2, 8), PWT(28, 20, 8)]),
        N("In this problem we draw 26 and write the parts.", "★★★ 26 is 2 tens and 6 ones: draw 2 rods and 6 cubes; the parts are 20 and 6.",
          ["Draw 2 long rods.", "Draw 6 small squares.", "Write 20 and 6 in the parts."], "Frame: “26 is the whole. 20 is a part and 6 is a part.”",
          "Build it first, then draw.", "Drawing 26 squares. Response: “Draw a rod for each 10.”", tell="“A long rod for each ten.”",
          reveals="Builds and breaks apart a number. Skip if overloaded.", tools=[BU(2, 6), PWT(26, 20, 6)]),
    ],
    "exit": [
        N("In this problem we break apart 35.", "30 and 5; 3 tens and 5 ones.", ["Write 30 and 5 in the parts.", "Write 3 and 5 in the sentence."],
          "Read the question aloud.", "Read aloud; allow rods and cubes.", "Writing 3 and 5 in the parts. Note it.", reveals="Breaks apart by value.", tools=[BU(3, 5), PWT(35, 30, 5)]),
        N("In this problem the parts are 4 and 30.", "30 and 4 make 34.", ["Find the tens part: 30.", "Write 34."],
          "Read the question aloud.", "Read aloud.", "Writing 43. Note it.", reveals="Finds the whole when the parts are swapped.", tools=[BU(3, 4), PWT(34, 4, 30)]),
    ],
})

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False


# ---- 26 Nov (qw7): Visual / concrete support card on every problem, warm-up teacher wording and tools
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


PV = lambda n: {"k": "pvchart", "cols": ["T", "O"], "digits": n}


def PART(n, where="top"):
    t, o = divmod(n, 10)
    return S([f"Build {n} with {t} rod{'s' if t != 1 else ''} and {o} cube{'s' if o != 1 else ''} in the whole of a part-whole mat" + (" (whole at the bottom)." if where == "bottom" else "."),
              f"Slide the rods to one part: count 10s to {10 * t}.", f"Slide the cubes to the other part: {o}."],
             [f"Draw the model with {n} in the whole.", f"Draw {t} long rods in one part, {o} small squares in the other.", f"Write {10 * t} and {o}."],
             f"“The rods are worth {10 * t}, not {t}. {n} is the whole. {10 * t} is a part and {o} is a part.”", [PWT(n, 10 * t, o), BU(t, o), PV(n)])


add_support(L, {
    "prereq": [
        S(["Lay 2 bundles of 10 straws and 4 single straws.", "Count the bundles: 10, 20.", "Count on the singles: 21, 22, 23, 24."], ["Draw 2 rods and 4 squares.", "Write 10, 20, then 21 to 24."],
          "“Each rod is 10. 2 tens and 4 ones is 24.”", [BU(2, 4), PV(24)]),
        S(["Put 10 counters in the whole of a mat.", "Move 6 to one part.", "Move the rest to the other part: 4."], ["Draw a ten frame with 6 dots.", "Count the empty squares: 4."],
          "“6 and 4 make 10. The other part is 4.”", [PWT(10, 6, 4), {"k": "tenframe", "count": 6}]),
        S(["Snap 10 cubes into a rod.", "Count the cubes in the rod: 10."], ["Draw a rod.", "Draw lines to show its 10 cubes. Count them."], "“1 ten is 10 ones stuck together.”", [BU(1, 0), {"k": "tenframe", "count": 10}]),
    ],
    "ido": [
        PART(47),
        S(["Put 3 rods in one part and 1 cube in the other.", "Push them together into the whole.", "Count 10, 20, 30, then 31."], ["Draw the model with 1 and 30 in the parts.", "Write 31 in the whole."],
          "“30 and 1 make 31, whichever way around the parts are.”", [PWT(31, 1, 30), BU(3, 1)]),
    ],
    "wedo": [
        S(["Lay 1 rod and 6 cubes.", "Say: 1 ten.", "Count the cubes: 6 ones. The number is 16."], ["Draw 1 rod and 6 squares.", "Write 1 under the rod and 6 under the squares."],
          "“1 ten and 6 ones is 16.”", [BU(1, 6), PV(16)]),
        PART(35, "bottom"),
        S(["Build 32 with rods and cubes.", "Slide the rods to one part: 10, 20, 30.", "Slide the cubes to the other part: 2. Not 3 and 2."], ["Draw 3 rods and 2 squares.", "Write 30 and 2 under them."],
          "“3 tens is worth 30, not 3. Talal is wrong.”", [PWT(32, 30, 2), BU(3, 2)]),
        S(["Build 50 with 5 rods.", "Slide the rods to one part: 50.", "No cubes: the other part is 0."], ["Draw 5 rods in one part.", "Write 0 in the other part."],
          "“5 tens is 50. There are no ones, so the ones part is 0.”", [PWT(50, 50, 0), BU(5, 0)]),
    ],
    "youdo": [
        PART(28),
        S(["Lay 1 rod and 4 cubes.", "Say: 1 ten.", "Count the cubes: 4 ones. The number is 14."], ["Draw 1 rod and 4 squares.", "Write 1 and 4 under them."],
          "“1 ten and 4 ones is 14.”", [BU(1, 4), PV(14)]),
        PART(41, "bottom"),
        S(["Build 23 with 2 rods and 3 cubes.", "Take the 2 rods away: that part is 20.", "The cubes left are the other part: 3."], ["Draw 2 rods and 3 squares.", "Ring the rods: 20. Ring the squares: 3."],
          "“23 is 20 and 3. The missing part is 3.”", [PWT(23, 20, 3), BU(2, 3)]),
        PART(36),
        S(["Build 28 with 2 rods and 8 cubes.", "Count the rods in 10s: 20.", "Noor's 2 and 8 make 10, not 28."], ["Draw 2 rods and 8 squares.", "Write 20 and 8."],
          "“2 tens is worth 20, so Rami is right.”", [PWT(28, 20, 8), BU(2, 8)]),
        PART(26),
    ],
    "exit": [PART(35), S(["Put 3 rods and 4 cubes on the parts of a mat.", "Push them together: 10, 20, 30, 31, 32, 33, 34."], ["Draw 4 squares and 3 rods in the parts.", "Write 34 in the whole."],
                         "“4 and 30 make 34.”", [PWT(34, 4, 30), BU(3, 4)])],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count apples.", steps=["Touch each apple once.", "Say one number for each apple.", "Write the last number: 6."],
        point="The last number we say tells how many: 6.", ell="Frame: “There are 6 apples.”", tier2="Put a counter on each apple as you count.",
        watch="Counting an apple twice. Response: “Touch each apple once.”", tools=[{"k": "objects", "kind": "apple", "n": 6}],
        support=S(["Put 6 counters in a line.", "Move each one as you count: 1 to 6."], ["Draw 6 dots.", "Check off each dot as you count."],
                  "“The last number tells how many: 6.”", [{"k": "objects", "kind": "apple", "n": 6}, {"k": "tenframe", "count": 6}])),
    _gd(intro="In this box we find the number after 19.", steps=["Read 17, 18, 19.", "Say the next number.", "Write 20."],
        point="After 19 comes 20: 10 ones make a new ten, so we have 2 tens.", ell="Frame: “After 19 comes 20.”", tier2="Point along a number track.",
        watch="Writing 10 or 110. Response: “Count on: 18, 19, 20.”", tools=[{"k": "numbertrack", "from": 17, "to": 20, "hide": [20]}],
        support=S(["Lay 1 rod and 9 cubes: 19.", "Add 1 cube: 10 cubes. Snap them into a rod.", "Now 2 rods: 20."], ["Draw a track 17 to 20.", "Ring 19. Jump on 1: 20."],
                  "“19 and 1 more is 20: 2 tens.”", [BU(1, 9), {"k": "numbertrack", "from": 17, "to": 20, "marker": 19}])),
    _gd(intro="In this box we name the turn.", steps=["Look at the start arrow.", "Look at where it ends.", "1 quarter of the way around: circle quarter turn."],
        point="A quarter turn goes 1 quarter of the way around. A half turn faces the other way.", ell="Frame: “It is a quarter turn.”", tier2="Stand up. Turn a quarter turn, then a half turn.",
        watch="Circling half turn. Response: “Does it face the other way?”", tools=[{"k": "turns", "start": "up", "turn": "quarter", "end": True, "hide": True}],
        support=S(["Stand and face the board.", "Turn to face the side wall: a quarter turn.", "Turn again to face the back: that is a half turn."], ["Draw a circle cut into 4.", "Shade 1 quarter: a quarter turn."],
                  "“A quarter turn is 1 of 4 turns to go all the way around.”", [{"k": "turns", "start": "up", "turn": "quarter"}])),
    _gd(intro="In this box we add 4 and 3.", steps=["Show 4 fingers.", "Put up 3 more.", "Count all: 7."],
        point="Adding puts 2 parts together: 4 and 3 make 7.", ell="Frame: “4 plus 3 is equal to 7.”", tier2="Count on 3 from 4 with cubes.",
        watch="Writing 1 (takes away). Response: “Plus means put together.”", tools=[{"k": "fingers", "n": 7}, PWT(7, 4, 3)],
        support=S(["Put 4 red and 3 yellow counters on a ten frame.", "Count all: 7."], ["Draw 4 dots and 3 dots.", "Count all: 7."],
                  "“4 and 3 more is 7.”", [{"k": "tenframe", "count": 7}, PWT(7, 4, 3)])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Tens and ones as the two parts: the part-whole model with the tens part and the ones part (the lesson's model) first;
# the number built in rods and cubes (planned base10 show mode; built bundles stand in) second; the tens-and-ones
# arrow cards (planned: 20 and 8 stack to 28, not 2 and 8) where a digit is read as its value. Concrete: the rods and
# cubes on a part-whole mat (planned partmat with tens), visual: the drawn part-whole model.
from lessons import set_best, set_support_tools  # noqa: E402
PW = lambda w, t, o, **k: dict({"k": "partwhole", "whole": w, "parts": [t, o]}, **k)
B10 = lambda n: {"k": "base10", "a": n, "op": "show", "cols": ["T", "O"]}
BU = lambda n: {"k": "bundles", "tens": n // 10, "ones": n % 10}
AC = lambda n, **k: dict({"k": "arrowcards", "n": n, "split": True}, **k)
PMT = lambda w, a, b, **k: dict({"k": "partmat", "whole": w, "parts": [a, b], "kind": "ten", "start": "whole"}, **k)
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 6, "kind": "apple", "layout": "line"}, {"k": "objects", "kind": "apple", "n": 6}, {"k": "tenframe", "count": 6}],
        [{"k": "numbertrack", "from": 17, "to": 21, "hide": [20], "marker": 19}, BU(19), {"k": "tenframe", "count": 19, "frames": 2}],
        [{"k": "turns", "start": "up", "turn": "quarter", "end": True, "hide": True}, {"k": "turns", "start": "up", "turn": "half"}],
        [{"k": "tenframe", "count": 4, "count2": 3}, {"k": "partwhole", "whole": "?", "parts": [4, 3], "answer": 7}, {"k": "fingers", "n": 7}],
    ],
    "prereq": [
        [BU(24), B10(24), {"k": "pvchart", "cols": ["T", "O"], "digits": 24, "show": "hidden"}],
        [{"k": "partwhole", "whole": 10, "parts": [6, "?"], "answer": 4}, {"k": "tenframe", "count": 6}, {"k": "partmat", "whole": 10, "parts": [6, 4], "start": "whole", "hide": "part"}],
        [{"k": "rod", "n": 1}, {"k": "tenframe", "count": 10}, BU(10)],
    ],
    "ido": [[PW(47, "?", "?", answers=[40, 7]), B10(47), BU(47)], [PW("?", 1, 30, answer=31), BU(31), AC(31)]],
    "wedo": [
        [BU(16), {"k": "pvchart", "cols": ["T", "O"], "digits": 16}, PW(16, 10, 6)],
        [PW(35, "?", "?", answers=[30, 5]), B10(35), BU(35)],
        [PW(32, 30, 2), AC(32), BU(32)],
        [PW(50, 50, "?", answer=0), BU(50), {"k": "rod", "n": 5}],
    ],
    "youdo": [
        [PW(28, "?", "?", answers=[20, 8]), B10(28), BU(28)],
        [BU(14), {"k": "pvchart", "cols": ["T", "O"], "digits": 14}, PW(14, 10, 4)],
        [PW(41, "?", "?", answers=[40, 1]), B10(41), BU(41)],
        [PW(23, 20, "?", answer=3), BU(23), PMT(23, 20, 3, hide="part")],
        [PW(36, 30, 6), AC(36), BU(36)],
        [AC(28), PW(28, 20, 8), BU(28)],
        [B10(26), BU(26), PW(26, 20, 6)],
    ],
    "exit": [[PW(35, "?", "?", answers=[30, 5]), BU(35), {"k": "pvchart", "cols": ["T", "O"], "digits": 35}],
             [PW("?", 4, 30, answer=34), BU(34), AC(34)]],
})
P = lambda w, t, o: {"k": "partwhole", "whole": w, "parts": [t, o]}
set_support_tools(L, {
    "warm": [
        ({"k": "counters", "n": 6, "rows": 6}, {"k": "dotcards", "n": 6, "layout": "line"}),
        (BU(19), {"k": "numbertrack", "from": 17, "to": 20, "marker": 19}),
        ({"k": "turns", "start": "up", "turn": "quarter"}, {"k": "fractioncircles", "den": 4, "shaded": 1}),
        ({"k": "tenframe", "count": 4, "count2": 3}, {"k": "dotcards", "n": 7, "layout": "line", "parts": [4, 3]}),
    ],
    "prereq": [(BU(24), {"k": "numberline", "from": 0, "to": 30, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 21, ""], [21, 22, ""], [22, 23, ""], [23, 24, ""]]}),
               ({"k": "partmat", "whole": 10, "parts": [6, 4], "start": "whole"}, {"k": "tenframe", "count": 6}),
               ({"k": "rod", "n": 1}, {"k": "tenframe", "count": 10})],
    "ido": [(PMT(47, 40, 7), P(47, 40, 7)), (PMT(31, 30, 1, start="parts"), P(31, 1, 30))],
    "wedo": [(BU(16), {"k": "pvchart", "cols": ["T", "O"], "digits": 16}), (PMT(35, 30, 5, side="bottom"), P(35, 30, 5)), (PMT(32, 30, 2), BU(32)), (PMT(50, 50, 0), P(50, 50, 0))],
    "youdo": [(PMT(28, 20, 8), P(28, 20, 8)), (BU(14), {"k": "pvchart", "cols": ["T", "O"], "digits": 14}), (PMT(41, 40, 1, side="bottom"), P(41, 40, 1)),
              (PMT(23, 20, 3, hide="part"), BU(23)), (PMT(36, 30, 6), P(36, 30, 6)), (BU(28), AC(28)), (PMT(26, 20, 6), P(26, 20, 6))],
    "exit": [(PMT(35, 30, 5), P(35, 30, 5)), (PMT(34, 4, 30, start="parts"), P(34, 4, 30))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'apple', 'layout': 'line'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[19, 20, 21], answer=20, correct_when='Points to or taps 20: 20', tool={'k': 'numbertrack', 'from': 17, 'to': 21, 'hide': [20], 'marker': 19}),
        dict(mode='hold_up', card='word', prompt='Show the card for the turn.', choices=['quarter turn', 'half turn', 'three-quarter turn', 'full turn'], answer='quarter turn', correct_when='Shows quarter turn: quarter turn', tool={'k': 'turns', 'start': 'up', 'turn': 'quarter', 'end': True, 'hide': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 4, 'count2': 3}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[23, 24, 25], answer=24, correct_when='Shows the 24 card: 24', tool={'k': 'bundles', 'tens': 2, 'ones': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'partwhole', 'whole': 10, 'parts': [6, '?'], 'answer': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show how many ones with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'rod', 'n': 1}),
    ],
    "ido": [
        dict(mode='say', prompt='Say the answer.', frame='40 and ___', correct_when='Says it (or points while the adult says it): 40 and 7', tool={'k': 'partwhole', 'whole': 47, 'parts': ['?', '?'], 'answers': [40, 7]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[30, 31, 32], answer=31, correct_when='Shows the 31 card: 31', tool={'k': 'partwhole', 'whole': '?', 'parts': [1, 30], 'answer': 31}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me how many ones.', frame='1 ten ___ ones', correct_when='Says it (or points while the adult says it): 1 ten 6 ones (16)', tool={'k': 'bundles', 'tens': 1, 'ones': 6}),
        dict(mode='build', prompt='Use counters on the part-whole model to break apart 35 into tens and ones.', correct_when='Builds it: 30 and 5', tool={'k': 'partwhole', 'whole': 35, 'parts': ['?', '?'], 'answers': [30, 5]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Talal right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 30 and 2.', tool={'k': 'partwhole', 'whole': 32, 'parts': [30, 2]}),
        dict(mode='build', prompt='Use counters on the part-whole model to break apart 50 into tens and ones.', correct_when='Builds it: 50 and 0', tool={'k': 'partwhole', 'whole': 50, 'parts': [50, '?'], 'answer': 0}),
    ],
    "youdo": [
        dict(mode='build', prompt='Use counters on the part-whole model to break apart 28 into tens and ones.', correct_when='Builds it: 20 and 8', tool={'k': 'partwhole', 'whole': 28, 'parts': ['?', '?'], 'answers': [20, 8]}),
        dict(mode='say', prompt='Tell me how many ones.', frame='1 ten ___ ones', correct_when='Says it (or points while the adult says it): 1 ten 4 ones (14)', tool={'k': 'bundles', 'tens': 1, 'ones': 4}),
        dict(mode='build', prompt='Use counters on the part-whole model to break apart 41 into tens and ones.', correct_when='Builds it: 40 and 1', tool={'k': 'partwhole', 'whole': 41, 'parts': ['?', '?'], 'answers': [40, 1]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'partwhole', 'whole': 23, 'parts': [20, '?'], 'answer': 3}),
        dict(mode='point', prompt='Point to the parts of 36.', correct_when='Points to b) 30 and 6', tool={'k': 'partwhole', 'whole': 36, 'parts': [30, 6]}),
        dict(mode='point', prompt='Point to the answer.', correct_when='Points to b) Rami', tool={'k': 'arrowcards', 'n': 28, 'split': True}),
        dict(mode='say', prompt='Say the answer.', frame='2 rods and 6 cubes; 20 and ___', correct_when='Says it (or points while the adult says it): 2 rods and 6 cubes; 20 and 6', tool={'k': 'base10', 'a': 26, 'op': 'show', 'cols': ['T', 'O']}),
    ],
    "exit": [
        dict(mode='build', prompt='Use counters on the part-whole model to break apart 35 into tens and ones.', correct_when='Builds it: 30 and 5; 3 tens and 5 ones', tool={'k': 'partwhole', 'whole': 35, 'parts': ['?', '?'], 'answers': [30, 5]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[33, 34, 35], answer=34, correct_when='Shows the 34 card: 34', tool={'k': 'partwhole', 'whole': '?', 'parts': [4, 30], 'answer': 34}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402


BU = lambda t, o=None: {"k": "bundles", "tens": t // 10, "ones": t % 10} if o is None else {"k": "bundles", "tens": t, "ones": o}  # BU(n) and PART's BU(t, o)


def _both(t, o, whole, a, b, r=58, s=18):
    """both() as drawn at the top (P is a tool setup by now): tens and ones, then the big part-whole model."""
    return W(svg.side_by_side(TO(t, o, s=s), pwm(whole, a, b, orient="down", r=r, fs=40, write=None in (whole, a, b)), gap=50))


_NP = lambda n: dict(mode='build', prompt=f'Use counters on the part-whole model to break apart {n} into tens and ones.', correct_when=f'Builds it: {n // 10 * 10} and {n % 10}',
                     tool={'k': 'partwhole', 'whole': n, 'parts': ['?', '?']})
# decision 7: a partly worked We Do 1 (the I Do 1 type): the tens part of 26 is written; students write the ones part
add_problem(L, "wedo", dict(wide=True, prompt="Break apart 26 into tens and ones. Write the parts.", svg=_both(2, 6, 26, 20, None, r=46, s=15),
                            work=fr("20 is a part and {B} is a part."), a="20 and 6", notes="Partly worked: the tens part, 20, is written. Students write the ones part, 6."),
            dict(intro="In this problem we finish the last step.", point="The 2 rods are worth 20: that part is done. The 6 cubes are the other part: 6.",
                 steps=["Read the tens part: 2 rods, 20.", "Count the cubes: 6.", "Students write 6 in the empty part and on the line."],
                 say="“The tens part is done: 20. How many ones? Write the other part.”", student="“26 is the whole. 20 is a part and 6 is a part.”",
                 ell="Point: whole, part, part. Frame: “20 is a part and 6 is a part.”", tier2="Build 26 on a part-whole mat and slide the cubes to the empty part.",
                 watch="Writing 26 or 2. Response: “Count only the cubes.”",
                 stuck="Reteach the prerequisite: count the ones. Lay 6 real cubes on the picture and touch each one.", tools=[BU(26), PWT(26, 20, 6)]),
            PART(26), best=[PW(26, 20, "?", answer=6), B10(26), BU(26)], tools=(PMT(26, 20, 6, hide="part"), P(26, 20, 6)), nopencil=_NP(26), at=0)
# decision 7: 3 ★ problems of one type in a row (break apart into tens and ones: the I Do 1 type): 28, 41 and a new 34.
move(L, "youdo", 1, 2)          # "How many tens? How many ones?" (14) follows as the 4th ★
add_problem(L, "youdo", dict(stars=1, wide=True, prompt="Break apart 34 into tens and ones.", svg=_both(3, 4, 34, None, None), a="30 and 4"),
            dict(intro="In this problem we break apart 34.", point="★ 3 tens is 30, 4 ones is 4.", steps=["Count the rods: 10, 20, 30.", "Write 30 in one part.", "Write 4 in the other part."],
                 tell="“Write what the rods are worth.”", ell="Frame: “30 is a part and 4 is a part.”", tier2="Rods and cubes on a mat.",
                 watch="Writing 3 and 4. Response: “Count the rods in 10s.”",
                 stuck="Reteach the prerequisite: count rods in 10s. Touch each rod: 10, 20, 30.", tools=[BU(34), PWT(34, 30, 4)]),
            PART(34), best=[PW(34, "?", "?", answers=[30, 4]), B10(34), BU(34)], tools=(PMT(34, 30, 4), P(34, 30, 4)), nopencil=_NP(34), at=2)
_V = "Reteach the prerequisite: a rod is worth 10. Count one rod in ones to 10, then count the rods in 10s."
_O = "Reteach the prerequisite: count the ones. Lay real cubes on the picture and touch each one."
_W = "Reteach the prerequisite: find the whole first. Point to the circle with the whole, then to the 2 parts."
fill_teacher(L, {
    "prereq": [("“Count the rods in 10s. Then count on the cubes.”", _V), ("“10 is the whole. 6 is a part. What is the other part?”",
               "Reteach the prerequisite: number bonds to 10. Put 10 counters on a ten frame and cover 6."), ("“How many cubes in the rod?”", None)],
    "ido": [(None, _V), ("“Where is the whole? Which part is the tens?”", _W)],
    "wedo": [(None, None), ("“How many tens? How many ones?”", _O), ("“Where is the whole? 3 tens is worth how many?”", _W),
             ("“Do 3 and 2 make 32?”", _V), ("“How many ones? Write 0.”", "Reteach the prerequisite: 0 means none. Build 50 with 5 rods and no cubes.")],
    "youdo": [(None, _V), (None, _W), (None, None), (None, _O), (None, "Reteach the prerequisite: take away the tens. Build 23 and lift off the 2 rods."),
              (None, _V), (None, _V), (None, "Reteach the prerequisite: draw a ten. Draw 1 long rod next to a real rod of 10 cubes.")],
    "exit": [("“Read it yourself. Write the parts.”", _V), ("“Read it yourself. Find the whole.”", _W)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Break apart into tens and ones" problems
