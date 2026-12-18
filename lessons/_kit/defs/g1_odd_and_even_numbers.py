"""G1 · Odd and even numbers.
Sources: WRM Y2 Spring Block 2 Step 12 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: counters in columns of 2 (a
ten frame turned on its side), each pair in a dashed loop, the counter with no partner in red; loose counters for
students to loop in pairs; a 1 to 30 square with the even numbers shaded."""
import svg
from lessons import BOX, SBOX, _gd, coins_svg
from defs._yb07 import (w4, fr, big, choices, vis, warm_guide, guide_url, TF, OE, pairs, loose, label)
from defs._g2_mult import hsq


def CT(n):
    return {"k": "counters", "n": n, "rows": 2}


def HS(n=30):
    return {"k": "hundred", "end": 100, "multiples": 2, "window": [1, n]}


W4, WARM = w4([
    dict(q=big("10 × 3 = {B}"), a="30", slide="10 × 3 = ___", strand="Times tables", when="last week", calc=True),
    dict(q=f'Circle the time.{vis(svg.clock(6, 30, r=58))}{choices(["6 o’clock", "half past 6"])}', a="half past 6",
         slide="Circle the time: 6 o’clock or half past 6?", strand="Time", when="last term"),
    dict(q=f'Count the money.{vis(coins_svg([10, 10, 5, 1], grade="Grade 1"))}<p class="big">{SBOX} dirhams</p>', a="26 dirhams",
         slide="10 dh, 10 dh, 5 dh and 1 dh. How many dirhams?", strand="Money", when="last term"),
    dict(q=big("15 − 7 = {B}"), a="8", slide="15 − 7 = ___", strand="Subtract", when="fluency", calc=True),
])

L = dict(
    id="G1_Odd_and_even_numbers", warm_h=30, check_h=46,
    tools=["counters", "tenframe", "hundred", "numbertrack"],
    grade="Grade 1",
    title="Odd and even numbers",
    ican="I can tell if a number is odd or even.",
    ccss="2.OA.C.3",
    wrm="WRM Year 2 · Spring Block 2 · Step 12",
    warm_domains=["Times tables", "Time", "Money", "Subtract"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=big("2 + 2 + 2 = {B}"), a="6", slide="2 + 2 + 2 = ___", calc=True),
        dict(q=big("4 + 4 = {B}"), a="8", slide="4 + 4 = ___", calc=True),
        dict(q=f'Circle the ones digit.<p class="big">47</p>{choices([4, 7])}', a="7", slide="47. Which digit is the ones digit?"),
    ],
    intro=dict(
        vocab=[("even", "groups of 2, none left over"), ("odd", "groups of 2, 1 left over"), ("left over", "has no partner")],
        svg=svg.side_by_side(label(pairs(6), "6 is even", 24), label(pairs(7), "7 is odd", 24), gap=60),
        rule="Make groups of 2. None left over: even. 1 left over: odd. Even numbers end in 0, 2, 4, 6 or 8.",
        stem="___ is even because it makes groups of 2 with none left over.",
    ),
    ido=[
        dict(prompt="Make groups of 2. Is 12 odd or even?", svg=pairs(12), work=OE, a="even",
             notes="DO: Point to each loop: “a group of 2.” Count: 2, 4, 6, 8, 10, 12. ASK: “Is 1 left over?” (No.) SAY: “12 is even because it makes groups of 2 with none left over.”"),
        dict(prompt="Make groups of 2. Is 13 odd or even?", svg=pairs(13), work=OE, a="odd",
             notes="DO: Count the pairs. Point to the red counter. SAY: “This counter has no partner. 1 left over. 13 is odd.”"),
        dict(wide=True, prompt="The even numbers are shaded. Is 38 odd or even?", svg=hsq(40, shade=list(range(2, 41, 2)), cell=40), work=OE, a="even",
             notes="ASK: “Look at the shaded numbers. What do their ones digits have?” (0, 2, 4, 6, 8.) SAY: “38 ends in 8. It is even. Only the ones digit tells us.”"),
    ],
    wedo=[
        dict(prompt="Draw loops round pairs. Is 9 odd or even?", svg=loose(9, per_row=5), work=OE, a="odd",
             notes="Partners loop 2 at a time. ASK: “Is 1 left over?” (Yes.) “So 9 is ___.” (odd.)"),
        dict(prompt="Make groups of 2. Is 16 odd or even?", svg=pairs(16), work=OE, a="even",
             notes="Count in 2s together. ASK: “Any left over?” Students say the stem."),
        dict(prompt="Circle the odd numbers.", work=choices([5, 10, 13, 22, 27]), a="5, 13 and 27",
             notes="ASK: “What is the ones digit of 13?” (3.) “Odd numbers end in 1, 3, 5, 7 or 9.”"),
        dict(prompt="Dalal says 70 is odd. Circle True or False.", work=TF, a="False: 70 is even",
             notes="ASK: “What is the ones digit?” (0.) “Share 70 into 2 equal groups: 35 and 35. None left over: even.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Is 8 odd or even?", svg=pairs(8), work=OE, a="even"),
        dict(stars=1, prompt="Is 11 odd or even?", svg=pairs(11), work=OE, a="odd"),
        dict(stars=1, prompt="Draw loops round pairs. Is 10 odd or even?", svg=loose(10, per_row=5), work=OE, a="even"),
        dict(stars=2, prompt="Circle the even numbers.", work=choices([12, 15, 26, 31, 40]), a="12, 26 and 40"),
        dict(stars=2, prompt="Is 45 odd or even?", work=big("45") + fr(f'The ones digit is {BOX}') + OE, a="5 · odd"),
        dict(stars=2, prompt="Write the next 2 even numbers.", work=big("14, 16, {B}, {B}"), a="18, 20"),
        dict(stars=3, prompt="The tens digit is hidden. Is it odd or even?", work=big("?6") + OE, a="even (the ones digit is 6)"),
        dict(stars=3, prompt="Add 2 odd numbers. Is the total odd or even?", work=big("3 + 5 = {B}") + OE, a="8 · even"),
    ],
    exit=[
        dict(wide=True, prompt="1. Draw loops round pairs. 2. Is 18 odd or even?", svg=loose(18, per_row=9), work=OE, a="even (9 groups of 2, none left over)"),
        dict(wide=True, prompt="A number ends in 5. Is it odd or even?", work=OE, a="odd"),
    ],
)
L["student_intro"] = "In this lesson we will find out if a number is odd or even."

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 2 · Step 12 · Odd and even numbers"
L["guide_url"] = guide_url("G1", 5, 12)
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Even numbers make groups of 2 with none left over; odd numbers have 1 left over: “___ is even because it makes groups of 2 with none left over.”</p>
<div class="dnm"><b>Do not miss:</b> group in 2s first, then spot the pattern: even numbers end in 0, 2, 4, 6 or 8. Only the ones digit tells you.</div>
<h4>Key model</h4><p>Counters in pairs (columns of 2); then 2 equal groups.</p>
<h4>Avoid</h4><p>Guessing by size. Teaching only the digit rule with no grouping.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: times tables, time, money, subtract.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Add 2s.</li><li>Add a double: 4 + 4.</li><li>Find the ones digit.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot pair objects and see the 1 left over, stay here. instructional assistant pre-teach: pair 6 counters (even), then 7 (1 left over: odd).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>even</b> = groups of 2, none left over</li><li><b>odd</b> = groups of 2, 1 left over</li><li><b>left over</b> = has no partner</li></ul>
<h4>Teacher words</h4><ul><li>“Put them into groups of 2. Is 1 left over?”</li><li>“None left over. So is it odd or even?”</li><li>“Look at the ones digit. What does it tell you?”</li></ul>
<h4>Routine</h4><p>See it, touch it (pair the 2s), say it, write it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>12 in pairs: none left over: even.</li><li>13 in pairs: 1 left over: odd.</li><li>The shaded even numbers end in 0, 2, 4, 6, 8: so 38 is even.</li></ol>
<h4>Watch for</h4><ul><li><b>Bigger number = even:</b> “Group it in 2s. Is 1 left over?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A loops the pairs. B says the stem: “___ is odd because 1 is left over.” Swap.</p>
<h4>Watch for</h4><ul><li><b>70 is odd:</b> “Look at the ones digit: 0. 35 and 35: none left over.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters on the tables for pairing.</p>
<h4>Skip if overloaded</h4><p>Protect: group in 2s, decide odd or even, then the ones digit. Leave the ★★★ problems until grouping is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>18 is even: 9 groups of 2, none left over. Shows: groups in 2s and decides.</li><li>Ends in 5: odd. Shows: uses the ones digit.</li></ul>
<h4>Show call</h4><p>Show 8 counters and 9 counters. “Group each in 2s. Which is odd? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I made groups of 2.” “There is 1 left over, so it is odd.” “None left over, so it is even.”</p><h4>Support</h4><p>Counters, ten frames and a 1 to 30 square.</p>""",
}
L["warm_guide"] = warm_guide("Read every box aloud. Help: count in 10s 3 times; the minute hand on 6 is half past; count the coins from the biggest; 15 − 5 − 2.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we add three 2s.", steps=["Count in 2s: 2, 4, 6.", "Write 6."], tools=[{"k": "numbertrack", "from": 1, "to": 10}],
        point="Count in 2s.", say="“Count in 2s: 2, 4 ...”", ell="Choral count in 2s with a clap.", tier2="Count counters in pairs along a track.",
        watch="Writing 222. Response: “Add them: count in 2s.”", stuck="Gate: run the instructional assistant pre-teach: pair 6, then 7 counters."),
    _gd(intro="In this problem we add a double: 4 + 4.", steps=["2 equal groups of 4.", "Count on 4 from 4: 5, 6, 7, 8.", "Write 8."], tools=[CT(8)],
        point="2 equal groups (a double).", say="“Is it fair? Same in each group?”", ell="Frame: “8 is 4 and 4.”", tier2="Share 8 real counters onto 2 plates.", watch="Writing 9. Response: “Count on 4 fingers from 4.”"),
    _gd(intro="In this problem we find the ones digit.", steps=["47 is 4 tens and 7 ones.", "The ones digit is 7."], tools=[{"k": "pvchart", "digits": 47, "cols": ["T", "O"]}],
        point="The ones digit.", say="“Which digit is on the right?”", ell="Point to the ones place.", tier2="Build 47 with rods and cubes.", watch="Circling 4. Response: “The ones digit is on the right.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: even, odd and left over.",
                       point="An even number makes groups of 2 with none left over, so it can also share into 2 equal groups. An odd number always has 1 left over.",
                       ell="Pre-teach 3 words with counters: pair them, point to the one with no partner: “left over”. Chorus: “1 left over: odd.”",
                       student="“___ is even because it makes groups of 2 with none left over.” “___ is odd because 1 is left over.” Rehearse: choral, partner, on your own.",
                       tier2="Pair real counters before every picture. Start with 6 and 7.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we make groups of 2 with 12 counters.", steps=["Count the groups of 2: 2, 4 ... 12.", "None left over.", "Circle even."], tools=[CT(12)],
        point="None left over: even.", say="“Is 1 left over?”", student="“12 is even because it makes groups of 2 with none left over.”", ell="Point to each loop: “a group of 2”.",
        tier2="Pair 12 real counters.", watch="Judging by size. Response: “Group it in 2s.”"),
    _gd(intro="In this problem we make groups of 2 with 13 counters.", steps=["Count the groups of 2.", "1 counter has no partner.", "Circle odd."], tools=[CT(13)],
        point="1 left over: odd.", say="“Does every counter have a partner?”", student="“There is 1 left over, so it is odd.”", ell="Point to the red counter: “left over”.",
        tier2="Pair 13 real counters.", watch="Circling even (13 is big). Response: “Find the counter with no partner.”"),
    _gd(intro="In this problem we look at the even numbers.", steps=["Read the shaded numbers: 2, 4, 6 ...", "Their ones digits: 0, 2, 4, 6, 8.", "38 ends in 8: even."], tools=[HS()],
        point="The ones digit tells odd or even.", say="“What do the shaded numbers end in?”", student="“Even numbers end in 0, 2, 4, 6 or 8.”", ell="Point to each ones digit.",
        tier2="Check with counters: 38 is 19 pairs.", watch="Using the tens digit (3 is odd). Response: “Only the ones digit tells us.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we loop 9 counters in pairs.", steps=["Loop 2 at a time.", "1 is left over.", "Circle odd."], tools=[CT(9)],
        point="Pair, then decide.", say="“Is 1 left over?”", student="“9 is odd because 1 is left over.”", ell="Partners say the stem.", tier2="Pair real counters first.", watch="Looping 3 together. Response: “Groups of 2 only.”"),
    _gd(intro="In this problem we make groups of 2 with 16.", steps=["Count in 2s to 16.", "None left over.", "Circle even."], tools=[CT(16)],
        point="Even: none left over.", say="“Any left over?”", student="“16 is even.”", ell="Count in 2s together.", tier2="Use 2 ten frames.", watch="Circling odd. Response: “Does every counter have a partner?”"),
    _gd(intro="In this problem we find the odd numbers.", steps=["Look at each ones digit.", "1, 3, 5, 7, 9: odd.", "Circle 5, 13 and 27."], tools=[HS()],
        point="Use the ones digit.", say="“What is the ones digit of 13?”", student="“Odd numbers end in 1, 3, 5, 7 or 9.”", ell="Read each number aloud.", tier2="Check one with counters.",
        watch="Circling 22 (2 tens). Response: “Look at the ones digit only.”"),
    _gd(intro="In this problem Dalal says 70 is odd.", steps=["The ones digit is 0.", "0 is even.", "Circle False."], tools=[{"k": "bundles", "tens": 7, "ones": 0}],
        point="Numbers ending in 0 are even.", say="“Can we share 70 into 2 equal groups?”", student="“70 is even. 35 and 35.”", ell="Frame: “Dalal is wrong. 70 is even.”",
        tier2="Share 7 rods: exchange 1 rod for 10 cubes.", watch="Circling True (7 is odd). Response: “Look at the ones digit: 0.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we look at 8 in pairs.", steps=["Count the pairs.", "None left over.", "Circle even."], tools=[CT(8)],
        point="★ Even.", tell="“Is 1 left over?”", ell="Frame: “8 is even.”", tier2="Pair real counters.", watch="Circling odd. Response: “Does each one have a partner?”"),
    _gd(intro="In this problem we look at 11 in pairs.", steps=["Count the pairs.", "1 left over.", "Circle odd."], tools=[CT(11)],
        point="★ Odd.", tell="“Find the red counter.”", ell="Frame: “11 is odd.”", tier2="Pair real counters.", watch="Circling even. Response: “Find the one with no partner.”"),
    _gd(intro="In this problem we loop 10 counters in pairs.", steps=["Loop 2 at a time.", "None left over.", "Circle even."], tools=[CT(10)],
        point="★ Loop, then decide.", tell="“Loop 2 at a time.”", ell="Frame: “10 is even.”", tier2="Cross off each pair as you loop.", watch="Missing a counter. Response: “Touch each one.”"),
    _gd(intro="In this problem we find the even numbers.", steps=["Look at each ones digit.", "0, 2, 4, 6, 8: even.", "Circle 12, 26, 40."], tools=[HS(40)],
        point="★★ Ones digit rule.", tell="“Look only at the ones digit.”", ell="Read each number aloud.", tier2="Use the shaded 1 to 30 square.", watch="Missing 40. Response: “0 is even.”"),
    _gd(intro="In this problem we look at 45.", steps=["The ones digit is 5.", "5 is odd.", "Circle odd."], tools=[HS(50)],
        point="★★ Name the ones digit.", tell="“Find the ones digit first.”", ell="Frame: “The ones digit is 5.”", tier2="Count 5 counters in pairs.", watch="Writing 4. Response: “The ones digit is on the right.”"),
    _gd(intro="In this problem we count on in even numbers.", steps=["Count in 2s: 14, 16.", "Next: 18, 20."], tools=[{"k": "numbertrack", "from": 10, "to": 22}],
        point="★★ Even numbers go up in 2s.", tell="“Add 2 each time.”", ell="Count in 2s aloud.", tier2="Use a number track.", watch="Writing 17. Response: “Even numbers skip 1.”"),
    _gd(intro="In this problem the tens digit is hidden.", steps=["The ones digit is 6.", "6 is even.", "Circle even."], tools=[HS()],
        point="★★★ Only the ones digit matters.", tell="“Do we need the tens digit?”", ell="Frame: “It ends in 6, so it is even.”", tier2="Try 16, 26 and 36 on the square.",
        watch="Saying “I can’t tell”. Response: “Only the ones digit tells us.”", reveals="Uses the ones digit. Skip if overloaded."),
    _gd(intro="In this problem we add 2 odd numbers.", steps=["3 + 5 = 8.", "8 is even.", "Circle even."], tools=[CT(8)],
        point="★★★ Odd + odd = even.", tell="“The 2 left-over counters make a pair.”", ell="Frame: “3 + 5 = 8. 8 is even.”", tier2="Pair 3 counters and 5 counters, then join them.",
        watch="Circling odd (both odd). Response: “Join the 2 left-over counters.”", reveals="Reasons about totals. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we loop 18 counters.", steps=["Loop 9 groups of 2.", "None left over.", "Circle even."], tools=[CT(18)],
        point="Groups in 2s and decides.", reveals="Even: 9 groups of 2, none left over.", ell="Read the prompt aloud.", tier2="Allow counters.", watch="Circling odd. Note it for tomorrow."),
    _gd(intro="In this problem a number ends in 5.", steps=["5 is odd.", "Circle odd."], tools=[HS()],
        point="Uses the ones digit.", reveals="Odd.", ell="Read the prompt aloud.", tier2="Allow 5 counters to pair.", watch="Circling even. Note it for tomorrow."),
]): p["guide"] = g


# ---- 27 Nov (content gaps): Visual / concrete support on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, PV, HUND, CNT, EQG, CLOCK, COINS, MULT  # noqa: E402
_EV = lambda w=30, **k: HUND(multiples=2, window=[1, w], **k)


def _oe(n, say=None):
    odd = n % 2
    return S([f"Count out {n} cubes.", "Snap them into pairs.", ("1 cube has no partner: odd." if odd else "Every cube has a partner: even.")],
             [f"Draw {n} dots in 2 rows.", "Join the dots in pairs.", ("1 dot is left over: odd." if odd else "No dot is left over: even.")],
             say or (f"“{n} is odd. 1 is left over.”" if odd else f"“{n} is even. Every one has a partner.”"), [CNT(n, rows=2), _EV(30, shade=[n]) if n <= 30 else _EV(50)])


add_support(L, {
    "prereq": [
        S(["Make 3 pairs of cubes.", "Count in 2s: 2, 4, 6."], ["Draw 3 groups of 2 dots.", "Count in 2s."], "“2 + 2 + 2 is 3 groups of 2: 6.”", [EQG(3, 2, total=6), NL(0, 10, [0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"])]),
        S(["Put 4 counters on each ten frame.", "Count: 8."], ["Draw 2 rows of 4 dots.", "Count all: 8."], "“4 and 4 is 8.”", [TF(4, 4), CNT(8, rows=4)]),
        S(["Build 47 with rods and cubes.", "The cubes are the ones: 7."], ["Write 4 under T and 7 under O.", "Point to the O: 7."], "“The ones digit is the last digit: 7.”", [BUN(47), PV(47)]),
    ],
    "ido": [
        _oe(12),
        _oe(13),
        S(["Find 38 on a hundred square.", "Look at the ones digit: 8.", "8 is even, so 38 is even."], ["Shade every 2nd number on a hundred square.", "The shaded ones end in 0, 2, 4, 6, 8."],
          "“Look at the ones digit. 8 is even.”", [_EV(40, shade=[38]), PV(38)]),
    ],
    "wedo": [
        _oe(9),
        _oe(16),
        S(["Make each number with cubes in pairs: 5, 10, 13, 22, 27.", "Which have 1 cube left over?"], ["Look at the ones digit of each.", "Ends in 1, 3, 5, 7 or 9: odd."],
          "“Odd numbers end in 1, 3, 5, 7 or 9.”", [_EV(30, shade=[5, 13, 27]), CNT(13, rows=2)]),
        S(["Build 70 with 7 rods.", "The ones digit is 0: no cubes left over.", "70 is even."], ["Write 7 under T and 0 under O.", "0 is even."], "“Look at the ones digit: 0. 70 is even.”",
          [BUN(70), PV(70)]),
    ],
    "youdo": [
        _oe(8),
        _oe(11),
        _oe(10),
        S(["Make each number with cubes in pairs: 12, 15, 26, 31, 40.", "Which have no cube left over?"], ["Look at the ones digit of each.", "Ends in 0, 2, 4, 6 or 8: even."],
          "“Even numbers end in 0, 2, 4, 6 or 8.”", [_EV(40, shade=[12, 26, 40]), CNT(12, rows=2)]),
        S(["Build 45 with rods and cubes.", "Pair up the 5 cubes: 1 left over.", "45 is odd."], ["Write 4 under T and 5 under O.", "5 is odd."], "“The ones digit is 5: odd.”", [BUN(45), _EV(50, shade=[45])]),
        S(["Hop along a number line in 2s: 14, 16 ...", "Next: 18, 20."], ["Draw jumps of 2 from 14.", "Write 18 and 20."], "“Even numbers go up in 2s.”",
          [NL(10, 22, [14, 16, "+2"], [16, 18, "+2"], [18, 20, "+2"]), _EV(30, shade=[14, 16, 18, 20])]),
        S(["Cover the tens digit with your hand.", "Look at the ones digit: 6.", "6 is even, so the number is even."], ["Draw ?6. Circle the 6."], "“Only the ones digit tells us odd or even.”",
          [_EV(30, shade=[16, 26]), CNT(6, rows=2)]),
        S(["Make 3 cubes and 5 cubes: each has 1 left over.", "Push them together: the 2 left-overs make a pair.", "8: even."], ["Draw 3 dots and 5 dots in pairs.", "Join the 2 extra dots."],
          "“Odd + odd: the 2 left-overs make a pair. Even.”", [CNT(8, rows=2), EQG(4, 2, total=8)]),
    ],
    "exit": [
        _oe(18),
        S(["Make 5, 15 and 25 with cubes in pairs.", "Each has 1 cube left over."], ["Look at the ones digit: 5.", "5 is odd."], "“A number that ends in 5 is odd.”", [_EV(30, shade=[5, 15, 25]), CNT(5, rows=2)]),
    ],
})

warm_guides(L, [
    W("In this box we find 10 groups of 3.", ["10 × 3 is 10 groups of 3, or 3 groups of 10.", "Count in 10s: 10, 20, 30.", "Write 30."], "3 groups of 10 is 30.",
      "Frame: “10 × 3 = ___.”", "Make 3 rods of 10.", "Writing 13 (added). Response: “× means groups of.”", [EQG(3, 10, total=30), MULT(10, 3)],
      S(["Put out 3 rods of 10.", "Count in 10s: 30."], ["Draw 3 sticks of 10.", "Count in 10s."], "“3 tens is 30.”", [BUN(30), EQG(3, 10, total=30)])),
    W("In this box we tell the time.", ["The minute hand points to 6.", "The hour hand is just past 6.", "It is half past 6."], "Minute hand on 6 means half past.",
      "Frame: “It is half past ___.”", "Use a toy clock.", "Circling 6 o’clock. Response: “Where is the minute hand? On 6: half past.”", [CLOCK("6:30", digital=False, hands=True)],
      S(["Set a toy clock to 6 o’clock.", "Move the minute hand half way round, to 6.", "It is half past 6."], ["Draw the clock. Shade half of it."], "“Half way round: half past.”",
        [CLOCK("6:30", digital=False, hands=True)])),
    W("In this box we count money.", ["Start with the biggest coin: 10.", "Count on: 20, 25.", "Then 26."], "Start with the biggest coin. Count on.",
      "Frame: “It is ___ dirhams.”", "Use play coins.", "Writing 4 (counting coins). Response: “Count the value on each coin.”", [COINS([10, 10, 5, 1]), NL(0, 30, [10, 20, "+10"], [20, 25, "+5"], [25, 26, "+1"])],
      S(["Put out play coins: 10, 10, 5, 1.", "Count on: 10, 20, 25, 26."], ["Draw the coins with their values.", "Count on from 10."], "“Biggest coin first. Count on.”", [COINS([10, 10, 5, 1])])),
    W("In this box we take 7 from 15.", ["Show 15: a full ten frame and 5.", "Take away 5 to get to 10.", "Take away 2 more: 8."], "15 − 7: take 5 to get to 10, then 2 more.",
      "Frame: “15 − 7 = ___.”", "Use two ten frames.", "Writing 22 (added). Response: “Take away means fewer.”", [TF(10, 5), NL(0, 20, [15, 10, "−5"], [10, 8, "−2"])],
      S(["Put 15 counters on two ten frames.", "Take 5 off the small frame, then 2 off the full one.", "Count: 8."], ["Draw a number line 0 to 20.", "Jump back 5 to 10, then 2 to 8."],
        "“7 is 5 and 2. Back to 10, then 2 more.”", [TF(10, 5), NL(0, 20, [15, 10, "−5"], [10, 8, "−2"])])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Odd and even numbers are Grade 2 (2.OA.C.3)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 10 × 3 with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'equalgroups', 'groups': 3, 'each': 10, 'total': 30}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=["6 o'clock", 'half past 6', "7 o'clock"], answer='half past 6', correct_when='Points to or taps half past 6: half past 6', tool={'k': 'clock', 'time': '6:30', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['25 dh', '26 dh', '27 dh'], answer='26 dh', correct_when='Points to or taps 26 dh: 26 dirhams', tool={'k': 'coins', 'coins': [10, 10, 5, 1]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 15 − 7 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 2 + 2 + 2 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'numbertrack', 'from': 1, 'to': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 4 + 4 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'counters', 'n': 8, 'rows': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'pvchart', 'digits': 47, 'cols': ['T', 'O']}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['odd', 'even'], answer='even', correct_when='Shows even: even', tool={'k': 'counters', 'n': 12, 'rows': 2}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['odd', 'even'], answer='odd', correct_when='Shows odd: odd', tool={'k': 'counters', 'n': 13, 'rows': 2}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['odd', 'even'], answer='even', correct_when='Shows even: even', tool={'k': 'hundred', 'end': 100, 'multiples': 2, 'window': [1, 30]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['odd', 'even'], answer='odd', correct_when='Shows odd: odd', tool={'k': 'counters', 'n': 9, 'rows': 2}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['odd', 'even'], answer='even', correct_when='Shows even: even', tool={'k': 'counters', 'n': 16, 'rows': 2}),
        dict(mode='tap', card='number', prompt='Point to the odd numbers.', choices=[5, 10, 13, 22, 27], answers=[5, 13, 27], correct_when='Points to 5, 13 and 27', tool={'k': 'hundred', 'end': 100, 'multiples': 2, 'window': [1, 30]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False: 70 is even', tool={'k': 'bundles', 'tens': 7, 'ones': 0}),
    ],
    "youdo": [
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['odd', 'even'], answer='even', correct_when='Shows even: even', tool={'k': 'counters', 'n': 8, 'rows': 2}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['odd', 'even'], answer='odd', correct_when='Shows odd: odd', tool={'k': 'counters', 'n': 11, 'rows': 2}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['odd', 'even'], answer='even', correct_when='Shows even: even', tool={'k': 'counters', 'n': 10, 'rows': 2}),
        dict(mode='tap', card='number', prompt='Point to the even numbers.', choices=[12, 15, 26, 31, 40], answers=[12, 26, 40], correct_when='Points to 12, 26 and 40', tool={'k': 'hundred', 'end': 100, 'multiples': 2, 'window': [1, 40]}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['odd', 'even'], answer='odd', correct_when='Shows odd: 5 · odd', tool={'k': 'hundred', 'end': 100, 'multiples': 2, 'window': [1, 50]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}], correct_when='Says 18 and 20 (or holds up the cards): 18, 20', tool={'k': 'numbertrack', 'from': 10, 'to': 22}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['odd', 'even'], answer='even', correct_when='Shows even: even (the ones digit is 6)', tool={'k': 'hundred', 'end': 100, 'multiples': 2, 'window': [1, 30]}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['odd', 'even'], answer='even', correct_when='Shows even: 8 · even', tool={'k': 'counters', 'n': 8, 'rows': 2}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['odd', 'even'], answer='even', correct_when='Shows even: even (9 groups of 2, none left over)', tool={'k': 'counters', 'n': 18, 'rows': 2}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['odd', 'even'], answer='odd', correct_when='Shows odd: odd', tool={'k': 'hundred', 'end': 100, 'multiples': 2, 'window': [1, 30]}),
    ],
})
