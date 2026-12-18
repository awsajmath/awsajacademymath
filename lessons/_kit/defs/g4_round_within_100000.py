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
        dict(stars=3, prompt="Esraa says: “24,555 rounds to 30,000 (nearest 10,000).” Explain why Esraa is wrong.",
             work=frs("The thousands digit is {B}.", "It rounds to {B}."), a="4; 20,000", multistep=True),
        dict(stars=3, prompt="A number rounds to 90,000 (nearest 10,000). What are the smallest and the greatest whole numbers?",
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
    gate="if students cannot name the multiple before and the next multiple, rehearse on a number line first (instructional assistant pre-teach: 47 is between 40 and 50).",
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
    skip="Protect: the number lines and the place value charts (★). Leave Esraa and the smallest / greatest problem until rounding to 10,000 is secure.",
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
          "Circling 45,000. Response: “45,000 is halfway to 50,000.”", tell="“Check the thousands digit of each.”", tools=[NL_T(30000, 50000, 5000, marks=[34999, 35000, 45000, 46000])]),
        N("In this problem we explain a mistake.", "Nearest 10,000: look at the thousands digit, 4. 4 is less than 5, so 24,555 rounds to 20,000.",
          ["Look at the thousands: 4.", "4 is less than 5.", "It rounds to 20,000."], "Frame: “Esraa looked at the ___. The thousands digit is ___.”",
          "Place value chart with TTh shaded.", "Agreeing with Esraa. Response: “Which digit do we look at for 10,000?”", tell="“Find the column first.”",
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


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = dict(getattr(g, "kw", {}) or {})
            if kw:
                kw.setdefault("tools", s["tools"]); kw["support"] = s
                p["guide"] = gd(**kw)
            else:
                p["guide"] = g + _gd0(support=s)


_add_support(L, {
    "prereq": [
        _sup(["Build 470 with base 10: 4 hundreds, 7 tens.", "Ask: is it nearer 4 hundreds or 5 hundreds?", "3 more tens make 500. 7 tens take us back to 400."],
             ["Draw a number line 400 to 500. Mark halfway, 450.", "Mark 470. It is after halfway."],
             "“470 is after halfway, so it is closer to 500.”", [NL_T(400, 500, 10, marks=[450, 470])]),
        _sup(["Build 4,700 with counters: 4 thousands, 7 hundreds.", "Add 3 hundreds: 5 thousands. Take 7 hundreds: 4 thousands."],
             ["Number line 4,000 to 5,000 in 100s.", "Mark 4,700 between the 2 thousands."],
             "“4,700 is more than 4,000 and less than 5,000.”", [NL_T(4000, 5000, 100, marks=[4700]), PV_T(4700, ("Th", "H", "T", "O"))]),
        _sup(["Put 4 counters in the TTh column: 40,000.", "Add 1 more counter: 5 ten thousands."],
             ["Number line 0 to 100,000 in 10,000s.", "Jump 1 step from 40,000 to 50,000."],
             "“1 more ten thousand. 4 ten thousands, then 5.”", [PV_T(40000), NL_T(0, 100000, 10000, labels="all", marks=[40000, 50000])]),
    ],
    "ido": [
        _sup(["Make a floor line with tape: 80,000 at one end, 90,000 at the other.", "Stand on 84,000. Count the steps to each end: 4 and 6.", "Fewer steps to 80,000."],
             ["Number line 80,000 to 90,000 in 1,000s.", "Mark halfway, 85,000, in red.", "84,000 is before halfway."],
             "“84,000 is before halfway, so it is closer to 80,000.”", [NL_T(80000, 90000, 1000, marks=[84000, 85000])]),
        _sup(["Build 65,124 with counters on a TTh to O chart.", "Cover the TTh column with a blue card. Point to the thousands: 5 counters.", "5 is halfway or more: the next multiple, 70,000."],
             ["Number line 60,000 to 70,000. Mark halfway, 65,000.", "65,124 is just after halfway."],
             "“5 thousands is halfway, so we go to the next multiple.”", [PV_T(65124), NL_T(60000, 70000, 1000, marks=[65000, 65124])]),
    ],
    "wedo": [
        _sup(["Tape floor line 20,000 to 30,000. Three students stand on 22,000, 25,000 and 28,000.", "Each walks to the closer end.", "25,000 is in the middle: it walks to 30,000."],
             ["Number line 20,000 to 30,000. Mark halfway.", "Draw an arrow from each number to the closer multiple."],
             "“Halfway rounds to the next multiple.”", [NL_T(20000, 30000, 1000, marks=[22000, 25000, 28000])]),
        _sup(["Build 53,555 with counters.", "Cover the TTh column. Look one place right: 3 thousands.", "3 is less than 5: stay at 50,000."],
             ["Number line 50,000 to 60,000. Mark halfway, 55,000.", "53,555 is before halfway."],
             "“Look at the thousands, not the 5s. 3 is less than 5.”", [PV_T(53555), NL_T(50000, 60000, 1000, marks=[53555, 55000])]),
        _sup(["Write each number on a card.", "Place the cards on a floor line 80,000 to 100,000.", "Keep the cards between 85,000 and 94,999."],
             ["Number line 80,000 to 100,000. Mark 85,000 and 95,000.", "Shade the part between them: those round to 90,000."],
             "“From 85,000 up to 94,999 rounds to 90,000.”", [NL_T(80000, 100000, 1000, marks=[84999, 85000, 91500, 95000])]),
    ],
    "youdo": [
        _sup(["Build 32,442: 3 ten thousands, 2 thousands.", "Count thousands to 30,000 (2) and to 40,000 (8)."],
             ["Number line 30,000 to 40,000. Mark halfway, 35,000.", "32,442 is before halfway."],
             "“32,442 is closer to 30,000.”", [NL_T(30000, 40000, 1000, marks=[32442, 35000])]),
        _sup(["Build 78,675. Cover the TTh column.", "Look one place right: 8 thousands. 8 is 5 or more: 80,000."],
             ["Number line 70,000 to 80,000. Mark halfway.", "78,675 is after halfway."],
             "“8 thousands is past halfway. It rounds to 80,000.”", [PV_T(78675), NL_T(70000, 80000, 1000, marks=[75000, 78675])]),
        _sup(["Build 7,906: 0 ten thousands, 7 thousands.", "The multiple before is 0. The next is 10,000.", "7 thousands is past halfway (5 thousands)."],
             ["Number line 0 to 10,000. Mark 5,000 and 7,906."],
             "“0 is a multiple too. 7,906 is closer to 10,000.”", [NL_T(0, 10000, 1000, marks=[5000, 7906])]),
        _sup(["Build 72,315 with counters.", "For each row, cover one column and look at the digit to its right.", "Do the same for 15,555."],
             ["Number line 72,310 to 72,320: 72,315 is halfway, so 72,320.", "Number line 15,000 to 16,000: 15,555 is past halfway, so 16,000."],
             "“Each row looks at a different digit. Same number, different multiples.”",
             [PV_T(72315), PV_T(15555), NL_T(72310, 72320, 1, marks=[72315])]),
        _sup(["Write each number on a card.", "Place them on a floor line 30,000 to 50,000.", "Find the card between 35,000 and 44,999."],
             ["Number line 30,000 to 50,000. Mark 35,000 and 45,000.", "Only 35,000 is in the part that rounds to 40,000."],
             "“35,000 is halfway, so it goes to the next multiple, 40,000.”", [NL_T(30000, 50000, 1000, marks=[34999, 35000, 45000, 46000])]),
        _sup(["Build 24,555. Cover the TTh column.", "Look at the thousands: 4. 4 is less than 5."],
             ["Number line 20,000 to 30,000. Mark halfway, 25,000.", "24,555 is just before halfway."],
             "“Esraa looked at the 5s. The thousands digit is 4, so 20,000.”", [PV_T(24555), NL_T(20000, 30000, 1000, marks=[24555, 25000])]),
        _sup(["Tape floor line 80,000 to 100,000. Put a card on 85,000 and on 95,000.", "Walk from 85,000 up. Stop before 95,000: 94,999."],
             ["Number line 80,000 to 100,000. Mark both halfway points.", "Shade from 85,000 to just before 95,000."],
             "“85,000 is the smallest. 95,000 goes to 100,000, so 94,999 is the greatest.”", [NL_T(80000, 100000, 1000, marks=[85000, 95000])]),
    ],
    "exit": [
        _sup(["Build 46,830. Cover the TTh column.", "Thousands digit: 6. 6 is 5 or more: 50,000."],
             ["Number line 40,000 to 50,000. Mark 45,000 and 46,830."],
             "“46,830 is after halfway. It is closer to 50,000.”", [NL_T(40000, 50000, 1000, marks=[45000, 46830]), PV_T(46830)]),
        _sup(["Build 38,472.", "Nearest 100: cover H, look at the tens: 7, so 38,500.", "Nearest 1,000: cover Th, look at the hundreds: 4, so 38,000."],
             ["Number line 38,400 to 38,500: 38,472 is past halfway.", "Number line 38,000 to 39,000: 38,472 is before halfway."],
             "“A new place means a new digit to look at.”", [PV_T(38472), NL_T(38000, 39000, 100, marks=[38472, 38500])]),
    ],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 6 × 8.", steps=["Find 6 rows of 8.", "5 eights are 40.", "1 more eight: 48."],
       point="6 × 8 means 6 groups of 8. 5 groups of 8 are 40, and 1 more group of 8 makes 48.", ell="Frame: “6 groups of 8 is 48.”",
       tier2="Use the 5 × 8 fact: 40, then add 8.", watch="Writing 42 or 54. Response: “Count 6 groups of 8.”",
       tools=[{"k": "multchart", "col": 8, "hit": [6, 8]}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}],
       support=_sup(["Make 6 rows of 8 counters.", "Count 5 rows: 40. Add the last row: 48."], ["Draw a 6 by 8 array.", "Split it after 5 rows: 40 + 8."],
                    "“6 eights. 5 eights and 1 more eight.”", [{"k": "array", "rows": 6, "cols": 8, "split": 5, "showTotal": True}])),
    gd(intro="In this box we find 1,000 more than 23,450.", steps=["Find the thousands digit: 3.", "Add 1: 4.", "Write 24,450."],
       point="1,000 is 1 thousand, so only the thousands digit changes: 3 thousands become 4 thousands.", ell="Frame: “1,000 more than 23,450 is 24,450.”",
       tier2="Place value counters: add 1 counter in the thousands.", watch="Writing 23,550 (added to the hundreds). Response: “Which column is 1,000?”",
       tools=[PV_T(23450)],
       support=_sup(["Build 23,450 with counters.", "Add 1 thousands counter.", "Read 24,450."], ["Number line 22,000 to 26,000 in 1,000s.", "Jump 1,000 from 23,450."],
                    "“1,000 more: the thousands go up by 1.”", [PV_T(23450), NL_T(22000, 26000, 1000, marks=[23450, 24450])])),
    gd(intro="In this box we change QR 1 into dirhams.", steps=["Remember: QR 1 is 100 dirhams.", "Write 100."],
       point="1 riyal is worth 100 dirhams, so 4 coins of 25 dh make QR 1.", ell="Frame: “QR 1 is 100 dirhams.”",
       tier2="Count 25 dh coins: 25, 50, 75, 100.", watch="Writing 10. Response: “Count the 25 dh coins to QR 1.”",
       tools=[{"k": "coins", "coins": [25, 25, 25, 25], "bills": [1]}],
       support=_sup(["Lay out 4 coins of 25 dh.", "Count 25, 50, 75, 100.", "Put a QR 1 note beside them: the same."], ["Draw a bar of QR 1 split into 4 parts of 25 dh."],
                    "“100 dirhams make 1 riyal.”", [{"k": "coins", "coins": [25, 25, 25, 25], "bills": [1], "total": True}])),
    gd(intro="In this box we add 456 + 378.", steps=["Ones: 6 + 8 = 14. Write 4, regroup 1 ten.", "Tens: 5 + 7 + 1 = 13. Write 3, regroup 1 hundred.", "Hundreds: 4 + 3 + 1 = 8. Write 834."],
       point="10 ones make 1 ten and 10 tens make 1 hundred, so we exchange twice.", ell="Frame: “10 ones make 1 ten.”",
       tier2="Base 10 on a place value chart; exchange 10 ones for a ten.", watch="Writing 7,214 (no regrouping). Response: “Can a column hold 14?”",
       tools=[{"k": "column", "op": "+", "a": 456, "b": 378}],
       support=_sup(["Build 456 and 378 with base 10.", "Push the ones together: 14. Swap 10 ones for 1 ten.", "Push the tens: 13. Swap 10 tens for 1 hundred.", "Count: 834."],
                    ["Draw the column method on grid paper.", "Write the regrouped 1s small under the line."],
                    "“When a column gets 10 or more, we exchange.”", [{"k": "column", "op": "+", "a": 456, "b": 378}, PV_T(456, ("H", "T", "O"))])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [6, 8]}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "countingstick", "step": 8}],
        [{"k": "pvchart", "digits": 23450}, {"k": "arrowcards", "n": 23450, "split": True}, {"k": "numberline", "from": 22000, "to": 26000, "step": 1000, "marks": [23450, 24450]}],
        [{"k": "coins", "coins": [25, 25, 25, 25], "bills": [1]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [25, 25, 25, 25], "unit": "dh", "answer": 100}],
        [{"k": "column", "op": "+", "a": 456, "b": 378}, {"k": "base10", "a": 456, "b": 378, "op": "+"}, {"k": "pvchart", "digits": 456, "cols": ["H", "T", "O"]}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 400, "to": 500, "step": 10, "marks": [470]}, {"k": "pvchart", "digits": 470}],
        [{"k": "numberline", "from": 4000, "to": 5000, "step": 100, "marks": [4700]}, {"k": "pvchart", "digits": 4700, "cols": ["Th", "H", "T", "O"]}],
        [{"k": "pvchart", "digits": 50000}, {"k": "numberline", "from": 0, "to": 100000, "step": 10000, "labels": "all", "marks": [40000, 50000]}, {"k": "column", "op": "+", "a": "40,000", "b": "10,000"}],
    ],
    "ido": [
        [{"k": "numberline", "from": 80000, "to": 90000, "step": 1000, "marks": [84000]}, {"k": "pvchart", "digits": 84000}],
        [{"k": "pvchart", "digits": 65124}, {"k": "numberline", "from": 60000, "to": 70000, "step": 1000, "marks": [65000, 65124]}, {"k": "arrowcards", "n": 65124, "split": True}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 20000, "to": 30000, "step": 1000, "marks": [22000, 28000, 25000]}, {"k": "pvchart", "digits": 22000}, {"k": "ruletable", "rule": "+ 3000", "inputs": [22000, 25000, 28000], "outputs": [25000, 28000, "?"]}],
        [{"k": "pvchart", "digits": 53555}, {"k": "numberline", "from": 50000, "to": 60000, "step": 1000, "marks": [53555, 55000]}, {"k": "arrowcards", "n": 53555, "split": True}],
        [{"k": "numberline", "from": 80000, "to": 100000, "step": 5000, "marks": [84999, 85000, 91500, 95000]}, {"k": "pvchart", "digits": 84999}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 30000, "to": 40000, "step": 1000, "marks": [32442]}, {"k": "pvchart", "digits": 32442}],
        [{"k": "pvchart", "digits": 78675}, {"k": "numberline", "from": 70000, "to": 80000, "step": 1000, "marks": [75000, 78675]}, {"k": "arrowcards", "n": 78675, "split": True}],
        [{"k": "numberline", "from": 0, "to": 10000, "step": 1000, "marks": [7906]}, {"k": "pvchart", "digits": 7906}],
        [{"k": "pvchart", "digits": 72315}, {"k": "numberline", "from": 72310, "to": 72320, "step": 1, "marks": [72315]}, {"k": "arrowcards", "n": 72315, "split": True}],
        [{"k": "numberline", "from": 30000, "to": 50000, "step": 5000, "marks": [34999, 35000, 45000, 46000]}, {"k": "pvchart", "digits": 34999}],
        [{"k": "pvchart", "digits": 24555}, {"k": "numberline", "from": 20000, "to": 30000, "step": 1000, "marks": [24555, 25000]}, {"k": "arrowcards", "n": 24555, "split": True}],
        [{"k": "numberline", "from": 80000, "to": 100000, "step": 5000, "marks": [85000, 95000]}, {"k": "pvchart", "digits": 85000}],
    ],
    "exit": [
        [{"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "marks": [45000, 46830]}, {"k": "pvchart", "digits": 46830}],
        [{"k": "pvchart", "digits": 38472}, {"k": "numberline", "from": 38000, "to": 39000, "step": 100, "marks": [38472, 38500]}, {"k": "arrowcards", "n": 38472, "split": True}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 8, "split": 5, "showTotal": True}, {"k": "array", "rows": 6, "cols": 8, "split": 5, "showTotal": True}),
        ({"k": "pvchart", "digits": 23450}, {"k": "numberline", "from": 22000, "to": 26000, "step": 1000, "marks": [23450, 24450]}),
        ({"k": "coins", "coins": [25, 25, 25, 25], "bills": [1], "total": True}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [25, 25, 25, 25], "unit": "dh", "answer": 100}),
        ([{"k": "base10", "a": 456, "b": 378, "op": "+"}, {"k": "pvchart", "digits": 456, "cols": ["H", "T", "O"]}], {"k": "numberline", "from": 456, "to": 834, "open": True, "jumps": [[456, 834, "+378"]]}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": 470}, {"k": "numberline", "from": 400, "to": 500, "step": 10, "marks": [450, 470]}),
        ({"k": "pvchart", "digits": 4700, "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 4000, "to": 5000, "step": 100, "marks": [4700]}),
        ({"k": "pvchart", "digits": 40000}, {"k": "numberline", "from": 0, "to": 100000, "step": 10000, "labels": "all", "marks": [40000, 50000]}),
    ],
    "ido": [
        ({"k": "numberline", "from": 80000, "to": 90000, "step": 1000, "marks": [84000, 85000]}, {"k": "numberline", "from": 80000, "to": 90000, "step": 1000, "marks": [84000, 85000]}),
        ({"k": "pvchart", "digits": 65124}, {"k": "numberline", "from": 60000, "to": 70000, "step": 1000, "marks": [65000, 65124]}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 20000, "to": 30000, "step": 1000, "marks": [22000, 25000, 28000]}, {"k": "numberline", "from": 20000, "to": 30000, "step": 1000, "marks": [22000, 25000, 28000]}),
        ({"k": "pvchart", "digits": 53555}, {"k": "numberline", "from": 50000, "to": 60000, "step": 1000, "marks": [53555, 55000]}),
        ({"k": "numberline", "from": 80000, "to": 100000, "step": 1000, "marks": [84999, 85000, 91500, 95000]}, {"k": "numberline", "from": 80000, "to": 100000, "step": 1000, "marks": [84999, 85000, 91500, 95000]}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 30000, "to": 40000, "step": 1000, "marks": [32442, 35000]}, {"k": "numberline", "from": 30000, "to": 40000, "step": 1000, "marks": [32442, 35000]}),
        ({"k": "pvchart", "digits": 78675}, {"k": "numberline", "from": 70000, "to": 80000, "step": 1000, "marks": [75000, 78675]}),
        ({"k": "numberline", "from": 0, "to": 10000, "step": 1000, "marks": [5000, 7906]}, {"k": "numberline", "from": 0, "to": 10000, "step": 1000, "marks": [5000, 7906]}),
        ({"k": "pvchart", "digits": 72315}, {"k": "numberline", "from": 72310, "to": 72320, "step": 1, "marks": [72315]}),
        ({"k": "numberline", "from": 30000, "to": 50000, "step": 1000, "marks": [34999, 35000, 45000, 46000]}, {"k": "numberline", "from": 30000, "to": 50000, "step": 1000, "marks": [34999, 35000, 45000, 46000]}),
        ({"k": "pvchart", "digits": 24555}, {"k": "numberline", "from": 20000, "to": 30000, "step": 1000, "marks": [24555, 25000]}),
        ({"k": "numberline", "from": 80000, "to": 100000, "step": 1000, "marks": [85000, 95000]}, {"k": "numberline", "from": 80000, "to": 100000, "step": 1000, "marks": [85000, 95000]}),
    ],
    "exit": [
        ({"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "marks": [45000, 46830]}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "marks": [45000, 46830]}),
        ({"k": "pvchart", "digits": 38472}, {"k": "numberline", "from": 38000, "to": 39000, "step": 100, "marks": [38472, 38500]}),
    ],
})
# ---- end best tools ----

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402,F401
_NB = lambda lo, hi, v: [NL_T(lo, hi, 1000, marks=[v, (lo + hi) // 2]), PV_T(v), {"k": "arrowcards", "n": v, "split": True}]
# decision 7: a partly worked We Do 1 (the I Do 1 type): the 2 multiples and halfway are written; students finish the stem
add_problem(L, "wedo", dict(wide=True, prompt="Round 67,300 to the nearest 10,000.", svg=RL(60000, 70000, 67300),
                            work=fr("Between 60,000 and 70,000. Halfway is 65,000.") + STEM, a="70,000; 70,000",
                            notes="Partly worked: the 2 multiples and halfway are written. Students say which multiple is closer and write the rounded number."),
            dict(intro="In this problem we finish the last step.", point="The 2 multiples (60,000 and 70,000) and halfway (65,000) are done. 67,300 is after halfway, so it is closer to 70,000.",
                 steps=["Read the first line: 60,000 and 70,000. Halfway 65,000.", "Find 67,300 on the line: after halfway.", "Students write 70,000 and 70,000."],
                 say="“The multiples and halfway are done. Is 67,300 before or after halfway?”", student="“67,300 is closer to 70,000. It rounds to 70,000.”",
                 ell="Frame: “67,300 is closer to ___.”", tier2="Count the thousand jumps: 7 to 60,000, 3 to 70,000.",
                 watch="Writing 67,000 or 60,000. Response: “Round to a multiple of 10,000. Before or after halfway?”",
                 stuck="Reteach the prerequisite: halfway. Fold a 60,000 to 70,000 strip in half: the fold is 65,000.", tools=[NL_T(60000, 70000, 1000, marks=[65000, 67300])]),
            _sup(["Make a floor line with tape: 60,000 at one end, 70,000 at the other.", "Stand on 67,300. Count the thousand steps to each end: 7 and 3.", "Fewer steps to 70,000."],
                 ["Number line 60,000 to 70,000 in 1,000s.", "Halfway, 65,000, is marked.", "67,300 is after halfway."],
                 "“67,300 is after halfway, so it is closer to 70,000.”", [NL_T(60000, 70000, 1000, marks=[65000, 67300])]),
            best=_NB(60000, 70000, 67300), tools=(PV_T(67300), NL_T(60000, 70000, 1000, marks=[65000, 67300])), at=0)
# decision 7: 3 ★ problems of one type in a row (round on a number line, the I Do 1 type): 32,442, 7,906 and a new 56,210; the chart problem 78,675 follows
move(L, "youdo", 2, 1)          # 7,906
add_problem(L, "youdo", dict(stars=1, wide=True, prompt="Round 56,210 to the nearest 10,000.", svg=RL(50000, 60000, 56210), work=STEM, a="60,000; 60,000"),
            dict(intro="In this problem we round 56,210 on a number line.", point="★ 56,210 is after halfway (55,000), so it is closer to 60,000.",
                 steps=["Name 50,000 and 60,000.", "Find halfway: 55,000.", "Say the stem."], tell="“Find halfway first.”", ell="Frame: “56,210 is closer to ___.”",
                 tier2="Count the big jumps.", watch="Writing 50,000 or 56,000. Response: “Before or after halfway? Round to a multiple of 10,000.”",
                 stuck="Reteach the prerequisite: halfway. Fold a 50,000 to 60,000 strip in half: the fold is 55,000.", tools=[NL_T(50000, 60000, 1000, marks=[56210])]),
            _sup(["Build 56,210: 5 ten thousands, 6 thousands.", "Count thousands to 50,000 (6) and to 60,000 (4)."], ["Number line 50,000 to 60,000. Mark halfway, 55,000.", "56,210 is after halfway."],
                 "“56,210 is closer to 60,000.”", [NL_T(50000, 60000, 1000, marks=[56210, 55000])]),
            best=_NB(50000, 60000, 56210), tools=(PV_T(56210), NL_T(50000, 60000, 1000, marks=[56210, 55000])), at=2)
_H = "Reteach the prerequisite: halfway. Fold a strip between the 2 multiples in half: the fold is halfway."
_M = "Reteach the prerequisite: the 2 multiples. Count in 10,000s on a number line and say the one before and the one after."
_C = "Reteach the prerequisite: the digit to the right. Put the number in a place value chart, shade the rounding column and ring the next digit."
fill_teacher(L, {
    "prereq": [("“Which 2 hundreds is 470 between? Where is halfway?”", _H), ("“Look at the thousands digit. What is the next thousand?”", None),
               ("“Count in 10,000s: 40,000, ...”", "Reteach the prerequisite: count in 10,000s with ten thousand counters.")],
    "ido": [(None, _M), (None, _C)],
    "wedo": [(None, None), ("“Is it before or after halfway? Halfway goes to the next multiple.”", _H), ("“Nearest 10,000: look at the thousands digit.”", _C),
             ("“Look at the thousands digit of each number.”", _H)],
    "youdo": [(None, _H), (None, _M), (None, None), (None, _C), (None, _C), (None, _H), (None, _C), (None, _H)],
    "exit": [("“Read it yourself. Name the 2 multiples and halfway.”", _H), ("“Read it yourself. Which digit do you look at each time?”", _C)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "round on a number line" problems
for _p in L["wedo"][2:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits
