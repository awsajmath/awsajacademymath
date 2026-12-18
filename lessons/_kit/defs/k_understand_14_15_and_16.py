"""Kindergarten · Understand 14, 15 and 16.
Sources: WRM Y1 Spring Block 1 (Place value within 20) Step 4 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). 14, 15 and 16 are 1 full ten and some ones: two ten frames, bead strings,
part-whole models (10 and __), a ten rod and cubes. CCSS test type added (gaps_by_lesson.md, NBT Q2): the missing
addend equation 10 + __ = teen number, in We Do, You Do and the exit ticket. Pictures are our own. Year build yb38."""
from defs._yb38 import (N, attach, finish_warm, guide, gd, vis, big, fr, choices, TF, wq, Wm, nc, towers, pw, hands,
                        tf1, teen, beadstring, rod_cubes, lettered_v, labeled, bignum, domino, group, svg)
from defs._k_w09 import trk

MADE = lambda n: fr(f"{n} is made of 1 full ten and {{B}} ones.")

WARM4 = [
    Wm(wq("Add.", domino(3, 2), "3 + 2 = {B}"), "5", "3 + 2 = ___", "Add within 5", "fluency"),
    Wm(wq("Count in 10s.", trk([10, 20, 30, None], cell=64, h=60, fs=30)), "40", "10, 20, 30, ___", "Count in 10s", "last term"),
    Wm(wq("Count. Cross out 3.", group("apple", 7, s=46, per=4), "7 − 3 = {B}"), "4", "7 apples. Cross out 3. 7 − 3 = ___", "Subtract", "last month"),
    Wm(wq("Complete.", hands(2, 2), "Double 2 is {B}."), "4", "Double 2 is ___.", "Doubles", "last week"),
]

L = dict(
    id="K_Understand_14_15_and_16", warm_h=30, check_h=48,
    tools=["tenframe", "rekenrek", "partwhole", "bundles"],
    grade="Kindergarten",
    title="Understand 14, 15 and 16",
    ican="I can show 14, 15 and 16 as 1 ten and some ones.",
    ccss="K.NBT.A.1",
    wrm="WRM Year 1 · Spring Block 1 · Step 4",
    prereq=[
        dict(q=wq("Write the number.", rod_cubes(13, s=16), "{B}"), a="13", slide="1 ten and 3 ones. What number?"),
        dict(q=wq("How many?", tf1(10, cell=40), "{B}"), a="10", slide="Is the ten frame full? How many?"),
        dict(q=wq("Count the single cubes.", rod_cubes(12, s=16), "{B}"), a="2", slide="1 ten and some ones. How many single cubes?"),
    ],
    intro=dict(
        vocab=[("ten", "a full ten frame: 10 ones"), ("ones", "the extra counters"), ("whole", "all of it: the number")],
        svg=nc(svg.side_by_side(teen(14, cell=40), pw(14, [10, 4], r=40), gap=40)),
        rule="14, 15 and 16 are 1 full ten and some ones. 14 is 10 and 4.",
        stem="___ is made of 1 full ten and ___ ones.",
    ),
    ido=[
        dict(prompt="Complete the sentence.", svg=teen(14, cell=58), work=MADE(14), a="4",
             notes="Full frame: 1 ten. 4 more: 4 ones. 14 is 1 ten and 4 ones."),
        dict(prompt="How many beads?", svg=beadstring(15), work=fr("There are {B} beads."), a="15",
             notes="10 red beads are 1 ten. Count on the white: 11, 12, 13, 14, 15."),
    ],
    wedo=[
        dict(prompt="Find the missing number.", svg=teen(15, cell=50), work=fr("10 + {B}<br>= 15"), a="5"),
        dict(prompt="Esraa says: “1 ten and 4 ones is 41.” Circle True or False.", svg=teen(14, cell=50),
             work=TF + fr("It is {B}."), a="False. It is 14."),
        dict(prompt="Complete the part-whole model.", svg=pw(16, [10, None]), work=fr("16 is 10 and {B}."), a="6",
             notes="The whole is 16. One part is the ten. The other part is 6 ones."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the number.", svg=teen(16, cell=56), work=big("{B}"), a="16"),
        dict(stars=1, prompt="How many tens? How many ones?", svg=rod_cubes(16, s=26), work=fr("{B} ten {B} ones"), a="1 ten 6 ones"),
        dict(stars=1, prompt="Circle the number for fifteen.", svg=None, work=choices(["51", "15", "105"]), a="15"),
        dict(stars=2, prompt="Find the missing number.", svg=teen(14, cell=50), work=fr("10 + {B}<br>= 14"), a="4"),
        dict(stars=2, prompt="Complete the part-whole model.", svg=pw(15, [10, None]), work=fr("15 is 10 and {B}."), a="5"),
        dict(stars=2, prompt="Draw counters to show 16.", svg=teen(16, cell=56, write=True), work=fr("16 is 10 and {B}."), a="6 counters. 6."),
        dict(stars=3, wide=True, prompt="Circle the one that is not 16.",
             svg=labeled([pw(16, [10, 6], r=40), rod_cubes(16, s=17, gap=20), bignum(14)], gap=40),
             work=choices(["A", "B", "C"]), a="C (14). A and B show 16."),
        dict(stars=3, prompt="Find the missing number.", svg=None, work=big("10 + {B} = 16"), a="6"),
    ],
    exit=[
        dict(wide=True, prompt="Write the number.", svg=teen(14, cell=52), work=big("{B}"), a="14"),
        dict(wide=True, prompt="Find the missing number.", svg=None, work=fr("10 + {B} = 15"), a="5"),
    ],
)
L["student_intro"] = "In this lesson we will make 14, 15 and 16. Each one is 1 full ten and some ones."
finish_warm(L, WARM4, "Give cubes for boxes 1 and 3, a hundred square for box 2 and fingers for box 4.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 1 · Step 4 · Understand 14, 15 and 16"
L["guide_url"] = "https://drive.google.com/file/d/1n1KSmcfFooYd7lnIYnm2UAfJEWtvAdXh/view"
L["guide"] = guide(
    one="14, 15 and 16 are 1 full ten and some ones: “14 is made of 1 full ten and 4 ones.”",
    dnm="write the ten first: 14, not 41. “Five” hides in “fifteen”. The whole is 15; the parts are 10 and 5.",
    model="A full ten frame (or 10 red beads) and the extra ones; a part-whole model with 10 as one part.",
    avoid="Adding teens; numbers past 16; writing the ones digit first.",
    strands=["add within 5 (fluency)", "count in 10s (last term)", "subtract (last month)", "doubles (last week)"],
    checks=["A ten rod and 3 cubes is 13.", "A full frame is 10.", "A ten rod and 2 cubes: 2 ones."],
    gate="if “1 ten and some ones” is not secure, stay with 11 to 13: fill one frame, then count the extra ones.",
    vocab=[("ten", "a full ten frame: 10 ones"), ("ones", "the extra counters"), ("whole", "all of it: the number")],
    words=["“Is the ten frame full? So how many tens?”", "“How many extra ones are there?”", "“The ten comes first, then the ones.”"],
    routine="See it, touch it, say it, write it.",
    route=["Recap 13 as 1 ten and 3 ones.", "Build 14: fill one ten, count 4 extra ones.", "Say “14 is made of 1 full ten and 4 ones.”",
           "Repeat for 15 and 16 on a bead string.", "Show the part-whole: 10 and ___.", "Write 10 + ___ = the teen number."],
    ido_watch=["<b>Writes 41 for 14:</b> “Which is the ten? Write the ten first.”", "<b>Says “fiveteen”:</b> “fif-teen: 1 ten, 5 ones.”"],
    talk="Partner A shows a teen on two frames. Partner B says the stem and writes 10 + ___ = ___. Swap.",
    wedo_watch=["<b>Agrees with Esraa (41):</b> “The ten is written first: 14.”",
                "<b>Writes 15 in 10 + ___ = 15:</b> “10 is there. How many more make 15?”"],
    stuck="Cover the full frame: “That is 10.” Then count only the ones.",
    indep="Check every student's first ★ problem within 2 minutes. Two ten frames and cubes on the tables. Read each question aloud.",
    skip="Protect: build, say and write 14, 15, 16 as 1 ten and ones. Leave the odd one out until the frames are secure.",
    exits=["14: writes the ten first, not 41.", "5: 10 and 5 make 15."],
    show="Show a full ten frame and 5 extra ones. “How many? How do you know?” (15: 1 full ten and 5 ones.)",
    stems="“___ is made of 1 full ten and ___ ones.” “The whole is 15. The parts are 10 and 5.”",
    support="Two ten frames, cubes, a bead string, a ten rod, part-whole mats.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: ten, ones, whole.",
                      point="Each teen is a full ten and some ones. The whole is the number; the parts are 10 and the ones.",
                      ell="Point: full frame “ten”, extra counters “ones”, all of it “whole”. Students echo and point.",
                      student="“14 is made of 1 full ten and 4 ones.” Rehearse: choral, partner, on your own.",
                      tier2="Students fill one frame with cubes, then put the extra ones in the second frame.",
                      watch="Students who write the ones first (41). Response: “The ten comes first.”")

TF2 = lambda n: {"k": "tenframe", "count": 10, "frames": 2, "count2": n - 10}
RK = lambda n: {"k": "rekenrek", "beads": 20, "show": n}
PW = lambda n: {"k": "partwhole", "whole": n, "parts": [10, n - 10]}
attach(L, {
    "prereq": [
        N("In this problem we write 13.", "1 ten and 3 ones is 13.", ["Full frame: 1 ten.", "3 ones.", "Write 13."], "Frame: “It is 13.”",
          "Build it with cubes.", "Writing 31. Response: “Ten first.”", tools=[{"k": "bundles", "tens": 1, "ones": 3}]),
        N("In this problem we check a full frame.", "A full frame is 10.", ["Is it full?", "Write 10."], "Frame: “It is full: 10.”",
          "Fill a frame.", "Counting from 1. Response: “Full means 10.”", tools=[{"k": "tenframe", "count": 10}]),
        N("In this problem we count the ones in 12.", "The single cubes are the ones: 2.", ["Find the single cubes.", "Count: 2."],
          "Frame: “There are 2 ones.”", "Cover the ten rod.", "Writing 12. Response: “Only the single cubes.”", tools=[{"k": "bundles", "tens": 1, "ones": 2}]),
    ],
    "ido": [
        N("In this problem we build 14.", "The full frame is 1 ten; 4 more are 4 ones.", ["Point to the full frame: 1 ten.", "Count the extra: 4.", "Say the stem."],
          "Frame: “14 is made of 1 full ten and 4 ones.”", "Build it on two frames.", "Writing 14 ones. Response: “How many extra?”",
          say="“Is the ten frame full? So how many tens?”", tools=[TF2(14)]),
        N("In this problem we count beads.", "10 red is 1 ten; count on the white: 15.", ["See 10 red.", "Count on: 11 to 15.", "Write 15."],
          "Frame: “There are 15 beads.”", "Use a real bead string.", "Counting all from 1. Response: “Start at 10.”",
          student="“fif-teen: 1 ten and 5 ones.”", tools=[RK(15)]),
    ],
    "wedo": [
        N("In this problem we find the missing number.", "15 is 10 and 5, so 10 + 5 = 15.", ["10 is the full frame.", "Count the ones: 5.", "Write 5."],
          "Frame: “10 and 5 make 15.”", "Cover the full frame, count the rest.", "Writing 15. Response: “10 is there. How many more?”", tools=[TF2(15), PW(15)]),
        N("In this problem we check Esraa's idea.", "1 ten and 4 ones is written 14; 41 is a different number.", ["Say 1 ten and 4 ones.", "Write 14.", "Circle False."],
          "Frame: “False. It is 14.”", "Lay card 4 over the 0 of card 10.", "Circling True. Response: “Which is written first?”", tools=[TF2(14)]),
        N("In this problem we fill a part-whole model.", "16 is the whole; 10 and 6 are the parts.", ["The whole: 16.", "One part: 10.", "The other part: 6."],
          "Frame: “The whole is 16. The parts are 10 and 6.”", "Put 16 cubes on the mat: 10 in one part.", "Writing 16 in the part. Response: “The part is smaller.”",
          tools=[PW(16)]),
    ],
    "youdo": [
        N("In this problem we write 16.", "1 ten and 6 ones.", ["Full frame: 1 ten.", "6 ones.", "Write 16."], "Frame: “It is 16.”",
          "Build it with cubes.", "Writing 61. Response: “Ten first.”", tell="“Write the ten first.”", tools=[TF2(16)]),
        N("In this problem we read a ten rod and cubes.", "The rod is 1 ten; 6 cubes are 6 ones: 16.", ["Rods: 1 ten.", "Cubes: 6 ones."],
          "Frame: “1 ten 6 ones.”", "Snap 10 cubes into a rod.", "Writing 16 tens. Response: “The rod is 1 ten.”", tell="“The rod is 1 ten.”", tools=[{"k": "bundles", "tens": 1, "ones": 6}]),
        N("In this problem we match fifteen.", "Fifteen is 1 ten and 5 ones: 15.", ["Say fifteen.", "Circle 15."], "Say the word and point.",
          "Show 15 on two frames.", "Circling 51. Response: “Ten first.”", tell="“The 1 comes first.”", tools=[{"k": "numcards", "from": 10, "to": 16}]),
        N("In this problem we find the missing number.", "14 is 10 and 4.", ["10 is the full frame.", "Count the ones: 4.", "Write 4."],
          "Frame: “10 and 4 make 14.”", "Cover the full frame.", "Writing 14. Response: “How many more than 10?”",
          tell="“10 is already there.”", tools=[TF2(14)]),
        N("In this problem we fill a part-whole model.", "15 is 10 and 5.", ["The whole: 15.", "One part: 10.", "Write 5."],
          "Frame: “15 is 10 and 5.”", "Use cubes on the mat.", "Writing 15. Response: “The part is smaller than the whole.”",
          tell="“The parts make the whole.”", tools=[PW(15)]),
        N("In this problem we draw 16.", "The full frame is 10; draw 6 more.", ["10 are there.", "Draw 6.", "Write 6."],
          "Frame: “16 is 10 and 6.”", "Use cubes first.", "Drawing 16. Response: “Draw only the ones.”",
          tell="“10 are already there.”", tools=[TF2(16)]),
        N("In this problem one picture is not 16.", "A: 10 and 6. B: 1 ten and 6 ones. C: 14.", ["Check A: 16.", "Check B: 16.", "C is 14: circle C."],
          "Frame: “C is not 16.”", "Build each one.", "Circling A (part-whole looks different). Response: “Add the parts.”",
          tell="“Check every picture.”", reveals="Same number, different models. Skip if overloaded.", tools=[PW(16), {"k": "bundles", "tens": 1, "ones": 6}]),
        N("In this problem there is no picture.", "16 is 1 ten and 6 ones, so 10 + 6 = 16.", ["Say 16: 1 ten and 6 ones.", "Write 6."],
          "Frame: “10 and 6 make 16.”", "Build 16 on two frames.", "Writing 16. Response: “How many ones in 16?”",
          tell="“Think: 16 is 10 and how many?”", reveals="10 + ___ without a picture. Skip if overloaded.", tools=[TF2(16)]),
    ],
    "exit": [
        N("In this problem we write 14.", "1 ten and 4 ones.", ["Full frame: 1.", "4 ones."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 41. Note it.", reveals="Writes the ten first."),
        N("In this problem we find the missing number.", "10 + 5 = 15.", ["15 is 10 and 5."], "Read the question aloud.",
          "Read aloud.", "Writing 15. Note it.", reveals="Teen = 10 + ones."),
    ],
})


# ---------- QA qw1 (27 Nov): visual / concrete support cards, warm-up teacher notes ----------
from lessons import _gd as _lgd


def _set(p, **upd):
    kw = dict(getattr(p.get("guide"), "kw", None) or {})
    assert kw, p.get("prompt") or p.get("q")
    kw.update(upd); p["guide"] = gd(**kw)


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def teen_card(n, ask="number"):          # n = 10 + ones
    o = n - 10
    end = {"number": f"Write the ten first: {n}.", "ones": f"The ones: {o}.", "missing": f"10 + {o} = {n}: write {o}."}[ask]
    return _S([f"Fill a ten frame with 10 red counters: 1 full ten.", f"Put {o} yellow counters on a second frame.", f"Count: 10, then on: " + ", ".join(str(10 + i) for i in range(1, o + 1)) + ".", end],
              [f"Draw a full ten frame and {o} more dots.", f"Draw a part-whole model: {n} on top, 10 and {o} below."],
              f"“{n} is 1 full ten and {o} ones. We say the ten first, so we write 1 then {o}: {n}.”",
              [{"k": "tenframe", "count": 10, "count2": o}, {"k": "bundles", "tens": 1, "ones": o}])


for p, s in zip(L["prereq"], [teen_card(13), 
                             _S(["Fill a ten frame with counters, 1 at a time: 10.", "Every box is full."], ["Count the empty boxes: 0. A full frame is 10."], "“A full ten frame is always 10.”",
                                [{"k": "tenframe", "count": 10}]),
                             teen_card(12, "ones")]):
    _set(p, support=s)
for p, s in zip(L["ido"], [teen_card(14, "ones"),
                          _S(["Slide 10 red beads on a bead string (rekenrek): 1 ten.", "Slide 5 white beads: count on 11 to 15."], ["Draw 10 red dots and 5 white dots in a line. Ring the 10."],
                             "“10 red beads are 1 ten. 10 and 5 more is 15.”", [{"k": "rekenrek", "beads": 20, "show": 15}])]):
    _set(p, support=s)
t = teen_card(14); t["say"] = "“1 ten and 4 ones is 14, not 41. 41 would be 4 tens. We write the ten first: 1, then 4.”"
for p, s in zip(L["wedo"], [teen_card(15, "missing"), t, teen_card(16, "missing")]): _set(p, support=s)
fif = _S(["Build 15: 1 ten rod and 5 cubes.", "Say “fifteen”: the “fif” is five, the “teen” is the ten."], ["Write 15 under the rod and cubes. 51 would be 5 rods."],
         "“Fifteen is 1 ten and 5 ones: 15.”", [{"k": "bundles", "tens": 1, "ones": 5}, {"k": "numcards", "from": 10, "to": 16}])
draw16 = teen_card(16); draw16["visual"] = ["Draw 6 counters on the empty frame.", "Count: 10, then 11 to 16."]
not16 = _S(["Build 16 with a ten rod and 6 cubes.", "Check each picture: A is 10 and 6, B is a rod and 6 cubes, C says 14."],
           ["Write the number under each picture: 16, 16, 14. Ring the one that is not 16."], "“16 is 1 ten and 6 ones. 14 is only 4 ones.”",
           [{"k": "bundles", "tens": 1, "ones": 6}, PW(16)])
for p, s in zip(L["youdo"], [teen_card(16), teen_card(16, "ones"), fif, teen_card(14, "missing"), teen_card(15, "missing"), draw16, not16, teen_card(16, "missing")]):
    _set(p, support=s)
for p, s in zip(L["exit"], [teen_card(14), teen_card(15, "missing")]): _set(p, support=s)

L["warm4_guides"] = [
    _lgd(intro="In this box we add 3 and 2.", steps=["Count the dots: 3.", "Count on 2: 4, 5.", "Write 5."], point="Adding puts the 2 parts together: 3 and 2 make 5.",
         ell="Frame: “3 and 2 make ___.”", tier2="Use fingers: 3 and 2.", watch="Writing 32 or 1. Response: “Count all the dots.”", tools=[{"k": "dotcards", "n": 5, "parts": [3, 2]}],
         support=_S(["Put 3 red and 2 yellow counters in a line. Count all: 5."], ["Draw the domino: 3 dots and 2 dots. Count on from 3."], "“3 and 2 more is 5.”",
                    [{"k": "dotcards", "n": 5, "parts": [3, 2]}, {"k": "fingers", "n": 5}])),
    _lgd(intro="In this box we count in 10s.", steps=["Read 10, 20, 30.", "Say the next ten: 40.", "Write 40."], point="Counting in 10s adds 1 ten each time.",
         ell="Frame: “After 30 comes ___.”", tier2="Count ten rods: 10, 20, 30, 40.", watch="Writing 31. Response: “We count in tens.”",
         tools=[{"k": "bundles", "tens": 4, "ones": 0}],
         support=_S(["Lay ten rods one at a time: 10, 20, 30, 40."], ["Draw 4 long lines. Write 10, 20, 30, 40."], "“Each rod is 10 more.”", [{"k": "bundles", "tens": 4, "ones": 0}])),
    _lgd(intro="In this box we take 3 away from 7.", steps=["Count 7 apples.", "Cross out 3.", "Count what is left: 4.", "Write 4."], point="Take away: 7 take away 3 leaves 4.",
         ell="Frame: “7 take away 3 is ___.”", tier2="Use 7 counters and move 3 away.", watch="Writing 10 (adding). Response: “Take away makes it smaller.”",
         tools=[{"k": "tenframe", "count": 7}],
         support=_S(["Put 7 counters on a ten frame. Take 3 away.", "Count what is left: 4."], ["Draw 7 dots. Cross out 3. Count the rest."], "“We take 3 away, so 4 are left.”",
                    [{"k": "tenframe", "count": 7}, {"k": "fingers", "n": 7}])),
    _lgd(intro="In this box we double 2.", steps=["Show 2 fingers on each hand.", "Count them all: 4.", "Write 4."], point="Double means 2 groups the same: 2 and 2.",
         ell="Frame: “Double 2 is ___.”", tier2="Use 2 hands.", watch="Writing 2. Response: “Double means 2 of them.”", tools=[{"k": "fingers", "n": 4}],
         support=_S(["Put 2 counters and 2 more counters.", "Count all: 4."], ["Draw 2 dots and 2 dots. Count them."], "“Double 2 is 2 and 2 again: 4.”", [{"k": "fingers", "n": 4}])),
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
        [{"k": "dotcards", "n": 5, "layout": "dice", "parts": [3, 2]}, {"k": "fingers", "n": 5}, {"k": "tenframe", "count": 3, "count2": 2}],
        [{"k": "bundles", "tens": 4, "ones": 0}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"]]}, {"k": "hundred", "end": 50, "multiples": 10}],
        [{"k": "tenframe", "count": 7}, {"k": "fingers", "n": 7}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 6, ""], [6, 5, ""], [5, 4, ""]], "marks": [{"at": 4, "show": "?", "answer": 4}]}],
        [{"k": "cube", "towers": [2, 2]}, {"k": "fingers", "n": 4}, {"k": "dotcards", "n": 4, "layout": "domino", "parts": [2, 2]}],
    ],
    "prereq": [TEEN(3), [{"k": "tenframe", "count": 10}, {"k": "rod", "n": 1}, {"k": "fingers", "n": 10}], PART(2)],
    "ido": [PART(4), [RK(15), T2(5), BU(5)]],
    "wedo": [[T2(5), PW(5), BU(5)], DIG(4), [PW(6), T2(6), BU(6)]],
    "youdo": [TEEN(6), [BU(6), T2(6), {"k": "pvchart", "cols": ["T", "O"], "digits": 16}], DIG(5), [T2(4), PW(4), BU(4)], [PW(5), T2(5), BU(5)], [T2(6), BU(6), RK(16)],
              [PF(6), BU(6), T2(4)], [T2(6), PW(6), BU(6)]],
    "exit": [TEEN(4), [T2(5), PW(5), BU(5)]],
})
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "towers": [3, 2]}, {"k": "dotcards", "n": 5, "layout": "domino", "parts": [3, 2]}),
        ({"k": "rod", "n": 4}, {"k": "numberline", "from": 0, "to": 40, "step": 10, "labels": "all"}),
        ({"k": "tenframe", "count": 7}, {"k": "fingers", "n": 7}),
        ({"k": "cube", "towers": [2, 2]}, {"k": "dotcards", "n": 4, "layout": "domino", "parts": [2, 2]}),
    ],
    "prereq": [SUP(3), ({"k": "tenframe", "count": 10}, {"k": "tenframe", "count": 10}), SUP(2)],
    "ido": [SUP(4), BEAD(5)],
    "wedo": [SUP(5), (T2(4), AC(14)), SUP(6)],
    "youdo": [SUP(6), SUP(6), (BU(5), AC(15)), SUP(4), SUP(5), (T2(6), T2(6)), (BU(6), [PF(6), PF(4)]), SUP(6)],
    "exit": [SUP(4), SUP(5)],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dotcards', 'n': 5, 'layout': 'dice', 'parts': [3, 2]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[30, 40, 50], answer=40, correct_when='Shows the 40 card: 40', tool={'k': 'bundles', 'tens': 4, 'ones': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'cube', 'towers': [2, 2]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[12, 13, 14], answer=13, correct_when='Shows the 13 card: 13', tool={'k': 'tenframe', 'count': 10, 'count2': 3, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show how many single with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'tenframe', 'count': 10, 'count2': 2, 'frames': 2}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'tenframe', 'count': 10, 'count2': 4, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many beads.', choices=[14, 15, 16], answer=15, correct_when='Shows the 15 card: 15', tool={'k': 'rekenrek', 'beads': 20, 'show': 15}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 10, 'count2': 5, 'frames': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Esraa right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. It is 14.', tool={'k': 'tenframe', 'count': 10, 'count2': 4, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'partwhole', 'whole': 16, 'parts': [10, '?'], 'answer': 6}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[15, 16, 17], answer=16, correct_when='Shows the 16 card: 16', tool={'k': 'tenframe', 'count': 10, 'count2': 6, 'frames': 2}),
        dict(mode='say', prompt='Tell me how many ones.', frame='1 ten ___ ones', correct_when='Says it (or points while the adult says it): 1 ten 6 ones', tool={'k': 'bundles', 'tens': 1, 'ones': 6}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[14, 15, 16], answer=15, correct_when='Points to or taps 15: 15', tool={'k': 'tenframe', 'count': 10, 'count2': 5, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'tenframe', 'count': 10, 'count2': 4, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'partwhole', 'whole': 15, 'parts': [10, '?'], 'answer': 5}),
        dict(mode='build', prompt='Put counters to show 16.', correct_when='Builds it: 6 counters. 6.', tool={'k': 'tenframe', 'count': 10, 'count2': 6, 'frames': 2}),
        dict(mode='point', prompt='Point to the one that is not 16.', at=3, correct_when='Points to C (14). A and B show 16.', tool={'k': 'partwhole', 'whole': 16, 'parts': [10, 6]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 10, 'count2': 6, 'frames': 2}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[13, 14, 15], answer=14, correct_when='Shows the 14 card: 14', tool={'k': 'tenframe', 'count': 10, 'count2': 4, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 10, 'count2': 5, 'frames': 2}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402
_CARD = lambda n, tool: dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[n - 1, n, n + 1], answer=n,
                             correct_when=f'Shows the {n} card: {n}', tool=tool)
# decision 7: a partly worked We Do 1 (the I Do 1 type): the full ten is already named; students write the ones
add_problem(L, "wedo", dict(prompt="Complete the sentence.", svg=teen(15, cell=58), work=fr("The red frame is full: 1 ten.") + MADE(15), a="5",
                            notes="Partly worked: the full frame is named as 1 ten. Students count the ones and write 5."),
            dict(intro="In this problem we finish the last step.", point="The full frame is 1 ten: it is done. 5 yellow counters are 5 ones. 15 is 1 ten and 5 ones.",
                 steps=["Read the first line: the red frame is 1 ten.", "Count the yellow counters: 5.", "Students write 5."],
                 say="“The ten is done. How many ones? Write it.”", student="“15 is made of 1 full ten and 5 ones.”",
                 ell="Frame: “15 is made of 1 full ten and ___ ones.”", tier2="Build 15 on two real ten frames with cubes.",
                 watch="Writing 15 (counts all). Response: “The ten is done. Count only the yellow ones.”",
                 stuck="Reteach the prerequisite: a full ten frame is 10. Fill a frame with cubes and count to 10.", tools=[TF2(15)]),
            teen_card(15, "ones"), best=PART(5), tools=SUP(5), nopencil=dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.',
                                                                              choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool=T2(5)), at=0)
# decision 7: 3 ★ problems of one type in a row ("Write the number"): 16 on ten frames, and a new 15 on ten frames and 14 as a rod and cubes
for _at, _n, _pic, _how, _tool in ((1, 15, teen(15, cell=56), "Full frame: 1 ten.", T2(5)), (2, 14, rod_cubes(14, s=26), "The rod: 1 ten.", BU(4))):
    _o = _n - 10
    add_problem(L, "youdo", dict(stars=1, prompt="Write the number.", svg=_pic, work=big("{B}"), a=str(_n)),
                dict(intro=f"In this problem we write {_n}.", point=f"★ 1 ten and {_o} ones is {_n}.", steps=[_how, f"{_o} ones.", f"Write {_n}."],
                     tell="“Write the ten first.”", ell=f"Frame: “It is {_n}.”", tier2="Build it with cubes.", watch=f"Writing {_o}1. Response: “Ten first.”",
                     stuck=f"Reteach the prerequisite: count on from 10. Point to the ten, say “10”, then touch each one: {', '.join(str(10 + i) for i in range(1, _o + 1))}.", tools=[_tool]),
                teen_card(_n), best=TEEN(_o), tools=SUP(_o), nopencil=_CARD(_n, _tool), at=_at)
set_stars(L["youdo"][3], 2)     # the ten rod (how many tens and ones) and "Circle the number for fifteen" follow as ★★
set_stars(L["youdo"][4], 2)
_F = "Reteach the prerequisite: a full ten frame is 10. Fill a frame with cubes and count to 10."
_O = "Reteach the prerequisite: count on from 10. Point to the full frame, say “10”, then touch each extra cube: 11, 12, 13, 14."
_D = "Reteach the prerequisite: write the teen numbers. Lay number card 10, put card 4 over the 0: 14, not 41."
_P = "Reteach the prerequisite: parts and the whole. Put 10 red and 5 yellow cubes on a part-whole mat, then push them together: 15."
fill_teacher(L, {
    "prereq": [("“1 ten and 3 ones. What number?”", _D), ("“Is the ten frame full? How many?”", "Reteach the prerequisite: count to 10 with 1 touch for each counter."),
               ("“Cover the ten. How many single cubes?”", "Reteach the prerequisite: count to 5 with 1 touch for each cube.")],
    "ido": [(None, _F), (None, _O)],
    "wedo": [(None, None), ("“10 is the full frame. How many more?”", _P), ("“Is it 14 or 41? Which is written first?”", _D),
             ("“The whole is 16. One part is 10. What is the other part?”", _P)],
    "youdo": [(None, _D), (None, None), (None, None), (None, _F), (None, _D), (None, _P), (None, _P), (None, _O), (None, _P), (None, _P)],
    "exit": [("“Read it yourself. Write the ten first.”", _D), ("“Read it yourself. 15 is 10 and how many?”", _P)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Write the number" problems
