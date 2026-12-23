"""Kindergarten · Add ones using number bonds.
Sources: WRM Y1 Spring Block 2 (Addition and subtraction within 20) Step 2 teaching slides, worksheet, answers, true or
false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a full ten frame plus a
second frame (red = the first number, yellow = the ones we add), tens rods and cubes, part-whole models, sums in column
form (CCSS test format). No total crosses the next ten (WRM). Year build yb61 (25 Nov)."""
from lessons import yes_no
from defs._yb31 import (gd, N, attach, finish_warm, guide, vis, big, fr, choices, wq, Wm, nc, W, done, NL, mc, tf_line, pad)
from defs._k_w09 import tfn, trk
from defs._cc_b1 import col
from defs._yb61_b import dots, pw, hrods
from defs._yb18 import wshapes

TF2 = lambda n, add: {"k": "tenframe", "count": 10, "count2": n - 10 + add, "frames": 2}
PW = lambda w, a, b: {"k": "partwhole", "whole": w, "parts": [a, b]}


def frames(n, add=0, cell=52):
    return nc(tfn(n, add=add, cell=cell))


WARM4 = [
    Wm(wq("Count the dots.", dots(9, r=22)), "9", "Count the dots.", "Counting", "fluency"),
    Wm(wq("Count on from 12.", pad(trk([12, 13, None, None], cell=74, h=74), 20)), "14, 15", "Count on: 12, 13, ___, ___", "Count on", "last week"),
    Wm(wq("Complete the part-whole model.", pw(7, [5, None], r=42)), "2", "The whole is 7. One part is 5. What is the other part?", "Number bonds", "last month"),
    Wm(wq("Circle the triangle.", wshapes("square", "tri", "circle")), "the triangle (in the middle)", "Circle the triangle.", "Shape", "last term"),
]

L = dict(
    id="K_Add_ones_using_number_bonds", warm_h=30, check_h=46,
    tools=["tenframe", "partwhole", "counters", "numberline"],
    grade="Kindergarten",
    title="Add ones using number bonds",
    ican="I can use a number bond I know to add ones to a teen number.",
    ccss="K.OA.A.1, 1.OA.C.6",
    wrm="WRM Year 1 · Spring Block 2 · Step 2",
    prereq=[
        dict(q=big("4 + 5 = {B}"), a="9", slide="4 + 5 = ___"),
        dict(q=big("5 + {B} = 9"), a="4", slide="5 + ___ = 9"),
        dict(q=wq("How many?", frames(15, cell=40), "{B}"), a="15", slide="1 full ten frame and 5 more. How many?"),
    ],
    intro=dict(
        vocab=[("number bond", "2 parts that make a whole"), ("ten", "a full ten frame"), ("ones", "the counters that are not in the full ten")],
        svg=frames(14, add=5, cell=50),
        rule="Find the bond you know: 4 + 5 = 9. The ten stays. So 14 + 5 = 19.",
        stem="___ and ___ make ___, so ___ and ___ make ___.",
    ),
    ido=[
        dict(prompt="6 + 2 = 8. Use it to add.", svg=frames(16, add=2), work=big("16 + 2 = {B}"), a="18"),
        dict(prompt="4 + 5 = 9. Add the cubes.", svg=nc(hrods(1, 4, add=5)), work=big("14 + 5 = {B}"), a="19"),
    ],
    wedo=[
        dict(prompt="Complete the part-whole model.", svg=pw(None, [13, 4]), work=big("13 + 4 = {B}"), a="17"),
        dict(prompt="Add. Use the bond you know.", svg=frames(15, add=3), work=big("15 + 3 = {B}"), a="18"),
        dict(prompt="I know 2 + 7 = 9. Complete.", work=big("12 + 7 = {B}") + big("17 + 2 = {B}"), a="19. 19."),
        dict(wide=True, prompt="Circle all the additions that make 16.", work=choices(["14 + 2", "15 + 2", "10 + 6", "13 + 3"]),
             a="14 + 2, 10 + 6 and 13 + 3"),
    ],
    youdo=[
        dict(stars=1, prompt="Add. Use the bond you know.", svg=frames(13, add=5), work=big("13 + 5 = {B}"), a="18"),
        dict(stars=1, prompt="Add the cubes.", svg=nc(hrods(1, 2, add=4)), work=big("12 + 4 = {B}"), a="16"),
        dict(stars=1, prompt="Add. 4 + 3 = 7 helps.", svg=col(14, "+", 3, fs=60), a="17"),
        dict(stars=2, prompt="Complete the part-whole model.", svg=pw(None, [11, 6]), work=big("11 + 6 = {B}"), a="17"),
        dict(stars=2, prompt="What is 13 + 6? Circle the answer.", work=mc(["9", "19", "20"]), a="b) 19"),
        dict(stars=2, prompt="Is it true? Circle True or False.", work=tf_line("12 + 4 = 15"), a="False. 2 + 4 = 6, so 12 + 4 = 16."),
        dict(stars=3, prompt="Find the missing number.", work=big("{B} + 5 = 19"), a="14"),
        dict(stars=3, prompt="Complete.", work=big("15 + 4 is the same as 10 + {B}"), a="9"),
    ],
    exit=[
        dict(wide=True, prompt="I know 6 + 3 = 9. Complete.", svg=frames(16, add=3, cell=44), work=big("16 + 3 = {B}"), a="19"),
        dict(wide=True, prompt="Find the missing number.", work=big("3 + {B} = 18"), a="15"),
    ],
)
L["student_intro"] = "In this lesson we will use a number bond we know to add ones to a teen number. The ten stays the same."
finish_warm(L, WARM4, "Touch each dot as you count; count on with fingers from 12; 7 counters split into 5 and some; find the shape with 3 sides.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 2 · Step 2 · Add ones using number bonds"
L["guide_url"] = "https://drive.google.com/file/d/1xHqFjtKvjd0pOokDt9hbhn4UaJQYbJZ1/view"
L["guide"] = guide(
    one="A bond we know within 10 gives the answer with a ten added: “4 and 5 make 9, so 14 and 5 make 19.”",
    dnm="The ten stays whole. Only the ones are added. Same ones, so the answer is 10 more. No total crosses the next ten.",
    model="A full ten frame (kept whole) beside a second frame for the ones; then a tens rod and cubes; then the part-whole model.",
    avoid="Crossing the ten (later step). Counting all from 1. Dropping the ten (16 + 2 = 8).",
    strands=["counting (fluency)", "count on (last week)", "number bonds (last month)", "shape (last term)"],
    checks=["4 + 5 = 9.", "5 + 4 = 9.", "15 is 1 ten and 5 ones."],
    gate="if bonds within 10 are not fluent, stay here. Run the instructional assistant pre-teach: part-whole with cubes, all the bonds to 6, then to 10.",
    vocab=[("number bond", "2 parts that make a whole"), ("ten", "a full ten frame"), ("ones", "the counters that are not in the full ten")],
    words=["“What bond do you already know?”", "“Where is the full ten? Is it whole?”", "“Only the ones change. How many ones?”",
           "“So the answer is 10 more.”"],
    routine="See it → touch the full ten → say the bond for the ones → add the ten → write it.",
    route=["Recall the bond: 6 + 2 = 8.", "Add a full ten: 16 + 2 = 18. What is the same? What is different?",
           "Cubes: 4 + 5 = 9, so 14 + 5 = 19. Say the “so” stem.", "Part-whole model: 13 and 4 make 17.",
           "One bond gives 2 facts: 12 + 7 and 17 + 2.", "Missing part: 3 + ___ = 18."],
    ido_watch=["<b>Drops the ten (16 + 2 = 8):</b> “Where did the full ten go? Keep it.”",
               "<b>Counts all from 1:</b> “What do you already know? Use 6 + 2.”"],
    talk="Partner A says the bond: “4 and 5 make 9.” Partner B says the “so” fact: “So 14 and 5 make 19.” Swap.",
    wedo_watch=["<b>Gets only 1 fact from 2 + 7:</b> “Where else can the ten go?”",
                "<b>Circles 15 + 2:</b> “5 and 2 make 7, so 15 + 2 = 17, not 16.”"],
    stuck="Cover the full ten with your hand. “Just the ones: 4 and 5?” Then uncover the ten: “So 14 and 5.”",
    indep="Check every child's first ★ problem within 2 minutes. Ten frames and cubes on the tables. Read each problem aloud.",
    skip="Protect: bond within 10, then add the ten, and the “so” stem. Leave the ★★★ problems (missing number, “the same as”) for later.",
    exits=["16 + 3 = 19: uses the bond and keeps the ten.", "3 + 15 = 18: keeps the ten in the missing part (Dana's error)."],
    show="Show 4 + 5 = 9 and 14 + 5 = 19 together. “What is the same? What is different?” (Same ones. The answer is 10 more.)",
    stems="“___ and ___ make ___, so ___ and ___ make ___.” “There is 1 ten and ___ ones.” “The ten stays the same. I add the ones.”",
    support="2 ten frames, red and yellow counters, tens rods and cubes, a part-whole mat.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: number bond, ten, ones.",
                      point="14 is 1 ten and 4 ones. We add 5 ones to the 4 ones: 9. The ten does not change, so 14 + 5 = 19, 10 more than 9.",
                      ell="Pre-teach 3 words with the ten frames: point to the full frame “ten”, the loose counters “ones”, 2 hands joining “number bond”.",
                      student="“4 and 5 make 9, so 14 and 5 make 19.” Choral, partner, alone.",
                      tier2="Two ten frames on the desk. Fill the first frame and say “ten”. Put the ones in the second frame. Add only there.",
                      watch="Saying 9 for 14 + 5. Response: “Where is the full ten? Add it back.”")

attach(L, {
    "prereq": [
        N("In this problem we add 2 small numbers.", "4 and 5 is a bond to 9: we will use it today.",
          ["Show 4 fingers and 5 fingers.", "Count all: 9.", "Write 9."], "Frame: “4 and 5 make 9.”", "Use 4 red and 5 yellow counters.",
          "Writing 8. Response: “Count them again with me.”", tools=[{"k": "tenframe", "count": 9, "frames": 1}]),
        N("In this problem we find a missing part.", "5 and 4 make 9, so the missing part is 4.",
          ["Show 9 counters.", "Cover 5.", "4 are left. Write 4."], "Frame: “5 and ___ make 9.”", "Part-whole mat with 9 counters.",
          "Writing 9 or 14. Response: “The whole is 9. What part is missing?”", tools=[PW(9, 5, "?")]),
        N("In this problem we count a teen number.", "A full ten frame is 10, and 5 more is 15: 1 ten and 5 ones.",
          ["Touch the full frame: 10.", "Count on: 11, 12, 13, 14, 15.", "Write 15."], "Frame: “1 ten and 5 ones is 15.”",
          "Two ten frames with counters.", "Counting from 1. Response: “The full frame is 10. Start at 10.”",
          stuck="Gate: if bonds within 10 are not fluent, run the instructional assistant pre-teach first.", tools=[TF2(15, 0)]),
    ],
    "ido": [
        N("In this problem we add 2 ones to 16.", "6 + 2 = 8. The full ten stays, so 16 + 2 = 18, 10 more than 8.",
          ["Look at the second frame: 6 red, 2 yellow.", "6 + 2 = 8.", "Add the full ten: 18.", "Write 18."],
          "Frame: “6 and 2 make 8, so 16 and 2 make 18.”", "Two ten frames: build 16, add 2 yellow.",
          "Writing 8 for 16 + 2. Response: “Where did the full ten go?”", say="“What is the same? What is different?”", tools=[TF2(16, 2)]),
        N("In this problem we use cubes.", "4 cubes and 5 cubes make 9 cubes. The rod is a ten, so 14 + 5 = 19.",
          ["Count the red cubes: 4.", "Add the yellow: 5. 4 and 5 make 9.", "Add the ten rod: 19.", "Say the “so” stem."],
          "Frame: “4 and 5 make 9, so 14 and 5 make 19.”", "A ten rod and loose cubes.", "Counting the rod as 1. Response: “The rod is 10 cubes.”",
          say="“What bond do you already know?”", tools=[TF2(14, 5)]),
    ],
    "wedo": [
        N("In this problem we fill a part-whole model.", "3 and 4 make 7, so 13 and 4 make 17: the whole is 17.",
          ["Read the parts: 13 and 4.", "3 + 4 = 7.", "Keep the ten: 17.", "Write 17 in the whole."],
          "Frame: “13 and 4 make 17.”", "Part-whole mat: a ten frame and 3, then 4 counters.", "Writing 7. Response: “13 has a ten. Keep it.”",
          tools=[PW(17, 13, 4)]),
        N("In this problem we add 3 ones to 15.", "5 + 3 = 8, so 15 + 3 = 18.", ["Look at the ones: 5 and 3.", "5 + 3 = 8.", "Keep the ten: 18."],
          "Frame: “5 and 3 make 8, so 15 and 3 make 18.”", "Two ten frames.", "Counting all from 1. Response: “Use the bond 5 + 3.”", tools=[TF2(15, 3)]),
        N("In this problem 1 bond gives 2 facts.", "2 + 7 = 9. The ten can go on the 2 or on the 7: 12 + 7 = 19 and 17 + 2 = 19.",
          ["Say the bond: 2 and 7 make 9.", "Put a ten on the 2: 12 + 7 = 19.", "Put a ten on the 7: 17 + 2 = 19."],
          "Frame: “2 and 7 make 9, so 12 and 7 make 19.”", "Ten frames: move the full ten from one part to the other.",
          "Getting only 1 fact. Response: “Where else can the ten go?”", tools=[PW(19, 12, 7)]),
        N("In this problem we circle all the additions that make 16.", "The ones must make 6: 14 + 2, 10 + 6 and 13 + 3 all make 16.",
          ["Read one addition.", "Add the ones: is it 6?", "Circle it if it makes 16."], "Frame: “4 and 2 make 6, so 14 + 2 = 16.”",
          "Ten frames to check each one.", "Circling 15 + 2. Response: “5 and 2 make 7. Is that 16?”", tools=[TF2(14, 2)]),
    ],
    "youdo": [
        N("In this problem we add 5 ones to 13.", "★ 3 + 5 = 8, so 13 + 5 = 18.",
          ["Look at the ones: 3 and 5.", "3 + 5 = 8.", "Keep the ten: 18."], "Frame: “3 and 5 make 8, so 13 and 5 make 18.”",
          "Two ten frames.", "Writing 8. Response: “Where is the full ten?”", tell="“Use the bond. Keep the ten.”", tools=[TF2(13, 5)]),
        N("In this problem we add cubes.", "★ 2 + 4 = 6, so 12 + 4 = 16.", ["Count the red ones: 2.", "Add the yellow: 4.", "2 + 4 = 6.", "Add the rod: 16."],
          "Frame: “2 and 4 make 6, so 12 and 4 make 16.”", "A rod and cubes.", "Counting the rod as 1. Response: “The rod is 10.”",
          tell="“The rod is a ten.”", tools=[TF2(12, 4)]),
        N("In this problem we add in a column.", "★ The ones go under the ones: 4 + 3 = 7, then the ten: 17.",
          ["Add the ones: 4 + 3 = 7.", "Write 7.", "Bring down the 1 ten.", "Write 17."], "Frame: “4 and 3 make 7, so 14 and 3 make 17.”",
          "Ten frames for 14, add 3.", "Writing 7 only. Response: “What about the 1 ten?”", tell="“The 3 lines up under the 4.”",
          tools=[{"k": "column", "op": "+", "a": "14", "b": "3"}]),
        N("In this problem we fill a part-whole model.", "★★ 1 + 6 = 7, so 11 + 6 = 17.", ["Read the parts.", "1 + 6 = 7.", "Keep the ten: 17.", "Write 17 twice."],
          "Frame: “11 and 6 make 17.”", "Part-whole mat with counters.", "Writing 7. Response: “11 has a ten.”", tell="“The whole is the biggest number.”",
          tools=[PW(17, 11, 6)]),
        N("In this problem we choose the answer.", "★★ 3 + 6 = 9, so 13 + 6 = 19.", ["Add the ones: 3 + 6 = 9.", "Keep the ten: 19.", "Circle 19."],
          "Read the 3 choices aloud.", "Two ten frames.", "Circling 9. Response: “Keep the ten.”", tell="“Work it out first. Then circle.”", tools=[TF2(13, 6)]),
        N("In this problem we check an addition.", "★★ 2 + 4 = 6, so 12 + 4 = 16, not 15: False.",
          ["Add the ones: 2 + 4 = 6.", "12 + 4 = 16.", "16 is not 15.", "Circle False."], "Teach True = right, False = not right.",
          "Ten frames for 12 and 4.", "Circling True. Response: “What do 2 and 4 make?”", tell="“Work it out. Then check.”", tools=[TF2(12, 4)]),
        N("In this problem we find a missing part.", "★★★ 4 + 5 = 9, so 14 + 5 = 19: the missing part is 14.",
          ["19 is 1 ten and 9 ones.", "What and 5 make 9? 4.", "Add the ten: 14."], "Frame: “___ and 5 make 19.”",
          "Build 19. Take away 5.", "Writing 4. Response: “Where does the ten go?”", tell="“The missing part has the ten.”",
          tools=[PW(19, "?", 5)], reveals="Keeps the ten in a missing part. Skip if overloaded."),
        N("In this problem we use 10.", "★★★ 15 is 10 and 5. 5 + 4 = 9, so 15 + 4 is the same as 10 + 9.",
          ["15 is 10 and 5.", "5 + 4 = 9.", "So 15 + 4 = 10 + 9.", "Write 9."], "Frame: “15 + 4 is the same as 10 + ___.”",
          "Two ten frames: the full ten, then the ones.", "Writing 19. Response: “10 + what is 19?”", tell="“Both sides make 19.”",
          tools=[TF2(15, 4)], reveals="Sees the ten and the ones. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we use 6 + 3 = 9.", "6 + 3 = 9 and the ten stays, so 16 + 3 = 19.", ["Add the ones.", "Keep the ten.", "Write 19."],
          "Read it aloud once.", "No prompting.", "Writing 9. Note it: reteach keeping the ten.", reveals="Uses the bond and adds the ten.", tools=[TF2(16, 3)]),
        N("In this problem we find a missing part.", "3 and 5 make 8, so 3 + 15 = 18.", ["18 is 1 ten and 8 ones.", "3 and 5 make 8.", "Write 15."],
          "Read it aloud once.", "No prompting.", "Writing 5 (Dana's error). Note it for tomorrow's warm-up.", reveals="Keeps the ten in a missing part.", tools=[PW(18, 3, "?")]),
    ],
})
done(L)

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw1)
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


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)

add_support(L, {
    "prereq": [
        S(["Put 4 red counters and 5 yellow counters on a ten frame.", "Count all: 9."], ["Draw 4 dots and 5 dots.", "Count all the dots: 9."],
          "“4 and 5 make 9. Remember this bond.”", [{"k": "tenframe", "count": 9}, {"k": "counters", "n": 9}]),
        S(["Put 9 counters on a part-whole mat.", "Move 5 to one part.", "Count the other part: 4."], ["Draw a part-whole model: 9 at the top, 5 in a part.", "Draw dots to 9. Count the new dots: 4."],
          "“The whole is 9. 5 is one part. The other part is 4.”", [PW(9, 5, "?")]),
        S(["Fill one ten frame: 10.", "Put 5 in a second frame.", "Count on from 10: 15."], ["Draw a full ten frame and 5 dots.", "Say 10, then count on: 15."],
          "“A full frame is 10. 1 ten and 5 ones is 15.”", [TF2(15, 0), {"k": "bundles", "tens": 1, "ones": 5}]),
    ],
    "ido": [
        S(["Build 16: a full frame and 6 red.", "Add 2 yellow to the 6.", "6 and 2 make 8. With the ten: 18."], ["Draw a full ten frame, 6 dots and 2 dots.", "Ring the 6 and 2: 8. Say “ten and 8: 18”."],
          "“The ten stays. Only the ones change: 6 and 2 make 8, so 16 and 2 make 18.”", [TF2(16, 2), PW(18, 16, 2)]),
        S(["Lay a ten rod and 4 cubes.", "Add 5 cubes to the 4.", "4 and 5 make 9. Ten and 9: 19."], ["Draw a long rod and 4 squares.", "Draw 5 more squares. Count the squares: 9. Add the rod: 19."],
          "“The rod is 10. We add only the cubes.”", [{"k": "bundles", "tens": 1, "ones": 9}, TF2(14, 5)]),
    ],
    "wedo": [
        S(["Make 13 (a full frame and 3) and 4 counters on a part-whole mat.", "Push the parts together.", "3 and 4 make 7. Ten and 7: 17."],
          ["Draw the part-whole model: 13 and 4.", "Draw 10 as a rod, 3 dots, 4 dots. Count: 17."], "“3 and 4 make 7, so 13 and 4 make 17.”", [PW(17, 13, 4), TF2(13, 4)]),
        S(["Build 15 on two ten frames.", "Add 3 yellow.", "5 and 3 make 8. Ten and 8: 18."], ["Draw a full ten frame, 5 dots and 3 dots.", "Count the ones: 8. Add the ten: 18."],
          "“5 and 3 make 8. The ten stays: 18.”", [TF2(15, 3)]),
        S(["Make 2 and 7 with cubes: 9.", "Put a ten rod by the 2: 12 + 7 = 19.", "Move the rod to the 7: 17 + 2 = 19."], ["Draw 2 dots and 7 dots.", "Draw the rod by 2, then by 7. Both make 19."],
          "“The ten can go on either part. The total is still 19.”", [PW(19, 12, 7), PW(19, 17, 2)]),
        S(["Build each addition on two ten frames.", "Count the ones in the second frame.", "6 ones and a ten: 16. Keep it."], ["Draw the ones of each addition as dots.", "Ring the ones that make 6."],
          "“16 is a ten and 6. The ones must make 6.”", [TF2(14, 2), TF2(13, 3), TF2(15, 2)]),
    ],
    "youdo": [
        S(["Build 13 on two ten frames.", "Add 5 yellow.", "3 and 5 make 8. Ten and 8: 18."], ["Draw a full ten frame, 3 dots and 5 dots.", "Count the ones: 8. Add the ten: 18."],
          "“3 and 5 make 8, so 13 and 5 make 18.”", [TF2(13, 5)]),
        S(["Lay a ten rod and 2 cubes.", "Add 4 cubes.", "2 and 4 make 6. Rod and 6: 16."], ["Draw a rod, 2 squares and 4 squares.", "Count the squares: 6. Add the rod: 16."],
          "“The rod stays 10. 2 and 4 make 6.”", [{"k": "bundles", "tens": 1, "ones": 6}, TF2(12, 4)]),
        S(["Build 14 on two frames: a ten and 4.", "Add 3 ones.", "4 and 3 make 7. Ten and 7: 17."], ["Draw the column: 14 over 3.", "Ring the ones 4 and 3: 7. Bring down the ten: 17."],
          "“Ones under ones. Add the ones, then the ten.”", [{"k": "column", "op": "+", "a": "14", "b": "3"}, TF2(14, 3)]),
        S(["Put 11 and 6 counters on a part-whole mat.", "Push them together.", "1 and 6 make 7. Ten and 7: 17."], ["Draw the model: 11 and 6.", "Draw a rod, 1 dot, 6 dots. Count: 17."],
          "“The whole is the parts together: 17.”", [PW(17, 11, 6)]),
        S(["Build 13 on two frames.", "Add 6 yellow.", "3 and 6 make 9. Ten and 9: 19."], ["Draw a full frame, 3 dots and 6 dots.", "Count the ones: 9. Add the ten: 19."],
          "“9 forgets the ten. 19 keeps it.”", [TF2(13, 6)]),
        S(["Build 12 on two frames.", "Add 4. Count: 16.", "16 is not 15: False."], ["Draw a ten, 2 dots and 4 dots.", "Count the ones: 6. So 16."], "“2 and 4 make 6, so 12 and 4 make 16, not 15.”", [TF2(12, 4)]),
        S(["Build 19: a full frame and 9.", "Take 5 ones away.", "A ten and 4 are left: 14."], ["Draw the model: 19 at the top, 5 in a part.", "Draw 9 ones, cross out 5: 4. Add the ten: 14."],
          "“The missing part keeps the ten: 14.”", [PW(19, "?", 5), TF2(19, 0)]),
        S(["Build 15 on two frames. Add 4.", "Point to the full frame: 10.", "Count the ones: 9. So 10 + 9."], ["Draw a full frame and 9 dots.", "Label the frame 10 and the dots 9."],
          "“15 + 4 and 10 + 9 both make 19: a ten and 9 ones.”", [TF2(15, 4)]),
    ],
    "exit": [
        S(["Build 16 on two frames.", "Add 3 yellow.", "6 and 3 make 9. Ten and 9: 19."], ["Draw a full frame, 6 dots and 3 dots.", "Count the ones: 9. Add the ten: 19."],
          "“6 and 3 make 9, so 16 and 3 make 19.”", [TF2(16, 3)]),
        S(["Build 18: a full frame and 8.", "Take 3 ones away.", "A ten and 5 are left: 15."], ["Draw the model: 18 at the top, 3 in a part.", "Draw 8 ones, cross out 3: 5. Add the ten: 15."],
          "“3 and 5 make 8, so 3 and 15 make 18.”", [PW(18, 3, "?")]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we count the dots.", ["Touch each dot.", "Say one number for each dot.", "Write 9."], "The last number we say is how many: 9.",
       "Frame: “There are 9 dots.”", "Put a counter on each dot as you count.", "Counting a dot twice. Response: “Touch each dot once.”",
       [{"k": "dotcards", "n": 9, "layout": "scatter"}],
       S(["Put 9 counters in a line.", "Move each one as you count."], ["Draw 9 dots on a ten frame.", "Count: 9. 1 box is empty."], "“The last number tells how many.”", [{"k": "tenframe", "count": 9}])),
    WG("In this box we count on from 12.", ["Say 12.", "Say 13.", "Write 14 and 15."], "Count on: start at 12 and keep going, 1 more each time.",
       "Frame: “12, 13, 14, 15.”", "Point to each box on a number track.", "Starting again at 1. Response: “Start at 12. Keep going.”",
       [{"k": "numbertrack", "from": 10, "to": 16, "hide": [14, 15], "marker": 12}],
       S(["Build 12 with a ten frame and 2.", "Add 1 counter at a time: 13, 14, 15."], ["Draw a number track 12 to 15.", "Jump 1 box each time."], "“Each box is 1 more.”", [TF2(12, 3)])),
    WG("In this box we find a missing part.", ["The whole is 7.", "One part is 5.", "Count on from 5 to 7: 2."], "The 2 parts make the whole: 5 and 2 make 7.",
       "Frame: “5 and ___ make 7.”", "Put 7 counters on a part-whole mat.", "Writing 12. Response: “7 is the whole. The part is smaller.”",
       [PW(7, 5, "?")], S(["Put 7 counters in the whole.", "Move 5 to one part. Move the rest: 2."], ["Draw 7 dots. Ring 5.", "Count the others: 2."],
                          "“5 and 2 make 7.”", [PW(7, 5, "?"), {"k": "tenframe", "count": 7}])),
    WG("In this box we find the triangle.", ["Look at the 3 shapes.", "Count the sides.", "Circle the shape with 3 sides."],
       "A triangle has 3 straight sides and 3 corners.", "Frame: “This is a triangle. It has 3 sides.”", "Trace each shape with a finger.",
       "Circling the square. Response: “Count the sides: 3 or 4?”", [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "hideNames": True}],
       S(["Hold a triangle, square and circle block.", "Run a finger along the sides. Count."], ["Draw a triangle.", "Number its 3 sides."],
         "“3 sides, 3 corners: a triangle.”", [{"k": "shapes2d", "shape": "triangle", "show": ["sides", "vertices"]}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Adding to a teen number (16 + 2) is Grade 1 (1.OA.C.6); Kindergarten adds within 10."

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "dotcards", "n": 9, "layout": "scatter"}, {"k": "flashdots", "n": 9, "style": "tenframe", "seconds": 2}, {"k": "tenframe", "count": 9}],
        [{"k": "numbertrack", "from": 10, "to": 16, "hide": [14, 15], "marker": 12}, {"k": "numberline", "from": 10, "to": 16, "labels": "all", "marks": [{"at": 14, "show": "?", "answer": 14}, {"at": 15, "show": "?", "answer": 15}]}, {"k": "numcards", "from": 10, "to": 16, "hide": [14, 15]}],
        [{"k": "partwhole", "whole": 7, "parts": [5, "?"]}, {"k": "partmat", "whole": 7, "parts": [5, 2], "start": "whole", "hide": "part"}, {"k": "tenframe", "count": 7}],
        [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 4, "count2": 5}, {"k": "partwhole", "whole": "?", "parts": [4, 5], "answer": 9}, {"k": "cube", "towers": [4, 5]}],
        [{"k": "partwhole", "whole": 9, "parts": [5, "?"]}, {"k": "tenframe", "count": 5}, {"k": "equationbalance", "left": "5 + ?", "right": "9", "show": "cubes", "answer": 4}],
        [{"k": "tenframe", "count": 10, "count2": 5, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 15}, {"k": "cube", "towers": [10, 5]}],
    ],
    "ido": [
        [{"k": "tenframe", "count": 16, "count2": 2, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [16, 2], "answer": 18}, {"k": "base10", "a": 16, "b": 2, "op": "+", "cols": ["T", "O"]}],
        [{"k": "tenframe", "count": 14, "count2": 5, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [14, 5], "answer": 19}, {"k": "base10", "a": 14, "b": 5, "op": "+", "cols": ["T", "O"]}],
    ],
    "wedo": [
        [{"k": "tenframe", "count": 13, "count2": 4, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [13, 4], "answer": 17}, {"k": "base10", "a": 13, "b": 4, "op": "+", "cols": ["T", "O"]}],
        [{"k": "tenframe", "count": 15, "count2": 3, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [15, 3], "answer": 18}, {"k": "base10", "a": 15, "b": 3, "op": "+", "cols": ["T", "O"]}],
        [{"k": "tenframe", "count": 12, "count2": 7, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [12, 7], "answer": 19}, {"k": "base10", "a": 12, "b": 7, "op": "+", "cols": ["T", "O"]}],
        [{"k": "tenframe", "count": 14, "count2": 2, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [14, 2], "answer": 16}, {"k": "base10", "a": 14, "b": 2, "op": "+", "cols": ["T", "O"]}],
    ],
    "youdo": [
        [{"k": "tenframe", "count": 13, "count2": 5, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [13, 5], "answer": 18}, {"k": "base10", "a": 13, "b": 5, "op": "+", "cols": ["T", "O"]}],
        [{"k": "tenframe", "count": 12, "count2": 4, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [12, 4], "answer": 16}, {"k": "base10", "a": 12, "b": 4, "op": "+", "cols": ["T", "O"]}],
        [{"k": "base10", "a": "14", "b": "3", "op": "+", "cols": ["T", "O"]}, {"k": "partwhole", "whole": "143", "parts": ["14", "3"]}],
        [{"k": "tenframe", "count": 11, "count2": 6, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [11, 6], "answer": 17}, {"k": "base10", "a": 11, "b": 6, "op": "+", "cols": ["T", "O"]}],
        [{"k": "tenframe", "count": 13, "count2": 6, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [13, 6], "answer": 19}, {"k": "base10", "a": 13, "b": 6, "op": "+", "cols": ["T", "O"]}],
        [{"k": "tenframe", "count": 12, "count2": 4, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [12, 4], "answer": 16}, {"k": "base10", "a": 12, "b": 4, "op": "+", "cols": ["T", "O"]}],
        [{"k": "partwhole", "whole": 19, "parts": ["?", 5]}, {"k": "partmat", "whole": 19, "parts": [14, 5], "start": "whole", "hide": "part"}, {"k": "tenframe", "count": 19, "frames": 2}],
        [{"k": "tenframe", "count": 15, "count2": 4, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [15, 4], "answer": 19}, {"k": "base10", "a": 15, "b": 4, "op": "+", "cols": ["T", "O"]}],
    ],
    "exit": [
        [{"k": "tenframe", "count": 16, "count2": 3, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [16, 3], "answer": 19}, {"k": "base10", "a": 16, "b": 3, "op": "+", "cols": ["T", "O"]}],
        [{"k": "partwhole", "whole": 18, "parts": [3, "?"]}, {"k": "tenframe", "count": 3}, {"k": "equationbalance", "left": "3 + ?", "right": "18", "show": "cubes", "answer": 15}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 9, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 9}),
        ({"k": "tenframe", "count": 12, "frames": 2}, {"k": "numbertrack", "from": 12, "to": 15}),
        ({"k": "countmat", "n": 7, "kind": "counter", "layout": "scatter"}, {"k": "dotcards", "n": 7, "layout": "line"}),
        ({"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 4}, {"k": "dotcards", "n": 4, "layout": "line", "parts": [4, 5]}),
        ({"k": "partmat", "whole": 9, "parts": [5, 4], "start": "whole"}, {"k": "partwhole", "whole": 9, "parts": [5, "?"]}),
        ({"k": "tenframe", "count": 10}, {"k": "tenframe", "count": 5}),
    ],
    "ido": [
        ({"k": "partwhole", "whole": "?", "parts": [16, 2], "answer": 18}, {"k": "tenframe", "count": 6}),
        ({"k": "base10", "a": 14, "b": 5, "op": "+", "cols": ["T", "O"]}, {"k": "tenframe", "count": 14, "count2": 5, "frames": 2}),
    ],
    "wedo": [
        ({"k": "partmat", "whole": 17, "parts": [13, 4], "start": "whole"}, {"k": "partwhole", "whole": 17, "parts": [13, 4]}),
        ({"k": "tenframe", "count": 15, "frames": 2}, {"k": "tenframe", "count": 5}),
        ({"k": "base10", "a": 12, "b": 7, "op": "+", "cols": ["T", "O"]}, {"k": "tenframe", "count": 12, "count2": 7, "frames": 2}),
        ({"k": "tenframe", "count": 6}, {"k": "dotcards", "n": 6, "layout": "line"}),
    ],
    "youdo": [
        ({"k": "tenframe", "count": 13, "frames": 2}, {"k": "tenframe", "count": 3}),
        ({"k": "base10", "a": 12, "b": 4, "op": "+", "cols": ["T", "O"]}, {"k": "tenframe", "count": 12, "count2": 4, "frames": 2}),
        ({"k": "base10", "a": "14", "b": "3", "op": "+", "cols": ["T", "O"]}, {"k": "partwhole", "whole": "143", "parts": ["14", "3"]}),
        ({"k": "partmat", "whole": 17, "parts": [11, 6], "start": "whole"}, {"k": "base10", "a": 11, "b": 6, "op": "+", "cols": ["T", "O"]}),
        ({"k": "partwhole", "whole": "?", "parts": [13, 6], "answer": 19}, {"k": "dotcards", "n": 3, "layout": "line", "parts": [3, 6]}),
        ({"k": "partwhole", "whole": "?", "parts": [12, 4], "answer": 16}, {"k": "base10", "a": 12, "b": 4, "op": "+", "cols": ["T", "O"]}),
        ({"k": "partmat", "whole": 19, "parts": [14, 5], "start": "whole", "hide": "part"}, {"k": "partwhole", "whole": 19, "parts": ["?", 5]}),
        ({"k": "partwhole", "whole": "?", "parts": [15, 4], "answer": 19}, {"k": "dotcards", "n": 9, "layout": "line"}),
    ],
    "exit": [
        ({"k": "partwhole", "whole": "?", "parts": [16, 3], "answer": 19}, {"k": "dotcards", "n": 6, "layout": "line", "parts": [6, 3]}),
        ({"k": "tenframe", "count": 3}, {"k": "partwhole", "whole": 18, "parts": [3, "?"]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'dotcards', 'n': 9, 'layout': 'scatter'}),
        dict(mode='hold_up', card='number', prompt='Count out loud.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says it (or points while the adult says it): 14, 15', tool={'k': 'numbertrack', 'from': 10, 'to': 16, 'hide': [14, 15], 'marker': 12}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'partwhole', 'whole': 7, 'parts': [5, '?']}),
        dict(mode='point', prompt='Point to the triangle.', at='middle', correct_when='Points to the triangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle'], 'hideNames': True}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 4, 'count2': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'partwhole', 'whole': 9, 'parts': [5, '?']}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[14, 15, 16], answer=15, correct_when='Shows the 15 card: 15', tool={'k': 'tenframe', 'count': 10, 'count2': 5, 'frames': 2}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[17, 18, 19], answer=18, correct_when='Shows the 18 card: 18', tool={'k': 'tenframe', 'count': 16, 'count2': 2, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[18, 19, 20], answer=19, correct_when='Shows the 19 card: 19', tool={'k': 'tenframe', 'count': 14, 'count2': 5, 'frames': 2}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[16, 17, 18], answer=17, correct_when='Shows the 17 card: 17', tool={'k': 'tenframe', 'count': 13, 'count2': 4, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[17, 18, 19], answer=18, correct_when='Shows the 18 card: 18', tool={'k': 'tenframe', 'count': 15, 'count2': 3, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[18, 19, 20], answer=19, correct_when='Shows the 19 card: 19. 19.', tool={'k': 'tenframe', 'count': 12, 'count2': 7, 'frames': 2}),
        dict(mode='point', prompt='Point to all the additions that make 16.', correct_when='Points to 14 + 2, 10 + 6 and 13 + 3', tool={'k': 'tenframe', 'count': 14, 'count2': 2, 'frames': 2}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[17, 18, 19], answer=18, correct_when='Shows the 18 card: 18', tool={'k': 'tenframe', 'count': 13, 'count2': 5, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[15, 16, 17], answer=16, correct_when='Shows the 16 card: 16', tool={'k': 'tenframe', 'count': 12, 'count2': 4, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[16, 17, 18], answer=17, correct_when='Shows the 17 card: 17', tool={'k': 'base10', 'a': '14', 'b': '3', 'op': '+', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[16, 17, 18], answer=17, correct_when='Shows the 17 card: 17', tool={'k': 'tenframe', 'count': 11, 'count2': 6, 'frames': 2}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[18, 19, 20], answer=19, correct_when='Points to or taps 19: b) 19', tool={'k': 'tenframe', 'count': 13, 'count2': 6, 'frames': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 2 + 4 = 6, so 12 + 4 = 16.', tool={'k': 'tenframe', 'count': 12, 'count2': 4, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[13, 14, 15], answer=14, correct_when='Shows the 14 card: 14', tool={'k': 'partwhole', 'whole': 19, 'parts': ['?', 5]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 15, 'count2': 4, 'frames': 2}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[18, 19, 20], answer=19, correct_when='Shows the 19 card: 19', tool={'k': 'tenframe', 'count': 16, 'count2': 3, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[14, 15, 16], answer=15, correct_when='Shows the 15 card: 15', tool={'k': 'partwhole', 'whole': 18, 'parts': [3, '?']}),
    ],
})
