"""Grade 1 · Add and subtract 1s (G1 W03, support block).
Sources: WRM Y2 Autumn Block 2 (Addition and subtraction) Step 5 and its Guide D teaching guide (Curriculum Hub).
Adding or subtracting a few 1s changes only the ones digit; the tens stay the same (no crossing a ten). Models: base 10
(add yellow ones cubes, cross ones out), number track and number line hops (+1 each hop, then one jump), a known fact
(3 + 5 = 8, so 83 + 5 = 88). Count on from the bigger number. CCSS test types added (gaps_by_lesson): "Start at ___.
Count on / back ___. Where do you end?" on a 0 to 20 number line (1.OA.C.5), column (vertical) + and −, multiple choice,
True / False. Year build yb75."""
from defs._yb75 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, trk, b10t, cg,
                        hop, NT_T, B10_T, NL_T, COL_T)
from defs._yb18 import wshapes

TRK = lambda vals, **k: trk(vals, cell=78, h=64, fs=32, **k)
COL = lambda a, b_, op: cg([str(a), str(b_), "??"], n=2, op={1: op}, cw=66, rh=64, fs=42)

WARM4 = [
    calc("6 + 3 =", "9", "Add", "fluency"),
    calc("9 − 4 =", "5", "Subtract", "fluency"),
    Wm(wq("Circle the triangle.", wshapes("square", "tri", "circle")), "the triangle (in the middle)", "Circle the triangle.", "Shape", "last term"),
    Wm(wq("Write the missing number.", TRK([47, 48, None, 50])), "49", "47, 48, ___, 50", "Counting", "last week"),
]

L = dict(
    id="G1_Add_and_subtract_1s", warm_h=30, check_h=46,
    tools=["bundles", "numbertrack", "numberline", "column", "pvchart"],
    grade="Grade 1",
    title="Add and subtract 1s",
    ican="I can add and subtract 1s. The tens stay the same.",
    ccss="1.OA.C.5, 1.NBT.C.4",
    wrm="WRM Year 2 · Autumn Block 2 · Step 5",
    prereq=[
        dict(q=wq("What number is shown?", b10t(34, s=18), "{B}"), a="34", slide="3 tens and 4 ones. What number is shown?"),
        dict(q=wq("Find 1 more than 25.", TRK([24, 25, None])), a="26", slide="1 more than 25 is ___."),
        dict(q=wq("Find 1 less than 38.", TRK([None, 38, 39])), a="37", slide="1 less than 38 is ___."),
    ],
    intro=dict(
        vocab=[("ones", "the right digit: 25 has 5 ones"), ("tens", "the left digit: 25 has 2 tens"),
               ("count on", "start at the bigger number and count up")],
        svg=b10t(25, add=2, s=20),
        rule="Add or subtract 1s. Only the ones change. The tens stay the same. 25 + 2 = 27.",
        stem="1 more than ___ is ___. 1 less than ___ is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Add 2 ones. Hop 1 each time.", svg=hop(30, 40, 35, 1, 2, w=640), work=fr("35 + 2 = {B}"), a="37",
             notes="Start at 35. Hop 1: 36. Hop 1: 37. The tens stay 3. Only the ones change: 5 ones, then 7 ones."),
        dict(prompt="Add 4 ones.", svg=b10t(65, add=4, s=20), work=fr("65 + 4 = {B}"), a="69",
             notes="6 tens and 5 ones. Add 4 yellow ones: 9 ones. Still 6 tens: 69."),
        dict(prompt="Take away 3 ones.", svg=b10t(38, take=3, s=20), work=fr("38 − 3 = {B}"), a="35",
             notes="3 tens and 8 ones. Cross out 3 ones: 5 ones left. Still 3 tens: 35."),
    ],
    wedo=[
        dict(prompt="Use the fact. 3 + 5 = 8.", work=frs("83 + 5 = {B}", "53 + 5 = {B}"), a="88; 58"),
        dict(wide=True, prompt="Start at 19. Count back 13. Where do you end?", svg=hop(0, 20, 19, -1, 13, w=680, fs=24), work=fr("I end at {B}."),
             a="6", multistep=False),
        dict(prompt="Add in columns.", svg=COL(43, 5, "+"), a="48"),
        dict(prompt="Tiny says: “23 + 1 = 33.” Circle True or False.", work=TF, a="False. 23 + 1 = 24. Only the ones change."),
    ],
    youdo=[
        dict(stars=1, prompt="Add 3 ones.", svg=b10t(42, add=3, s=20), work=fr("42 + 3 = {B}"), a="45"),
        dict(stars=1, prompt="Take away 2 ones.", svg=b10t(57, take=2, s=20), work=fr("57 − 2 = {B}"), a="55"),
        dict(stars=1, prompt="Find the answers.", work=frs("71 + 1 = {B}", "86 − 1 = {B}"), a="72; 85"),
        dict(stars=2, prompt="Subtract in columns.", svg=COL(69, 4, "−"), a="65"),
        dict(stars=2, wide=True, prompt="Start at 5. Count on 7. Where do you end?", svg=hop(0, 20, 5, 1, 7, w=680, fs=24), work=fr("I end at {B}."), a="12"),
        dict(stars=2, prompt="Which is the same as 64 + 3? Circle.", work=mc(["94", "67", "61", "34"]), a="b) 67"),
        dict(stars=3, prompt="Circle True or False.", work=tf_rows("2 + 47 = 49", "74 − 3 = 44", "4 + 5 = 9, so 54 + 5 = 59"),
             a="True; False (71); True"),
        dict(stars=3, prompt="Tiny says: “To find 2 + 47, count on from 2.” Explain a better way.", work=frs("Start at {B}.", "Count on {B}."),
             a="Start at 47. Count on 2: 48, 49. 2 + 47 = 49.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find the answers.", work=frs("34 + 5 = {B}", "78 − 6 = {B}"), a="39; 72"),
        dict(wide=True, prompt="Start at 18. Count back 5. Where do you end?", work=fr("I end at {B}."), a="13"),
    ],
)
L["student_intro"] = "In this lesson we will add and subtract 1s. Only the ones change. The tens stay the same."

L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 5 · Add and subtract 1s"
L["guide_url"] = "https://drive.google.com/file/d/15KY9TuSuBJAPGHtsxH2lkb9JMu9K-jV_/view"
L["guide"] = guide(
    one="Adding or subtracting a few 1s changes only the ones digit; the tens stay the same: “1 more than ___ is ___.” “1 less than ___ is ___.”",
    dnm="only the ones change, the tens stay (23 + 1 = 24, not 33). Count on from the bigger number (2 + 47: start at 47).",
    model="Base 10 (add yellow ones cubes, cross ones out), then number track and number line hops, then column + and −.",
    avoid="Numbers that cross a ten (29 + 1): a later step.",
    strands=["add (fluency)", "subtract (fluency)", "shape (last term)", "counting (last week)"],
    checks=["3 tens 4 ones is 34.", "1 more than 25 is 26.", "1 less than 38 is 37."],
    gate="if children cannot name the tens digit and the ones digit, stop: build 25 in base 10, add 1 ones cube, name the column that changed.",
    vocab=[("ones", "the right digit"), ("tens", "the left digit"), ("count on", "start at the bigger number and count up")],
    words=["“Which digit is the ones? Which is the tens?”", "“Add 1 ones cube. Which column changed?”",
           "“To add 3 ones, how many times do you hop 1?”", "“Can you count on instead of counting all?”"],
    routine="Build it, change the ones, say the stem, write it.",
    route=["Name tens and ones in base 10.", "Add or take 1 ones cube; say which column changed.", "Say the stem.",
           "Show the same on a number track (hops of 1).", "Add 2, 3, 4 in one jump (count on).", "Use a known fact: 3 + 5 = 8, so 83 + 5 = 88.",
           "Count on and back on a 0 to 20 number line (start at ___, count ___)."],
    ido_watch=["<b>Changes the tens (35 + 2 = 55):</b> “Which column did the cubes go in?”", "<b>Counts all from 1:</b> “Start at 65. Count on.”"],
    talk="Partner A builds a number in base 10. Partner B adds or takes 1 ones cube and says the stem. Swap.",
    wedo_watch=["<b>Counts back 13 and ends at 7:</b> “Count the hops, not the start number.”", "<b>Writes 33 for Tiny:</b> “Did we add a ten or a one?”"],
    stuck="Give base 10 and a number track. Hop 1 at a time before the one-jump method.",
    indep="Check every student's first ★ problem within 2 minutes. Base 10 and number tracks on the tables.",
    skip="Protect: add and subtract ones with base 10 (★). Leave the Explain item until counting on is secure.",
    exits=["39 and 72. Shows: changes only the ones.", "13. Shows: counts back on a number line."],
    show="Show 23 + 1 = 33. “What mistake is here? How do you know?” (Only the ones change: 24.)",
    stems="“1 more than ___ is ___.” “Only the ones change. The tens stay ___.” “I start at ___ and count on ___.”",
    support="Base 10, a 0 to 100 number track, a 0 to 20 number line, a T | O chart.",
)
finish_warm(L, WARM4, "Number facts with counters for boxes 1 and 2; a paper triangle for box 3; a number track for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: ones, tens and count on.",
                      point="25 is 2 tens and 5 ones. We add 2 ones cubes: the ones go from 5 to 7, the 2 tens do not move, so 25 + 2 = 27.",
                      ell="Point to the rods: “tens”. Point to the cubes: “ones”. Students echo “Only the ones change.”",
                      student="“1 more than 25 is 26.” “25 + 2 = 27. The tens stay the same.” Choral, partner, alone.",
                      tier2="Build 25 in base 10 on a T | O mat. Add 1 cube at a time and say each number.",
                      watch="Students who add to the tens. Response: “Did we add a rod or a cube?”")

attach(L, {
    "prereq": [
        N("In this problem we read base 10.", "3 tens is 30, 4 ones is 4: 34.", ["Count the rods in 10s.", "Count on the ones."], "Frame: “3 tens and 4 ones is 34.”",
          "Real base 10.", "Writing 7. Response: “A rod is 10.”", stuck="Gate: if tens and ones are not secure, run the TA pre-teach first.", tools=[B10_T(34)]),
        N("In this problem we find 1 more.", "The next number after 25 is 26.", ["Find 25.", "Step on 1."], "Frame: “1 more than 25 is 26.”",
          "Add 1 ones cube to 25.", "Writing 35. Response: “1 more, not 10 more.”", tools=[NT_T(20, 30)]),
        N("In this problem we find 1 less.", "The number before 38 is 37.", ["Find 38.", "Step back 1."], "Frame: “1 less than 38 is 37.”",
          "Take 1 ones cube away.", "Writing 39. Response: “Less: step back.”", tools=[NT_T(30, 40)]),
    ],
    "ido": [
        N("In this problem we hop to add 2 ones.", "Each hop adds 1: 35, 36, 37. The tens stay 3.", ["Start at 35.", "Hop 1: 36.", "Hop 1: 37."],
          "Frame: “35 + 2 = 37.”", "Hop a finger on a number track.", "Counting 35 as a hop (36). Response: “Start on 35. Count the hops.”",
          say="“To add 2 ones, I hop 1 two times.”", tools=[NL_T(30, 40, 1)]),
        N("In this problem we add ones cubes.", "5 ones and 4 more ones make 9 ones. The 6 tens stay: 69.", ["Build 65.", "Add 4 ones.", "Count the ones: 9."],
          "Frame: “65 + 4 = 69.”", "Real base 10.", "Writing 105 (adds 4 tens). Response: “The new cubes are ones.”", tools=[B10_T(69)]),
        N("In this problem we take ones away.", "8 ones, take 3: 5 ones. The 3 tens stay: 35.", ["Build 38.", "Cross out 3 ones.", "Count: 35."],
          "Frame: “38 − 3 = 35.”", "Real base 10.", "Writing 8 (takes 3 tens). Response: “We took cubes, not rods.”", tools=[B10_T(38)]),
    ],
    "wedo": [
        N("In this problem we use a known fact.", "3 + 5 = 8 ones, so 83 + 5 = 88 and 53 + 5 = 58: the tens stay.", ["3 + 5 = 8.", "Keep the tens.", "Write 88 and 58."],
          "Frame: “3 + 5 = 8, so 83 + 5 = 88.”", "Base 10 for 83.", "Writing 133. Response: “Add the ones only.”", tools=[B10_T(83)]),
        N("In this problem we count back on a number line.", "Start at 19, make 13 hops back: 18, 17 ... 6. We end at 6.",
          ["Finger on 19.", "Hop back 13 times. Count the hops.", "Write 6."], "Frame: “I start at 19. I count back 13. I end at 6.”",
          "Count the hops with tally marks.", "Counting 19 as hop 1 (ends at 7). Response: “Count the hops, not the numbers.”", tools=[NL_T(0, 20, 1)]),
        N("In this problem we add in columns.", "Ones first: 3 + 5 = 8. Tens: 4 stays. 48.", ["Add the ones: 8.", "Write the tens: 4.", "Read 48."],
          "Frame: “3 ones and 5 ones is 8 ones.”", "Base 10 on a T | O mat.", "Writing 93 (adds 5 to the tens). Response: “5 is in the ones column.”",
          tools=[COL_T("+", 43, 5)]),
        N("In this problem we check Tiny.", "23 + 1 adds 1 one: 24. 33 adds 1 ten. False.", ["Add 1 one.", "23 + 1 = 24.", "Circle False."],
          "Frame: “Only the ones change.”", "Base 10: add 1 cube.", "Circling True. Response: “Did we add a rod?”", tools=[B10_T(24)]),
    ],
    "youdo": [
        N("In this problem we add ones.", "2 ones and 3 ones: 5 ones. 45.", ["Count the ones.", "Keep 4 tens."], "Frame: “42 + 3 = 45.”", "Base 10.",
          "Writing 72. Response: “Add to the ones.”", tell="“Only the ones change.”", tools=[B10_T(45)]),
        N("In this problem we take ones away.", "7 ones, take 2: 5. 55.", ["Cross out 2.", "Count 55."], "Frame: “57 − 2 = 55.”", "Base 10.",
          "Writing 37. Response: “Take cubes, not rods.”", tell="“The tens stay 5.”", tools=[B10_T(55)]),
        N("In this problem we add and subtract 1.", "1 more than 71 is 72. 1 less than 86 is 85.", ["+ 1: next number.", "− 1: number before."],
          "Frame: “1 more than ___ is ___.”", "Number track.", "Writing 81. Response: “1, not 10.”", tell="“Next number or number before.”", tools=[NT_T(70, 90)]),
        N("In this problem we subtract in columns.", "Ones: 9 − 4 = 5. Tens: 6. 65.", ["Ones first.", "Write the tens."], "Frame: “9 ones take 4 ones is 5 ones.”",
          "Base 10.", "Writing 29. Response: “4 is a ones number.”", tell="“Start with the ones.”", tools=[COL_T("−", 69, 4)]),
        N("In this problem we count on.", "Start at 5, hop 7 times: 12.", ["Finger on 5.", "Hop 7 times.", "Write 12."], "Frame: “I start at 5. I count on 7. I end at 12.”",
          "Tally the hops.", "Ending at 11 (counts 5). Response: “Count the hops.”", tell="“Count the hops.”", tools=[NL_T(0, 20, 1)]),
        N("In this problem we choose the answer.", "4 ones and 3 ones: 7 ones. 6 tens stay: 67.", ["Add the ones.", "Circle b) 67."], "Frame: “64 + 3 = 67.”",
          "Base 10.", "Circling a) 94 (adds 3 tens). Response: “3 is ones.”", tell="“Only the ones change.”", tools=[B10_T(67)]),
        N("In this problem we check 3 facts.", "2 + 47 = 49 True. 74 − 3 = 71, False. 54 + 5 = 59 True.", ["Work out each one.", "Circle."],
          "Frame: “This is false because ___.”", "Base 10.", "Circling True for 44. Response: “Did we take tens?”", tell="“Check each line.”", tools=[B10_T(74)]),
        N("In this problem we explain a better way.", "Start at the bigger number, 47, and count on 2: 48, 49. Counting on 45 from 2 is slow.",
          ["Find the bigger number: 47.", "Count on 2.", "Write 49."], "Frame: “Start at ___. Count on ___.”", "Number track.",
          "Starting at 2. Response: “Which number is bigger?”", tell="“Start with the bigger number.”", reveals="Counts on from the bigger number. Skip if overloaded.",
          tools=[NT_T(40, 50)]),
    ],
    "exit": [
        N("In this problem we add and subtract ones.", "39; 72.", ["Change the ones only."], "Read the question aloud.", "Read aloud; base 10 allowed.",
          "Writing 84 or 18. Note it.", reveals="Changes only the ones."),
        N("In this problem we count back.", "18, back 5 hops: 13.", ["Count the hops."], "Read the question aloud.", "Read aloud.",
          "Writing 14. Note it.", reveals="Counts back the right number of hops."),
    ],
})
