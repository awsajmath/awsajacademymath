"""G5 · Round any integer.
Sources: WRM Y6 Autumn Block 1 (Place value) Step 7 teaching slides, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). A number rounds to the multiple it is closer to on a number line: find the previous and next
multiple, mark the midpoint, choose the closer one (exactly halfway rounds up). To round to the nearest 1,000, look at
the NEXT digit down (the hundreds). Round to the nearest 10 up to the nearest 1,000,000; the same number rounds to
different answers for different powers of 10.
CCSS test type added (G4 NBT test Q5): round ONE 6-digit number to the nearest hundred, thousand, ten thousand and
hundred thousand (547,639), in We Do and You Do. Also practised: circle all that apply, multiple choice, True / False
with Explain, missing digit. Pictures are our own number lines with both multiples and the midpoint. Year build yb77."""
from lessons import SBOX
from defs._yb77 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, nl, wb, ans_table)

NL = lambda a, b, s: {"k": "numberline", "from": a, "to": b, "step": s, "labels": "all"}
RND = lambda what: f"Rounded to the nearest {what}: {wb(9)}"
W7 = wb(7)

WARM4 = [
    calc("9 × 6 =", "54", "Times tables", "fluency"),
    Wm(wq("Compare. Write &lt;, &gt; or =.", None, f"543 {SBOX} 554"), "&lt;", "543 ___ 554", "Compare", "this week"),
    calc("45,662 − 28,915 =", "16,747", "Subtraction", "this week"),
    Wm(wq("Round 46 to the nearest 10.", None, "{B}"), "50", "Round 46 to the nearest 10.", "Rounding", "earlier grade"),
]

L = dict(
    id="G5_Round_any_integer", warm_h=30, check_h=46,
    tools=["numberline", "pvchart"],
    grade="Grade 5",
    title="Round any integer",
    ican="I can round any whole number to the nearest 10, 100, 1,000 ... 1,000,000.",
    ccss="4.NBT.A.3, 5.NBT.A.1",
    wrm="WRM Year 6 · Autumn Block 1 · Step 7",
    prereq=[
        dict(q=wq("Round 3,404 to the nearest 100.", None, "{B}"), a="3,400", slide="Round 3,404 to the nearest 100."),
        dict(q=wq("Count in 10,000s.", None, "410,000 · 420,000 · {B}"), a="430,000", slide="Count in 10,000s: 410,000, 420,000, ___"),
        dict(q=wq("Find half.", None, "10,000 ÷ 2 = {B}"), a="5,000", slide="10,000 ÷ 2 = ___"),
    ],
    intro=dict(
        vocab=[("multiple", "a number in the count: 420,000, 430,000"), ("round", "swap for the nearest multiple"), ("midpoint", "halfway")],
        svg=nl(420000, 430000, 10, labels={0, 5, 10}, arrows=(427241,)),
        rule="427,241 is between 420,000 and 430,000. The midpoint is 425,000. 427,241 is past the midpoint, so it is closer to 430,000.",
        stem="The previous multiple of ___ is ___. The next multiple is ___. ___ rounded to the nearest ___ is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Round 427,241 to the nearest 10,000.", svg=nl(420000, 430000, 10, labels={0, 5, 10}, arrows=(427241,)), work=fr(RND("10,000")),
             a="430,000", notes="Previous 420,000, next 430,000, midpoint 425,000. 427,241 is past the midpoint: 430,000."),
        dict(wide=True, prompt="Round 427,241 to the nearest 100,000.", svg=nl(400000, 500000, 10, labels={0, 5, 10}, arrows=(427241,)), work=fr(RND("100,000")),
             a="400,000", notes="Previous 400,000, next 500,000, midpoint 450,000. 427,241 is before the midpoint: 400,000. A different answer from 10,000!"),
        dict(wide=True, prompt="Ahmed says: “To round 32,847 to the nearest 1,000, look at the 2.” Round it.", svg=nl(32000, 33000, 10, labels={0, 5, 10}, arrows=(32847,)),
             work=fr(RND("1,000")), a="33,000 (look at the hundreds: 8)", notes="To round to the nearest 1,000, look at the NEXT digit down: the hundreds, 8. 32,847 is past 32,500."),
    ],
    wedo=[
        dict(wide=True, prompt="Round 8,982,604 to the nearest 1,000,000.", svg=nl(8000000, 9000000, 10, labels={0, 5, 10}, arrows=(8982604,)), work=fr(RND("1,000,000")),
             a="9,000,000", notes="Previous 8,000,000, next 9,000,000. Look at the hundred thousands: 9. Past the midpoint 8,500,000."),
        dict(wide=True, prompt="Round 547,639 to the nearest:",
             svg=ans_table(["nearest 100", "nearest 1,000", "nearest 10,000", "nearest 100,000"]), work="",
             a="547,600; 548,000; 550,000; 500,000", notes="This is an assessment question. One number, 4 places. Each time: find the 2 multiples, then look at the next digit down."),
        dict(wide=True, prompt="Circle all the numbers that round to 38,000 (nearest 1,000).", work=choices(["37,500", "38,499", "38,500", "37,499", "38,050"]),
             a="37,500, 38,499 and 38,050", notes="Between 37,500 and 38,499. 37,500 is exactly halfway: it rounds up to 38,000. 38,500 rounds up to 39,000."),
        dict(wide=True, prompt="Round 65,000 to the nearest 10,000. Circle it.", work=mc(["60,000", "70,000", "65,000"]), a="b) 70,000",
             notes="65,000 is exactly halfway between 60,000 and 70,000. Halfway rounds up."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Round 46,372 to the nearest 1,000.", svg=nl(46000, 47000, 10, labels={0, 5, 10}, arrows=(46372,)), work=fr(RND("1,000")), a="46,000"),
        dict(stars=1, wide=True, prompt="Round 273,815 to the nearest 10,000.", svg=nl(270000, 280000, 10, labels={0, 5, 10}, arrows=(273815,)), work=fr(RND("10,000")), a="270,000"),
        dict(stars=1, prompt="Round 3,250,000 to the nearest 1,000,000.", work=fr(f"{wb(9)}"), a="3,000,000"),
        dict(stars=2, wide=True, prompt="Round 68,547 to the nearest:", svg=ans_table(["nearest 10", "nearest 100", "nearest 1,000", "nearest 10,000"]), work="",
             a="68,550; 68,500; 69,000; 70,000"),
        dict(stars=2, wide=True, prompt="Ali says: “428,513 rounded to the nearest 100,000 is 328,513.” Circle True or False. Explain.", work=TF + fr(f"It is {W7}."),
             a="False. 400,000. Rounding does not take away 100,000."),
        dict(stars=2, prompt="Which rounds to 500,000 (nearest 100,000)? Circle it.", work=mc(["449,999", "550,000", "512,300"]), a="c) 512,300"),
        dict(stars=3, prompt="It rounds to 14,000 (nearest 1,000). Write all the digits that work.", work=big(f"14,{SBOX}00"), a="0, 1, 2, 3 or 4"),
        dict(stars=3, prompt="Find the greatest whole number that rounds to 70,000 (nearest 10,000).", work=fr(f"{W7}"), a="74,999"),
    ],
    exit=[
        dict(wide=True, prompt="Round 34,682.", work=frs(f"To the nearest 1,000: {W7}", f"To the nearest 10,000: {W7}"), a="35,000; 30,000"),
        dict(wide=True, prompt="Round 4,712,300 to the nearest 1,000,000. Explain how you know.", work=fr(wb(9)), a="5,000,000: the hundred thousands digit is 7, past the midpoint."),
    ],
)
L["student_intro"] = "In this lesson we will round any whole number. We find the 2 multiples and choose the closer one."
finish_warm(L, WARM4, "A multiplication chart for box 1; a place value chart for box 2; the column method for box 3; a 40 to 50 number line for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 1 · Step 7 · Round any integer"
L["guide_url"] = ""
L["guide"] = guide(
    one="A number rounds to the multiple it is closer to on a number line: “The previous multiple of ___ is ___. The next multiple is ___. ___ rounded to the nearest ___ is ___.”",
    dnm="look at the NEXT digit down, not the rounding digit: nearest 1,000 → look at the hundreds. Exactly halfway rounds up. “Round down” keeps the lower multiple; it does not take away.",
    model="A number line with both multiples and the midpoint marked: “Which is it closer to?”",
    avoid="A digit rule with no number line; assuming the same number rounds the same way for every power of 10.",
    strands=["times tables (fluency)", "comparing (this week)", "subtraction (this week)", "rounding (earlier grade)"],
    checks=["3,404 → 3,400.", "410,000, 420,000, 430,000.", "10,000 ÷ 2 = 5,000."],
    gate="if children cannot name the 2 multiples either side of a number, stay there with a 200,000 to 300,000 line.",
    vocab=[("multiple", "a number in the count: 420,000, 430,000"), ("round", "swap for the nearest multiple"), ("midpoint", "halfway")],
    words=["“Which multiples of ___ is it between?”", "“Which is it closer to?”", "“Which column do we look at to round to the nearest ___?”",
           "“It is exactly halfway: which way do we round?”"],
    routine="Read it, mark the 2 multiples and the midpoint, say “closer to ___”, write the value, check with the next digit.",
    route=["Round 427,241 to the nearest 10,000: 430,000.", "The same number to the nearest 100,000: 400,000.", "Fix Ahmed: nearest 1,000 → look at the hundreds.", "We Do 1, partly worked: 563,180; the multiples and midpoint are found; students round to 560,000.",
           "The nearest 1,000,000 (new).", "One number to 4 places in a table.", "Halfway rounds up; which numbers round to ___?"],
    ido_watch=["<b>Looks at the thousands to round to 1,000:</b> “Look at the NEXT digit down.”", "<b>Writes 420,000 for 10,000:</b> “Is it past the midpoint?”"],
    talk="Partner A names the 2 multiples. Partner B finds the midpoint and says which one is closer. Both say the stem.",
    wedo_watch=["<b>Leaves out 37,500:</b> “Exactly halfway: up or down?”", "<b>Writes 65,000:</b> “Rounding gives a multiple of 10,000.”"],
    stuck="Forced choice: “420,000 or 430,000?” Then explain with the midpoint.",
    indep="Check every child's first ★ problem within 2 minutes. Underline the rounding digit, circle the next digit, sketch a line.",
    skip="Protect: 2 multiples, midpoint, closer one, the stem. Leave missing digits and the greatest number (★★★) until secure.",
    exits=["34,682: 35,000 and 30,000 (one number, 2 powers).", "4,712,300 → 5,000,000 with a reason."],
    show="Show 427,241 on a line: “Round it to the nearest 10,000 and the nearest 100,000. Why are the answers different?”",
    stems="“The previous multiple of ___ is ___.” “The next multiple of ___ is ___.” “___ is closer to ___ than ___.” “___ rounded to the nearest ___ is ___.”",
    support="Number lines, place value charts, highlighters for the rounding and next digits.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: multiple, round and midpoint.",
                      point="Rounding swaps a number for the nearest multiple. 427,241 sits between 420,000 and 430,000; it is past the midpoint 425,000, so 430,000 is closer.",
                      ell="Point to each end: “multiple.” Point halfway: “midpoint.” Move the arrow to the closer end: “round.” Students echo.",
                      student="“427,241 rounded to the nearest 10,000 is 430,000.” Choral, partner, alone.",
                      tier2="Draw the line, mark both multiples and the midpoint, then place the number.",
                      watch="Children who write 427,000. Response: “Is that a multiple of 10,000?”")

attach(L, {
    "prereq": [
        N("In this problem we round to 100.", "3,404 is between 3,400 and 3,500; tens 0: closer to 3,400.", ["Multiples: 3,400 and 3,500.", "Look at the tens: 0.", "Write 3,400."],
          "Frame: “3,404 rounded to the nearest 100 is 3,400.”", "Number line 3,400 to 3,500.", "Writing 3,500. Response: “Is it past 3,450?”", tools=[NL(3400, 3500, 10)]),
        N("In this problem we count in multiples of 10,000.", "Each step adds 1 ten thousand: 420,000, then 430,000.", ["Look at the ten thousands: 1, 2.", "Add 1: 3.", "Write 430,000."],
          "Frame: “The next multiple of 10,000 is 430,000.”", "Number line in 10,000s.", "Writing 421,000. Response: “Count in 10,000s.”", tools=[NL(400000, 450000, 10000)],
          stuck="Gate: if the 2 multiples are not secure, practice on a 200,000 to 300,000 line."),
        N("In this problem we halve 10,000.", "Half of 10 thousand is 5 thousand. We use it to find a midpoint: 420,000 + 5,000 = 425,000.", ["Half of 10 is 5.", "Write 5,000."], "Frame: “Half of 10,000 is 5,000.”",
          "Number line 0 to 10,000.", "Writing 500. Response: “Half of 10 thousand?”", tools=[NL(420000, 430000, 1000)]),
    ],
    "ido": [
        N("In this problem we round to 10,000.", "427,241 is past the midpoint 425,000, so it is closer to 430,000.", ["Multiples: 420,000 and 430,000.", "Midpoint: 425,000.", "Past it: 430,000."],
          "Frame: “427,241 is closer to 430,000.”", "Mark the multiples and midpoint on the line.", "Writing 427,000. Response: “Is that a multiple of 10,000?”",
          say="“Which multiples is it between? Which is it closer to?”", tools=[NL(420000, 430000, 1000)]),
        N("In this problem we round the same number to 100,000.", "Now the multiples are 400,000 and 500,000; the midpoint is 450,000. 427,241 is before it: 400,000.",
          ["Multiples: 400,000 and 500,000.", "Midpoint: 450,000.", "Before it: 400,000."], "Frame: “It rounds to a different number because ___.”", "Second line under the first.",
          "Writing 430,000 again. Response: “Which multiples of 100,000?”", tools=[NL(400000, 500000, 10000)]),
        N("In this problem we check Ahmed.", "To round to the nearest 1,000 we look at the next digit down, the hundreds: 8. 32,847 is past 32,500: 33,000.",
          ["Multiples: 32,000 and 33,000.", "Look at the hundreds: 8.", "8 is 5 or more: 33,000."], "Frame: “To round to the nearest 1,000, I look at the hundreds.”",
          "Underline the thousands, circle the hundreds.", "Looking at the 2 and writing 32,000. Response: “Look at the next digit down.”", tools=[NL(32000, 33000, 100)]),
    ],
    "wedo": [
        N("In this problem we round to a million.", "Look at the hundred thousands: 9. Past 8,500,000: 9,000,000.", ["Multiples: 8,000,000 and 9,000,000.", "Next digit: 9.", "Write 9,000,000."],
          "Frame: “8,982,604 is closer to 9,000,000.”", "Line from 8 to 9 million.", "Writing 8,000,000. Response: “Is it past the midpoint?”", tools=[NL(8000000, 9000000, 100000)]),
        N("In this problem we round one number 4 ways. This is an assessment question.", "Each place has its own 2 multiples: 547,600; 548,000; 550,000; 500,000.",
          ["Hundred: look at the tens (3): 547,600.", "Thousand: hundreds (6): 548,000.", "Ten thousand: thousands (7): 550,000.", "Hundred thousand: TTh (4): 500,000."],
          "Frame: “___ rounded to the nearest ___ is ___.”", "Place value chart; circle the next digit each time.", "Writing 540,000 for ten thousand. Response: “Look at the thousands: 7.”",
          tools=[{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "547639"}]),
        N("In this problem we circle all that round to 38,000.", "From 37,500 up to 38,499 round to 38,000: 37,500, 38,499, 38,050.", ["Find the range: 37,500 to 38,499.", "Check each.", "Circle 3."],
          "Frame: “37,500 is halfway, so it rounds up.”", "Line 37,000 to 39,000.", "Leaving out 37,500. Response: “Halfway rounds up.”", tools=[NL(37000, 39000, 500)]),
        N("In this problem the number is exactly halfway.", "65,000 is halfway between 60,000 and 70,000: halfway rounds up to 70,000.", ["Multiples: 60,000 and 70,000.", "Halfway.", "Round up: b)."],
          "Frame: “Halfway rounds up.”", "Number line.", "Circling 65,000. Response: “Is 65,000 a multiple of 10,000?”", tools=[NL(60000, 70000, 1000)]),
    ],
    "youdo": [
        N("In this problem we round to 1,000.", "Hundreds 3: before the midpoint: 46,000.", ["Multiples: 46,000 and 47,000.", "Hundreds: 3.", "Write 46,000."], "Frame: “46,372 is closer to 46,000.”",
          "Number line.", "Writing 47,000. Response: “Is it past 46,500?”", tell="“Look at the next digit down.”", tools=[NL(46000, 47000, 100)]),
        N("In this problem we round to 10,000.", "Thousands 3: before 275,000: 270,000.", ["Multiples: 270,000 and 280,000.", "Thousands: 3.", "Write 270,000."], "Frame: “273,815 is closer to 270,000.”",
          "Number line.", "Writing 280,000. Response: “Is it past the midpoint?”", tell="“Find the midpoint first.”", tools=[NL(270000, 280000, 1000)]),
        N("In this problem we round to a million.", "Hundred thousands 2: 3,000,000.", ["Multiples: 3,000,000 and 4,000,000.", "Next digit: 2.", "Write 3,000,000."], "Frame: “3,250,000 is closer to 3,000,000.”",
          "Line 3 to 4 million.", "Writing 3,300,000. Response: “Is that a multiple of 1,000,000?”", tell="“The answer is a multiple of 1,000,000.”", tools=[NL(3000000, 4000000, 100000)]),
        N("In this problem we round one number 4 ways.", "★★ 68,550; 68,500; 69,000; 70,000.", ["Ten: ones 7: 68,550.", "Hundred: tens 4: 68,500.", "Thousand: hundreds 5: 69,000.", "Ten thousand: thousands 8: 70,000."],
          "Frame: “___ rounded to the nearest ___ is ___.”", "Place value chart.", "Writing 68,600 for hundred. Response: “Look at the tens: 4.”", tell="“Each time, look at the next digit down.”",
          tools=[{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "68547"}]),
        N("In this problem we check Ali.", "★★ Rounding gives the nearest multiple; it does not take away 100,000. 400,000.", ["Multiples: 400,000 and 500,000.", "Before 450,000.", "Circle False. Write 400,000."],
          "Frame: “Round down keeps the lower multiple.”", "Number line.", "Agreeing with Ali. Response: “Is 328,513 a multiple of 100,000?”", tell="“The answer is a multiple.”",
          tools=[NL(400000, 500000, 10000)]),
        N("In this problem we choose a number.", "★★ 450,000 to 549,999 round to 500,000: only 512,300.", ["Check 449,999: 400,000.", "550,000: 600,000.", "512,300: 500,000."],
          "Frame: “512,300 rounds to 500,000.”", "Line 400,000 to 600,000.", "Circling 550,000. Response: “Halfway rounds up.”", tell="“Check each one.”", tools=[NL(400000, 600000, 50000)]),
        N("In this problem we find missing digits.", "★★★ 14,_00 rounds to 14,000 when the hundreds are 0 to 4.", ["Multiples: 14,000 and 15,000.", "Midpoint 14,500.", "Digits 0 to 4."],
          "Frame: “The hundreds digit must be less than 5.”", "Number line.", "Including 5. Response: “14,500 is halfway: it rounds up.”", tell="“Find every digit.”",
          reveals="Reasons backwards from a rounded value. Skip if overloaded.", tools=[NL(14000, 15000, 100)]),
        N("In this problem we find the greatest number.", "★★★ 75,000 rounds up to 80,000, so the greatest is 74,999.", ["Midpoint of 70,000 and 80,000: 75,000.", "75,000 rounds up.", "So 74,999."],
          "Frame: “74,999 is just before the midpoint.”", "Number line.", "Writing 75,000. Response: “Halfway rounds up.”", tell="“Think about the midpoint.”",
          reveals="Uses the halfway rule. Skip if overloaded.", tools=[NL(70000, 80000, 1000)]),
    ],
    "exit": [
        N("In this problem we round one number 2 ways.", "Nearest 1,000: hundreds 6, so 35,000. Nearest 10,000: thousands 4, so 30,000.", ["Look at the next digit each time."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 35,000 for both. Note it.", reveals="Rounds one number to two powers.", tools=[NL(34000, 35000, 100), NL(30000, 40000, 1000)]),
        N("In this problem we round to a million.", "Hundred thousands 7: 5,000,000.", ["Multiples: 4 and 5 million."], "Read the question aloud.", "Read aloud.",
          "Writing 4,000,000. Note it.", reveals="Rounds to the nearest million and justifies.", tools=[NL(4000000, 5000000, 100000)]),
    ],
})


# ---------- 26 Nov: Visual / concrete support card on every problem + warm-up guides (QA qw6 part 4)
from lessons import _gd as _gd26
def _S(c, v, s, t, i=None):
    return dict(concrete=c, visual=v, say=s, tools=t, **({"ideas": i} if i else {}))
def _R(n, lo, hi, ans, what):
    mid = (lo + hi) // 2
    return _S(["Make a floor number line with tape. Put a card at each end: " + f"{lo:,} and {hi:,}.", f"Put a card at the midpoint: {mid:,}.",
               f"Stand on {n:,}. Which end is closer? Walk to it: {ans}."],
              [f"Draw a line from {lo:,} to {hi:,}. Mark the midpoint {mid:,}.", f"Mark {n:,} with an arrow.", f"Circle the closer end: {ans}."],
              f"“{n:,} is closer to {ans} than to the other multiple of {what}.”", [NL(lo, hi, (hi - lo) // 10) | {"marks": [mid, n]}])
PVR = lambda d, cols: {"k": "pvchart", "digits": d, "cols": cols}
_SUP = {
    "prereq": [
        _R(3404, 3400, 3500, "3,400", "100"),
        _S(["Count along a floor line in 10,000 steps: 410,000, 420,000, 430,000."], ["Number line in 10,000s. Write the next one."], "“Each step is 10 thousand.”", [NL(400000, 450000, 10000)]),
        _S(["Take 10 thousand-cubes (or 10 cards of 1,000).", "Share them into 2 equal groups: 5 each = 5,000."], ["Bar of 10,000 in 2 equal parts: 5,000 each."], "“Half of 10 thousand is 5 thousand.”",
           [{"k": "barmodel", "mode": "share", "total": 10000, "groups": 2, "each": 5000}]),
    ],
    "ido": [
        _R(427241, 420000, 430000, "430,000", "10,000"),
        _R(427241, 400000, 500000, "400,000", "100,000"),
        _R(32847, 32000, 33000, "33,000", "1,000"),
    ],
    "wedo": [
        _R(8982604, 8000000, 9000000, "9,000,000", "1,000,000"),
        _S(["Put 547,639 on a place value chart with counters.", "For each place, cover the digits to its right and look at the next digit down.", "547,600; 548,000; 550,000; 500,000."],
           ["Draw 4 short number lines, one for each place.", "Mark the 2 multiples, the midpoint and 547,639 on each."], "“Each time: 2 multiples, then the next digit down.”",
           [PVR("547639", ["HTh", "TTh", "Th", "H", "T", "O"]), NL(547000, 548000, 100)]),
        _S(["Floor line from 37,000 to 39,000 with 37,500 and 38,500 marked.", "Put each number card on the line. Which are between 37,500 and 38,499?"], ["Shade the part of the line that rounds to 38,000."],
           "“Halfway rounds up.”", [NL(37000, 39000, 500) | {"marks": [37499, 37500, 38050, 38499, 38500]}]),
        _R(65000, 60000, 70000, "70,000 (halfway rounds up)", "10,000"),
    ],
    "youdo": [
        _R(46372, 46000, 47000, "46,000", "1,000"),
        _R(273815, 270000, 280000, "270,000", "10,000"),
        _R(3250000, 3000000, 4000000, "3,000,000", "1,000,000"),
        _S(["Put 68,547 on a place value chart.", "For each place, cover the digits to its right; look at the next digit down.", "68,550; 68,500; 69,000; 70,000."],
           ["Draw 4 short number lines with the 2 multiples and the midpoint."], "“Each time, look at the next digit down.”", [PVR("68547", ["TTh", "Th", "H", "T", "O"]), NL(68500, 68600, 10)]),
        _R(428513, 400000, 500000, "400,000", "100,000"),
        _S(["Floor line from 400,000 to 600,000 with 450,000 and 550,000 marked.", "Put each card on the line. Only 512,300 is between them."], ["Shade 450,000 to 549,999."],
           "“Which numbers round to 500,000?”", [NL(400000, 600000, 50000) | {"marks": [449999, 512300, 550000]}]),
        _S(["Floor line 14,000 to 15,000 in hundreds.", "Try 14,000, 14,100 ... 14,900. Which are before 14,500?"], ["Shade 14,000 to 14,400."], "“Before the midpoint rounds down.”",
           [NL(14000, 15000, 100) | {"marks": [14500]}]),
        _S(["Floor line 70,000 to 80,000 with 75,000 marked.", "75,000 rounds up. Step back 1: 74,999."], ["Mark 75,000 and 74,999."], "“Halfway rounds up, so the greatest is just before it.”",
           [NL(70000, 80000, 1000) | {"marks": [74999, 75000]}]),
    ],
    "exit": [
        _S(["Put 34,682 on a place value chart.", "Nearest 1,000: look at the hundreds (6): 35,000.", "Nearest 10,000: look at the thousands (4): 30,000."], ["Draw 2 short number lines with the midpoints 34,500 and 35,000."],
           "“Same number, different multiples.”", [NL(34000, 35000, 100) | {"marks": [34500, 34682]}, NL(30000, 40000, 1000) | {"marks": [34682, 35000]}]),
        _R(4712300, 4000000, 5000000, "5,000,000", "1,000,000"),
    ],
}
for _k, _rows in _SUP.items():
    assert len(_rows) == len(L[_k]), (_k, len(_rows), len(L[_k]))
    for _p, _s in zip(L[_k], _rows):
        _p["guide"] = _p["guide"] + _gd26(support=_s)
L["warm4_guides"] = [
    _gd26(intro="In this box we multiply 9 by 6.", steps=["10 × 6 = 60.", "Take away one 6: 54."], point="9 sixes is 10 sixes take away 1 six.",
          ell="Frame: “9 times 6 is ___.”", tier2="Multiplication chart, column 6.", watch="Writing 56 or 45. Response: “10 sixes take away 1 six.”", tools=[{"k": "multchart", "col": 6, "hit": [9, 6]}],
          support=_S(["Make 10 rows of 6 counters: 60.", "Take away 1 row: 54."], ["Draw a 9 by 6 array."], "“1 six less than 60.”", [{"k": "array", "rows": 9, "cols": 6}])),
    _gd26(intro="In this box we compare 543 and 554.", steps=["Hundreds: 5 and 5, the same.", "Tens: 4 and 5.", "4 tens is less: 543 < 554."], point="We compare from the greatest place; the first place that is different decides.",
          ell="Frame: “543 is less than 554.”", tier2="Base-10 blocks.", watch="Writing > because 3 < 4 in the ones. Response: “Start with the hundreds.”",
          tools=[{"k": "compare", "a": 543, "b": 554}],
          support=_S(["Build 543 and 554 with base-10.", "Same hundreds. Compare the tens: 4 rods and 5 rods."], ["Number line 540 to 560: mark both."], "“Start at the greatest place.”",
                     [{"k": "compare", "a": 543, "b": 554}, NL(540, 560, 2) | {"marks": [543, 554]}])),
    _gd26(intro="In this box we subtract 28,915 from 45,662.", steps=["Line up the places.", "Exchange where the top digit is smaller.", "16,747."],
          point="When a place has too few, we exchange 1 from the next place for 10.", ell="Frame: “45,662 take away 28,915 is ___.”", tier2="Place value counters.",
          watch="Writing 23,253 (took the smaller digit from the bigger). Response: “Top minus bottom. Exchange.”", tools=[{"k": "column", "op": "-", "a": "45,662", "b": "28,915"}],
          support=_S(["Make 45,662 with place value counters.", "Exchange where needed. Take away 28,915.", "Count: 16,747."], ["Number line: count on from 28,915 to 29,000 (85), to 45,000 (16,000), to 45,662 (662)."],
                     "“Count on to find the difference.”", [{"k": "pvchart", "digits": "45,662", "cols": ["TTh", "Th", "H", "T", "O"]}])),
    _gd26(intro="In this box we round 46 to the nearest 10.", steps=["46 is between 40 and 50.", "The midpoint is 45.", "46 is past it: 50."], point="46 is closer to 50 than to 40.",
          ell="Frame: “46 rounds to ___.”", tier2="Number line 40 to 50.", watch="Writing 40. Response: “Is 46 past 45?”", tools=[NL(40, 50, 1) | {"marks": [45, 46]}],
          support=_S(["Floor line 40 to 50. Stand on 46.", "Count steps to 40 (6) and to 50 (4): 50 is closer."], ["Mark 40, 45, 50 and 46."], "“Which ten is closer?”", [NL(40, 50, 1) | {"marks": [45, 46]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):
    _w["guide"] = _g
L["prereq"] = [L["prereq"][i] for i in (1, 0, 2)]   # the wide check box prints first: make it Check A

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# numberline zoomline pvchart (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6}, {"k": "areamodel", "a": 6, "b": 9, "split": [[6], [5, 4]]}],
        [{"k": "compare", "a": 543, "b": 554}, {"k": "numberline", "from": 540, "to": 560, "step": 2, "labels": "all", "marks": [543, 554]}],
        [{"k": "column", "op": "-", "a": "45,662", "b": "28,915"}, {"k": "pvchart", "digits": "45,662", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "open": True, "from": 16747, "to": 45662, "jumps": [[45662, 16747, "−28,915"]]}],
        [{"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "all", "marks": [45, 46]}, {"k": "zoomline", "n": "46", "round": "10"}, {"k": "pvchart", "digits": "46", "cols": ["T", "O"]}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 400000, "to": 450000, "step": 10000, "labels": "all"}, {"k": "pvchart", "digits": "420,000", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "countingstick", "step": 10000, "from": 400000, "ask": 3}],
        [{"k": "numberline", "from": 3400, "to": 3500, "step": 10, "labels": "all"}, {"k": "zoomline", "n": "3,404", "round": "100"}, {"k": "pvchart", "digits": "3,404", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "numberline", "from": 420000, "to": 430000, "step": 1000, "labels": "all"}, {"k": "pvchart", "digits": "10,000", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
    ],
    "ido": [
        [{"k": "numberline", "from": 420000, "to": 430000, "step": 1000, "labels": "all"}, {"k": "zoomline", "n": "427,241", "round": "10000"}, {"k": "pvchart", "digits": "427,241", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}],
        [{"k": "numberline", "from": 400000, "to": 500000, "step": 10000, "labels": "all"}, {"k": "zoomline", "n": "427,241", "round": "100000"}, {"k": "pvchart", "digits": "427,241", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}],
        [{"k": "numberline", "from": 32000, "to": 33000, "step": 100, "labels": "all"}, {"k": "zoomline", "n": "32,847", "round": "1000"}, {"k": "pvchart", "digits": "32,847", "cols": ["TTh", "Th", "H", "T", "O"]}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 8000000, "to": 9000000, "step": 100000, "labels": "all"}, {"k": "zoomline", "n": "8,982,604", "round": "1000"}, {"k": "pvchart", "digits": "8,982,604", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}],
        [{"k": "numberline", "from": 547000, "to": 548000, "step": 100, "labels": "all"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "547639"}, {"k": "arrowcards", "n": "547639"}],
        [{"k": "numberline", "from": 37000, "to": 39000, "step": 500, "labels": "all"}, {"k": "numberline", "from": 37000, "to": 39000, "step": 500, "labels": "all", "marks": [37499, 37500, 38050, 38499, 38500]}],
        [{"k": "numberline", "from": 60000, "to": 70000, "step": 1000, "labels": "all"}, {"k": "zoomline", "n": "65,000", "round": "10000"}, {"k": "pvchart", "digits": "65,000", "cols": ["TTh", "Th", "H", "T", "O"]}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 46000, "to": 47000, "step": 100, "labels": "all"}, {"k": "zoomline", "n": "46,372", "round": "1000"}, {"k": "pvchart", "digits": "46,372", "cols": ["TTh", "Th", "H", "T", "O"]}],
        [{"k": "numberline", "from": 270000, "to": 280000, "step": 1000, "labels": "all"}, {"k": "zoomline", "n": "273,815", "round": "10000"}, {"k": "pvchart", "digits": "273,815", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}],
        [{"k": "numberline", "from": 3000000, "to": 4000000, "step": 100000, "labels": "all"}, {"k": "zoomline", "n": "3,250,000", "round": "1000"}, {"k": "pvchart", "digits": "3,250,000", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}],
        [{"k": "numberline", "from": 68500, "to": 68600, "step": 10, "labels": "all"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "68547"}, {"k": "arrowcards", "n": "68547"}],
        [{"k": "numberline", "from": 400000, "to": 500000, "step": 10000, "labels": "all"}, {"k": "numberline", "from": 400000, "to": 500000, "step": 10000, "labels": "all", "marks": [450000, 428513]}],
        [{"k": "numberline", "from": 400000, "to": 600000, "step": 50000, "labels": "all"}, {"k": "numberline", "from": 400000, "to": 600000, "step": 50000, "labels": "all", "marks": [449999, 512300, 550000]}],
        [{"k": "numberline", "from": 14000, "to": 15000, "step": 100, "labels": "all"}, {"k": "numberline", "from": 14000, "to": 15000, "step": 100, "labels": "all", "marks": [14500]}],
        [{"k": "numberline", "from": 70000, "to": 80000, "step": 1000, "labels": "all"}, {"k": "numberline", "from": 70000, "to": 80000, "step": 1000, "labels": "all", "marks": [74999, 75000]}],
    ],
    "exit": [
        [{"k": "numberline", "from": 34000, "to": 35000, "step": 100, "labels": "all"}, {"k": "zoomline", "n": "34,682", "round": "1000"}, {"k": "pvchart", "digits": "34,682", "cols": ["TTh", "Th", "H", "T", "O"]}],
        [{"k": "numberline", "from": 4000000, "to": 5000000, "step": 100000, "labels": "all"}, {"k": "zoomline", "n": "4,712,300", "round": "1000"}, {"k": "pvchart", "digits": "4,712,300", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 54, "rows": 6}, {"k": "array", "rows": 9, "cols": 6}),
        ({"k": "compare", "a": 543, "b": 554}, {"k": "numberline", "from": 540, "to": 560, "step": 2, "labels": "all", "marks": [543, 554]}),
        ({"k": "pvchart", "digits": "45,662", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "open": True, "from": 16747, "to": 45662, "jumps": [[45662, 16747, "−28,915"]]}),
        ({"k": "pvchart", "digits": "46", "cols": ["T", "O"]}, {"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "all", "marks": [45, 46]}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": "420,000", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 400000, "to": 450000, "step": 10000, "labels": "all"}),
        ({"k": "pvchart", "digits": "3,404", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 3400, "to": 3500, "step": 10, "labels": "all", "marks": [3450, 3404]}),
        ({"k": "barmodel", "mode": "share", "total": 10000, "groups": 2, "each": 5000}, {"k": "numberline", "from": 420000, "to": 430000, "step": 1000, "labels": "all"}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "427,241", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 420000, "to": 430000, "step": 1000, "labels": "all", "marks": [425000, 427241]}),
        ({"k": "pvchart", "digits": "427,241", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 400000, "to": 500000, "step": 10000, "labels": "all", "marks": [450000, 427241]}),
        ({"k": "pvchart", "digits": "32,847", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 32000, "to": 33000, "step": 100, "labels": "all", "marks": [32500, 32847]}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "8,982,604", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 8000000, "to": 9000000, "step": 100000, "labels": "all", "marks": [8500000, 8982604]}),
        ({"k": "pvchart", "digits": "547639", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 547000, "to": 548000, "step": 100, "labels": "all"}),
        ({"k": "numberline", "from": 37000, "to": 39000, "step": 500, "labels": "all", "marks": [37499, 37500, 38050, 38499, 38500]}, {"k": "numberline", "from": 37000, "to": 39000, "step": 500, "labels": "all"}),
        ({"k": "pvchart", "digits": "65,000", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 60000, "to": 70000, "step": 1000, "labels": "all", "marks": [65000, 65000]}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "46,372", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 46000, "to": 47000, "step": 100, "labels": "all", "marks": [46500, 46372]}),
        ({"k": "pvchart", "digits": "273,815", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 270000, "to": 280000, "step": 1000, "labels": "all", "marks": [275000, 273815]}),
        ({"k": "pvchart", "digits": "3,250,000", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 3000000, "to": 4000000, "step": 100000, "labels": "all", "marks": [3500000, 3250000]}),
        ({"k": "pvchart", "digits": "68547", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 68500, "to": 68600, "step": 10, "labels": "all"}),
        ({"k": "numberline", "from": 400000, "to": 500000, "step": 10000, "labels": "all", "marks": [450000, 428513]}, {"k": "numberline", "from": 400000, "to": 500000, "step": 10000, "labels": "all"}),
        ({"k": "numberline", "from": 400000, "to": 600000, "step": 50000, "labels": "all", "marks": [449999, 512300, 550000]}, {"k": "numberline", "from": 400000, "to": 600000, "step": 50000, "labels": "all"}),
        ({"k": "numberline", "from": 14000, "to": 15000, "step": 100, "labels": "all", "marks": [14500]}, {"k": "numberline", "from": 14000, "to": 15000, "step": 100, "labels": "all"}),
        ({"k": "numberline", "from": 70000, "to": 80000, "step": 1000, "labels": "all", "marks": [74999, 75000]}, {"k": "numberline", "from": 70000, "to": 80000, "step": 1000, "labels": "all"}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "34,682", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 34000, "to": 35000, "step": 100, "labels": "all", "marks": [34500, 34682]}),
        ({"k": "pvchart", "digits": "4,712,300", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 4000000, "to": 5000000, "step": 100000, "labels": "all", "marks": [4500000, 4712300]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402

# decision 7: a partly worked We Do 1 (the I Do 1 type): the 2 multiples and the midpoint are found; students round
_line = {"k": "numberline", "from": 560000, "to": 570000, "step": 1000, "labels": "all", "marks": [565000, 563180]}
add_problem(L, "wedo", dict(wide=True, prompt="Round 563,180 to the nearest 10,000.", svg=nl(560000, 570000, 10, labels={0, 5, 10}, arrows=(563180,)),
                            work=fr("Multiples: 560,000 and 570,000. Midpoint: 565,000.") + fr(RND("10,000")), a="560,000",
                            notes="Partly worked: the 2 multiples and the midpoint are found. Students decide which multiple is closer and write it."),
            dict(intro="In this problem we finish the last step.", point="563,180 is between 560,000 and 570,000. It is before the midpoint 565,000, so it is closer to 560,000.",
                 steps=["Read the done part: multiples 560,000 and 570,000, midpoint 565,000.", "Is 563,180 before or past the midpoint? Before.", "Students write 560,000."],
                 say="“The multiples and the midpoint are found. Is the arrow before or past 565,000? Which multiple is closer?”", student="“563,180 rounded to the nearest 10,000 is 560,000.”",
                 ell="Frame: “___ is closer to ___.”", tier2="Point to the midpoint on the line. Move a finger from the arrow to each end.",
                 watch="Writing 570,000 or 563,000. Response: “Is it past the midpoint? Is 563,000 a multiple of 10,000?”",
                 stuck="Reteach the prerequisite: before or past the midpoint. On a 0 to 10 line, is 3 before or past 5? It is closer to 0.", tools=[NL(560000, 570000, 1000)]),
            _R(563180, 560000, 570000, "560,000", "10,000"),
            best=[_line, {"k": "pvchart", "digits": "563,180", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}],
            tools=({"k": "pvchart", "digits": "563,180", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, _line), at=0)
# decision 7: the first 3 You Do problems are already ★ "Round to the nearest ___" (46,372; 273,815; 3,250,000)
_M = "Reteach the prerequisite: the 2 multiples either side. On a 200,000 to 300,000 line, find the multiples of 10,000 next to 237,000."
_P = "Reteach the prerequisite: before or past the midpoint. On a 0 to 10 line, 3 is before 5 and 7 is past 5."
_N = "Reteach the prerequisite: the next digit down. Underline the rounding place in a chart, then circle the digit to its right."
_H = "Reteach the prerequisite: halfway rounds up. On a 60 to 70 line, 65 is halfway: it rounds up to 70."
fill_teacher(L, {
    "prereq": [("“Which multiples of 100? Is it past 3,450?”", _P), ("“Count in 10,000s.”", None), ("“Half of 10 thousand?”", "Reteach the prerequisite: half of 10 is 5. Show 10 counters in 2 equal groups.")],
    "ido": [(None, _M), ("“Which multiples of 100,000? Where is the midpoint now?”", _M), ("“To round to the nearest 1,000, which digit do we look at?”", _N)],
    "wedo": [(None, None), ("“Is it past the midpoint 8,500,000?”", _P), ("“Each time, find the 2 multiples. Look at the next digit down.”", _N),
             ("“Which numbers are closer to 38,000? Halfway rounds up.”", _H), ("“65,000 is exactly halfway. Up or down?”", _H)],
    "youdo": [(None, _P), (None, _P), (None, _M), (None, _N), (None, _M), (None, _H), (None, _H), (None, _H)],
    "exit": [("“Read it yourself. Look at the next digit each time.”", _N), ("“Read it yourself. Is it past the midpoint?”", _P)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Round to the nearest ___" problems
