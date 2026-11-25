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
        dict(wide=True, prompt="Tiny says: “To round 32,847 to the nearest 1,000, look at the 2.” Round it.", svg=nl(32000, 33000, 10, labels={0, 5, 10}, arrows=(32847,)),
             work=fr(RND("1,000")), a="33,000 (look at the hundreds: 8)", notes="To round to the nearest 1,000, look at the NEXT digit down: the hundreds, 8. 32,847 is past 32,500."),
    ],
    wedo=[
        dict(wide=True, prompt="Round 8,982,604 to the nearest 1,000,000.", svg=nl(8000000, 9000000, 10, labels={0, 5, 10}, arrows=(8982604,)), work=fr(RND("1,000,000")),
             a="9,000,000", notes="Previous 8,000,000, next 9,000,000. Look at the hundred thousands: 9. Past the midpoint 8,500,000."),
        dict(wide=True, prompt="Round 547,639 to the nearest:",
             svg=ans_table(["nearest 100", "nearest 1,000", "nearest 10,000", "nearest 100,000"]), work="",
             a="547,600; 548,000; 550,000; 500,000", notes="This is a test question. One number, 4 places. Each time: find the 2 multiples, then look at the next digit down."),
        dict(wide=True, prompt="Circle all the numbers that round to 38,000 (nearest 1,000).", work=choices(["37,500", "38,499", "38,500", "37,499", "38,050"]),
             a="37,500, 38,499 and 38,050", notes="Between 37,500 and 38,499. 37,500 is exactly halfway: it rounds up to 38,000. 38,500 rounds up to 39,000."),
        dict(wide=True, prompt="Round 65,000 to the nearest 10,000. Circle it.", work=mc(["60,000", "70,000", "65,000"]), a="b) 70,000",
             notes="65,000 is exactly halfway between 60,000 and 70,000. Halfway rounds up."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Round 46,372 to the nearest 1,000.", svg=nl(46000, 47000, 10, labels={0, 5, 10}, arrows=(46372,)), work=fr(RND("1,000")), a="46,000"),
        dict(stars=1, wide=True, prompt="Round 274,815 to the nearest 10,000.", svg=nl(270000, 280000, 10, labels={0, 5, 10}, arrows=(274815,)), work=fr(RND("10,000")), a="270,000"),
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
        dict(wide=True, prompt="Round 68,547.", work=frs(f"To the nearest 1,000: {W7}", f"To the nearest 10,000: {W7}"), a="69,000; 70,000"),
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
    route=["Round 427,241 to the nearest 10,000: 430,000.", "The same number to the nearest 100,000: 400,000.", "Fix Tiny: nearest 1,000 → look at the hundreds.",
           "The nearest 1,000,000 (new).", "One number to 4 places in a table.", "Halfway rounds up; which numbers round to ___?"],
    ido_watch=["<b>Looks at the thousands to round to 1,000:</b> “Look at the NEXT digit down.”", "<b>Writes 420,000 for 10,000:</b> “Is it past the midpoint?”"],
    talk="Partner A names the 2 multiples. Partner B finds the midpoint and says which one is closer. Both say the stem.",
    wedo_watch=["<b>Leaves out 37,500:</b> “Exactly halfway: up or down?”", "<b>Writes 65,000:</b> “Rounding gives a multiple of 10,000.”"],
    stuck="Forced choice: “420,000 or 430,000?” Then explain with the midpoint.",
    indep="Check every child's first ★ problem within 2 minutes. Underline the rounding digit, circle the next digit, sketch a line.",
    skip="Protect: 2 multiples, midpoint, closer one, the stem. Leave missing digits and the greatest number (★★★) until secure.",
    exits=["68,547: 69,000 and 70,000 (one number, 2 powers).", "4,712,300 → 5,000,000 with a reason."],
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
          stuck="Gate: if the 2 multiples are not secure, practise on a 200,000 to 300,000 line."),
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
        N("In this problem we check Tiny.", "To round to the nearest 1,000 we look at the next digit down, the hundreds: 8. 32,847 is past 32,500: 33,000.",
          ["Multiples: 32,000 and 33,000.", "Look at the hundreds: 8.", "8 is 5 or more: 33,000."], "Frame: “To round to the nearest 1,000, I look at the hundreds.”",
          "Underline the thousands, circle the hundreds.", "Looking at the 2 and writing 32,000. Response: “Look at the next digit down.”", tools=[NL(32000, 33000, 100)]),
    ],
    "wedo": [
        N("In this problem we round to a million.", "Look at the hundred thousands: 9. Past 8,500,000: 9,000,000.", ["Multiples: 8,000,000 and 9,000,000.", "Next digit: 9.", "Write 9,000,000."],
          "Frame: “8,982,604 is closer to 9,000,000.”", "Line from 8 to 9 million.", "Writing 8,000,000. Response: “Is it past the midpoint?”", tools=[NL(8000000, 9000000, 100000)]),
        N("In this problem we round one number 4 ways. This is a test question.", "Each place has its own 2 multiples: 547,600; 548,000; 550,000; 500,000.",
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
        N("In this problem we round to 10,000.", "Thousands 4: before 275,000: 270,000.", ["Multiples: 270,000 and 280,000.", "Thousands: 4.", "Write 270,000."], "Frame: “274,815 is closer to 270,000.”",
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
        N("In this problem we round one number 2 ways.", "69,000 and 70,000.", ["Look at the next digit each time."], "Read the question aloud.", "Read aloud; no prompting.",
          "Same answer both times. Note it.", reveals="Rounds one number to two powers."),
        N("In this problem we round to a million.", "Hundred thousands 7: 5,000,000.", ["Multiples: 4 and 5 million."], "Read the question aloud.", "Read aloud.",
          "Writing 4,000,000. Note it.", reveals="Rounds to the nearest million and justifies."),
    ],
})
