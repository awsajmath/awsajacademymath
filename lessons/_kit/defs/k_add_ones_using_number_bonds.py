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

TF2 = lambda n, add: {"k": "tenframe", "count": 10, "count2": n - 10 + add, "frames": 2}
PW = lambda w, a, b: {"k": "partwhole", "whole": w, "parts": [a, b]}


def frames(n, add=0, cell=52):
    return nc(tfn(n, add=add, cell=cell))


WARM4 = [
    Wm(wq("Count the dots.", dots(9, r=22)), "9", "Count the dots.", "Counting", "fluency"),
    Wm(wq("Count on from 12.", pad(trk([12, 13, None, None], cell=74, h=74), 20)), "14, 15", "Count on: 12, 13, ___, ___", "Count on", "last week"),
    Wm(wq("Complete the part-whole model.", pw(7, [5, None], r=42)), "2", "The whole is 7. One part is 5. What is the other part?", "Number bonds", "last month"),
    Wm(big("10 + 6 = {B}"), "16", "10 + 6 = ___", "Teen numbers", "last term"),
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
        dict(stars=2, prompt="What is 15 + 4? Circle the answer.", work=mc(["9", "19", "20"]), a="b) 19"),
        dict(stars=2, prompt="Is it true? Circle True or False.", work=tf_line("12 + 4 = 15"), a="False. 2 + 4 = 6, so 12 + 4 = 16."),
        dict(stars=3, prompt="Find the missing number.", work=big("{B} + 5 = 19"), a="14"),
        dict(stars=3, prompt="Complete.", work=big("15 + 4 is the same as 10 + {B}"), a="9"),
    ],
    exit=[
        dict(wide=True, prompt="I know 5 + 4 = 9. Complete.", svg=frames(15, add=4, cell=44), work=big("15 + 4 = {B}"), a="19"),
        dict(wide=True, prompt="Find the missing number.", work=big("3 + {B} = 18"), a="15"),
    ],
)
L["student_intro"] = "In this lesson we will use a number bond we know to add ones to a teen number. The ten stays the same."
finish_warm(L, WARM4, "Touch each dot as you count; count on with fingers from 12; 7 counters split into 5 and some; a full ten frame and 6 more.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 2 · Step 2 · Add ones using number bonds"
L["guide_url"] = "https://drive.google.com/file/d/1xHqFjtKvjd0pOokDt9hbhn4UaJQYbJZ1/view"
L["guide"] = guide(
    one="A bond we know within 10 gives the answer with a ten added: “4 and 5 make 9, so 14 and 5 make 19.”",
    dnm="The ten stays whole. Only the ones are added. Same ones, so the answer is 10 more. No total crosses the next ten.",
    model="A full ten frame (kept whole) beside a second frame for the ones; then a tens rod and cubes; then the part-whole model.",
    avoid="Crossing the ten (later step). Counting all from 1. Dropping the ten (16 + 2 = 8).",
    strands=["counting (fluency)", "count on (last week)", "number bonds (last month)", "teen numbers (last term)"],
    checks=["4 + 5 = 9.", "5 + 4 = 9.", "15 is 1 ten and 5 ones."],
    gate="if bonds within 10 are not fluent, stay here. Run the TA pre-teach: part-whole with cubes, all the bonds to 6, then to 10.",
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
    exits=["15 + 4 = 19: uses the bond and keeps the ten.", "3 + 15 = 18: keeps the ten in the missing part (Tiny's error)."],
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
          stuck="Gate: if bonds within 10 are not fluent, run the TA pre-teach first.", tools=[TF2(15, 0)]),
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
          "1. Look at the ones: 3 and 5. 2. 3 + 5 = 8. 3. Keep the ten: 18.", "Frame: “3 and 5 make 8, so 13 and 5 make 18.”",
          "Two ten frames.", "Writing 8. Response: “Where is the full ten?”", tell="“Use the bond. Keep the ten.”", tools=[TF2(13, 5)]),
        N("In this problem we add cubes.", "★ 2 + 4 = 6, so 12 + 4 = 16.", "1. Count the red ones: 2. 2. Add the yellow: 4. 3. 2 + 4 = 6. 4. Add the rod: 16.",
          "Frame: “2 and 4 make 6, so 12 and 4 make 16.”", "A rod and cubes.", "Counting the rod as 1. Response: “The rod is 10.”",
          tell="“The rod is a ten.”", tools=[TF2(12, 4)]),
        N("In this problem we add in a column.", "★ The ones go under the ones: 4 + 3 = 7, then the ten: 17.",
          "1. Add the ones: 4 + 3 = 7. 2. Write 7. 3. Bring down the 1 ten. 4. Write 17.", "Frame: “4 and 3 make 7, so 14 and 3 make 17.”",
          "Ten frames for 14, add 3.", "Writing 7 only. Response: “What about the 1 ten?”", tell="“The 3 lines up under the 4.”",
          tools=[{"k": "column", "op": "+", "a": "14", "b": "3"}]),
        N("In this problem we fill a part-whole model.", "★★ 1 + 6 = 7, so 11 + 6 = 17.", "1. Read the parts. 2. 1 + 6 = 7. 3. Keep the ten: 17. 4. Write 17 twice.",
          "Frame: “11 and 6 make 17.”", "Part-whole mat with counters.", "Writing 7. Response: “11 has a ten.”", tell="“The whole is the biggest number.”",
          tools=[PW(17, 11, 6)]),
        N("In this problem we choose the answer.", "★★ 5 + 4 = 9, so 15 + 4 = 19.", "1. Add the ones: 5 + 4 = 9. 2. Keep the ten: 19. 3. Circle 19.",
          "Read the 3 choices aloud.", "Two ten frames.", "Circling 9. Response: “Keep the ten.”", tell="“Work it out first. Then circle.”", tools=[TF2(15, 4)]),
        N("In this problem we check an addition.", "★★ 2 + 4 = 6, so 12 + 4 = 16, not 15: False.",
          "1. Add the ones: 2 + 4 = 6. 2. 12 + 4 = 16. 3. 16 is not 15. 4. Circle False.", "Teach True = right, False = not right.",
          "Ten frames for 12 and 4.", "Circling True. Response: “What do 2 and 4 make?”", tell="“Work it out. Then check.”", tools=[TF2(12, 4)]),
        N("In this problem we find a missing part.", "★★★ 4 + 5 = 9, so 14 + 5 = 19: the missing part is 14.",
          "1. 19 is 1 ten and 9 ones. 2. What and 5 make 9? 4. 3. Add the ten: 14.", "Frame: “___ and 5 make 19.”",
          "Build 19. Take away 5.", "Writing 4. Response: “Where does the ten go?”", tell="“The missing part has the ten.”",
          tools=[PW(19, "?", 5)], reveals="Keeps the ten in a missing part. Skip if overloaded."),
        N("In this problem we use 10.", "★★★ 15 is 10 and 5. 5 + 4 = 9, so 15 + 4 is the same as 10 + 9.",
          "1. 15 is 10 and 5. 2. 5 + 4 = 9. 3. So 15 + 4 = 10 + 9. 4. Write 9.", "Frame: “15 + 4 is the same as 10 + ___.”",
          "Two ten frames: the full ten, then the ones.", "Writing 19. Response: “10 + what is 19?”", tell="“Both sides make 19.”",
          tools=[TF2(15, 4)], reveals="Sees the ten and the ones. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we use 5 + 4 = 9.", "Keep the ten: 19.", ["Add the ones.", "Keep the ten.", "Write 19."],
          "Read it aloud once.", "No prompting.", "Writing 9. Note it: reteach keeping the ten.", reveals="Uses the bond and adds the ten."),
        N("In this problem we find a missing part.", "3 and 5 make 8, so 3 + 15 = 18.", ["18 is 1 ten and 8 ones.", "3 and 5 make 8.", "Write 15."],
          "Read it aloud once.", "No prompting.", "Writing 5 (Tiny's error). Note it for tomorrow's warm-up.", reveals="Keeps the ten in a missing part."),
    ],
})
done(L)
