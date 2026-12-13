"""G3 · One-step multiplication and division word problems. Custom CCSS lesson (3.OA.A.3), L8 build 3 (Tim, 12 Dec:
"Build all 4 as shown"; mockup /mnt/project-files/large/L8/build3/2-g3-mult-div-word-problems.png).
Before this lesson G3 taught the × and ÷ signs and facts, but no lesson taught how to CHOOSE × or ÷ for a one-step
story (5 ladders pointed at the two-step lesson). One lesson with × and ÷ side by side (Tim's choice 2). The house
word-problem routine (defs/_wordprob.py, L3): Read, Circle, Draw, Write, Solve, with the G3 Equal groups bar and the
letter n for the unknown. Times as many (4.OA.A.2) is Harder (★★★) only (Tim's choice 1), with the L3 Times as many bar.
Equal groups, arrays and measurement; facts within 100. Money in riyals (QR beside prices)."""
from lessons import BOX, choices, _gd
from defs._cc_b5 import frame, finish, warm_guide, N, guide, learn_guide, T, INK
from defs._cc_b2 import side, WR
import svg
import defs._wordprob as WP

EQ = lambda groups, each, total, unit="": dict({"k": "barmodel", "mode": "equal" if total == "?" else ("share" if each == "?" else "group"),
                                                "groups": groups, "each": each, "total": total}, **({"unit": unit} if unit else {}))
ARR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
EG = lambda g, e, t, item="": dict({"k": "equalgroups", "groups": g, "each": e, "total": t}, **({"item": item} if item else {}))
MC = lambda c: {"k": "multchart", "col": c}

COLS = ["#8ec5ee", "#f6b26b", "#a8d98a", "#f4a6c0", "#c5b3e6", "#ffe08a", "#9fd8d0", "#f7c59f", "#b6d7a8", "#d5a6bd"]


def bar(groups, each, total, W=440, h=62):
    """the G3 Equal groups bar, slide size: the total (or n) over equal groups (each a number or n); the mockup's colors."""
    n = groups if isinstance(groups, int) else 4
    b = f'<path d="M6 46 v-10 H{W - 6} v10" fill="none" stroke="{INK}" stroke-width="3"/>' + T(W / 2, 28, total, 30, "700")
    bw = (W - 12) / n
    for i in range(n):
        b += f'<rect x="{6 + i * bw:.1f}" y="52" width="{bw:.1f}" height="{h}" fill="{COLS[i % 10]}" stroke="{INK}" stroke-width="3"/>'
        b += T(6 + (i + .5) * bw, 52 + h / 2 + 11, each, 30 if n <= 6 else 24, "700")
    return svg._svg(W, 52 + h + 8, b)


def grouping_bar(each, total, W=440, h=62):
    """how many groups: one group drawn, the rest dashed (the L3 bar, slide size)."""
    b = f'<path d="M6 46 v-10 H{W - 6} v10" fill="none" stroke="{INK}" stroke-width="3"/>' + T(W / 2, 28, total, 30, "700")
    bw = (W - 12) / 6
    for i in range(2):
        b += f'<rect x="{6 + i * bw:.1f}" y="52" width="{bw:.1f}" height="{h}" fill="{COLS[i]}" stroke="{INK}" stroke-width="3"/>' + T(6 + (i + .5) * bw, 52 + h / 2 + 11, each, 30, "700")
    b += (f'<rect x="{6 + 2 * bw:.1f}" y="52" width="{W - 12 - 2 * bw:.1f}" height="{h}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="9 6"/>'
          + T(6 + 2 * bw + (W - 12 - 2 * bw) / 2, 52 + h / 2 + 11, "n groups", 26))
    return svg._svg(W, 52 + h + 8, b)


def times_bar(times, one, total, lab=("rope", "hose"), W=440, h=56):
    """Times as many: one bar, then the bar that is n times as long (the L3 bar, slide size)."""
    x0 = 110
    w1 = (W - x0 - 6) / times
    b = (T(x0 - 14, 8 + h / 2 + 9, lab[0], 26, "700", anchor="end")
         + f'<rect x="{x0}" y="8" width="{w1:.1f}" height="{h}" fill="#a8d98a" stroke="{INK}" stroke-width="3"/>' + T(x0 + w1 / 2, 8 + h / 2 + 11, one, 28, "700")
         + T(x0 - 14, 80 + h / 2 + 9, lab[1], 26, "700", anchor="end"))
    for i in range(times):
        b += f'<rect x="{x0 + i * w1:.1f}" y="80" width="{w1:.1f}" height="{h}" fill="#ffe08a" stroke="{INK}" stroke-width="3"/>' + T(x0 + (i + .5) * w1, 80 + h / 2 + 11, one, 28, "700")
    b += f'<path d="M{x0} {84 + h} v10 H{W - 6} v-10" fill="none" stroke="{INK}" stroke-width="3"/>' + T((x0 + W) / 2, 126 + h, total, 30, "700")
    return svg._svg(W, 134 + h, b)


def dots(rows, cols, r=15, gap=12):
    """an array of chairs (squares), one row per row of the story."""
    s = 2 * r + gap
    b = "".join(f'<rect x="{6 + j * s}" y="{6 + i * s}" width="{2 * r}" height="{2 * r}" rx="5" fill="#8ec5ee" stroke="{INK}" stroke-width="2.4"/>'
                for i in range(rows) for j in range(cols))
    return svg._svg(12 + cols * s - gap, 12 + rows * s - gap, b)


def draw_box(W=440, H=120):
    """an empty dashed box to draw the bar in (the You Do Draw row)."""
    b = (f'<rect x="3" y="3" width="{W - 6}" height="{H - 6}" rx="10" fill="white" stroke="#9aa5b1" stroke-width="2.4" stroke-dasharray="10 7"/>'
         + T(18, 32, "Draw your bar here.", 20, fill="#6b7785", anchor="start"))
    return WR(svg._svg(W, H, b))


def rows(op, solve, draw=True):
    """the Write and Solve rows (the Draw row is the picture or an empty box)."""
    return frame(f'Write: {BOX} {op} {BOX} = {BOX}') + frame(f'Solve: {solve}')


L = dict(
    id="G3_One_step_multiplication_and_division_word_problems", warm_h=30, check_h=46,
    tools=["barmodel", "array", "equalgroups", "multchart"],
    grade="Grade 3",
    title="One-step multiplication and division word problems",
    ican="I can solve a word problem with × or ÷ and a bar model.",
    ccss="3.OA.A.3",
    wrm="Custom CCSS lesson · L8 build 3",
    student_intro="In this lesson we will solve word problems with × or ÷. We read, circle, draw a bar, write and solve.",
    warm4=[
        dict(q='<p class="big">6 × 4 =</p>', a="24", slide="6 × 4 = ___", strand="Multiplication", when="fluency", calc=True),
        dict(q='<p class="big">35 ÷ 5 =</p>', a="7", slide="35 ÷ 5 = ___", strand="Division", when="last week", calc=True),
        dict(q='<p class="big">48 + 27 =</p>', a="75", slide="48 + 27 = ___", strand="Add", when="last month", calc=True),
        dict(q=f'How many in all?{dots(3, 5, r=13, gap=10)}{frame(f"3 rows of 5 = {BOX}")}', a="15", slide="3 rows of 5. How many in all?", strand="Arrays", when="last term"),
    ],
    prereq=[
        dict(q=f'Circle the number sentence for 4 groups of 3.{choices(["4 + 3", "4 × 3", "4 − 3"])}', a="4 × 3", slide="4 groups of 3: 4 + 3, 4 × 3 or 4 − 3?"),
        dict(q=f'Share 12 into 3 equal groups. Circle the number sentence.{choices(["12 ÷ 3", "12 − 3", "12 × 3"])}', a="12 ÷ 3", slide="Share 12 into 3 equal groups: 12 ÷ 3, 12 − 3 or 12 × 3?"),
        dict(q='<p class="big">7 × 5 =</p>', a="35", slide="7 × 5 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("equal groups", "groups with the same number in each"), ("multiply (×)", "find the total of equal groups"),
               ("divide (÷)", "share equally, or find how many groups")],
        svg=side(bar(4, "5", "n"), bar(4, "n", "24"), gap=50, words=["4 groups of 5: 4 × 5 = n", "24 shared into 4: 24 ÷ 4 = n"]),
        rule="Read, Circle, Draw, Write, Solve. Find the total of equal groups: multiply. Share, or find how many groups: divide.",
        stem="___ groups of ___ is ___. ___ × ___ = ___.",
    ),
    ido=[
        dict(wide=True, prompt="Sara has 4 bags. Each bag has 5 dates. How many dates in all?", svg=bar(4, "5", "n"),
             work=rows("×", f'Sara has {BOX} dates.'), a="4 × 5 = ? · ? = 20 dates"),
        dict(wide=True, prompt="There are 18 cookies. 3 cookies go in each bag. How many bags?", svg=grouping_bar("3", "18"),
             work=rows("÷", f'There are {BOX} bags.'), a="18 ÷ 3 = ? · ? = 6 bags"),
    ],
    wedo=[
        dict(wide=True, prompt="Omar shares 24 stickers equally into 4 books. How many stickers are in each book?", svg=bar(4, "n", "24"),
             work=rows("÷", f'{BOX} stickers are in each book.'), a="24 ÷ 4 = ? · ? = 6 stickers"),
        dict(wide=True, prompt="A box has 3 rows of eggs. Each row has 6 eggs. How many eggs are there?", svg=side(dots(3, 6), bar(3, "6", "n", W=330), gap=40),
             work=rows("×", f'There are {BOX} eggs.'), a="3 × 6 = ? · ? = 18 eggs"),
        dict(wide=True, prompt="A rope is 20 m long. Ali cuts it into pieces. Each piece is 4 m long. How many pieces?", svg=grouping_bar("4 m", "20 m"),
             work=rows("÷", f'There are {BOX} pieces.'), a="20 ÷ 4 = ? · ? = 5 pieces"),
    ],
    youdo=[
        dict(wide=True, stars=1, prompt="There are 3 plates. Each plate has 6 dates. How many dates in all?", svg=draw_box(),
             work=rows("×", f'There are {BOX} dates.'), a="3 × 6 = ? · ? = 18 dates"),
        dict(wide=True, stars=1, prompt="Mariam has 20 crayons. She shares them equally between 5 friends. How many crayons does each friend get?", svg=draw_box(),
             work=rows("÷", f'Each friend gets {BOX} crayons.'), a="20 ÷ 5 = ? · ? = 4 crayons"),
        dict(wide=True, stars=2, prompt="A room has 5 rows of chairs. Each row has 6 chairs. How many chairs are there?", svg=side(dots(5, 6), draw_box(W=330, H=110), gap=36),
             work=rows("×", f'There are {BOX} chairs.'), a="5 × 6 = ? · ? = 30 chairs"),
        dict(wide=True, stars=2, prompt="There are 28 children. 4 children sit at each table. How many tables?", svg=draw_box(),
             work=rows("÷", f'There are {BOX} tables.'), a="28 ÷ 4 = ? · ? = 7 tables"),
        dict(wide=True, stars=2, prompt="Huda buys 5 packs of pens. Each pack costs QR 3. How much does she pay?", svg=draw_box(),
             work=rows("×", f'She pays QR {BOX}.'), a="5 × 3 = ? · ? = 15. She pays QR 15."),
        dict(wide=True, stars=2, prompt="A ribbon is 30 cm long. Noor cuts it into 5 equal pieces. How long is each piece?", svg=draw_box(),
             work=rows("÷", f'Each piece is {BOX} cm.'), a="30 ÷ 5 = ? · ? = 6 cm"),
        dict(wide=True, stars=3, prompt="A rope is 6 m long. A hose is 3 times as long. How long is the hose?", svg=times_bar(3, "6 m", "n"),
             work=rows("×", f'The hose is {BOX} m.'), a="3 × 6 = ? · ? = 18 m"),
        dict(wide=True, stars=3, prompt="Ali has 8 marbles. Omar has 4 times as many. How many marbles does Omar have?", svg=draw_box(),
             work=rows("×", f'Omar has {BOX} marbles.'), a="4 × 8 = ? · ? = 32 marbles"),
    ],
    exit=[
        dict(wide=True, prompt="There are 3 boxes. Each box has 8 pencils. How many pencils are there?", svg=bar(3, "8", "n", W=330),
             work=frame(f'{BOX} × {BOX} = {BOX}'), a="3 × 8 = 24 pencils"),
        dict(wide=True, prompt="A 30 cm ribbon is cut into pieces. Each piece is 5 cm long. How many pieces?", svg=grouping_bar("5", "30 cm", W=330),
             work=frame(f'{BOX} ÷ {BOX} = {BOX}'), a="30 ÷ 5 = 6 pieces"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 3.OA.A.3"
L["guide_url"] = ""
L["guide"] = guide(
    one="Every one-step × or ÷ story is equal groups: find the total, multiply; share, or find how many groups, divide. Read, Circle, Draw, Write, Solve.",
    dnm="Draw the Equal groups bar before choosing × or ÷, and name what is unknown with n: the total, the number in each group, or the number of groups.",
    model="The Equal groups bar: the total over equal parts. Times as many (★★★ only): one bar, then the bar that is 3 times as long.",
    avoid="Key-word tricks (“each means multiply”). Draw the bar and ask: “Do we know the total?”",
    strands=["multiplication", "division", "add", "arrays"],
    checks=["4 groups of 3 is 4 × 3.", "Share 12 into 3 is 12 ÷ 3.", "7 × 5 = 35."],
    gate="if × and ÷ facts are not secure, give a multiplication chart and keep the numbers within the 2, 5 and 10 tables.",
    vocab=[("equal groups", "groups with the same number in each"), ("multiply (×)", "find the total of equal groups"), ("divide (÷)", "share equally, or find how many groups")],
    words=["“Do we know the total?”", "“What is n?”", "“Point to one group.”"],
    routine=WP.LEARN_ROUTINE,
    route=["4 bags of 5 dates: the total is n, so multiply.", "We Do: 24 shared into 4 (each is n) and a 20 m rope in 4 m pieces (how many is n): divide."],
    ido_watch=["<b>4 + 5 = 9:</b> “4 bags OF 5. Draw 4 equal parts.”"],
    talk="A reads and circles the numbers, B draws the bar. Both say the number sentence.",
    wedo_watch=["<b>24 × 4 = 96 (multiplies the total):</b> “Is 24 the total? Then we share it: divide.”"],
    stuck="Act it out with counters in cups, then draw the bar from the cups.",
    indep="Check every student's first ★ problem within 2 minutes. Counters, cups and multiplication charts on the tables.",
    skip="Protect: one × story and one ÷ story with the bar. The Times as many stories (★★★) are the Harder level.",
    exits=["3 boxes of 8: 3 × 8 = 24. Shows: multiplies for the total.", "30 cm in 5 cm pieces: 30 ÷ 5 = 6. Shows: divides for how many groups."],
    show="“5 bags, 4 apples in each. Amal writes 5 + 4 = 9.” (No: 5 × 4 = 20.) “Draw the bar to show why.”",
    stems="“___ groups of ___ is ___.” “I divide because I know the total.”",
    support="Counters and cups, a multiplication chart, squared paper for the bars.",
)
WP.learn(L, "g3")
L["warm_guide"] = warm_guide(["multiplication", "division", "add", "arrays"], "Give a multiplication chart for boxes 1 and 2 and base 10 blocks for box 3.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will solve word problems with × or ÷. We read, circle, draw a bar, write and solve.",
    point="Every one-step × or ÷ story is equal groups. The bar shows the total over the groups: total unknown, multiply; a group or the number of groups unknown, divide.",
    ell="Pre-teach equal groups (cups with the same counters), multiply, divide. Frame: “4 groups of 5 is 20.”",
    student="“Total unknown: multiply. Total known: divide.” Choral, partner, alone.",
    tier2="Act out each story with counters in cups before drawing the bar.",
    watch="Adding the 2 numbers. Response: “Are they equal groups? Draw the bar.”")


def S(concrete, visual, say, tools):
    return dict(concrete=concrete, visual=visual, say=say, tools=tools)


def mul(g, e, item, tools):
    return S([f"Put {e} counters in each of {g} cups.", f"Count all: {g * e} {item}."], [f"Draw {g} equal parts of {e}.", f"{g} × {e} = {g * e}."], f"“{g} groups of {e} is {g * e}.”", tools)


def share(t, g, item, tools):
    return S([f"Share {t} counters into {g} cups, 1 at a time.", f"Count 1 cup: {t // g} {item}."], [f"Draw a bar of {t} in {g} equal parts.", f"{t} ÷ {g} = {t // g}."], f"“{t} shared into {g} is {t // g} each.”", tools)


def group(t, e, item, tools):
    return S([f"Make {t} counters.", f"Put them in groups of {e}.", f"Count the groups: {t // e}."], [f"Draw {t} dots. Ring groups of {e}.", f"{t} ÷ {e} = {t // e}."], f"“{t} in groups of {e} is {t // e} groups.”", tools)


finish(L, {
    "prereq": [
        N("We match 4 groups of 3 to a number sentence.", "Equal groups: multiply.", ["4 groups of 3.", "Equal groups: ×.", "Circle 4 × 3."], "Frame: “4 groups of 3 is 4 × 3.”", "Make 4 cups of 3 counters.",
          "Circling 4 + 3. Response: “4 groups OF 3: 3, 6, 9, 12.”", tools=[EG(4, 3, "?")], best=[EG(4, 3, "?"), ARR(4, 3)], support=mul(4, 3, "counters", [EG(4, 3, 12)])),
        N("We match sharing 12 into 3 to a number sentence.", "Sharing equally: divide.", ["Share 12 into 3 equal groups.", "Sharing: ÷.", "Circle 12 ÷ 3."], "Frame: “12 shared into 3 is 12 ÷ 3.”", "Share 12 counters into 3 cups.",
          "Circling 12 − 3. Response: “Share equally: divide.”", tools=[EQ(3, "?", 12)], best=[{"k": "sharemat", "total": 12, "groups": 3, "mode": "share"}, EQ(3, "?", 12)], support=share(12, 3, "counters", [EQ(3, "?", 12)])),
        N("We multiply 7 by 5.", "7 groups of 5: count in 5s 7 times.", ["Count in 5s: 5, 10, 15, 20, 25, 30, 35.", "Write 35."], "Frame: “7 times 5 is 35.”", "Multiplication chart, the 5s column.",
          "Writing 12 (7 + 5). Response: “7 groups of 5.”", tools=[MC(5)], best=[ARR(7, 5), MC(5)], support=mul(7, 5, "counters", [ARR(7, 5)])),
    ],
    "ido": [
        N("Sara has 4 bags of 5 dates.", "Equal groups: 4 bags of 5. The total is n, so we multiply.", ["Read.", "Circle.", "Draw.", "Write.", "Solve."], "Act it out: 4 bags, 5 dates each.", "Counters in 4 cups of 5.",
          "Writing 4 + 5 = 9. Response: “4 bags OF 5: draw 4 equal parts.”", tools=[EQ(4, 5, "?", "dates")], best=[EQ(4, 5, "?", "dates"), EG(4, 5, "?", "dates"), ARR(4, 5)],
          say="“The total is n. I multiply.”", student="“4 groups of 5 is 20. Sara has 20 dates.”", support=mul(4, 5, "dates", [EG(4, 5, 20, "dates")])),
        N("18 cookies go in bags of 3.", "We know the total (18) and the number in each bag (3). The number of bags is n: divide.", ["Read.", "Circle.", "Draw.", "Write.", "Solve."],
          "Frame: “18 in groups of 3 is ___ groups.”", "Group 18 counters in 3s.", "Writing 18 × 3 = 54. Response: “Is 18 the total? Then divide.”",
          tools=[EQ("?", 3, 18)], best=[EQ("?", 3, 18), EG("?", 3, 18), ARR(6, 3)], say="“We know the total. I divide.”", support=group(18, 3, "bags", [EQ("?", 3, 18)])),
    ],
    "wedo": [
        N("Omar shares 24 stickers into 4 books.", "Sharing equally: 24 is the total, 4 is the number of groups. Each book is n: divide.", ["Read.", "Circle.", "Draw.", "Write.", "Solve."],
          "Partners: A circles, B draws the bar.", "Share 24 counters into 4 cups.", "Writing 24 × 4. Response: “Shares equally: we know the total.”",
          tools=[EQ(4, "?", 24)], best=[EQ(4, "?", 24), {"k": "sharemat", "total": 24, "groups": 4, "mode": "share"}, ARR(4, 6)], support=share(24, 4, "stickers", [EQ(4, "?", 24)])),
        N("A box has 3 rows of 6 eggs.", "An array is equal groups: 3 rows of 6. The total is n: multiply.", ["Read.", "Circle.", "Draw.", "Write.", "Solve."],
          "Frame: “3 rows of 6 is ___.”", "Build 3 rows of 6 counters.", "Writing 9 (3 + 6). Response: “Count the rows: 3 groups of 6.”",
          tools=[ARR(3, 6), EQ(3, 6, "?", "eggs")], best=[ARR(3, 6), EQ(3, 6, "?", "eggs"), MC(6)], support=mul(3, 6, "eggs", [ARR(3, 6)])),
        N("A 20 m rope is cut into 4 m pieces.", "We know the total length (20 m) and each piece (4 m). The number of pieces is n: divide.", ["Read.", "Circle.", "Draw.", "Write.", "Solve."],
          "Pre-teach cut and piece with a paper strip.", "Mark a 20 cm paper strip every 4 cm. Count the pieces.", "Writing 80 (20 × 4). Response: “Is 20 m the whole rope?”",
          tools=[EQ("?", 4, 20, "m")], best=[EQ("?", 4, 20, "m"), {"k": "numberline", "from": 0, "to": 20, "step": 4, "labels": "all"}],
          support=group(20, 4, "pieces", [{"k": "numberline", "from": 0, "to": 20, "step": 4, "labels": "all"}])),
    ],
    "youdo": [
        N("3 plates of 6 dates.", "★ Equal groups: the total is n, multiply.", ["Read.", "Circle.", "Draw.", "Write.", "Solve."], "Frame: “3 groups of 6 is ___.”", "Counters on 3 plates.",
          "Writing 9. Response: “3 plates OF 6.”", tell="“Draw 3 equal parts.”", tools=[EQ(3, 6, "?", "dates")], best=[EQ(3, 6, "?", "dates"), EG(3, 6, "?", "dates")], support=mul(3, 6, "dates", [EG(3, 6, 18, "dates")])),
        N("20 crayons shared between 5 friends.", "★ Sharing equally: divide.", ["Read.", "Circle.", "Draw.", "Write.", "Solve."], "Frame: “Each friend gets ___.”", "Share 20 counters into 5 cups.",
          "Writing 100. Response: “Shares: we know the total.”", tell="“Is 20 the total?”", tools=[EQ(5, "?", 20)], best=[EQ(5, "?", 20), {"k": "sharemat", "total": 20, "groups": 5, "mode": "share"}],
          support=share(20, 5, "crayons", [EQ(5, "?", 20)])),
        N("5 rows of 6 chairs.", "★★ An array: 5 rows of 6, multiply.", ["Read.", "Circle.", "Draw.", "Write.", "Solve."], "Frame: “5 rows of 6 is ___.”", "Count the rows of the array in 6s.",
          "Writing 11. Response: “5 groups of 6.”", tell="“Each row is a group.”", tools=[ARR(5, 6)], best=[ARR(5, 6), EQ(5, 6, "?", "chairs")], support=mul(5, 6, "chairs", [ARR(5, 6)])),
        N("28 children, 4 at each table.", "★★ We know the total and the number in each group: divide.", ["Read.", "Circle.", "Draw.", "Write.", "Solve."], "Frame: “There are ___ tables.”", "Group 28 counters in 4s.",
          "Writing 112. Response: “Is 28 the total?”", tell="“How many groups of 4?”", tools=[EQ("?", 4, 28)], best=[EQ("?", 4, 28), EG("?", 4, 28)], support=group(28, 4, "tables", [EQ("?", 4, 28)])),
        N("5 packs of pens at QR 3 each.", "★★ Equal groups of money: 5 groups of QR 3, multiply.", ["Read.", "Circle.", "Draw.", "Write.", "Solve."], "Frame: “She pays QR ___.”", "QR 1 notes: 5 groups of 3.",
          "Writing QR 8. Response: “5 packs, QR 3 each: 5 equal parts.”", tell="“Each pack is one group.”", tools=[EQ(5, 3, "?", "QR")], best=[EQ(5, 3, "?", "QR"), {"k": "coins", "currency": "QR", "bills": [1] * 15}],
          support=mul(5, 3, "riyals", [EQ(5, 3, "?", "QR")])),
        N("A 30 cm ribbon cut into 5 equal pieces.", "★★ Sharing a length into 5 equal parts: divide.", ["Read.", "Circle.", "Draw.", "Write.", "Solve."], "Frame: “Each piece is ___ cm.”", "Fold a 30 cm strip into 5 equal parts.",
          "Writing 150. Response: “The whole ribbon is 30 cm.”", tell="“5 equal parts of 30.”", tools=[EQ(5, "?", 30, "cm")], best=[EQ(5, "?", 30, "cm"), {"k": "ruler", "unit": "cm", "length": 30}],
          support=share(30, 5, "cm", [EQ(5, "?", 30, "cm")])),
        N("A hose is 3 times as long as a 6 m rope.", "★★★ Times as many: the hose bar is 3 rope bars long, multiply.", ["Read.", "Circle.", "Draw.", "Write.", "Solve."], "Frame: “3 times as long as 6 m is ___.”",
          "Lay 3 strips of 6 cm next to 1 strip.", "Writing 9 (3 + 6). Response: “3 times as long: 3 rope bars.”", tell="“Draw the rope, then 3 ropes for the hose.”",
          tools=[EQ(3, 6, "?", "m")], best=[EQ(3, 6, "?", "m"), MC(6)],
          support=mul(3, 6, "m", [EQ(3, 6, "?", "m")])),
        N("Omar has 4 times as many marbles as Ali's 8.", "★★★ Times as many: Omar's bar is 4 of Ali's bars, multiply.", ["Read.", "Circle.", "Draw.", "Write.", "Solve."], "Frame: “4 times as many as 8 is ___.”",
          "Make 8 cubes, then 4 towers of 8.", "Writing 12 (4 + 8). Response: “4 times as many: 4 bars of 8.”", tell="“Draw Ali's bar, then Omar's bar.”",
          tools=[EQ(4, 8, "?", "marbles")], best=[EQ(4, 8, "?", "marbles"), MC(8)], support=mul(4, 8, "marbles", [EQ(4, 8, "?", "marbles")])),
    ],
    "exit": [
        N("3 boxes of 8 pencils.", "Equal groups: the total is n, multiply.", ["3 × 8 = 24."], "Read the problem aloud once.", "Counters allowed.", "Writing 11 (3 + 8). Note who adds.",
          reveals="Multiplies for the total.", tools=[EQ(3, 8, "?", "pencils")], best=[EQ(3, 8, "?", "pencils"), EG(3, 8, "?")], support=mul(3, 8, "pencils", [EQ(3, 8, "?", "pencils")])),
        N("A 30 cm ribbon in 5 cm pieces.", "We know the total and each piece: divide.", ["30 ÷ 5 = 6."], "Read the problem aloud once.", "Allow a ruler.", "Writing 150 (30 × 5). Note it for tomorrow.",
          reveals="Divides to find how many groups.", tools=[EQ("?", 5, 30, "cm")], best=[EQ("?", 5, 30, "cm"), {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all"}],
          support=group(30, 5, "pieces", [{"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all"}])),
    ],
})

# Page cap (G3 5 pages): the eggs array We Do moves to You Do (★★, Extra Practice); the chairs array You Do keeps arrays on the sheet.
_eggs = L["wedo"].pop(1)
_eggs["stars"] = 2
L["youdo"].insert(3, _eggs)
# the cookies I Do (÷, how many groups) moves to You Do (★, Extra Practice): the rope We Do teaches the same model
_cook = L["ido"].pop(1)
_cook["stars"] = 1
L["youdo"].insert(2, _cook)

# ---- the house routine (L3): Read, Circle, Draw, Write, Solve, with the Equal groups bar picture and tool ----
WP.rcdws(L, {
    "ido": ["Equal groups"],
    "wedo": ["Equal groups", "Equal groups"],
    "youdo": ["Equal groups"] * 8 + ["Times as many", "Times as many"],
    "exit": [("Equal groups", "3 × 8 = ? · ? = 24"), ("Equal groups", "30 ÷ 5 = ? · ? = 6")],
}, g="g3")
# measurement grouping (how many pieces): the routine's guess is sharing, so the bar and tool are set by hand
for _p, (_e, _t) in ((L["wedo"][1], (4, 20)), (L["exit"][1], (5, 30))):
    WP.put_pic(_p, WP.bar_svg("Equal groups", "?", _e, _t))
    WP.add_tool(_p, {"k": "barmodel", "mode": "group", "groups": "?", "each": _e, "total": _t})

# the letter n for the unknown (as on the bars and in the two-step lesson): "Write 4 × 5 = ?" reads "Write 4 × 5 = n."
import re as _re  # noqa: E402
for _sec in ("ido", "wedo", "youdo", "exit"):
    for _p in L[_sec]:
        _p["guide"] = _re.sub(r"(<li>Write [^<]*?= )\?(</li>)", r"\1n.\2", str(_p["guide"]))

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 6 × 4.", steps=["6 groups of 4.", "Count in 4s: 4, 8, 12, 16, 20, 24."], point="6 × 4 is 6 groups of 4.", ell="Frame: “6 times 4 is 24.”",
        tier2="Multiplication chart.", watch="Writing 10 (6 + 4). Response: “6 groups of 4.”", tools=[MC(4)], support=mul(6, 4, "counters", [ARR(6, 4)])),
    _gd(intro="In this box we divide 35 by 5.", steps=["How many 5s make 35?", "5, 10, 15, 20, 25, 30, 35: 7."], point="35 ÷ 5: count in 5s to 35.", ell="Frame: “35 divided by 5 is 7.”",
        tier2="Count in 5s on fingers.", watch="Writing 30 (35 − 5). Response: “How many 5s?”", tools=[{"k": "numberline", "from": 0, "to": 35, "step": 5, "labels": "all"}],
        support=group(35, 5, "groups", [EQ("?", 5, 35)])),
    _gd(intro="In this box we add 48 + 27.", steps=["Tens: 40 + 20 = 60.", "Ones: 8 + 7 = 15.", "60 + 15 = 75."], point="15 ones is 1 ten and 5 ones.", ell="Frame: “48 plus 27 is 75.”",
        tier2="Base 10 blocks.", watch="Writing 65 (forgets the ten). Response: “15 ones: 1 ten and 5 ones.”", tools=[{"k": "column", "op": "+", "a": 48, "b": 27}],
        support=S(["Build 48 and 27 with base 10.", "Exchange 10 ones for 1 ten: 75."], ["Number line: 48, +20 to 68, +7 to 75."], "“10 ones make 1 ten.”", [{"k": "base10", "a": 48, "b": 27, "op": "+"}])),
    _gd(intro="In this box we count an array.", steps=["3 rows.", "5 in each row.", "5, 10, 15."], point="An array is equal groups: 3 rows of 5 is 15.", ell="Frame: “3 rows of 5 is 15.”",
        tier2="Count each row in 5s.", watch="Writing 8 (3 + 5). Response: “3 rows OF 5.”", tools=[ARR(3, 5)], support=mul(3, 5, "squares", [ARR(3, 5)])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
