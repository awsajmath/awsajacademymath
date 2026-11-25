"""Grade 4 · Round within 100,000 (G4 W03).
Sources: WRM Year 5 Autumn Block 1 (Place value) Step 13 teaching slides, worksheet, answers, true or false and its
Guide D teaching guide (Curriculum Hub). Round to the multiple the number is closer to: name the multiple before and
the next multiple, place the number on a number line with the halfway mark, then link to the digit one place to the
right (place value chart: the rounding column in blue, the digit we look at ringed in red). New: the nearest 10,000.
Say "rounds to the nearest", never "round up / round down". Test formats practised (CCSS NBT test Q5): one number
rounded to several places in a table, "Circle all", 4-option multiple choice, True / False, "Explain".
Year build yb76."""
from defs._yb76 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, rline, dig5, rtable,
                        PV_T, NL_T)

RL = lambda lo, hi, v=None, n=10, labels=None, **k: rline(lo, hi, n, value=v, labels=labels or [lo, (lo + hi) // 2, hi], W=700, fs=26, **k)
STEM = fr("It is closer to {B}. It rounds to {B}.")

WARM4 = [
    calc("6 × 8 =", "48", "Multiply", "fluency"),
    Wm(wq("Find 1,000 more than 23,450.", None, "{B}"), "24,450", "1,000 more than 23,450 = ___", "Place value", "last week"),
    Wm(wq("Complete.", None, "QR 1 = {B} dirhams"), "100", "QR 1 = ___ dirhams", "Money", "last term"),
    calc("456 + 378 =", "834", "Add", "last month"),
]

L = dict(
    id="G4_Round_within_100000", warm_h=30, check_h=46,
    tools=["numberline", "pvchart", "hundred"],
    grade="Grade 4",
    title="Round within 100,000",
    ican="I can round a number within 100,000 to the nearest 10, 100, 1,000 or 10,000.",
    ccss="4.NBT.A.3",
    wrm="WRM Year 5 · Autumn Block 1 · Step 13",
    prereq=[
        Wm(wq("Round 470 to the nearest 100.", None, "{B}"), "500", "Round 470 to the nearest 100.", "Round", "check"),
        Wm(wq("4,700 is between 2 thousands.", None, "{B} and {B}"), "4,000 and 5,000", "4,700 is between ___ and ___.", "Multiples", "check"),
        calc("40,000 + 10,000 =", "50,000", "Count in 10,000s", "check"),
    ],
    intro=dict(
        vocab=[("multiple", "10,000, 20,000, 30,000 ... are multiples of 10,000"), ("nearest", "the closest"),
               ("halfway", "the middle: 85,000 is halfway between 80,000 and 90,000")],
        svg=RL(80000, 90000, 84000, nearer=True),
        rule="Find the multiple before and the next multiple. Find halfway. Which one is it closer to? Halfway rounds to the next multiple.",
        stem="The multiple before is ___. The next is ___. ___ is closer to ___, so it rounds to ___.",
    ),
    ido=[
        dict(wide=True, prompt="Round 84,000 to the nearest 10,000.", svg=RL(80000, 90000, 84000), work=STEM, a="80,000; 80,000"),
        dict(prompt="Round 65,124 to the nearest 10,000. Look at the thousands digit.", svg=dig5(65124, "TTh"),
             work=fr("The thousands digit is {B}."), a="5, so 65,124 rounds to 70,000",
             notes="Nearest 10,000: shade the ten thousands. Look one place to the right: 5 thousands. 5 or more: the next multiple, 70,000."),
    ],
    wedo=[
        dict(wide=True, prompt="Use the number line. Round to the nearest 10,000.", svg=RL(20000, 30000, labels=[20000, 22000, 25000, 28000, 30000]),
             work=frs("22,000 rounds to {B}.", "28,000 rounds to {B}.", "25,000 rounds to {B}."), a="20,000; 30,000; 30,000"),
        dict(prompt="Circle True or False: 53,555 rounded to the nearest 10,000 is 60,000.", svg=dig5(53555, "TTh"),
             work=TF + fr("It rounds to {B}."), a="False: the thousands digit is 3, so 50,000."),
        dict(prompt="Circle all the numbers that round to 90,000 (nearest 10,000).", work=choices(["84,999", "85,000", "91,500", "95,000"]),
             a="85,000 and 91,500"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Round 32,442 to the nearest 10,000.", svg=RL(30000, 40000, 32442), work=STEM, a="30,000; 30,000"),
        dict(stars=1, prompt="Round 78,675 to the nearest 10,000.", svg=dig5(78675, "TTh"), work=fr("78,675 rounds to {B}."), a="80,000"),
        dict(stars=1, wide=True, prompt="Round 7,906 to the nearest 10,000.", svg=RL(0, 10000, 7906), work=STEM, a="10,000; 10,000"),
        dict(stars=2, wide=True, prompt="Complete the table.", svg=rtable([72315, 15555]),
             a="72,320, 72,300, 72,000, 70,000 · 15,560, 15,600, 16,000, 20,000"),
        dict(stars=2, prompt="Which number rounds to 40,000 (nearest 10,000)? Circle.", work=mc(["34,999", "35,000", "45,000", "46,000"]), a="b) 35,000"),
        dict(stars=3, prompt="Tiny says: “24,555 rounds to 30,000 (nearest 10,000).” Explain why Tiny is wrong.",
             work=frs("The thousands digit is {B}.", "It rounds to {B}."), a="4; 20,000", multistep=True),
        dict(stars=3, prompt="A number rounds to 90,000 (nearest 10,000). Find the smallest and the greatest whole number.",
             work=frs("smallest: {B}", "greatest: {B}"), a="85,000; 94,999", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Round 46,830 to the nearest 10,000.", svg=RL(40000, 50000, 46830), work=STEM, a="50,000; 50,000"),
        dict(wide=True, prompt="Round 38,472.", work=frs("nearest 100: {B}", "nearest 1,000: {B}"), a="38,500; 38,000"),
    ],
)
L["student_intro"] = "In this lesson we will round numbers within 100,000. We find the closer multiple."
L["guide_url"] = "https://drive.google.com/file/d/1Q3V9mXZ9gRW2aVRm8MADpWP1w2GqrgmY/view"
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a place value chart for box 2, coins for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 1 · Step 13 · Round within 100,000"
L["guide"] = guide(
    one="A number rounds to the multiple it is closer to, now to the nearest 10,000 too: “The multiple before is ___; the next is ___. ___ is closer to ___, so it rounds to ___.”",
    dnm="look at the digit ONE place to the right of the rounding column (nearest 10,000: the thousands). Halfway (a 5) rounds to the next multiple.",
    model="A number line with the multiple before, the next multiple and halfway in red; then a place value chart with the rounding column shaded and the digit to its right ringed.",
    avoid="“Round up / round down” (78,564 turns into 88,564); the digit rule without the line; the nearest 100,000 (next step).",
    strands=["multiply (fluency)", "place value (last week)", "money (last term)", "add (last month)"],
    checks=["470 rounds to 500.", "4,700 is between 4,000 and 5,000.", "40,000 + 10,000 = 50,000."],
    gate="if students cannot name the multiple before and the next multiple, rehearse on a number line first (TA pre-teach: 47 is between 40 and 50).",
    vocab=[("multiple", "10,000, 20,000, 30,000 ..."), ("nearest", "the closest"), ("halfway", "the middle of 2 multiples")],
    words=["“What are we rounding to? Which column?”", "“Which 2 multiples is it between?”", "“Is it closer to the multiple before or the next one?”",
           "“Look one place to the right: 5 or more, or less than 5?”"],
    routine="Say the place, name the 2 multiples, place it on the line, find halfway, say the stem, then check with the digit.",
    route=["84,000 on a line from 80,000 to 90,000: closer to 80,000.", "65,124: the thousands digit is 5, so 70,000.",
           "22,000, 28,000 and 25,000 (halfway) on one line.", "53,555: look at the thousands, not the 5s.", "Circle all that round to 90,000."],
    ido_watch=["<b>Looks at the wrong digit:</b> “Nearest 10,000: which column? Look one place right.”",
               "<b>Changes only one digit (88,564):</b> “Round to a MULTIPLE: 80,000 or 90,000?”"],
    talk="Partner A names the 2 multiples, partner B places the number and says the stem; swap.",
    wedo_watch=["<b>25,000 rounds to 20,000:</b> “Halfway rounds to the next multiple.”", "<b>53,555 to 60,000:</b> “Point to the thousands digit: 3.”"],
    stuck="Forced choice: “80,000 or 90,000?” Then place it on the line and check the midpoint.",
    indep="Check every student's first ★ problem within 2 minutes. Number lines and place value charts on the tables.",
    skip="Protect: the number lines and the place value charts (★). Leave Tiny and the smallest / greatest problem until rounding to 10,000 is secure.",
    exits=["46,830 rounds to 50,000. Shows: the line and the stem.", "38,472: 38,500 and 38,000. Shows: the right column for each place."],
    show="True or False: “53,555 rounded to the nearest 10,000 is 60,000.” Prove it on a line. (False: 50,000.)",
    stems="“___ is between ___ and ___.” “___ is closer to ___.” “___ rounded to the nearest ___ is ___.” “The digit to the right is ___.”",
    support="Number lines with halfway marked, a place value chart (TTh Th H T O), a highlighter for the rounding column.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: multiple, nearest, halfway.",
                      point="84,000 is between 80,000 and 90,000. Halfway is 85,000. 84,000 is before halfway, so it is closer to 80,000.",
                      ell="Point to each word on the line: “multiple”, “halfway”, “nearest”. Students echo. Frame: “___ is closer to ___.”",
                      student="“The multiple before is 80,000. The next is 90,000. 84,000 is closer to 80,000.” Rehearse: choral, partner, on your own.",
                      tier2="Start with 2-digit numbers (47 to the nearest 10), then the same idea with 10,000s.",
                      watch="Students who always look at the same digit. Response: “What are we rounding to? Which column is next?”")

attach(L, {
    "prereq": [
        N("In this problem we round to the nearest 100.", "470 is between 400 and 500; halfway is 450; 470 is after halfway, so 500.",
          ["Name 400 and 500.", "Halfway: 450.", "470 is closer to 500."], "Frame: “470 is closer to ___.”", "A 400 to 500 number line.",
          "Writing 400. Response: “Is 470 before or after halfway?”", tools=[NL_T(400, 500, 10, marks=[470])]),
        N("In this problem we find the 2 multiples.", "4,700 is 4 thousands and 7 hundreds, so it sits between 4,000 and 5,000.",
          ["Look at the thousands: 4.", "The next thousand: 5,000."], "Frame: “4,700 is between ___ and ___.”", "Place value chart.",
          "Writing 4,000 and 4,800. Response: “Multiples of 1,000 end in 000.”", stuck="Gate: if this is not secure, rehearse on a number line first.",
          tools=[NL_T(4000, 5000, 100, marks=[4700])]),
        N("In this problem we count in 10,000s.", "Adding 10,000 adds 1 ten thousand: 40,000, then 50,000.", ["Look at the ten thousands digit.", "Add 1."],
          "Choral count with a clap. Frame: “The next multiple is ___.”", "Place value chart: add 1 counter in TTh.", "Writing 41,000. Response: “Count in TEN thousands.”",
          tools=[PV_T(50000)]),
    ],
    "ido": [
        N("In this problem we round 84,000 on a number line.", "Halfway between 80,000 and 90,000 is 85,000. 84,000 is before halfway, so it is closer to 80,000.",
          ["Name 80,000 and 90,000.", "Mark halfway: 85,000.", "84,000 is before halfway.", "It rounds to 80,000."], "Point to each part of the line as you say the stem.",
          "Count the jumps: 4 jumps to 80,000, 6 jumps to 90,000.", "Saying 90,000. Response: “Count the jumps to each end.”",
          say="“Which multiple is closer?”", tools=[NL_T(80000, 90000, 1000, marks=[84000])]),
        N("In this problem we use the digit to the right.", "Nearest 10,000: we look one place right, at the thousands. 5 thousands is halfway or more, so 70,000.",
          ["Shade the ten thousands: 6.", "Look one place right: 5.", "5 or more: the next multiple.", "70,000."], "Frame: “The thousands digit is ___.”",
          "Cover the H, T and O columns.", "Looking at the 1 or the 2. Response: “Which column is one place right of TTh?”",
          student="“5 is 5 or more, so it rounds to 70,000.”", tools=[PV_T(65124)]),
    ],
    "wedo": [
        N("In this problem we round 3 numbers on one line.", "22,000 is closer to 20,000; 28,000 is closer to 30,000; 25,000 is halfway, so the next multiple: 30,000.",
          ["Find each number.", "Compare with halfway.", "Halfway goes to the next multiple."], "Partners say the stem for each number.",
          "A finger on halfway.", "25,000 rounds to 20,000. Response: “Halfway rounds to the next multiple.”", tools=[NL_T(20000, 30000, 1000, marks=[22000, 28000, 25000])]),
        N("In this problem we check a statement.", "Nearest 10,000: the thousands digit is 3, less than 5, so 53,555 rounds to 50,000. False.",
          ["Shade the ten thousands.", "Look one place right: 3.", "3 is less than 5: 50,000.", "Circle False."], "Frame: “It is false because ___.”",
          "Point to the thousands column.", "Looking at the 5s. Response: “Which column is next to TTh?”", tools=[PV_T(53555)]),
        N("In this problem we circle all the numbers that round to 90,000.", "Numbers from 85,000 up to 94,999 round to 90,000: 85,000 and 91,500.",
          ["Check each number.", "Look at the thousands digit.", "Circle 85,000 and 91,500."], "Frame: “___ rounds to 90,000.”", "Number line 80,000 to 100,000.",
          "Circling 95,000. Response: “95,000 is halfway to 100,000: the next multiple.”", tools=[NL_T(80000, 100000, 5000, marks=[84999, 85000, 91500, 95000])]),
    ],
    "youdo": [
        N("In this problem we round 32,442 on a number line.", "32,442 is before halfway (35,000), so it is closer to 30,000.", ["Name 30,000 and 40,000.", "Find halfway.", "Say the stem."],
          "Frame: “32,442 is closer to ___.”", "Count the big jumps.", "Writing 40,000. Response: “Before or after halfway?”", tell="“Find halfway first.”",
          tools=[NL_T(30000, 40000, 1000, marks=[32442])]),
        N("In this problem we use the place value chart.", "The thousands digit is 8, 5 or more, so 78,675 rounds to 80,000.", ["Look at the blue column: 7.", "Look one place right: 8.", "8 is 5 or more: 80,000."],
          "Frame: “The thousands digit is ___.”", "Cover the H, T and O columns.", "Writing 78,000. Response: “Round to a multiple of 10,000.”", tell="“Look at the red ring.”",
          tools=[PV_T(78675)]),
        N("In this problem we round a 4-digit number to 10,000.", "7,906 is between 0 and 10,000; halfway is 5,000; it is closer to 10,000.",
          ["Name 0 and 10,000.", "Halfway: 5,000.", "7,906 is after halfway."], "Frame: “7,906 is closer to ___.”", "The number line on the sheet.",
          "Writing 8,000. Response: “Nearest 10,000, not 1,000.”", tell="“The multiple before can be 0.”", tools=[NL_T(0, 10000, 1000, marks=[7906])]),
        N("In this problem we round 1 number 4 ways.", "The same number rounds to different multiples: 72,315 is 72,320, 72,300, 72,000 and 70,000.",
          ["Nearest 10: look at the ones.", "Nearest 100: look at the tens.", "Nearest 1,000: look at the hundreds.", "Nearest 10,000: look at the thousands."],
          "Read each row heading aloud. Frame: “To the nearest ___, it is ___.”", "Place value chart; shade a new column for each row.",
          "Writing the same answer in every row. Response: “Which column for this row?”", tell="“Each row looks at a different digit.”", tools=[PV_T(72315)]),
        N("In this problem we choose the number that rounds to 40,000.", "35,000 to 44,999 round to 40,000. 35,000 is halfway, so it rounds to the next multiple: b).",
          ["Check each number.", "34,999 rounds to 30,000.", "35,000 rounds to 40,000.", "Circle b)."], "Frame: “___ rounds to 40,000.”", "Number line 30,000 to 50,000.",
          "Circling 45,000. Response: “45,000 is halfway to 50,000.”", tell="“Check the thousands digit of each.”", tools=[NL_T(30000, 50000, 5000)]),
        N("In this problem we explain a mistake.", "Nearest 10,000: look at the thousands digit, 4. 4 is less than 5, so 24,555 rounds to 20,000.",
          ["Look at the thousands: 4.", "4 is less than 5.", "It rounds to 20,000."], "Frame: “Tiny looked at the ___. The thousands digit is ___.”",
          "Place value chart with TTh shaded.", "Agreeing with Tiny. Response: “Which digit do we look at for 10,000?”", tell="“Find the column first.”",
          reveals="Explains the column choice. Skip if overloaded.", tools=[PV_T(24555)]),
        N("In this problem we find the smallest and the greatest number.", "Halfway 85,000 is the smallest that rounds to 90,000; 94,999 is the greatest (95,000 goes to 100,000).",
          ["Halfway below: 85,000.", "Halfway above: 95,000 goes up.", "So 94,999."], "Frame: “The smallest is ___. The greatest is ___.”",
          "Number line 80,000 to 100,000 with both halfway marks.", "Writing 95,000. Response: “Where does 95,000 round to?”", tell="“Use the halfway marks.”",
          reveals="Reasons about the range. Skip if overloaded.", tools=[NL_T(80000, 100000, 5000, marks=[85000, 95000])]),
    ],
    "exit": [
        N("In this problem we round 46,830.", "46,830 is after halfway (45,000), so 50,000.", ["Name 40,000 and 50,000.", "Halfway: 45,000.", "50,000."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 47,000. Note it.", reveals="The line and the stem."),
        N("In this problem we round to 2 places.", "Nearest 100: tens digit 7, so 38,500. Nearest 1,000: hundreds digit 4, so 38,000.", ["Nearest 100: look at the tens.", "Nearest 1,000: look at the hundreds."],
          "Read the question aloud.", "Read aloud.", "Writing 38,000 for both. Note it.", reveals="The right column for each place."),
    ],
})
