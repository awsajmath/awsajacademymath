"""Kindergarten · Understand 11, 12 and 13.
Sources: WRM Y1 Spring Block 1 (Place value within 20) Step 3 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). 11, 12 and 13 are 1 full ten and some ones: two ten frames, bead strings, a ten
rod and cubes, number words. CCSS test type added (gaps_by_lesson.md, NBT Q1): a ten rod and cubes written as
"__ ten __ ones". Pictures are our own. Year build yb38 (24 Nov)."""
from defs._yb38 import (N, attach, finish_warm, guide, gd, vis, big, fr, choices, TF, wq, Wm, nc, labeled, towers, pw,
                        tf1, teen, beadstring, rod_cubes, numword, lettered_v, teen_v, domino, group, svg, RED, YEL)
from defs._k_w09 import trk

HAS = lambda n: fr(f"{n} has {{B}} ten and {{B}} ones.")

WARM4 = [
    Wm(wq("Subtract.", towers(5, s=40), "5 − 2 = {B}"), "3", "5 cubes. Take away 2. 5 − 2 = ___", "Subtract within 5", "fluency"),
    Wm(wq("What comes next?", trk([15, 16, 17, None], cell=64, h=60, fs=30)), "18", "15, 16, 17, ___", "Count to 20", "last term"),
    Wm(wq("Find the missing part.", pw(7, [5, None], r=40)), "2", "The whole is 7. One part is 5. The other part is ___.", "Number bonds", "last month"),
    Wm(wq("Find the difference.", towers(6, 4, s=30, nums=True), "{B}"), "2", "6 cubes and 4 cubes. The difference is ___.", "Difference", "last week"),
]

L = dict(
    id="K_Understand_11_12_and_13", warm_h=30, check_h=48,
    tools=["tenframe", "rekenrek", "bundles", "numcards"],
    grade="Kindergarten",
    title="Understand 11, 12 and 13",
    ican="I can show 11, 12 and 13 as 1 ten and some ones.",
    ccss="K.NBT.A.1",
    wrm="WRM Year 1 · Spring Block 1 · Step 3",
    prereq=[
        dict(q=wq("How many?", tf1(10, cell=40), "{B}"), a="10", slide="Is the ten frame full? How many?"),
        dict(q=wq("Count the cubes.", towers(9, s=24), "{B}"), a="9", slide="Count the cubes."),
        dict(q=wq("Write the number.", numword("ten"), "{B}"), a="10", slide="Write the number ten."),
    ],
    intro=dict(
        vocab=[("ten", "a full ten frame: 10 ones"), ("ones", "the extra counters"), ("eleven", "1 ten and 1 one")],
        svg=teen(11, cell=48),
        rule="11, 12 and 13 are 1 full ten and some ones. Write the 1 for the ten, then the ones.",
        stem="___ has 1 ten and ___ ones.",
    ),
    ido=[
        dict(prompt="Complete the sentence.", svg=teen(11, cell=58), work=fr("11 has {B} ten and {B} one."), a="1 ten and 1 one",
             notes="1 full frame is the ten. 1 more counter is the one."),
        dict(prompt="Write the number.", svg=teen(12, cell=58), work=fr("1 ten and 2 ones is {B}."), a="12",
             notes="Write 1 for the ten, then 2 for the ones: 12, not 102."),
    ],
    wedo=[
        dict(prompt="Complete the sentence.", svg=teen(13, cell=58), work=HAS(13), a="1 ten and 3 ones"),
        dict(prompt="How many beads?", svg=beadstring(12), work=fr("1 ten and {B} ones. There are {B}."), a="2 ones. There are 12."),
        dict(prompt="Circle the number for twelve.", svg=None, work=choices(["21", "12", "102"]), a="12"),
        dict(prompt="Bilal says: “1 ten and 3 ones is 103.” Circle True or False.", svg=teen(13, cell=50),
             work=TF + fr("It is {B}."), a="False. It is 13."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the number.", svg=teen(11, cell=56), work=big("{B}"), a="11"),
        dict(stars=1, prompt="Complete the sentence.", svg=teen(12, cell=56), work=HAS(12), a="1 ten and 2 ones"),
        dict(stars=1, prompt="How many tens? How many ones?", svg=rod_cubes(13, s=26), work=fr("{B} ten {B} ones"), a="1 ten 3 ones"),
        dict(stars=2, prompt="Circle the number for thirteen.", svg=None, work=choices(["31", "13", "103"]), a="13"),
        dict(stars=2, prompt="Draw counters to show 12.", svg=teen(12, cell=56, write=True), work=fr("12 has 1 ten and {B} ones."),
             a="2 counters in the second frame. 2 ones."),
        dict(stars=2, prompt="How many beads?", svg=beadstring(11), work=big("{B}"), a="11"),
        dict(stars=3, prompt="Complete the sentence.", svg=teen(12, cell=50), work=fr("1 more than 12 is {B}."), a="13"),
        dict(stars=3, wide=True, prompt="Circle all the pictures that show 13.",
             svg=labeled([teen_v(13), rod_cubes(13, s=17, gap=20), pw(12, [10, 2], r=40)], gap=40),
             work=choices(["A", "B", "C"]), a="A and B (C shows 12)"),
    ],
    exit=[
        dict(wide=True, prompt="How many beads?", svg=beadstring(13), work=fr("1 ten and {B} ones. There are {B}."), a="3 ones. There are 13."),
        dict(wide=True, prompt="Write the number.", svg=None, work=fr("1 ten and 3 ones is {B}."), a="13"),
    ],
)
L["student_intro"] = "In this lesson we will make 11, 12 and 13. Each one is 1 full ten and some ones."
finish_warm(L, WARM4, "Give cubes for boxes 1 and 4 and a number track for box 2.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 1 · Step 3 · Understand 11, 12 and 13"
L["guide_url"] = "https://drive.google.com/file/d/1n25qyA_0cSFFr4rQufACWDZqaSrXT9pZ/view"
L["guide"] = guide(
    one="11, 12 and 13 are 1 full ten and some ones: “12 has 1 ten and 2 ones.”",
    dnm="the ten is written as the single digit 1: 1 ten and 3 ones is 13, not 103. “Twelve” hides the 2.",
    model="Two ten frames: one full (the ten), the second with the ones. Then a bead string: 10 red, then white.",
    avoid="Numbers past 13; tens and ones columns.",
    strands=["subtract within 5 (fluency)", "count to 20 (last term)", "number bonds (last month)", "difference (last week)"],
    checks=["A full ten frame is 10.", "Count 9 cubes.", "Write ten as 10."],
    gate="if a full frame is not yet 10, re-teach Understand 10: fill a frame, count to 10, “The ten frame is full.”",
    vocab=[("ten", "a full ten frame: 10 ones"), ("ones", "the extra counters"), ("eleven", "1 ten and 1 one")],
    words=["“The frame is full: that is 1 ten. How many more?”", "“How many tens? How many ones?”",
           "“Which digit shows the ten? Which shows the ones?”"],
    routine="See it, touch it, say it, write it.",
    route=["Fill one ten frame: that is the ten.", "1 more in a second frame: 11.", "Say “11 has 1 ten and 1 one.”",
           "1 more each time: 12, then 13.", "Write the number: the 1 for the ten, then the ones.", "Bead string: see the 10 red beads."],
    ido_watch=["<b>Writes 102 for 12:</b> “The ten is the 1. The ones are the 2. It is 12.”",
               "<b>Says only the ones (2):</b> “Do not forget the full ten.”"],
    talk="Partner A builds a number on two frames. Partner B says “___ has 1 ten and ___ ones.” Swap.",
    wedo_watch=["<b>Picks 21 for twelve:</b> “Ten digit first: 1, then 2.”", "<b>Counts every bead:</b> “10 red beads is 1 ten. How many white?”"],
    stuck="Hand two ten frames and 13 cubes: fill one frame first, then put the ones in the second frame.",
    indep="Check every student's first ★ problem within 2 minutes. Two ten frames and cubes on the tables. Read each question aloud.",
    skip="Protect: 1 ten and some ones, and writing 11, 12, 13. Leave the bead strings and ★★★ until the frames are secure.",
    exits=["1 ten and 3 ones, 13 beads: a teen is 1 ten and ones.", "13: writes the ten digit first, not 103."],
    show="Show a full ten frame and 3 loose ones. “How many? How do you know? Which digit is the ten?”",
    stems="“___ has 1 ten and ___ ones.” “I can see 1 full ten, so I do not count them all.”",
    support="Two ten frames, cubes, a bead string, a ten rod, number cards 10 to 13.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: ten, ones, eleven.",
                      point="A full frame is 1 ten. The extra counters are ones. Eleven is 1 ten and 1 one.",
                      ell="Point to the full frame: “ten”. Point to the extra counter: “one”. Say “eleven: 1 ten, 1 one.” Students echo.",
                      student="“11 has 1 ten and 1 one.” Rehearse: choral, partner, on your own.",
                      tier2="Students fill one frame with cubes, then put 1 cube in a second frame.",
                      watch="Students who count all 11 from 1. Response: “The frame is full: start at 10.”")

TF2 = lambda n: {"k": "tenframe", "count": 10, "frames": 2, "count2": n - 10}
RK = lambda n: {"k": "rekenrek", "beads": 20, "show": n}
BU = lambda n: {"k": "bundles", "tens": 1, "ones": n - 10}
attach(L, {
    "prereq": [
        N("In this problem we look at a full frame.", "A full ten frame is 10.", ["Is it full?", "Write 10."], "Frame: “It is full: 10.”",
          "Fill a real frame.", "Counting from 1. Response: “Full means 10.”", tools=[{"k": "tenframe", "count": 10}]),
        N("In this problem we count 9 cubes.", "Touch each cube once.", ["Touch and count.", "Write 9."], "Frame: “There are 9.”",
          "Touch each cube.", "Writing 10. Response: “Count again slowly.”", tools=[{"k": "counters", "n": 9}]),
        N("In this problem we write ten.", "Ten is written 1 then 0.", ["Say ten.", "Write 1, then 0."], "Model the digits in the air.",
          "Trace 10 first.", "Writing 01. Response: “1 first, then 0.”", tools=[{"k": "numcards", "from": 1, "to": 10}]),
    ],
    "ido": [
        N("In this problem the first frame is full and 1 more is in the second.", "The full frame is the ten; the extra counter is 1 one.",
          ["Point to the full frame: 1 ten.", "Point to the extra: 1 one.", "Say “11 has 1 ten and 1 one.”"], "Frame: “11 has 1 ten and 1 one.”",
          "Build it with cubes on two frames.", "Writing 11 ones. Response: “The full frame is 1 ten.”",
          say="“The frame is full: that is 1 ten. How many more?”", tools=[TF2(11)]),
        N("In this problem we write the number.", "1 ten and 2 ones is written 12: the 1 is the ten.",
          ["Say “1 ten and 2 ones.”", "Write 1 for the ten.", "Write 2 for the ones."], "Frame: “1 ten and 2 ones is 12.”",
          "Use number cards 10 and 2, then lay the 2 over the 0.", "Writing 102. Response: “The ten is the 1. It is 12.”", tools=[TF2(12), BU(12)]),
    ],
    "wedo": [
        N("In this problem we build 13.", "1 full ten and 3 ones.", ["Full frame: 1 ten.", "Extra: 3 ones.", "Write 1 and 3."],
          "Partner says the stem.", "Build on two frames.", "Writing 3 tens. Response: “How many full frames?”", tools=[TF2(13)]),
        N("In this problem we count beads.", "10 red beads are 1 ten; 2 white beads are 2 ones: 12.",
          ["See 10 red: 1 ten.", "Count the white: 2.", "Write 2 and 12."], "Frame: “I see 1 ten and 2 ones. There are 12.”",
          "Use a real bead string.", "Counting all from 1. Response: “10 red is 1 ten.”", tools=[RK(12)]),
        N("In this problem we match the word twelve.", "Twelve is 1 ten and 2 ones: 12.", ["Say twelve.", "1 ten, 2 ones.", "Circle 12."],
          "Say the word, then point to each number.", "Show 12 on two frames.", "Circling 21. Response: “Ten digit first.”",
          tools=[{"k": "numcards", "from": 10, "to": 13}]),
        N("In this problem we check Bilal's idea.", "1 ten and 3 ones is written 13; 103 is a much bigger number.",
          ["Say 1 ten and 3 ones.", "Write 1, then 3.", "Circle False."], "Frame: “False. It is 13.”",
          "Lay card 3 over the 0 of card 10.", "Circling True. Response: “The ten is the 1.”", tools=[TF2(13)]),
    ],
    "youdo": [
        N("In this problem we write 11.", "1 ten and 1 one is 11.", ["Full frame: 1 ten.", "1 one.", "Write 11."], "Frame: “It is 11.”",
          "Build it with cubes.", "Writing 101. Response: “Write 1, then 1.”", tell="“Write the 1 for the ten first.”", tools=[TF2(11)]),
        N("In this problem we say 12.", "12 is 1 ten and 2 ones.", ["Count the full frames: 1.", "Count the ones: 2.", "Write 1 and 2."],
          "Frame: “12 has 1 ten and 2 ones.”", "Point to each part.", "Writing 12 and 12. Response: “How many full frames?”",
          tell="“A full frame is 1 ten.”", tools=[TF2(12)]),
        N("In this problem we read a ten rod and cubes.", "The rod is 1 ten; the single cubes are ones.", ["Count rods: 1 ten.", "Count cubes: 3 ones.", "Write 1 and 3."],
          "Frame: “1 ten 3 ones.”", "Snap 10 cubes into a rod.", "Writing 13 tens. Response: “The rod is 1 ten.”",
          tell="“The long rod is 1 ten.”", tools=[BU(13)]),
        N("In this problem we match the word thirteen.", "Thirteen is 1 ten and 3 ones: 13.", ["Say thirteen.", "Circle 13."],
          "Say the word and point.", "Show 13 on two frames.", "Circling 31. Response: “Ten digit first.”",
          tell="“The 1 comes first.”", tools=[{"k": "numcards", "from": 10, "to": 13}]),
        N("In this problem we draw 12.", "The full frame is 10; draw 2 more for 12.", ["The frame is full: 10.", "Draw 2 in the second frame.", "Write 2."],
          "Frame: “12 has 1 ten and 2 ones.”", "Use cubes first.", "Drawing 12 counters. Response: “10 are there. Draw only the ones.”",
          tell="“10 are already there.”", tools=[TF2(12)]),
        N("In this problem we count beads.", "10 red and 1 white: 11.", ["See 10 red.", "Count on 1: 11.", "Write 11."],
          "Frame: “There are 11.”", "Use a real bead string.", "Counting all from 1. Response: “Start at 10.”",
          tell="“10 red beads are 1 ten.”", tools=[RK(11)]),
        N("In this problem we find 1 more.", "12 and 1 more is 13: 1 ten and 3 ones.", ["Start at 12.", "1 more: 13.", "Write 13."],
          "Frame: “1 more than 12 is 13.”", "Add 1 cube to the frame.", "Writing 11 (1 less). Response: “More means add 1.”",
          tell="“1 more: add 1 counter.”", reveals="Links the teens in order. Skip if overloaded.", tools=[TF2(13)]),
        N("In this problem we find every picture of 13.", "A: 10 and 3. B: 1 ten and 3 ones. C: 10 and 2 is 12.",
          ["Check A: 13.", "Check B: 13.", "Check C: 12.", "Circle A and B."], "Frame: “A and B show 13.”",
          "Build each one with cubes.", "Circling only A. Response: “Check every picture.”",
          tell="“There can be more than 1 answer.”", reveals="Sees 13 in 3 models. Skip if overloaded.", tools=[TF2(13), BU(13)]),
    ],
    "exit": [
        N("In this problem we count beads.", "10 red beads are 1 ten; 3 white beads are 3 ones: 13.", ["See 10 red: 1 ten.", "Count the white: 3.", "Write 3 and 13."],
          "Read the question aloud.", "Read aloud; no prompting.", "Counting all from 1, or writing 103. Note it.", reveals="A teen is 1 ten and ones.", tools=[RK(13)]),
        N("In this problem we write 1 ten and 3 ones.", "It is 13.", ["Write 1.", "Write 3."], "Read the question aloud.",
          "Read aloud.", "Writing 103. Note it for tomorrow.", reveals="Writes the ten digit first."),
    ],
})


# ---- 26 Nov additions: visual / concrete support card on every problem, warm-up teacher wording and tools
def _teen(n, how="frames", task="say"):
    k = n - 10
    con = ["Fill 1 ten frame with 10 cubes: that is 1 ten.", f"Put {k} cube{'s' if k > 1 else ''} in a second frame: {k} one{'s' if k > 1 else ''}.",
           f"Say “10” and count on: {', '.join(str(i) for i in range(11, n + 1))}."]
    if how == "beads":
        con = ["Use a 20-bead string: 10 red, then white.", f"Slide 10 red and {k} white.", f"Say “10”, then count on the white: {n}."]
    if how == "rod":
        con = ["Snap 10 cubes into a rod: 1 ten.", f"Put {k} loose cube{'s' if k > 1 else ''} next to it.", f"1 ten and {k} ones is {n}."]
    vis = ["Draw a long box for the ten. Write 10 in it.", f"Draw {k} small dot{'s' if k > 1 else ''} for the ones.", f"Write {n}: 1 for the ten, then {k}."]
    if task == "draw":
        vis = ["The first frame is full: 10.", f"Draw {k} dot{'s' if k > 1 else ''} in the second frame.", f"12 has 1 ten and {k} ones."]
    return dict(concrete=con, visual=vis, say=f"“{n} has 1 ten and {k} one{'s' if k > 1 else ''}. The 1 is the ten.”",
                ideas=f"Lay number card 10, then put card {k} over the 0: it makes {n}.",
                tools=[TF2(n), BU(n), RK(n) if how == "beads" else {"k": "numcards", "from": 10, "to": 13}])


_SUP = {
    "prereq": [dict(concrete=["Fill a ten frame with 10 cubes.", "Every box is full.", "A full frame is 10."], visual=["Cross each counter as you count: 10."],
                    say="“The frame is full. It is 10.”", tools=[{"k": "tenframe", "count": 10}]),
               dict(concrete=["Build a tower of 9 cubes.", "Touch and count each cube.", "The last number: 9."], visual=["Touch each cube in the picture: 9."],
                    say="“1 number for each cube: 9.”", tools=[{"k": "unitmeasure", "mode": "height", "items": [{"name": "tower", "len": 9}], "unit": "cubes", "units": True}]),
               dict(concrete=["Show 10 fingers.", "Hold up the number card 10.", "Trace the 1, then the 0."], visual=["Write 1, then 0 next to it: 10."],
                    say="“Ten: a 1 and a 0.”", tools=[{"k": "fingers", "n": 10}, {"k": "numcards", "from": 1, "to": 10}])],
    "ido": [_teen(11), _teen(12)],
    "wedo": [_teen(13), _teen(12, "beads"),
             dict(_teen(12), visual=["Say “twelve”: 1 ten and 2 ones.", "Write 1, then 2: 12.", "21 is 2 tens; 102 is too big."]),
             dict(_teen(13), say="“1 ten and 3 ones is 13, not 103. Bilal is wrong.”")],
    "youdo": [_teen(11), _teen(12), _teen(13, "rod"),
              dict(_teen(13), visual=["Say “thirteen”: 1 ten and 3 ones.", "Write 1, then 3: 13.", "31 is 3 tens; 103 is too big."]),
              _teen(12, task="draw"), _teen(11, "beads"),
              dict(_teen(13), concrete=["Build 12: a full frame and 2 cubes.", "Add 1 more cube.", "Count: 13."], say="“1 more than 12 is 13.”"),
              dict(_teen(13), visual=["A: a full frame and 3: 13.", "B: a rod and 3 cubes: 13.", "C: 10 and 2 make 12, not 13."],
                   say="“A and B show 1 ten and 3 ones. C shows 12.”")],
    "exit": [_teen(13, "beads"), _teen(13)],
}
for _sec, _lst in _SUP.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + gd(support=_s)

L["warm4_guides"] = [
    gd(intro="In this box we take 2 away from 5.", steps=["Count the tower: 5.", "Take 2 away.", "Count what is left: 3."], point="Subtract means take away: 5 take away 2 leaves 3.",
       ell="Frame: “5 take away 2 is 3.”", tier2="Build 5 cubes; snap 2 off.", watch="Writing 7. Response: “Take away: more or fewer?”",
       tools=[{"k": "numberline", "from": 0, "to": 5, "labels": "all", "jumps": [[5, 4, ""], [4, 3, ""]]}],
       support=dict(concrete=["Build a tower of 5 cubes.", "Snap 2 off.", "Count what is left: 3."], visual=["Draw 5 dots. Cross out 2.", "Count the dots left: 3."],
                    say="“5 take away 2 is 3.”", tools=[{"k": "tenframe", "count": 5}, {"k": "fingers", "n": 5}])),
    gd(intro="In this box we count on to 18.", steps=["Read 15, 16, 17.", "Say the next number.", "Write 18."], point="Each number is 1 more: after 17 comes 18.",
       ell="Frame: “After 17 comes 18.”", tier2="Point along a number track.", watch="Writing 71 or 81. Response: “Say it: eighteen. 1 first.”",
       tools=[{"k": "numbertrack", "from": 15, "to": 18, "hide": [18]}],
       support=dict(concrete=["Build 17: a full frame and 7.", "Add 1 more: 18."], visual=["Point to 15, 16, 17 on a track.", "The next box: 18."],
                    say="“15, 16, 17, 18.”", tools=[{"k": "numbertrack", "from": 15, "to": 18, "hide": [18]}])),
    gd(intro="In this box we find the missing part.", steps=["The whole is 7.", "One part is 5.", "Count on from 5 to 7: 2."], point="The 2 parts make the whole: 5 and 2 make 7.",
       ell="Frame: “5 and 2 make 7.”", tier2="7 cubes: move 5 away, count the rest.", watch="Writing 12. Response: “A part is smaller than the whole.”",
       tools=[{"k": "partwhole", "whole": 7, "parts": [5, "?"]}],
       support=dict(concrete=["Make a tower of 7 cubes.", "Break off 5.", "Count the other part: 2."], visual=["Draw 7 dots. Ring 5.", "Count the dots not ringed: 2."],
                    say="“The whole is 7. 5 is one part. 2 is the other part.”", tools=[{"k": "partwhole", "whole": 7, "parts": [5, "?"]}])),
    gd(intro="In this box we find the difference between 6 and 4.", steps=["Count each tower: 6 and 4.", "Match the cubes across.", "Count the extra: 2."],
       point="The difference is how many more: the extra cubes.", ell="Frame: “6 is 2 more than 4.”", tier2="Build both towers with cubes.",
       watch="Writing 10. Response: “Count only the extra cubes.”", tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "6", "value": 6}, {"label": "4", "value": 4}], "diff": "?", "answer": 2}],
       support=dict(concrete=["Build towers of 6 and 4 cubes.", "Stand them side by side.", "Count the cubes above the short tower: 2."],
                    visual=["Draw 6 dots and 4 dots in 2 rows.", "Match them. 2 dots have no partner."], say="“6 is 2 more than 4. The difference is 2.”",
                    tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "6", "value": 6}, {"label": "4", "value": 4}], "diff": "?", "answer": 2}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# A teen number is 1 ten and some ones: the double ten frame (a full frame is the ten, the ones in the second frame;
# the lesson's model) first; the ten rod (bundle) and loose ones second; the third view is the 20 bead rekenrek (10 red
# beads and the white ones), the part-whole of 10 and the ones, or the tens-and-ones arrow cards (planned: 10 and 3 stack
# to 13, never 103 or 31) when the digits are the trap.
from lessons import set_best, set_support_tools  # noqa: E402
T2 = lambda o: {"k": "tenframe", "count": 10, "count2": o, "frames": 2}
BU = lambda o, t=1: {"k": "bundles", "tens": t, "ones": o}
RK = lambda n: {"k": "rekenrek", "beads": 20, "show": n}
PW = lambda o, q="o": {"k": "partwhole", "whole": "?" if q == "w" else 10 + o, "parts": [10, "?" if q == "o" else o], "answer": 10 + o if q == "w" else o}
PF = lambda o: {"k": "partwhole", "whole": 10 + o, "parts": [10, o]}
AC = lambda n: {"k": "arrowcards", "n": n, "split": True}
TEEN = lambda o: [T2(o), BU(o), RK(10 + o)]
PART = lambda o: [T2(o), BU(o), PW(o)]
DIG = lambda o: [T2(o), AC(10 + o), BU(o)]
SUP = lambda o: ([T2(o), BU(o)], PF(o))
BEAD = lambda o: (RK(10 + o), T2(o))
set_best(L, {
    "warm": [
        [{"k": "numberline", "from": 0, "to": 5, "labels": "all", "jumps": [[5, 4, ""], [4, 3, ""]], "marks": [{"at": 3, "show": "?", "answer": 3}]}, {"k": "fingers", "n": 5}, {"k": "tenframe", "count": 5}],
        [{"k": "numbertrack", "from": 15, "to": 18, "hide": [18]}, T2(7), {"k": "numcards", "from": 15, "to": 18, "hide": [18]}],
        [{"k": "partwhole", "whole": 7, "parts": [5, "?"], "answer": 2}, {"k": "tenframe", "count": 5, "count2": 2}, {"k": "partmat", "whole": 7, "parts": [5, 2], "start": "whole", "hide": "part"}],
        [{"k": "matchline", "a": 6, "b": 4, "kind_a": "counter", "kind_b": "counter", "spread": "even"}, {"k": "cube", "towers": [6, 4]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "6", "value": 6}, {"label": "4", "value": 4}], "diff": "?", "answer": 2}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 10}, {"k": "rod", "n": 1}, {"k": "fingers", "n": 10}],
        [{"k": "countmat", "n": 9, "kind": "cube", "layout": "line"}, {"k": "cube", "n": 9}, {"k": "tenframe", "count": 9}],
        [{"k": "numeralwrite", "n": 10, "show_amount": True}, {"k": "fingers", "n": 10}, {"k": "numcards", "from": 1, "to": 10}],
    ],
    "ido": [PART(1), TEEN(2)],
    "wedo": [PART(3), [RK(12), T2(2), BU(2)], DIG(2), DIG(3)],
    "youdo": [TEEN(1), PART(2), [BU(3), T2(3), {"k": "pvchart", "cols": ["T", "O"], "digits": 13}], DIG(3), [T2(2), BU(2), PW(2)], [RK(11), T2(1), BU(1)],
              [T2(3), {"k": "numberline", "from": 10, "to": 15, "labels": "all", "jumps": [[12, 13, "+1"]], "marks": [{"at": 13, "show": "?", "answer": 13}]}, BU(3)], [T2(3), BU(3), T2(2)]],
    "exit": [[RK(13), T2(3), BU(3)], PART(3)],
})
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "n": 5}, {"k": "tenframe", "count": 5}),
        (T2(7), {"k": "numbertrack", "from": 15, "to": 18, "hide": [18]}),
        ({"k": "cube", "towers": [5, 2]}, {"k": "dotcards", "n": 7, "layout": "line", "parts": [5, 2]}),
        ({"k": "cube", "towers": [6, 4]}, {"k": "matchline", "a": 6, "b": 4, "kind_a": "counter", "kind_b": "counter", "spread": "even"}),
    ],
    "prereq": [({"k": "tenframe", "count": 10}, {"k": "tenframe", "count": 10}), ({"k": "cube", "n": 9}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "tower", "len": 9}], "unit": "cubes", "units": True}),
               ({"k": "fingers", "n": 10}, {"k": "numeralwrite", "n": 10, "show_amount": True})],
    "ido": [SUP(1), SUP(2)],
    "wedo": [SUP(3), BEAD(2), (T2(2), AC(12)), (T2(3), AC(13))],
    "youdo": [SUP(1), SUP(2), SUP(3), (T2(3), AC(13)), (T2(2), T2(2)), BEAD(1), SUP(3), ([T2(3), BU(3)], [T2(3), T2(2)])],
    "exit": [BEAD(3), SUP(3)],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'numberline', 'from': 0, 'to': 5, 'labels': 'all', 'jumps': [[5, 4, ''], [4, 3, '']], 'marks': [{'at': 3, 'show': '?', 'answer': 3}]}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[17, 18, 19], answer=18, correct_when='Points to or taps 18: 18', tool={'k': 'numbertrack', 'from': 15, 'to': 18, 'hide': [18]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'partwhole', 'whole': 7, 'parts': [5, '?'], 'answer': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'matchline', 'a': 6, 'b': 4, 'kind_a': 'counter', 'kind_b': 'counter', 'spread': 'even'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'countmat', 'n': 9, 'kind': 'cube', 'layout': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'fingers', 'n': 10}),
    ],
    "ido": [
        dict(mode='say', prompt='Say the number sentence.', frame='1 ten and ___ one', correct_when='Says it (or points while the adult says it): 1 ten and 1 one', tool={'k': 'tenframe', 'count': 10, 'count2': 1, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[11, 12, 13], answer=12, correct_when='Shows the 12 card: 12', tool={'k': 'tenframe', 'count': 10, 'count2': 2, 'frames': 2}),
    ],
    "wedo": [
        dict(mode='say', prompt='Say the number sentence.', frame='1 ten and ___ ones', correct_when='Says it (or points while the adult says it): 1 ten and 3 ones', tool={'k': 'tenframe', 'count': 10, 'count2': 3, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many beads.', choices=[11, 12, 13], answer=12, correct_when='Shows the 12 card: 2 ones. There are 12.', tool={'k': 'rekenrek', 'beads': 20, 'show': 12}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[11, 12, 13], answer=12, correct_when='Points to or taps 12: 12', tool={'k': 'tenframe', 'count': 10, 'count2': 2, 'frames': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Bilal right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. It is 13.', tool={'k': 'tenframe', 'count': 10, 'count2': 3, 'frames': 2}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[10, 11, 12], answer=11, correct_when='Shows the 11 card: 11', tool={'k': 'tenframe', 'count': 10, 'count2': 1, 'frames': 2}),
        dict(mode='say', prompt='Say the number sentence.', frame='1 ten and ___ ones', correct_when='Says it (or points while the adult says it): 1 ten and 2 ones', tool={'k': 'tenframe', 'count': 10, 'count2': 2, 'frames': 2}),
        dict(mode='say', prompt='Tell me how many ones.', frame='1 ten ___ ones', correct_when='Says it (or points while the adult says it): 1 ten 3 ones', tool={'k': 'bundles', 'tens': 1, 'ones': 3}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[12, 13, 14], answer=13, correct_when='Points to or taps 13: 13', tool={'k': 'tenframe', 'count': 10, 'count2': 3, 'frames': 2}),
        dict(mode='build', prompt='Put counters to show 12.', correct_when='Builds it: 2 counters in the second frame. 2 ones.', tool={'k': 'tenframe', 'count': 10, 'count2': 2, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many beads.', choices=[10, 11, 12], answer=11, correct_when='Shows the 11 card: 11', tool={'k': 'rekenrek', 'beads': 20, 'show': 11}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[12, 13, 14], answer=13, correct_when='Shows the 13 card: 13', tool={'k': 'tenframe', 'count': 10, 'count2': 3, 'frames': 2}),
        dict(mode='point', prompt='Point to all the pictures that show 13.', correct_when='Points to A and B (C shows 12)', tool={'k': 'tenframe', 'count': 10, 'count2': 3, 'frames': 2}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many beads.', choices=[12, 13, 14], answer=13, correct_when='Shows the 13 card: 3 ones. There are 13.', tool={'k': 'rekenrek', 'beads': 20, 'show': 13}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[12, 13, 14], answer=13, correct_when='Shows the 13 card: 13', tool={'k': 'tenframe', 'count': 10, 'count2': 3, 'frames': 2}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402
_SAY = lambda n: dict(mode='say', prompt='Say the number sentence.', frame=f'{n} has 1 ten and ___ one{"s" if n > 11 else ""}',
                      correct_when=f'Says it (or points while the adult says it): 1 ten and {n - 10} one{"s" if n > 11 else ""}', tool=T2(n - 10))
# decision 7: a partly worked We Do 1 (the I Do 1 type): the ten is already written; students write the ones
add_problem(L, "wedo", dict(prompt="Complete the sentence.", svg=teen(12, cell=58), work=fr("12 has 1 ten and {B} ones."), a="2",
                            notes="Partly worked: 1 ten is written. Students write the ones: 2."),
            dict(intro="In this problem we finish the last step.", point="The full frame is 1 ten: it is written. The 2 yellow counters are 2 ones.",
                 steps=["Read it: 12 has 1 ten.", "Point to the yellow counters: 2.", "Students write 2."],
                 say="“The full frame is 1 ten. How many ones? Write it.”", student="“12 has 1 ten and 2 ones.”",
                 ell="Frame: “12 has 1 ten and ___ ones.”", tier2="Build 12 on two real ten frames with cubes.",
                 watch="Writing 12 (counts all). Response: “The ten is done. Count only the yellow ones.”",
                 stuck="Reteach the prerequisite: a full ten frame is 10. Fill a frame with cubes and count to 10.", tools=[T2(2)]),
            dict(_teen(12), say="“The ten is done. 2 ones: 12 has 1 ten and 2 ones.”"),
            best=PART(2), tools=SUP(2), nopencil=_SAY(12), at=0)
# decision 7: 3 ★ problems of one type in a row (the I Do 1 type: ___ has 1 ten and ___ ones): 12, and a new 13 and 11
move(L, "youdo", 1, 0)
for _at, _n in ((1, 13), (2, 11)):
    _o = _n - 10; _w = "ones" if _o > 1 else "one"
    add_problem(L, "youdo", dict(stars=1, prompt="Complete the sentence.", svg=teen(_n, cell=56), work=fr(f"{_n} has {{B}} ten and {{B}} {_w}."), a=f"1 ten and {_o} {_w}"),
                dict(intro=f"In this problem we say {_n}.", point=f"★ {_n} is 1 ten and {_o} {_w}.", steps=["Count the full frames: 1.", f"Count the {_w}: {_o}.", f"Write 1 and {_o}."],
                     tell="“A full frame is 1 ten.”", ell=f"Frame: “{_n} has 1 ten and {_o} {_w}.”", tier2="Point to each part.",
                     watch=f"Writing {_n} for the ones. Response: “How many yellow counters?”",
                     stuck="Reteach the prerequisite: a full ten frame is 10. Fill a frame with cubes and count to 10.", tools=[T2(_o)]),
                _teen(_n), best=PART(_o), tools=SUP(_o), nopencil=_SAY(_n), at=_at)
set_stars(L["youdo"][3], 2)     # write the number 11 and the ten rod and cubes follow as ★★
set_stars(L["youdo"][4], 2)
_F = "Reteach the prerequisite: a full ten frame is 10. Fill a frame with cubes and count to 10."
_O = "Reteach the prerequisite: count on from 10. Point to a full frame, say “10”, then touch each extra cube: 11, 12, 13."
_D = "Reteach the prerequisite: write 10 to 13. Lay number card 10, put card 3 over the 0: 13, not 103."
fill_teacher(L, {
    "prereq": [("“Is the ten frame full? How many?”", "Reteach the prerequisite: count to 10 with 1 touch for each counter."),
               ("“Touch each cube once. How many?”", "Reteach the prerequisite: count to 10 with 1 touch for each cube."),
               ("“Say ten. Write 1, then 0.”", "Reteach the prerequisite: trace 10 on a number card, then write it in the air.")],
    "ido": [(None, _F), ("“1 ten and 2 ones. Which digit is the ten?”", _D)],
    "wedo": [(None, None), ("“The frame is full: 1 ten. How many ones?”", _F), ("“10 red beads are 1 ten. How many white?”", _O),
             ("“Say twelve. Which digit is the ten?”", _D), ("“Is it 13 or 103? Which digit is the ten?”", _D)],
    "youdo": [(None, _F), (None, None), (None, None), (None, _D), (None, _F), (None, _D), (None, _F), (None, _O), (None, _O), (None, _F)],
    "exit": [("“Read it yourself. How many white beads?”", _O), ("“Read it yourself. Write the ten first.”", _D)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "___ has 1 ten and ___ ones" problems
