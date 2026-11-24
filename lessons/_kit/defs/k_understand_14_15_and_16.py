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
        dict(prompt="Complete the part-whole model.", svg=pw(16, [10, None]), work=fr("16 is 10 and {B}."), a="6",
             notes="The whole is 16. One part is the ten. The other part is 6 ones."),
    ],
    wedo=[
        dict(prompt="Write the number.", svg=teen(15, cell=58), work=big("{B}"), a="15"),
        dict(prompt="How many tens? How many ones?", svg=rod_cubes(16, s=26), work=fr("{B} ten {B} ones"), a="1 ten 6 ones"),
        dict(prompt="Tiny says: “1 ten and 4 ones is 41.” Circle True or False.", svg=teen(14, cell=50),
             work=TF + fr("It is {B}."), a="False. It is 14."),
        dict(prompt="Find the missing number.", svg=teen(15, cell=50), work=big("10 + {B} = 15"), a="5"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the number.", svg=teen(16, cell=56), work=big("{B}"), a="16"),
        dict(stars=1, prompt="Complete the sentence.", svg=beadstring(14), work=MADE(14), a="4"),
        dict(stars=1, prompt="Circle the number for fifteen.", svg=None, work=choices(["51", "15", "105"]), a="15"),
        dict(stars=2, prompt="Find the missing number.", svg=teen(14, cell=50), work=big("10 + {B} = 14"), a="4"),
        dict(stars=2, prompt="Complete the part-whole model.", svg=pw(15, [10, None]), work=fr("15 is 10 and {B}."), a="5"),
        dict(stars=2, prompt="Draw counters to show 16.", svg=teen(16, cell=56, write=True), work=fr("16 is 10 and {B}."), a="6 counters. 6."),
        dict(stars=3, prompt="Find the missing number.", svg=None, work=big("10 + {B} = 16"), a="6"),
        dict(stars=3, wide=True, prompt="Circle the one that is not 16.",
             svg=labeled([pw(16, [10, 6], r=40), rod_cubes(16, s=17, gap=20), bignum(14)], gap=40),
             work=choices(["A", "B", "C"]), a="C (14). A and B show 16."),
    ],
    exit=[
        dict(wide=True, prompt="Write the number.", svg=teen(14, cell=52), work=big("{B}"), a="14"),
        dict(wide=True, prompt="Find the missing number.", svg=None, work=big("10 + {B} = 15"), a="5"),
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
    wedo_watch=["<b>Agrees with Tiny (41):</b> “The ten is written first: 14.”",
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
        N("In this problem we fill a part-whole model.", "16 is the whole; 10 and 6 are the parts.", ["The whole: 16.", "One part: 10.", "The other part: 6."],
          "Frame: “The whole is 16. The parts are 10 and 6.”", "Put 16 cubes on the mat: 10 in one part.", "Writing 16 in the part. Response: “The part is smaller.”",
          tools=[PW(16)]),
    ],
    "wedo": [
        N("In this problem we write 15.", "1 ten and 5 ones is 15.", ["Full frame: 1.", "5 ones.", "Write 15."], "Partner says the stem.",
          "Build on two frames.", "Writing 51. Response: “Ten first.”", tools=[TF2(15)]),
        N("In this problem we read a ten rod and cubes.", "The rod is 1 ten; 6 cubes are 6 ones: 16.", ["Rods: 1 ten.", "Cubes: 6 ones."],
          "Frame: “1 ten 6 ones.”", "Snap 10 cubes into a rod.", "Writing 16 tens. Response: “The rod is 1 ten.”", tools=[{"k": "bundles", "tens": 1, "ones": 6}]),
        N("In this problem we check Tiny's idea.", "1 ten and 4 ones is written 14; 41 is a different number.", ["Say 1 ten and 4 ones.", "Write 14.", "Circle False."],
          "Frame: “False. It is 14.”", "Lay card 4 over the 0 of card 10.", "Circling True. Response: “Which is written first?”", tools=[TF2(14)]),
        N("In this problem we find the missing number.", "15 is 10 and 5, so 10 + 5 = 15.", ["10 is the full frame.", "Count the ones: 5.", "Write 5."],
          "Frame: “10 and 5 make 15.”", "Cover the full frame, count the rest.", "Writing 15. Response: “10 is there. How many more?”", tools=[TF2(15), PW(15)]),
    ],
    "youdo": [
        N("In this problem we write 16.", "1 ten and 6 ones.", ["Full frame: 1 ten.", "6 ones.", "Write 16."], "Frame: “It is 16.”",
          "Build it with cubes.", "Writing 61. Response: “Ten first.”", tell="“Write the ten first.”", tools=[TF2(16)]),
        N("In this problem we count the ones in 14.", "10 red is the ten; 4 white are the ones.", ["See 10 red.", "Count white: 4.", "Write 4."],
          "Frame: “14 is made of 1 full ten and 4 ones.”", "Use a bead string.", "Writing 14. Response: “Only the ones.”",
          tell="“Count only the white beads.”", tools=[RK(14)]),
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
        N("In this problem there is no picture.", "16 is 1 ten and 6 ones, so 10 + 6 = 16.", ["Say 16: 1 ten and 6 ones.", "Write 6."],
          "Frame: “10 and 6 make 16.”", "Build 16 on two frames.", "Writing 16. Response: “How many ones in 16?”",
          tell="“Think: 16 is 10 and how many?”", reveals="10 + ___ without a picture. Skip if overloaded.", tools=[TF2(16)]),
        N("In this problem one picture is not 16.", "A: 10 and 6. B: 1 ten and 6 ones. C: 14.", ["Check A: 16.", "Check B: 16.", "C is 14: circle C."],
          "Frame: “C is not 16.”", "Build each one.", "Circling A (part-whole looks different). Response: “Add the parts.”",
          tell="“Check every picture.”", reveals="Same number, different models. Skip if overloaded.", tools=[PW(16), {"k": "bundles", "tens": 1, "ones": 6}]),
    ],
    "exit": [
        N("In this problem we write 14.", "1 ten and 4 ones.", ["Full frame: 1.", "4 ones."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 41. Note it.", reveals="Writes the ten first."),
        N("In this problem we find the missing number.", "10 + 5 = 15.", ["15 is 10 and 5."], "Read the question aloud.",
          "Read aloud.", "Writing 15. Note it.", reveals="Teen = 10 + ones."),
    ],
})
