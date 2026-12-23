"""G5 · Solve ratio problems with a ratio table. Key lesson with G6 content (6.RP.A.1, 6.RP.A.3a), for struggling
learners (Tim, 11 Dec: "put percents, ratios and one-step equations into G5 as key lessons"). Built like the area
model division lessons: one model for the whole lesson, the ratio table (defs/_g6_key.py): one row per quantity, the
ratio in the first column, the same × for both rows (orange arrows over and under). Ratio language first: "For every
2 cups of juice, there are 3 cups of water." The tape picture (colored squares in equal groups) is the Make it / See it
before the table. ★: × 2, 3, 4, 5 with the known amount on the top row; ★★: the unknown on the top row and bigger
×; ★★★: word problems and a True / False on "add the same" (the main mistake). No part-whole totals (G6 later)."""
from lessons import BOX, _gd
from defs._cc_b5 import frame, finish, warm_guide, N, guide, learn_guide
from defs._g6_key import rtable, tapes, fmt, KEY
from defs._area_div import side_by_side

RT = lambda a, k: {"k": "ruletable", "inputs": [1, 2, 3, 4, 5], "rule": f"× {a}"}
MC = lambda c: {"k": "multchart", "col": c}
EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e, "total": g * e, "item": "counters"}


class R:
    """one ratio problem: a A for every b B; the known amount `known` is on row `row` (0 = top, 1 = bottom)."""
    def __init__(self, a, b, names, known, row=0, unit=None):
        self.a, self.b, self.names, self.known, self.row = a, b, names, known, row
        base = (a, b)[row]
        assert known % base == 0, (a, b, known)
        self.k = known // base
        self.ans = (b, a)[row] * self.k
        self.unit = unit or names[1 - row]

    def rows(self):
        return [(self.a, self.b), (self.known, "?") if self.row == 0 else ("?", self.known)]

    def pic(self, upto=0, helper=False, **kw):
        t = rtable(self.names, self.rows(), upto=upto, arrows=[(0, 1, f"× {self.k}" if (upto is None or KEY()) else "× __")], ask=self.ans, **kw)
        return tint(self.names, side_by_side(tapes(self.names, self.a, self.b, groups=1), t) if helper else t)


HUE = {"red": ("#d62828", "#f8cfca"), "blue": ("#1f5fa8", "#cfe3f7"), "yellow": ("#f2c200", "#fff0a8"), "green": ("#2e7d32", "#cdebc4")}


def hues(names):
    return [HUE.get(n.split()[0]) for n in names]


def tint(names, s):
    """names with a color word ("red cubes") get squares, chips and rows in that color."""
    h = hues(names)
    if not all(h): return s
    for r, old in enumerate((("#1f5fa8", "#cfe3f7"), ("#b26a00", "#fbd9b0"))):
        for i in (0, 1): s = s.replace(f'"{old[i]}"', f'"@{r}{i}"')
    for r in (0, 1):
        for i in (0, 1): s = s.replace(f'"@{r}{i}"', f'"{h[r][i]}"')
    return s


def one(n, name):
    return f"{n} {name[:-1]}" if n == 1 and name.endswith("s") else f"{n} {name}"


def say(r):
    return f"For every {one(r.a, r.names[0])}, there are {one(r.b, r.names[1])}."


def P(r, prompt=None, upto=0, stars=None, helper=True, cw=118, **kw):
    ask = f"How many {r.names[1 - r.row] if r.unit == 'yellow' else r.unit} for {r.known} {r.names[r.row]}?"
    p = dict(prompt=prompt or f"{say(r)} {ask}", svg=r.pic(upto, helper, cw=cw), work=frame(f'{BOX} {r.unit}'), wide=True,
             a=f"{fmt(r.ans)} {r.unit} (× {r.k})", **kw)
    if stars:
        p["stars"] = stars
    return p


def steps(r):
    base = (r.a, r.b)[r.row]
    other = (r.b, r.a)[r.row]
    return [f"Write the ratio in the first column: {r.a} {r.names[0]}, {r.b} {r.names[1]}.",
            f"Write {r.known} {r.names[r.row]} in the next column.",
            f"{base} × {r.k} = {r.known}. The arrow is × {r.k}.",
            f"Do the same to the other row: {other} × {r.k} = {fmt(r.ans)}.",
            f"So {fmt(r.ans)} {r.unit}."]


def sup(r):
    c1, c2 = [n.split()[0] for n in r.names] if all(hues(r.names)) else ("blue", "orange")
    return dict(
        concrete=[f"Make one group: {r.a} {c1} cubes and {r.b} {c2} cubes.",
                  f"Make more of the same group until one color shows {r.known}: {r.k} groups.",
                  f"Count the other color: {fmt(r.ans)}."],
        visual=[f"Draw {r.k} groups of {r.a} and {r.b} squares.", "Write the table: one column per group, or jump with × straight away.",
                f"Count by {(r.b, r.a)[r.row]}s: {r.k} times."],
        say="“Do the same to both rows.”",
        tools=[EG(r.k, (r.b, r.a)[r.row])])


def note(r, star="", ell=None, watch=None, tell=None, reveals=None, tier2=None):
    base = (r.a, r.b)[r.row]
    other = (r.b, r.a)[r.row]
    add = r.known - base
    t = dict(
        intro=f"We solve a ratio problem with a ratio table: {r.a} to {r.b}.",
        point=(star + " " if star else "") + f"{say(r)} {base} × {r.k} = {r.known}, so the other row is × {r.k} too: {other} × {r.k} = {fmt(r.ans)}.",
        steps=steps(r),
        ell=ell or f"Frame: “For every {r.a} {r.names[0]}, there are {r.b} {r.names[1]}. Times {r.k}: {fmt(r.ans)}.”",
        tier2=tier2 or f"Make {r.k} groups of {r.a} and {r.b} cubes with the teacher. Then fill the table one column at a time.",
        watch=watch or f"Adding instead of multiplying ({other} + {add} = {other + add}). Response: “What did we do to {base}? Times {r.k}. Do the same to {other}.”",
        tools=[EG(r.k, other), MC(other)], best=[EG(r.k, other), MC(other)], support=sup(r))
    if tell:
        t["tell"] = tell
    if reveals:
        t["reveals"] = reveals
    return N(**t)


JW = R(2, 3, ("juice", "water"), 6, unit="cups of water")
I1 = R(1, 5, ("teachers", "students"), 3)
I2 = R(3, 2, ("red beads", "blue beads"), 12)
I3 = R(2, 5, ("eggs", "cups of flour"), 10, row=1, unit="eggs")
W1 = R(4, 3, ("pencils", "erasers"), 12)
W2 = R(5, 4, ("boys", "girls"), 20)
W3 = R(2, 7, ("laps", "minutes"), 6)
W4 = R(3, 2, ("cups of rice", "cups of water"), 8, row=1, unit="cups of rice")
Y = [R(1, 4, ("cars", "wheels"), 5), R(2, 3, ("red cubes", "blue cubes"), 6), R(3, 5, ("apples", "oranges"), 9),
     R(6, 5, ("boys", "girls"), 30, row=1, unit="boys"), R(4, 7, ("blue cubes", "green cubes"), 20), R(3, 8, ("cats", "dogs"), 21)]
Y7 = R(2, 3, ("cups of flour", "cups of milk"), 8, unit="cups of milk")
Y8 = R(2, 3, ("boys", "girls"), 12, row=1, unit="boys")
E1 = R(3, 4, ("red cubes", "yellow cubes"), 15, unit="yellow")
E2 = R(5, 2, ("stickers", "stars"), 8, row=1, unit="stickers")

L = dict(
    id="G5_Solve_ratio_problems_with_a_ratio_table", warm_h=30, check_h=46,
    slug="g5-solve-ratio-problems-with-a-ratio-table",
    tools=["ruletable", "equalgroups", "multchart", "counters"],
    grade="Grade 5",
    title="Solve ratio problems with a ratio table",
    ican="I can solve a ratio problem with a ratio table.",
    ccss="6.RP.A.3a",
    wrm="Custom CCSS lesson · key lesson (Grade 6 content)",
    student_intro="In this lesson we will solve ratio problems with a ratio table: for every ..., there are ...; do the same to both rows.",
    warm4=[
        dict(q='<p class="big">3 × 6 =</p>', a="18", slide="3 × 6 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q='<p class="big">4 × 7 =</p>', a="28", slide="4 × 7 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q='<p class="big">24 ÷ 3 =</p>', a="8", slide="24 ÷ 3 = ___", strand="Divide", when="last week", calc=True),
        dict(q='<p class="big">5, 10, 15, ___</p>', a="20", slide="5, 10, 15, ___", strand="Patterns", when="last term", calc=True),
    ],
    prereq=[
        dict(q='<p class="big">2 × 4 =</p>', a="8", slide="2 × 4 = ___", calc=True),
        dict(q='<p class="big">3 × ___ = 15</p>', a="5", slide="3 × ___ = 15", calc=True),
        dict(q='<p class="big">5 × 6 =</p>', a="30", slide="5 × 6 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("ratio", "how 2 amounts compare: 2 to 3"), ("for every", "each time we have this many"),
               ("ratio table", "a table of equal ratios")],
        svg=side_by_side(tapes(("juice", "water"), 2, 3, groups=3),
                         rtable(("juice", "water"), [(2, 3), (4, 6), (6, 9)], arrows=[(0, 2, "× 3")])),
        rule="For every 2 cups of juice, there are 3 cups of water. Do the same × to both rows.",
        stem="For every ___, there are ___. × ___ : ___.",
    ),
    ido=[P(I1, upto=None, helper=True), P(I2, upto=None, helper=True), P(I3, upto=None)],
    wedo=[P(W1, upto=0, helper=True), P(W2, upto=0, helper=True), P(W3, upto=0, helper=True), P(W4, upto=0)],
    youdo=[
        P(Y[0], stars=1, helper=True), P(Y[1], stars=1, helper=True), P(Y[2], stars=1, helper=True),
        P(Y[3], stars=2), P(Y[4], stars=2), P(Y[5], stars=2),
        P(Y7, stars=3, prompt="A recipe uses 2 cups of flour for every 3 cups of milk. How much milk for 8 cups of flour?"),
        P(Y8, stars=3, multistep=True, prompt="In a class, for every 2 boys there are 3 girls. There are 12 girls. How many boys?"),
        dict(stars=3, prompt="Laith says: “2 to 3 is the same as 4 to 5. I added 2 to both.” Circle True or False. Explain.",
             svg=tint(("red", "blue"), side_by_side(tapes(("red", "blue"), 2, 3, groups=1), rtable(("red cubes", "blue cubes"), [(2, 3), (4, "?")], upto=1, ask=6))),
             work=frame('True &nbsp; False') + frame(f'2 to 3 is the same as 4 to {BOX}'), wide=True,
             a="6 (False: 2 × 2 = 4, so 3 × 2 = 6: 4 to 6)"),
    ],
    exit=[dict(P(E1, helper=False, cw=100), wide=False), dict(P(E2, helper=False, cw=100), wide=False)],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 6.RP.A.1, 6.RP.A.3a (key lesson in Grade 5)"
L["guide_url"] = ""
L["guide"] = guide(
    one="A ratio says how 2 amounts compare: for every 2 juice, there are 3 water. In a ratio table we multiply both rows by the same number.",
    dnm="Equal ratios come from multiplying both amounts by the same number, never from adding the same number. Find the × from the row we know, then do it to the other row.",
    model="A ratio table: one row per amount with a color chip, the ratio in the first column, the problem's amount in the next column, orange × arrows over and under. Equal groups of colored squares (the tape) show the same ratio.",
    avoid="Adding the same number to both rows (2 to 3 becomes 4 to 5), mixing up the rows, and reading a ratio backwards.",
    strands=["multiply facts", "multiply facts", "divide facts", "count in steps"],
    checks=["2 × 4 = 8.", "3 × 5 = 15.", "5 × 6 = 30."],
    gate="if the facts to 10 × 10 are not secure, give a multiplication chart for every problem and keep to × 2, 3, 4, 5.",
    vocab=[("ratio", "how 2 amounts compare: 2 to 3"), ("for every", "each time we have this many"), ("ratio table", "a table of equal ratios")],
    words=["“For every ..., there are ...”", "“What did we do to this row?”", "“Do the same to both rows.”"],
    routine="Say the ratio. Write it in the first column. Write the amount we know. Find the ×. Do the same × to the other row.",
    route=["1 teacher for every 5 students; 3 teachers: × 3, 15.", "3 red for every 2 blue; 12 red: × 4, 8.", "2 eggs for every 5 cups of flour; 10 cups: × 2, 4 eggs (the bottom row is known)."],
    ido_watch=["<b>Adding (12 − 3 = 9, so 2 + 9 = 11):</b> “We multiplied 3 by 4. Do the same to 2.”"],
    talk="A says the ratio with “for every”, B says the ×. Swap for the next problem.",
    wedo_watch=["<b>Mixing up the rows (puts 20 girls under boys):</b> “Read the names: which row is boys?”"],
    stuck="Give cubes in 2 colors: build one group, then more groups until the known amount is there. Count the other color.",
    indep="Check every student's first ★ problem within 2 minutes. The cube picture stays on the ★ problems.",
    skip="Protect: × 2 to × 5 with the amount on the top row. Unknown on the top row and word problems (★★ and ★★★) are the Harder level.",
    exits=["3 red for every 4 yellow; 15 red: × 5, 20 yellow.", "5 stickers for every 2 stars; 8 stars: × 4, 20 stickers (bottom row known)."],
    show="“For every 2 juice, there are 3 water. How much water for 8 juice?” (12.) “What did you multiply by?”",
    stems="“For every ___, there are ___.” “× ___ : ___.”",
    support="Cubes in 2 colors, a multiplication chart, and printed blank ratio tables (2 rows, 3 columns).",
)
L["warm_guide"] = warm_guide(["multiply facts", "multiply facts", "divide facts", "count in steps"],
                             "Give a multiplication chart for boxes 1 to 3 and a number line for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will solve ratio problems with a ratio table.",
    point="For every 2 cups of juice, there are 3 cups of water. 3 groups: 6 juice and 9 water. 2 × 3 = 6 and 3 × 3 = 9: the same × for both rows.",
    ell="Pre-teach ratio, for every, ratio table. Point to one group of squares: “For every 2 blue, there are 3 orange.”",
    student="“For every 2 juice, there are 3 water. Do the same to both rows.” Choral, partner, alone.",
    tier2="Build 3 groups of 2 blue and 3 orange cubes. Write each group in a column.",
    watch="Adding 2 to both rows (4 and 5). Response: “Count the squares in 2 groups: 4 and 6.”")

finish(L, {
    "prereq": [
        N("We multiply 2 by 4.", "2 groups of 4.", ["4, 8.", "2 × 4 = 8."], "Frame: “2 times 4 is 8.”",
          "Multiplication chart: column 4, row 2.", "Writing 6 (adds). Response: “2 groups of 4.”",
          tools=[MC(4)], best=[MC(4)], support=dict(concrete=["2 groups of 4 counters."], visual=["Count by 4: 4, 8."], say="“2 groups of 4.”", tools=[MC(4)])),
        N("We find the missing factor: 3 × ? = 15.", "How many 3s make 15?", ["Count by 3: 3, 6, 9, 12, 15.", "5 jumps.", "3 × 5 = 15."],
          "Frame: “3 times 5 is 15.”", "Multiplication chart: column 3, find 15.", "Writing 12 (subtracts). Response: “3 times what is 15?”",
          tools=[MC(3)], best=[MC(3)], support=dict(concrete=["15 counters in groups of 3. Count the groups."], visual=["Count by 3 on a number line to 15."], say="“How many 3s?”", tools=[MC(3)])),
        N("We multiply 5 by 6.", "5 groups of 6.", ["6, 12, 18, 24, 30.", "5 × 6 = 30."], "Frame: “5 times 6 is 30.”",
          "Multiplication chart: column 6, row 5.", "Writing 11 (adds). Response: “5 groups of 6.”",
          tools=[MC(6)], best=[MC(6)], support=dict(concrete=["5 groups of 6 counters."], visual=["Count by 6 to 30."], say="“5 groups of 6.”", tools=[MC(6)])),
    ],
    "ido": [note(I1), note(I2, watch="Adding (12 − 3 = 9, so 2 + 9 = 11). Response: “We multiplied 3 by 4. Do the same to 2.”"),
            note(I3, watch="Putting 10 under eggs. Response: “10 is cups of flour. Which row is flour?”")],
    "wedo": [note(W1, ell="Frame: “For every 4 pencils, there are 3 erasers.” Partners say the next part."),
             note(W2, watch="Mixing up the rows (puts 20 under girls). Response: “Read the names: which row is boys?”"),
             note(W3), note(W4, tier2="Give the ×: “2 × 4 = 8.” Students do the other row.")],
    "youdo": [
        note(Y[0], "★", tell="“Use the cube picture.”"), note(Y[1], "★", tell="“Find the ×. Do the same to both rows.”"),
        note(Y[2], "★", tell="“Find the ×. Do the same to both rows.”"),
        note(Y[3], "★★", tell="“The amount we know is on the bottom row.”"), note(Y[4], "★★", tell="“4 times what is 20?”"),
        note(Y[5], "★★", tell="“3 times what is 21?”"),
        note(Y7, "★★★ Read the order: flour first, then milk.", tell="“Draw the table. Name the rows.”"),
        note(Y8, "★★★ The 12 is girls: the bottom row.", tell="“Which row do you know?”",
             ell="Show 2 boys and 3 girls in one group (picture). Frame: “There are 8 boys.”"),
        N("We check Laith's ratio: 2 to 3 and 4 to 5.", "★★★ Equal ratios multiply both rows by the same number; adding does not keep the ratio.",
          ["2 × 2 = 4.", "Do the same to 3: 3 × 2 = 6.", "4 to 6, not 4 to 5. False."],
          "Frame: “False. 2 to 3 is the same as 4 to 6.”", "Build 2 groups of 2 red and 3 blue cubes. Count: 4 red, 6 blue.",
          "Circling True. Response: “Build 2 groups. How many blue?”", tell="“What did Laith do? Should we add or multiply?”",
          tools=[EG(2, 3)], best=[EG(2, 3), MC(3)], support=sup(R(2, 3, ("red", "blue"), 4))),
    ],
    "exit": [note(E1, reveals="Finds × 5 from the top row and does it to the bottom: 20."),
             note(E2, reveals="Works from the bottom row: × 4, 20 stickers.")],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 3 × 6.", steps=["6, 12, 18.", "3 × 6 = 18."], point="3 groups of 6.", ell="Frame: “3 times 6 is 18.”",
        tier2="Multiplication chart: column 6.", watch="Writing 9 (adds). Response: “3 groups of 6.”", tools=[MC(6)]),
    _gd(intro="In this box we multiply 4 × 7.", steps=["Double 7 is 14.", "Double 14 is 28."], point="4 × is double, double.", ell="Frame: “4 times 7 is 28.”",
        tier2="Multiplication chart: column 7.", watch="Writing 11 (adds). Response: “4 groups of 7.”", tools=[MC(7)]),
    _gd(intro="In this box we divide 24 by 3.", steps=["3 times what is 24?", "3 × 8 = 24.", "24 ÷ 3 = 8."], point="Use the times fact.",
        ell="Frame: “24 divided by 3 is 8.”", tier2="24 counters in 3 groups.", watch="Writing 21 (subtracts). Response: “How many 3s make 24?”", tools=[MC(3)]),
    _gd(intro="In this box we continue the pattern 5, 10, 15.", steps=["Each step is + 5.", "15 + 5 = 20."], point="Count by 5.",
        ell="Frame: “The next number is 20.”", tier2="Number line: jumps of 5.", watch="Writing 16. Response: “How much is each jump?”",
        tools=[{"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all"}]),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
