"""G5 · Divide by a 2-digit number with an area model. Custom CCSS lesson (5.NBT.B.6): divide a 3- or 4-digit number
by a 2-digit number with an area model (Tim, 12 Dec: "2 lessons on area model division"; mockup
/mnt/project-files/large/area-division/mockups/2-g5-area-model-division.png).
Goes in G5 week 4, after Division using factors, just before Introduction to long division. Same model as the G4
lesson g4-divide-with-an-area-model: place value parts (Tim, Q1 = A), write-on lines on blank models (Tim, Q2 = A),
the divisor on the side, each part's area taken away in the "What is left?" column, the parts on top add to the
quotient. A short list of easy multiples (× 1, 2, 5, 10 and the tens part) sits beside the model on the teaching
slides and the ★ problems. Remainders only at the Harder level (★★★). Area model division keeps its area model in
Steps (Tim's rule; the other non-fact division uses DMSB). Pictures: our own (defs/_area_div.py)."""
from lessons import BOX, choices, _gd
from defs._cc_b5 import frame, finish, warm_guide, N, guide, learn_guide
from defs._area_div import area_div, place_parts, fmt, multiples, side_by_side

AM = lambda area, b: {"k": "areamodel", "mode": "divide", "area": area, "b": b, "a": "?", "answer": area // b}
MC = lambda c: {"k": "multchart", "col": c}


def ans(n, d):
    q, r = divmod(n, d)
    return f"{fmt(q)} r {r}" if r else fmt(q)


def ks(n, d):
    """the multiples list for n ÷ d: × 1, 2, 5, 10, then the biggest part of 10 or more (if not already there)."""
    qs, _ = place_parts(n, d)
    out = [1, 2, 5, 10]
    for q in qs:
        if q >= 10 and q not in out:
            out.append(q)
            break
    return tuple(out)


def pic(n, d, upto=0, helper=False):
    m = area_div(n, d, upto=upto)
    return side_by_side(multiples(d, ks(n, d)), m) if helper else m


def P(n, d, prompt=None, upto=0, stars=None, helper=False, **kw):
    qs, r = place_parts(n, d)
    p = dict(prompt=prompt or f"Find {fmt(n)} ÷ {d}. Use the area model.", svg=pic(n, d, upto, helper),
             work=frame(f'{fmt(n)} ÷ {d} = {BOX}' + (f' r {BOX}' if r else '')), wide=True,
             a=ans(n, d) if r else ans(n, d) + f" ({' + '.join(fmt(q) for q in qs)})", **kw)
    if stars:
        p["stars"] = stars
    return p


def steps(n, d):
    qs, r = place_parts(n, d)
    out, left = [f"Write {d} on the side and {fmt(n)} for the area."], n
    for q in qs:
        left -= q * d
        out.append(f"{d} × {fmt(q)} = {fmt(q * d)}. Take it away: {fmt(left)} left.")
    out.append(f"Add the parts on top: {' + '.join(fmt(q) for q in qs)} = {fmt(sum(qs))}" + (f", remainder {r}." if r else "."))
    return out


def sup(n, d):
    qs, r = place_parts(n, d)
    q0 = qs[0]
    return dict(
        concrete=[f"Cut a paper rectangle and write {fmt(n)} on it. Write {d} on its side.",
                  f"Cut off a piece {d} by {fmt(q0)}: it is {fmt(q0 * d)}. Write what is left on the rest.",
                  "Keep cutting off easy pieces. Add the numbers on top of the pieces."],
        visual=[f"List easy multiples of {d}: × 1, 2, 5, 10.", f"Draw a rectangle with {d} on the side, split into {len(qs)} parts.",
                "Take away each part in the What is left? column."],
        say=f"“{d} times what fits? Take it away. Add the parts on top.”",
        tools=[AM(n - r, d)])


def note(n, d, star="", ell=None, watch=None, tell=None, reveals=None, tier2=None):
    qs, r = place_parts(n, d)
    q0 = qs[0]
    t = dict(
        intro=f"We find {fmt(n)} ÷ {d} with an area model.",
        point=(star + " " if star else "") + f"{fmt(n)} is the area and {d} is the side. We find the other side in place value parts: "
              + ", ".join(fmt(q) for q in qs) + (f". {r} is left over: the remainder." if r else "."),
        steps=steps(n, d),
        ell=ell or f"Frame: “{d} times {fmt(q0)} is {fmt(q0 * d)}. {fmt(n - q0 * d)} is left.”",
        tier2=tier2 or f"Write the multiples of {d} (× 1, 2, 5, 10) first. Fill one part at a time with the teacher.",
        watch=watch or f"A part too big ({d} × {fmt(q0 + 10 ** (len(str(q0)) - 1))} = {fmt(d * (q0 + 10 ** (len(str(q0)) - 1)))} is more than {fmt(n)}). Response: “Is it more than what is left? Try a smaller part.”",
        tools=[AM(n - r, d), MC(10)], best=[AM(n - r, d), MC(10)], support=sup(n, d))
    if tell:
        t["tell"] = tell
    if reveals:
        t["reveals"] = reveals
    return N(**t)


L = dict(
    id="G5_Divide_by_a_2digit_number_with_an_area_model", warm_h=30, check_h=46,
    slug="g5-divide-by-a-2-digit-number-with-an-area-model",
    tools=["areamodel", "multchart", "pvchart", "column"],
    grade="Grade 5",
    title="Divide by a 2-digit number with an area model",
    ican="I can divide a 3- or 4-digit number by a 2-digit number with an area model.",
    ccss="5.NBT.B.6",
    wrm="Custom CCSS lesson · area model division",
    student_intro="In this lesson we will divide by a 2-digit number with an area model: easy multiples, then place value parts.",
    warm4=[
        dict(q='<p class="big">23 × 4 =</p>', a="92", slide="23 × 4 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q='<p class="big">24 × 30 =</p>', a="720", slide="24 × 30 = ___", strand="Multiply", when="last week", calc=True),
        dict(q='<p class="big">5,000 − 1,875 =</p>', a="3,125", slide="5,000 − 1,875 = ___", strand="Subtract", when="last term", calc=True),
        dict(q='<p class="big">848 ÷ 4 =</p>', a="212", slide="848 ÷ 4 = ___", strand="Divide", when="last week", calc=True),
    ],
    prereq=[
        dict(q='<p class="big">23 × 40 =</p>', a="920", slide="23 × 40 = ___", calc=True),
        dict(q='<p class="big">1,035 − 920 =</p>', a="115", slide="1,035 − 920 = ___", calc=True),
        dict(q=f'Circle the one that is not more than 288.{choices(["12 × 20 = 240", "12 × 30 = 360"])}', a="12 × 20 = 240",
             slide="Not more than 288: 12 × 20 = 240 or 12 × 30 = 360?"),
    ],
    intro=dict(
        vocab=[("dividend", "the number we divide"), ("divisor", "the number we divide by"), ("quotient", "the answer"),
               ("multiple", "a number times 1, 2, 3 ...")],
        svg=side_by_side(multiples(12, (1, 2, 5, 10, 20)), area_div(288, 12)),
        rule="List easy multiples. Use tens first. Take away. Then the ones.",
        stem="___ × ___ = ___. ___ is left. The parts add to ___.",
    ),
    ido=[
        P(1035, 23, upto=None, helper=True),
        P(378, 14, upto=None, helper=True),
        P(2592, 24, upto=None, helper=True),
    ],
    wedo=[
        P(672, 16, upto=1, helper=True),
        P(525, 21, upto=1, helper=True),
        P(1786, 38, upto=1, helper=True),
        P(3600, 15, upto=0, helper=True),
    ],
    youdo=[
        P(360, 15, upto=1, stars=1, helper=True),
        P(468, 13, upto=1, stars=1, helper=True),
        P(704, 22, upto=1, stars=1, helper=True),
        P(3348, 27, stars=2),
        P(1296, 54, stars=2),
        P(2385, 45, stars=2),
        P(1000, 24, stars=3, prompt="Find 1,000 ÷ 24. Use the area model. Write the remainder."),
        P(1152, 32, stars=3, multistep=True, prompt="A school packs 1,152 pencils in boxes of 32. How many boxes does it fill?"),
        P(4350, 25, stars=3, prompt="Find 4,350 ÷ 25. Use the area model. Check: multiply back."),
    ],
    exit=[
        dict(P(1656, 36), wide=False),
        dict(P(896, 28), wide=False),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 5.NBT.B.6"
L["guide_url"] = ""
L["guide"] = guide(
    one="To divide by a 2-digit number with an area model, list easy multiples of the divisor, then take away place value parts: hundreds, tens, ones. The parts on top add to the quotient.",
    dnm="The divisor is the side. Each part: divisor × part on top = the part's area. Take it away in the What is left? column until 0 (or a remainder) is left. The multiples list (× 1, 2, 5, 10) gives the facts.",
    model="An area model with the divisor on the side, one coloured part per place value chunk, the same colour in the What is left? column, and a multiples list beside it.",
    avoid="A part too big (23 × 50 = 1,150 for 1,035), adding the areas instead of the parts on top, and forgetting a zero part (2,592 ÷ 24 = 108, not 18).",
    strands=["multiply 2-digit by 1-digit", "multiply by multiples of 10", "subtract", "divide by 1 digit"],
    checks=["23 × 40 = 920.", "1,035 − 920 = 115.", "12 × 20 = 240 is not more than 288."],
    gate="if × by multiples of 10 is not secure (24 × 30), work the G4 lesson Divide with an area model first, or give the multiples list for every problem.",
    vocab=[("dividend", "the number we divide"), ("divisor", "the number we divide by"), ("quotient", "the answer"), ("multiple", "a number times 1, 2, 3 ...")],
    words=["“List easy multiples.”", "“How many fit? Take it away.”", "“The parts on top add up to the quotient.”"],
    routine="List the multiples. Write the divisor on the side. Find the biggest place value part that fits. Take it away. Repeat. Add the parts on top.",
    route=["1,035 ÷ 23: 40 and 5.", "378 ÷ 14: 20 and 7.", "2,592 ÷ 24: 100 and 8 (no tens part)."],
    ido_watch=["<b>23 × 50 = 1,150 for 1,035:</b> “Is 1,150 more than 1,035? Try 40.”"],
    talk="A says the multiplication from the list, B says what is left. Swap for the next part.",
    wedo_watch=["<b>Adding the areas (640 + 32 = 672):</b> “That is the dividend. Add the parts on top.”"],
    stuck="Give the multiples list and a model with the first part filled in.",
    indep="Check every student's first ★ problem within 2 minutes. Multiples lists stay on the ★ problems.",
    skip="Protect: 3- and 4-digit numbers with 2 or 3 place value parts. Remainders and word problems (★★★) are the Harder level.",
    exits=["1,656 ÷ 36 = 46. Shows: 40 and 6 for a 4-digit number.", "896 ÷ 28 = 32. Shows: 30 and 2."],
    show="“Find 288 ÷ 12.” (24.) “Which multiple did you use first? Why?”",
    stems="“___ × ___ = ___. ___ is left.” “The parts add to ___.”",
    support="Multiples lists, a calculator to check multiples (not the answer), and a printed blank area model (2 and 3 parts).",
)
L["warm_guide"] = warm_guide(["multiply 2-digit by 1-digit", "multiply by multiples of 10", "subtract", "divide by 1 digit"],
                             "Give an area model for boxes 1 and 2 and place value counters for box 3.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will divide by a 2-digit number with an area model.",
    point="288 ÷ 12: 12 is the side. 12 × 20 = 240, 48 is left. 12 × 4 = 48. The parts on top, 20 + 4, are the quotient: 24.",
    ell="Pre-teach dividend, divisor, quotient, multiple. Read the multiples list together. Frame: “12 times 20 is 240.”",
    student="“List easy multiples. Tens first, then ones.” Choral, partner, alone.",
    tier2="Cut a paper rectangle: a 12 by 20 piece, then a 12 by 4 piece.",
    watch="Adding the areas (240 + 48 = 288). Response: “That is the number we divided. Add the parts on top.”")

finish(L, {
    "prereq": [
        N("We multiply 23 by 40.", "23 × 4 tens is 92 tens: 920.", ["23 × 4 = 92.", "23 × 4 tens = 92 tens.", "92 tens = 920."],
          "Frame: “23 times 40 is 920.”", "Area model: 20 × 40 and 3 × 40.", "Writing 92 (forgets the tens). Response: “4 tens, not 4.”",
          tools=[{"k": "areamodel", "a": 23, "b": 40, "split": "place"}], best=[{"k": "areamodel", "a": 23, "b": 40, "split": "place"}, MC(10)],
          support=dict(concrete=["Place value counters: 23 rows of 4 tens is too many. Do 20 rows and 3 rows on the area model."],
                       visual=["Area model: 20 × 40 = 800 and 3 × 40 = 120. 800 + 120 = 920."], say="“Multiply by 4, then make it tens.”",
                       tools=[{"k": "areamodel", "a": 23, "b": 40, "split": "place"}])),
        N("We subtract 920 from 1,035.", "Take away 9 hundreds and 2 tens.", ["1,035 − 900 = 135.", "135 − 20 = 115."],
          "Frame: “1,035 take away 920 is 115.”", "Number line: jump back 900, then 20.", "Writing 1,955 (adding). Response: “Take away.”",
          tools=[{"k": "column", "op": "-", "a": "1,035", "b": "920"}], best=[{"k": "column", "op": "-", "a": "1,035", "b": "920"}],
          support=dict(concrete=["Place value counters: 1,035.", "Exchange 1 thousand for 10 hundreds. Take away 9 hundreds and 2 tens."],
                       visual=["Number line: 1,035, back 900 to 135, back 20 to 115."], say="“Take away the hundreds, then the tens.”",
                       tools=[{"k": "column", "op": "-", "a": "1,035", "b": "920"}])),
        N("We find which part fits in 288.", "The part must not be more than 288.", ["12 × 20 = 240: less than 288.", "12 × 30 = 360: too big.", "Circle 12 × 20 = 240."],
          "Frame: “360 is more than 288. Too big.”", "Compare on a number line to 400.", "Circling 12 × 30. Response: “Is 360 more than 288?”",
          tools=[MC(10)], best=[{"k": "numberline", "from": 0, "to": 400, "step": 40, "labels": "all"}, MC(10)],
          support=dict(concrete=["Write 240, 288 and 360 on cards. Put them in order."], visual=["Number line: mark 240, 288 and 360."],
                       say="“Too big? Try a smaller part.”", tools=[MC(10)])),
    ],
    "ido": [note(1035, 23), note(378, 14),
            note(2592, 24, watch="Writing 18 (missing the zero tens). Response: “The parts are 100 and 8. 100 + 8 = 108.”")],
    "wedo": [
        note(672, 16, ell="Frame: “16 times 40 is 640. 32 is left.” Partners say the next part.",
             watch="Adding the areas (640 + 32 = 672). Response: “That is the dividend. Add the parts on top.”"),
        note(525, 21), note(1786, 38), note(3600, 15, tier2="Give the first part: “15 × 200 = 3,000.” Students do the second part."),
    ],
    "youdo": [
        note(360, 15, "★", tell="“Fill the lines. Use the multiples list.”"),
        note(468, 13, "★", tell="“Fill the lines. Use the multiples list.”"),
        note(704, 22, "★", tell="“Fill the lines. Use the multiples list.”"),
        note(3348, 27, "★★", tell="“Hundreds first, then tens, then ones.”"),
        note(1296, 54, "★★", tell="“Is 54 × 100 more than 1,296? Start with tens.”",
             watch="Starting with 54 × 100 = 5,400 (too big). Response: “Is 5,400 more than 1,296? Start with tens.”"),
        note(2385, 45, "★★", tell="“List the multiples of 45 first.”"),
        note(1000, 24, "★★★", tell="“What is left at the end is the remainder.”",
             watch="Writing 41 with no remainder, or 41 r 40. Response: “16 is left. Is 16 enough for another 24?”"),
        note(1152, 32, "★★★ Boxes of 32: how many 32s in 1,152? That is 1,152 ÷ 32.", tell="“Equal groups: divide.”",
             ell="Show a box of 32 pencils (picture). Frame: “The school fills 36 boxes.”"),
        note(4350, 25, "★★★", tell="“Check: 25 × your answer = 4,350.”"),
    ],
    "exit": [
        note(1656, 36, reveals="Uses tens then ones for a 4-digit number: 40 and 6."),
        note(896, 28, reveals="Uses tens then ones for a 3-digit number: 30 and 2."),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 23 × 4.", steps=["20 × 4 = 80.", "3 × 4 = 12.", "80 + 12 = 92."], point="Split 23 into 20 and 3.",
        ell="Frame: “23 times 4 is 92.”", tier2="Area model: 20 and 3.", watch="Writing 812 (80 and 12 side by side). Response: “Add the parts: 80 + 12.”",
        tools=[{"k": "areamodel", "a": 23, "b": 4, "split": "place"}]),
    _gd(intro="In this box we multiply 24 × 30.", steps=["24 × 3 = 72.", "24 × 3 tens = 72 tens.", "72 tens = 720."], point="24 × 3 tens is 72 tens.",
        ell="Frame: “24 times 30 is 720.”", tier2="Area model: 20 × 30 and 4 × 30.", watch="Writing 72 (forgets the tens). Response: “3 tens, not 3.”",
        tools=[{"k": "areamodel", "a": 24, "b": 30, "split": "place"}]),
    _gd(intro="In this box we subtract 5,000 − 1,875.", steps=["Exchange: 5,000 is 4 thousands, 9 hundreds, 9 tens and 10 ones.",
                                                           "10 − 5 = 5. 9 − 7 = 2. 9 − 8 = 1. 4 − 1 = 3.", "Write 3,125."],
        point="Exchange across the zeros.", ell="Frame: “I exchange 1 thousand.”",
        tier2="Place value counters on a Th H T O chart.", watch="Writing 4,875 or 4,000. Response: “0 take away 5: exchange.”",
        tools=[{"k": "column", "op": "-", "a": "5,000", "b": "1,875"}]),
    _gd(intro="In this box we divide 848 by 4.", steps=["8 hundreds ÷ 4 = 2 hundreds.", "4 tens ÷ 4 = 1 ten.", "8 ones ÷ 4 = 2 ones.", "212."],
        point="Share each place into 4.", ell="Frame: “848 divided by 4 is 212.”", tier2="Place value counters: share into 4 groups.",
        watch="Writing 2,12. Response: “2 hundreds, 1 ten, 2 ones: 212.”",
        tools=[{"k": "areamodel", "mode": "divide", "area": 848, "b": 4, "a": "?", "answer": 212}]),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
