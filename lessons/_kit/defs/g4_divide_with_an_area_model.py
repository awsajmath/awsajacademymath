"""G4 · Divide with an area model. Custom CCSS lesson (4.NBT.B.6): divide a 2- or 3-digit number by a 1-digit number
with an area model (Tim, 12 Dec: "2 lessons on area model division"; mockup
/mnt/project-files/large/area-division/mockups/1-g4-area-model-division.png).
Goes in G4 week 7, the first division lesson, just before Short division. The area model splits the dividend into
place value parts (hundreds, then tens, then ones): the divisor is the side, each part's area is taken away in the
"What is left?" column, and the parts on top add to the quotient. Remainders only at the Harder level (★★★).
Area model division keeps its area model in Steps (Tim's rule; the other non-fact division uses DMSB).
Pictures: our own area models (defs/_area_div.py)."""
from lessons import BOX, choices, _gd
from defs._cc_b5 import frame, finish, warm_guide, N, guide, learn_guide
from defs._area_div import area_div, place_parts, fmt

AM = lambda area, b: {"k": "areamodel", "mode": "divide", "area": area, "b": b, "a": "?", "answer": area // b}
MC = lambda c: {"k": "multchart", "col": c}
PV = lambda digits: {"k": "pvchart", "cols": ["H", "T", "O"], "digits": digits}


def ans(n, d):
    q, r = divmod(n, d)
    return f"{fmt(q)} r {r}" if r else fmt(q)


def work(n, d):
    """the answer line under the model."""
    return frame(f'{fmt(n)} ÷ {d} = {BOX}' + (f' r {BOX}' if n % d else ''))


def P(n, d, prompt=None, upto=0, stars=None, **kw):
    qs, r = place_parts(n, d)
    p = dict(prompt=prompt or f"Find {fmt(n)} ÷ {d}. Use the area model.", svg=area_div(n, d, upto=upto), work=work(n, d), wide=True,
             a=ans(n, d) if r else ans(n, d) + f" ({' + '.join(fmt(q) for q in qs)})", **kw)
    if stars:
        p["stars"] = stars
    return p


def steps(n, d):
    """the How to do it lines, from the numbers (place value parts)."""
    qs, r = place_parts(n, d)
    out, left = [f"Write {d} on the side and {fmt(n)} for the area."], n
    for q in qs:
        left -= q * d
        out.append(f"{d} × {fmt(q)} = {fmt(q * d)}. Take it away: {fmt(left)} left.")
    out.append(f"Add the parts on top: {' + '.join(fmt(q) for q in qs)} = {fmt(sum(qs))}" + (f", remainder {r}." if r else "."))
    return out


def sup(n, d):
    qs, r = place_parts(n, d)
    return dict(
        concrete=[f"Build {fmt(n)} with base 10 flats (hundreds), rods (tens) and unit cubes (ones).", f"Share them into {d} equal rows: flats first, then rods, then cubes (exchange when you need to).",
                  f"One row has {fmt(sum(qs))}" + (f"; {r} left over." if r else ".")],
        visual=[f"Draw a rectangle with {d} on the side.", f"Split it into {len(qs)} parts: {', '.join(fmt(q) for q in qs)} on top.",
                "Take away each part in the What is left? column."],
        say=f"“{d} times what fits? Take it away. Add the parts on top.”",
        tools=[AM(n - r, d)])


def note(n, d, star="", ell=None, watch=None, tell=None, reveals=None, tier2=None):
    qs, r = place_parts(n, d)
    q0 = qs[0]
    d_ = dict(
        intro=f"We find {fmt(n)} ÷ {d} with an area model.",
        point=(star + " " if star else "") + f"{fmt(n)} is the area and {d} is the side. We find the other side in easy parts: "
              + ", ".join(fmt(q) for q in qs) + (f". {r} is left over: the remainder." if r else "."),
        steps=steps(n, d),
        ell=ell or f"Frame: “{d} times {fmt(q0)} is {fmt(q0 * d)}. {fmt(n - q0 * d)} is left.”",
        tier2=tier2 or f"Multiplication chart, column {d}. Fill one part at a time with the teacher.",
        watch=watch or f"Writing {fmt(n - d)} ({fmt(n)} − {d}). Response: “Divide: how many groups of {d}?”",
        tools=[AM(n - r, d), MC(d)], best=[AM(n - r, d), MC(d), PV(str(n))], support=sup(n, d))
    if tell:
        d_["tell"] = tell
    if reveals:
        d_["reveals"] = reveals
    return N(**d_)


L = dict(
    id="G4_Divide_with_an_area_model", warm_h=30, check_h=46,
    tools=["areamodel", "multchart", "pvchart", "base10"],
    grade="Grade 4",
    title="Divide with an area model",
    ican="I can divide a 2- or 3-digit number by a 1-digit number with an area model.",
    ccss="4.NBT.B.6",
    wrm="Custom CCSS lesson · area model division",
    student_intro="In this lesson we will divide with an area model: split the number into easy parts.",
    warm4=[
        dict(q='<p class="big">6 × 7 =</p>', a="42", slide="6 × 7 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q='<p class="big">4 × 30 =</p>', a="120", slide="4 × 30 = ___", strand="Multiply", when="last week", calc=True),
        dict(q='<p class="big">3,605 − 1,248 =</p>', a="2,357", slide="3,605 − 1,248 = ___", strand="Subtract", when="last term", calc=True),
        dict(q='<p class="big">72 ÷ 8 =</p>', a="9", slide="72 ÷ 8 = ___", strand="Divide", when="fluency", calc=True),
    ],
    prereq=[
        dict(q='<p class="big">4 × 20 =</p>', a="80", slide="4 × 20 = ___", calc=True),
        dict(q='<p class="big">96 − 80 =</p>', a="16", slide="96 − 80 = ___", calc=True),
        dict(q=f'Circle the one that is not more than 96.{choices(["4 × 20 = 80", "4 × 30 = 120"])}', a="4 × 20 = 80",
             slide="Not more than 96: 4 × 20 = 80 or 4 × 30 = 120?"),
    ],
    intro=dict(
        vocab=[("dividend", "the number we divide"), ("divisor", "the number we divide by"), ("quotient", "the answer"),
               ("area model", "a rectangle split into parts")],
        svg=area_div(84, 4, left=False),
        rule="Split the area into easy parts. Add the parts on top.",
        stem="___ × ___ = ___. ___ is left. The parts add to ___.",
    ),
    ido=[
        P(96, 4, upto=None),
        P(75, 5, upto=None),
        P(248, 2, upto=None),
    ],
    wedo=[
        P(156, 6, upto=1),
        P(91, 7, upto=1),
        P(432, 3, upto=1),
        P(85, 5, upto=0),
    ],
    youdo=[
        P(48, 4, upto=1, stars=1),
        P(65, 5, upto=1, stars=1),
        P(72, 6, upto=1, stars=1),
        P(584, 4, stars=2),
        P(135, 3, stars=2),
        P(738, 6, stars=2),
        P(158, 6, stars=3, prompt="Find 158 ÷ 6. Use the area model. Write the remainder."),
        P(96, 8, stars=3, multistep=True, prompt="8 children share 96 stickers equally. How many stickers does each child get?"),
        P(525, 5, stars=3, prompt="Find 525 ÷ 5. Use the area model. Check: multiply back."),
    ],
    exit=[
        dict(P(72, 3), wide=False, prompt="Find 72 ÷ 3. Use the area model."),
        dict(P(345, 5), wide=False, prompt="Find 345 ÷ 5. Use the area model."),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 4.NBT.B.6"
L["guide_url"] = ""
L["guide"] = guide(
    one="To divide with an area model, the divisor is the side. Split the area into easy place value parts, take each part away, and add the parts on top.",
    dnm="Hundreds first, then tens, then ones. Each part: divisor × part on top = the part's area. Take it away in the What is left? column until 0 (or a remainder) is left.",
    model="An area model: the divisor on the left side, one coloured part for each place value chunk, the same colour in the What is left? column, the parts on top added under the model.",
    avoid="Subtracting the divisor (96 − 4), adding the areas instead of the parts on top, and a part too big (4 × 30 = 120 is more than 96). Check: “Is it more than what is left?”",
    strands=["multiply facts", "multiply by multiples of 10", "subtract", "divide facts"],
    checks=["4 × 20 = 80.", "96 − 80 = 16.", "4 × 20 = 80 is not more than 96."],
    gate="if × by multiples of 10 is not secure (4 × 20, 6 × 30), give a multiplication chart and do 2 We Do problems with the teacher before You Do.",
    vocab=[("dividend", "the number we divide"), ("divisor", "the number we divide by"), ("quotient", "the answer"), ("area model", "a rectangle split into parts")],
    words=["“The divisor goes on the side.”", "“How many fit? Take it away.”", "“The parts on top add up to the quotient.”"],
    routine="Write the divisor on the side. Find the biggest easy part. Take it away. Repeat. Add the parts on top.",
    route=["96 ÷ 4: 20 and 4.", "75 ÷ 5: 10 and 5.", "248 ÷ 2: 100, 20 and 4."],
    ido_watch=["<b>4 × 30 = 120 for 96:</b> “Is 120 more than 96? Try 20.”"],
    talk="A says the multiplication, B says what is left. Swap for the next part.",
    wedo_watch=["<b>Adding the areas (120 + 36 = 156):</b> “That is the dividend. Add the parts on top.”"],
    stuck="Give the multiplication chart and a model with the first part filled in.",
    indep="Check every student's first ★ problem within 2 minutes. Multiplication charts on the tables.",
    skip="Protect: 2-digit and 3-digit numbers with 2 or 3 place value parts. Remainders and word problems (★★★) are the Harder level.",
    exits=["72 ÷ 3 = 24. Shows: 2 parts, 20 and 4.", "345 ÷ 5 = 69. Shows: a 3-digit number, 60 and 9."],
    show="“Find 84 ÷ 4.” (21.) “What are the parts on top? Why do we add them?”",
    stems="“___ × ___ = ___. ___ is left.” “The parts add to ___.”",
    support="A multiplication chart, base-ten blocks, and a printed blank area model (2 and 3 parts).",
)
L["warm_guide"] = warm_guide(["multiply facts", "multiply by multiples of 10", "subtract", "divide facts"],
                             "Give a multiplication chart for boxes 1, 2 and 4 and place value counters for box 3.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will divide with an area model.",
    point="84 ÷ 4: 84 is the area, 4 is the side. 4 × 20 = 80 and 4 × 1 = 4. The parts on top, 20 + 1, are the quotient: 21.",
    ell="Pre-teach dividend, divisor, quotient. Point to each part of 84 ÷ 4 = 21 as you say it. Frame: “4 times 20 is 80.”",
    student="“The divisor goes on the side. The parts on top add up.” Choral, partner, alone.",
    tier2="Build 84 with base-ten blocks in 4 equal rows: each row has 2 tens and 1 one.",
    watch="Adding the areas (80 + 4 = 84). Response: “That is the number we divided. Add the parts on top.”")

finish(L, {
    "prereq": [
        N("We multiply 4 by 20.", "4 groups of 2 tens is 8 tens: 80.", ["4 × 2 = 8.", "4 × 2 tens = 8 tens.", "8 tens = 80."],
          "Frame: “4 times 20 is 80.”", "Multiplication chart, column 4.", "Writing 24 (4 + 20). Response: “4 groups of 20.”",
          tools=[MC(4)], best=[{"k": "areamodel", "a": 4, "b": 20, "split": "place"}, MC(4)],
          support=dict(concrete=["Make 4 rows of 2 ten-sticks.", "Count the tens: 8 tens = 80."], visual=["Draw 4 rows of 2 tens."],
                       say="“4 times 2 tens is 8 tens.”", tools=[MC(4)])),
        N("We subtract 80 from 96.", "96 is 9 tens and 6 ones. Take away 8 tens.", ["9 tens − 8 tens = 1 ten.", "1 ten and 6 ones = 16."],
          "Frame: “96 take away 80 is 16.”", "Base-ten blocks: 9 tens, 6 ones; take away 8 tens.", "Writing 176 (adding). Response: “Take away.”",
          tools=[PV("96")], best=[PV("96"), {"k": "numberline", "from": 80, "to": 100, "step": 2, "labels": "all"}],
          support=dict(concrete=["Build 96 with 9 tens and 6 ones.", "Take away 8 tens.", "16 is left."], visual=["Number line: jump back 80 from 96."],
                       say="“Take away the tens.”", tools=[PV("96")])),
        N("We find which part fits in 96.", "The part must not be more than 96.", ["4 × 20 = 80: 80 is less than 96.", "4 × 30 = 120: too big.", "Circle 4 × 20 = 80."],
          "Frame: “120 is more than 96. Too big.”", "Compare on a number line to 120.", "Circling 4 × 30. Response: “Is 120 more than 96?”",
          tools=[MC(4)], best=[MC(4), {"k": "numberline", "from": 0, "to": 120, "step": 10, "labels": "all"}],
          support=dict(concrete=["Count out 96 counters.", "Can you make 4 rows of 30? No, not enough."], visual=["Number line: mark 80, 96 and 120."],
                       say="“Too big? Try a smaller part.”", tools=[MC(4)])),
    ],
    "ido": [note(96, 4), note(75, 5), note(248, 2, watch="Missing the tens part (writing 104). Response: “What is left after 200? 48. Keep going.”")],
    "wedo": [
        note(156, 6, ell="Frame: “6 times 20 is 120. 36 is left.” Partners say the next part.",
             watch="Adding the areas (120 + 36 = 156). Response: “That is the dividend. Add the parts on top.”"),
        note(91, 7), note(432, 3), note(85, 5, tier2="Give the first part: “5 × 10 = 50.” Students do the second part."),
    ],
    "youdo": [
        note(48, 4, "★", tell="“Fill the empty boxes. Add the parts on top.”"),
        note(65, 5, "★", tell="“Fill the empty boxes. Add the parts on top.”"),
        note(72, 6, "★", tell="“Fill the empty boxes. Add the parts on top.”"),
        note(584, 4, "★★", tell="“Hundreds first, then tens, then ones.”"),
        note(135, 3, "★★", tell="“Is 3 × 100 more than 135? Start with tens.”",
             watch="Starting with 3 × 100 = 300 (too big). Response: “Is 300 more than 135? Start with tens.”"),
        note(738, 6, "★★", tell="“Hundreds first, then tens, then ones.”"),
        note(158, 6, "★★★", tell="“What is left at the end is the remainder.”",
             watch="Writing 26 with no remainder. Response: “2 is left. Is 2 enough for another 6?”"),
        note(96, 8, "★★★ Share equally: 96 stickers, 8 children. That is 96 ÷ 8.", tell="“Share equally: divide.”",
             ell="Act out sharing with 8 cups. Frame: “Each child gets 12 stickers.”"),
        note(525, 5, "★★★", tell="“Check: 5 × your answer = 525.”",
             watch="Writing 15 (missing the zero tens). Response: “After 500, 25 is left. 5 × 5. The parts are 100 and 5: 105.”"),
    ],
    "exit": [
        note(72, 3, reveals="Splits a 2-digit number into 20 and 4."),
        note(345, 5, reveals="Starts with tens when hundreds are too big: 60 and 9."),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 6 × 7.", steps=["6 × 7 = 42.", "Check: 7 × 6 = 42."], point="A times table fact.",
        ell="Frame: “6 times 7 is 42.”", tier2="Multiplication chart: row 6, column 7.", watch="Writing 36 or 48 (a neighbor fact). Response: “Count on 7 from 35.”",
        tools=[MC(6)]),
    _gd(intro="In this box we multiply 4 × 30.", steps=["4 × 3 = 12.", "4 × 3 tens = 12 tens.", "12 tens = 120."], point="4 × 3 tens is 12 tens.",
        ell="Frame: “4 times 30 is 120.”", tier2="Place value counters: 4 rows of 3 tens.", watch="Writing 12 (forgets the tens). Response: “3 tens, not 3.”",
        tools=[{"k": "areamodel", "a": 4, "b": 30, "split": "place"}, MC(4)]),
    _gd(intro="In this box we subtract 3,605 − 1,248.", steps=["Ones: 5 − 8: exchange 1 ten (the tens are 0, so exchange 1 hundred first).",
                                                           "15 − 8 = 7. Tens: 9 − 4 = 5.", "Hundreds: 5 − 2 = 3.", "Thousands: 3 − 1 = 2. Write 2,357."],
        point="Exchange across the zero: 1 hundred becomes 10 tens, then 1 ten becomes 10 ones.", ell="Frame: “I exchange 1 hundred for 10 tens.”",
        tier2="Place value counters on a Th H T O chart.", watch="Writing 2,443 (takes the smaller from the bigger). Response: “5 take away 8: exchange.”",
        tools=[{"k": "column", "op": "-", "a": "3,605", "b": "1,248"}]),
    _gd(intro="In this box we divide 72 by 8.", steps=["8 × 9 = 72.", "So 72 ÷ 8 = 9."], point="Use the multiplication fact: 8 × 9 = 72.",
        ell="Frame: “72 divided by 8 is 9.”", tier2="Multiplication chart: column 8, find 72.", watch="Writing 8 or 64. Response: “8 times what is 72?”",
        tools=[MC(8)]),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
