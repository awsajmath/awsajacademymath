"""Grade 2 · Compare capacity and volume.
Sources: WRM Y3 Spring Block 4 (Mass and capacity) Step 10 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Capacity is how much a container can hold; volume is how much liquid is in it.
Read each pitcher scale, make the units the same (1 liter = 1,000 mL), then compare the numbers with <, > or = and order.
Simplified for Grade 2 (SPED / ELL): same-unit comparisons first, liters against milliliters at ★★ and ★★★ only.
CCSS: K.MD.A.2 (compare two objects by a measurable attribute) as listed on the site, plus 2.NBT.A.4 (compare
3-digit numbers). Test formats practised: multiple choice, true / false statements, "Explain why". Pictures are our
own: measuring pitchers with scales in mL, glasses and everyday containers. US spelling (liter, milliliter). Year build yb38."""
from defs._yb38 import (N, attach, finish_warm, guide, gd, vis, big, fr, choices, pick, TF, wq, Wm, calc, nc, labeled,
                        mc, tf_rows, jug, glasses, rect_parts, svg)

SYM = lambda a, b: big(f'{a} {{B}} {b}'.replace(' mL', '&nbsp;mL').replace(' L ', '&nbsp;L ').replace('a liter', 'a&nbsp;liter'))


def jugs(*specs, gap=30):
    """pitchers side by side with letters A, B: specs = (value, maxv, major, minor)."""
    return labeled([jug(v, maxv=m, major=M, minor=n, h=250, w=160) for v, m, M, n in specs], gap=gap)


def rect(w, h, s=26):
    b = (f'<rect x="76" y="34" width="{w*s}" height="{h*s}" fill="#fdf0c8" stroke="#222" stroke-width="3"/>'
         f'<text x="{76+w*s/2}" y="26" font-family="Andika, sans-serif" font-size="26" font-weight="700" text-anchor="middle">{w} cm</text>'
         f'<text x="68" y="{34+h*s/2+9}" font-family="Andika, sans-serif" font-size="26" font-weight="700" text-anchor="end">{h} cm</text>')
    return nc(svg._svg(w * s + 86, h * s + 44, b))


WARM4 = [
    calc("5 × 3 =", "15", "Multiply", "fluency"),
    dict(q='<p class="big">56 + 32</p>', a="88", slide="56 + 32 = ___ (column method)", strand="Add 2-digit numbers", when="last term", calc=True),
    Wm(wq("Find the perimeter.", rect(5, 3), "{B} cm"), "16 cm", "A rectangle 5 cm by 3 cm. Perimeter = ___ cm", "Perimeter", "last month"),
    Wm(wq("Circle. 1 foot is the same as:", None, None) + choices(["10 inches", "12 inches"]), "12 inches",
       "1 foot is the same as 10 inches or 12 inches?", "Length", "last week"),
]

L = dict(
    id="G2_Compare_capacity_and_volume", warm_h=30, check_h=46,
    tools=["jug", "compare", "numberline"],
    grade="Grade 2",
    title="Compare capacity and volume",
    ican="I can read a pitcher in milliliters. I can compare volumes with <, > and =.",
    ccss="K.MD.A.2, 2.NBT.A.4",
    wrm="WRM Year 3 · Spring Block 4 · Step 10",
    prereq=[
        dict(q=wq("Write &lt;, &gt; or =.", None, "350 {B} 400"), a="<", slide="350 ___ 400"),
        dict(q=wq("Complete.", None, "1 L = {B} mL"), a="1,000", slide="1 liter = ___ milliliters"),
        dict(q=wq("How much water?", jug(300, maxv=500, major=100, minor=50, h=220, w=150), "{B} mL"), a="300 mL", slide="Read the pitcher. ___ mL"),
    ],
    intro=dict(
        vocab=[("capacity", "the most a container can hold"), ("volume", "how much liquid is in it now"), ("milliliter", "a small unit of liquid volume (mL)")],
        svg=jug(600, maxv=1000, major=200, minor=100, h=200, w=140),
        rule="Read each pitcher. Make the units the same: 1 L = 1,000 mL. Then compare the numbers.",
        stem="The volume in A is ___ than the volume in B because ___.",
    ),
    ido=[
        dict(prompt="Read the pitcher.", svg=jug(600, maxv=1000, major=200, minor=100, h=280, w=190),
             work=fr("The capacity is {B} mL.") + fr("The volume is {B} mL."), a="capacity 1,000 mL; volume 600 mL",
             notes="The top mark is the most it can hold: capacity 1,000 mL. The water is at 600 mL: the volume."),
        dict(wide=True, prompt="Write &lt;, &gt; or =.", svg=jugs((400, 1000, 200, 100), (700, 1000, 200, 100)), work=SYM("400 mL", "700 mL"), a="400 mL < 700 mL",
             notes="Same unit (mL), so compare the numbers: 400 is less than 700."),
        dict(prompt="Write &lt;, &gt; or =.", svg=None, work=fr("3 L = {B} mL") + SYM("3 L", "300 mL"), a="3,000 mL. 3 L > 300 mL",
             notes="Make the units the same: 3 L is 3,000 mL. 3,000 mL is more than 300 mL."),
    ],
    wedo=[
        dict(prompt="Read the pitcher.", svg=jug(250, maxv=500, major=100, minor=50, h=280, w=190), work=fr("{B} mL"), a="250 mL"),
        dict(prompt="Write &lt;, &gt; or =.", svg=jugs((600, 1000, 200, 100), (400, 500, 100, 50)), work=SYM("A", "B"), a="A > B (600 mL > 400 mL)"),
        dict(prompt="Tamim says: “500 mL is more than 1 L because 500 is more than 1.” Circle True or False.", svg=None,
             work=TF + fr("1 L = {B} mL"), a="False. 1 L = 1,000 mL, so 1 L is more."),
        dict(prompt="Order the volumes. Start with the greatest.", svg=None, work=choices(["300 mL", "1 L", "750 mL"]) + fr("{B} {B} {B}"),
             a="1 L, 750 mL, 300 mL"),
    ],
    youdo=[
        dict(stars=1, prompt="Read the pitcher.", svg=jug(400, maxv=500, major=100, minor=50, h=280, w=190), work=fr("{B} mL"), a="400 mL"),
        dict(stars=1, wide=True, prompt="Write &lt;, &gt; or =.", svg=None, work=SYM("200 mL", "500 mL"), a="200 mL < 500 mL"),
        dict(stars=1, prompt="Find the capacity of the pitcher: the top mark.", svg=jug(300, maxv=500, major=100, minor=50, h=280, w=190), work=fr("The capacity is {B} mL."), a="500 mL"),
        dict(stars=2, prompt="Circle the pitcher with more water.", svg=jugs((700, 1000, 200, 100), (300, 500, 100, 50)), work=choices(["A", "B"]),
             a="A (700 mL > 300 mL)"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", svg=None, work=SYM("1 L", "900 mL"), a="1 L > 900 mL (1,000 mL > 900 mL)"),
        dict(stars=2, prompt="Which is the greatest volume? Circle it.", svg=None, work=mc(["450 mL", "1 L", "800 mL"]), a="b) 1 L"),
        dict(stars=3, prompt="Write &lt;, &gt; or =. Explain why.", svg=None,
             work=SYM("half a liter", "600 mL") + fr("Half a liter is {B} mL."), a="half a liter < 600 mL, because half a liter is 500 mL"),
        dict(stars=3, wide=True, prompt="Circle True or False for each.", svg=None, work=tf_rows("2 L = 2,000 mL", "4 L &lt; 400 mL"),
             a="True. False (4 L = 4,000 mL, so 4 L > 400 mL)."),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", svg=None, work=SYM("5 L", "200 mL"), a="5 L > 200 mL"),
        dict(wide=True, prompt="Which is more: half a liter or 400 mL? Explain why.", svg=None,
             work=choices(["half a liter", "400 mL"]) + fr("Half a liter is {B} mL."), a="half a liter, because half a liter is 500 mL"),
    ],
)
L["student_intro"] = "In this lesson we will read pitchers and compare volumes. We make the units the same, then compare."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, grid paper for box 2, a ruler for box 3 and a foot ruler for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 4 · Step 10 · Compare capacity and volume"
L["guide_url"] = "https://drive.google.com/file/d/1G6c7ZZPGZQfuPZUThH7uf57w_PqPLmgs/view"
L["guide"] = guide(
    one="Capacity is how much a container can hold and volume is how much liquid is in it; read each scale, make the units the same, then compare with <, > or =.",
    dnm="compare the numbers, not the height of the pitcher or the water. 300 mL is NOT more than 3 L: 3 L = 3,000 mL.",
    model="Two pitcher scales read as number lines: find what each mark is worth, read the water, then compare the mL values.",
    avoid="Comparing liters and milliliters without changing to the same unit; adding volumes (next step).",
    strands=["multiply (fluency)", "add 2-digit numbers (last term)", "perimeter (last month)", "length (last week)"],
    checks=["350 < 400.", "1 L = 1,000 mL.", "Read a pitcher: 300 mL."],
    gate="if 1 L = 1,000 mL is not secure, stay with same-unit pairs (mL and mL) and label a real 1 L pitcher.",
    vocab=[("capacity", "the most a container can hold"), ("volume", "how much liquid is in it now"), ("milliliter", "a small unit of liquid volume (mL)")],
    words=["“Are we comparing capacity or volume?”", "“What is each mark worth on this scale?”", "“Are the units the same? What do we do first?”"],
    routine="Read it, mark the level, make the units the same, compare, explain.",
    route=["Capacity or volume?", "Read each scale: what is each mark worth?", "Check the units: same unit, compare the numbers.",
           "Different units: change liters to mL (1 L = 1,000 mL).", "Write <, > or =.", "Order a set and explain with the stem."],
    ido_watch=["<b>Says 300 mL > 3 L:</b> “3 L is 3,000 mL. Now which is more?”", "<b>Says the higher water is more:</b> “Different pitchers, different marks: read the number.”"],
    talk="Partner A reads pitcher A. Partner B reads pitcher B. Together: “The volume in A is ___ than the volume in B because ___.”",
    wedo_watch=["<b>Agrees with Tamim:</b> “1 L = 1,000 mL. Is 500 more than 1,000?”", "<b>Misreads 250 as 300:</b> “Count the marks: each small mark is 50.”"],
    stuck="Forced choice: “1 L or 600 mL: which is more?” Then “How do you know?”",
    indep="Check every student's first ★ problem within 2 minutes. A 1 L pitcher and a 500 mL pitcher with water on the table. Read each question aloud.",
    skip="Protect: read a scale and compare same-unit amounts. Leave half a liter and True or False until same-unit comparing is secure.",
    exits=["5 L > 200 mL: changes 5 L to 5,000 mL.", "Half a liter: it is 500 mL, more than 400 mL."],
    show="Show Tamim: “500 mL is more than 1 L because 500 > 1.” “Do you agree? Why not?”",
    stems="“There are 1,000 mL in 1 L.” “I made the units the same first.” “3 L is 3,000 mL, so 3 L > 300 mL.”",
    support="A 1 liter pitcher, a 500 mL pitcher, water, a place value chart, sticky notes for the water line.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: capacity, volume, milliliter.",
                      point="The pitcher's top mark is its capacity; the water line is the volume. A pitcher scale is a number line standing up.",
                      ell="Point to the top mark: “capacity”. Point to the water line: “volume”. Students echo and point on their own pitcher picture.",
                      student="“The capacity is 1,000 mL. The volume is 600 mL.” Rehearse: choral, partner, on your own.",
                      tier2="Lay a number line beside the pitcher scale; count the marks in 100s.",
                      watch="Students who read the capacity as the volume. Response: “Where is the water?”")

JG = lambda v, m=1000, st=100: {"k": "jug", "value": v, "max": m, "step": st, "unit": "ml"}
CMP = lambda a, b: {"k": "compare", "a": a, "b": b, "towers": False}
attach(L, {
    "prereq": [
        N("In this problem we compare 350 and 400.", "Compare the hundreds first: 3 hundreds is less than 4 hundreds.", ["Look at the hundreds.", "3 < 4.", "Write <."],
          "Frame: “350 is less than 400.”", "Use a number line 300 to 400.", "Writing >. Response: “Compare the hundreds.”", tools=[CMP(350, 400)]),
        N("In this problem we recall liters and milliliters.", "1 liter is 1,000 milliliters.", ["Say “1 liter is 1,000 milliliters.”", "Write 1,000."],
          "Choral: “1 L = 1,000 mL.”", "Show a 1 L pitcher with its marks.", "Writing 100. Response: “Count the 100s to the top: 10 of them.”", tools=[JG(1000)]),
        N("In this problem we read a pitcher.", "Each long mark is 100 mL; the water is at 300.", ["Find the water line.", "Read the number.", "Write 300."],
          "Frame: “There are 300 mL.”", "Put a finger on the water line.", "Writing 3. Response: “What does each mark show?”", tools=[JG(300, 500)]),
    ],
    "ido": [
        N("In this problem we find capacity and volume in 1 pitcher.", "Capacity is the top mark (1,000 mL); volume is the water line (600 mL).",
          ["Find the top mark: 1,000.", "Find the water line: 600.", "Write both."], "Frame: “The capacity is 1,000 mL. The volume is 600 mL.”",
          "Use a real pitcher with water.", "Writing 600 for capacity. Response: “Is that the most it can hold?”", say="“Are we comparing capacity or volume?”", tools=[JG(600)]),
        N("In this problem the units are the same.", "Both are in mL, so we compare the numbers: 400 < 700.", ["Read A: 400 mL.", "Read B: 700 mL.", "Write <."],
          "Frame: “The volume in A is less than the volume in B.”", "Put sticky notes on the water lines.", "Writing >. Response: “Which number is greater?”", tools=[JG(400), JG(700)]),
        N("In this problem the units are different.", "Change liters to mL first: 3 L is 3,000 mL, so 3 L is more.", ["3 L = 3,000 mL.", "Compare 3,000 and 300.", "Write >."],
          "Frame: “3 L is 3,000 mL, so 3 L > 300 mL.”", "Use a place value chart for 3,000 and 300.", "Writing < (3 is less than 300). Response: “Make the units the same.”",
          student="“I made the units the same first.”", tools=[CMP(3000, 300)]),
    ],
    "wedo": [
        N("In this problem the water is between 2 labels.", "Each small mark is 50 mL; halfway between 200 and 300 is 250.", ["Find 200 and 300.", "The water is halfway.", "Write 250."],
          "Partner says the reading.", "Count the small marks: 200, 250, 300.", "Writing 200 or 300. Response: “What is each small mark worth?”", tools=[JG(250, 500, 50)]),
        N("In this problem the pitchers have different scales.", "Read the numbers, not the height: A 600 mL, B 400 mL.", ["Read A: 600.", "Read B: 400.", "Write >."],
          "Frame: “The volume in A is more than the volume in B.”", "Read each pitcher with a finger.", "Writing < (B looks higher). Response: “Read the number.”", tools=[JG(600), JG(400, 500)]),
        N("In this problem we check Tamim's idea.", "1 L is 1,000 mL, and 1,000 is more than 500.", ["1 L = 1,000 mL.", "Compare 500 and 1,000.", "Circle False."],
          "Frame: “False. 1 L is 1,000 mL.”", "Pour 500 mL into a 1 L pitcher.", "Circling True. Response: “Are the units the same?”", tools=[CMP(500, 1000)]),
        N("In this problem we order 3 volumes.", "Make all mL: 300, 1,000, 750. Greatest first.", ["1 L = 1,000 mL.", "Order 1,000, 750, 300.", "Write them."],
          "Frame: “1 L is the greatest.”", "Write each in mL on a sticky note.", "Putting 300 mL last as 1 L. Response: “Change 1 L to mL.”",
          tools=[{"k": "numberline", "from": 0, "to": 1000, "step": 250, "marks": [300, 750, 1000]}]),
    ],
    "youdo": [
        N("In this problem we read a pitcher.", "The water is at 400 mL.", ["Find the water line.", "Write 400."], "Frame: “There are 400 mL.”",
          "Put a finger on the line.", "Writing 500 (the top). Response: “Where is the water?”", tell="“Read the water line, not the top.”", tools=[JG(400, 500)]),
        N("In this problem the units are the same.", "200 < 500.", ["Same unit.", "Compare: 200 < 500.", "Write <."], "Frame: “200 mL is less than 500 mL.”",
          "Use a number line.", "Writing >. Response: “Open side to the greater amount.”", tell="“Same unit: compare the numbers.”", tools=[CMP(200, 500)]),
        N("In this problem we find capacity.", "The top mark is the capacity: 500 mL.", ["Find the top mark.", "Write 500."], "Frame: “The capacity is 500 mL.”",
          "Point to the top mark.", "Writing 300 (the water). Response: “Capacity is the most it can hold.”", tell="“Capacity is the top mark.”", tools=[JG(300, 500)]),
        N("In this problem the pitchers have different scales.", "Read the numbers: A 700 mL, B 300 mL.", ["Read A.", "Read B.", "Circle A."],
          "Frame: “Pitcher A has more water.”", "Read each with a finger.", "Circling the pitcher that looks fuller. Response: “Read the number.”",
          tell="“Read the numbers, not the height.”", tools=[JG(700), JG(300, 500)]),
        N("In this problem the units are different.", "1 L = 1,000 mL, and 1,000 > 900.", ["1 L = 1,000 mL.", "Compare 1,000 and 900.", "Write >."],
          "Frame: “1 L is more than 900 mL.”", "Use a place value chart.", "Writing <. Response: “Make the units the same.”",
          tell="“Change liters to mL first.”", tools=[CMP(1000, 900)]),
        N("In this problem we find the greatest.", "In mL: 450, 1,000, 800. The greatest is 1 L.", ["Change 1 L to 1,000 mL.", "Compare.", "Circle b)."],
          "Frame: “1 L is the greatest.”", "Write each in mL.", "Circling 800 mL. Response: “What is 1 L in mL?”",
          tell="“Make all the units the same.”", tools=[CMP(800, 1000)]),
        N("In this problem we compare half a liter.", "Half of 1,000 mL is 500 mL, and 500 < 600.", ["Half a liter = 500 mL.", "Compare 500 and 600.", "Write <."],
          "Frame: “Half a liter is 500 mL, so it is less than 600 mL.”", "Pour half of a 1 L pitcher.", "Writing > (half sounds big). Response: “What is half of 1,000?”",
          tell="“Change half a liter to mL.”", reveals="Explains with units. Skip if overloaded.", tools=[JG(500)]),
        N("In this problem we check 2 statements.", "2 L = 2,000 mL is true. 4 L is 4,000 mL, so 4 L < 400 mL is false.",
          ["Change liters to mL.", "Check each one.", "Circle True, then False."], "Frame: “4 L is 4,000 mL.”",
          "Use a place value chart.", "Circling True for 4 L < 400 mL. Response: “Make the units the same.”",
          tell="“Check each line on its own.”", reveals="True or false with units. Skip if overloaded.", tools=[CMP(4000, 400)]),
    ],
    "exit": [
        N("In this problem the units are different.", "5 L = 5,000 mL > 200 mL.", ["Change 5 L to mL.", "Write >."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing <. Note it.", reveals="Changes units before comparing.", tools=[CMP(5000, 200)]),
        N("In this problem we compare half a liter.", "Half a liter is 500 mL, and 500 mL > 400 mL.", ["Half a liter = 500 mL.", "Circle half a liter."], "Read the question aloud.",
          "Read aloud.", "Circling 400 mL. Note it.", reveals="Explains with units.", tools=[JG(500), CMP(500, 400)]),
    ],
})


# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides (def-only)
from lessons import _gd as _gd_s


class _Gs(str):
    pass


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _G(**kw):
    g = _Gs(_gd_s(**kw)); g.kw = kw
    return g


def _add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide")
            kw = dict(getattr(g, "kw", None) or {})
            if kw:
                kw["support"] = s
                p["guide"] = _G(**kw)
            else:                                   # an older note string: add the card after it
                assert g, (L["id"], sec, "no guide")
                p["guide"] = str(g) + _gd_s(support=s)


def _cmp(a, ua, b, ub, sym):
    """support card: compare 2 amounts (in mL after changing L to mL)."""
    ma, mb = a * (1000 if ua == "L" else 1), b * (1000 if ub == "L" else 1)
    conc = [f"Fill a pitcher to {ma:,} mL and another to {mb:,} mL (or use the pitcher pictures).", "Stand them side by side on the table.",
            f"Read the numbers: {ma:,} mL {sym} {mb:,} mL."]
    if "L" in (ua, ub):
        conc.insert(0, "Show a 1 liter pitcher: it holds 1,000 mL.")
    vis = [f"Draw a number line 0 to {max(ma, mb):,}.", f"Mark {ma:,} and {mb:,}.", "The one further right is more."]
    tl = [JG(ma, max(1000, ma)), JG(mb, max(1000, mb)), CMP(ma, mb)] if max(ma, mb) <= 1000 else [CMP(ma, mb), {"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4, 5]}]
    return _S(conc[:4], vis, "“Make the units the same. Then compare the numbers.”", tl)


def _read(v, m, st, what="volume"):
    return _S([f"Pour water into a {m} mL pitcher up to the {v} mark.", "Put a sticky note on the water line.", "Read the number by the note."],
              [f"Draw the pitcher scale as a number line standing up: 0 to {m}.", f"Count the marks in {st}s up to the water.", f"The {what} is {v if what == 'volume' else m} mL."],
              "“The top mark is the capacity. The water line is the volume.”", [JG(v, m, st)])


L["warm4_guides"] = [
    _G(intro="In this box we multiply 5 by 3.", steps=["Make 3 groups of 5.", "Count in 5s: 5, 10, 15.", "Write 15."],
       point="5 × 3 means 3 groups of 5, so we count in 5s 3 times.", ell="Frame: “3 groups of 5 is ___.”", tier2="Counters in 3 rows of 5.",
       watch="Writing 8 (adds). Response: “× means groups of. Count the groups.”", tools=[{"k": "array", "rows": 3, "cols": 5}],
       support=_S(["Put 5 counters on each of 3 plates.", "Count in 5s: 5, 10, 15."], ["Draw 3 rows of 5 dots.", "Count each row: 5, 10, 15."],
                  "“3 groups of 5 is 15.”", [{"k": "equalgroups", "groups": 3, "each": 5, "total": 15}, {"k": "array", "rows": 3, "cols": 5}])),
    _G(intro="In this box we add 56 and 32 in columns.", steps=["Line up tens and ones.", "Add the ones: 6 + 2 = 8.", "Add the tens: 5 + 3 = 8.", "Write 88."],
       point="We add ones to ones and tens to tens, because they are the same kind of thing.", ell="Frame: “56 + 32 = ___.”", tier2="Base 10 on a place value chart.",
       watch="Adding 5 + 2 (wrong columns). Response: “Line up the ones under the ones.”", tools=[{"k": "column", "op": "+", "a": 56, "b": 32}],
       support=_S(["Show 56 and 32 with rods and cubes.", "Put the cubes together: 8.", "Put the rods together: 8 tens.", "Read: 88."],
                  ["Draw a line from 56.", "Jump +30 to 86, then +2 to 88."], "“Tens with tens, ones with ones.”",
                  [{"k": "bundles", "tens": 5, "ones": 6}, {"k": "column", "op": "+", "a": 56, "b": 32}])),
    _G(intro="In this box we find the perimeter.", steps=["Write the 4 sides: 5, 3, 5, 3.", "Add: 5 + 3 = 8. 8 + 8 = 16.", "Write 16 cm."],
       point="Perimeter is the distance all the way around, so we add all 4 sides, not 2.", ell="Frame: “The perimeter is ___ cm.”", tier2="Trace around the shape with a finger.",
       watch="Writing 8 (2 sides only). Response: “How many sides does a rectangle have?”", tools=[{"k": "grid", "cols": 7, "rows": 5}],
       support=_S(["Make the rectangle with a string or cubes: 5 by 3.", "Walk a finger round and count each cm: 16."], ["Draw it on grid paper.", "Write the length on all 4 sides. Add them."],
                  "“Perimeter goes all the way around.”", [{"k": "grid", "cols": 7, "rows": 5}, {"k": "ruler", "unit": "cm", "start": 0, "end": 5}])),
    _G(intro="In this box we remember feet and inches.", steps=["Show a foot ruler.", "Count the inches: 12.", "Circle 12 inches."],
       point="A foot ruler is 12 inches long, so 1 foot = 12 inches.", ell="Frame: “1 foot is ___ inches.”", tier2="A real foot ruler.",
       watch="Circling 10 (thinks in tens). Response: “Count the inches on the ruler.”", tools=[{"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 12}],
       support=_S(["Hold a 1 foot ruler.", "Count the inch marks: 1 to 12."], ["Draw a long bar. Split it into 12 inches."], "“12 inches make 1 foot.”",
                  [{"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 12}, {"k": "convert", "pair": "ft-in", "rows": [1, 2]}])),
]

_add_support(L, {
    "prereq": [
        _S(["Show 350 and 400 with flats and rods.", "Compare the flats: 3 < 4."], ["Draw a line 300 to 400.", "Mark 350: it is before 400."], "“Fewer hundreds is less.”",
           [CMP(350, 400), {"k": "numberline", "from": 300, "to": 400, "step": 10, "marks": [350]}]),
        _S(["Fill a 1 liter pitcher from a 100 mL cup: count the cups, 10.", "10 hundreds is 1,000."], ["Draw a pitcher 0 to 1,000 with marks every 100.", "The top is 1 liter."],
           "“1 liter is 1,000 milliliters.”", [JG(1000), {"k": "convert", "pair": "l-ml", "rows": [1, 2]}]),
        _read(300, 500, 100),
    ],
    "ido": [
        _S(["Show a 1,000 mL pitcher with water to 600.", "Point to the top mark: capacity.", "Point to the water line: volume."],
           ["Draw the pitcher as a number line 0 to 1,000.", "Ring the top: 1,000. Ring the water: 600."], "“Capacity: the most it holds. Volume: the water now.”", [JG(600)]),
        _cmp(400, "mL", 700, "mL", "<"), _cmp(3, "L", 300, "mL", ">"),
    ],
    "wedo": [_read(250, 500, 50), _cmp(600, "mL", 400, "mL", ">"), _cmp(500, "mL", 1, "L", "<"),
             _S(["Write each amount on a card in mL: 300, 1,000, 750.", "Order the cards: greatest first."], ["Draw a line 0 to 1,000.", "Mark 300, 750, 1,000.", "Read from the right."],
                "“1 L is 1,000 mL, so it is the greatest.”", [{"k": "numberline", "from": 0, "to": 1000, "step": 250, "marks": [300, 750, 1000]}, JG(750)])],
    "youdo": [_read(400, 500, 100), _cmp(200, "mL", 500, "mL", "<"), _read(300, 500, 100, "capacity"), _cmp(700, "mL", 300, "mL", ">"),
              _cmp(1, "L", 900, "mL", ">"),
              _S(["Write each in mL on a card: 450, 1,000, 800.", "Point to the greatest card."], ["Mark 450, 800 and 1,000 on a line 0 to 1,000."],
                 "“Change 1 L to 1,000 mL first.”", [{"k": "numberline", "from": 0, "to": 1000, "step": 100, "marks": [450, 800, 1000]}, CMP(800, 1000)]),
              _S(["Fill a 1 liter pitcher. Pour half into a second pitcher: 500 mL.", "Fill a third pitcher to 600 mL. Compare."], ["Draw a pitcher 0 to 1,000. Mark half: 500.", "Mark 600. 500 < 600."],
                 "“Half of 1,000 mL is 500 mL.”", [JG(500), JG(600), CMP(500, 600)]),
              _S(["Show 2 one-liter pitchers: 2,000 mL.", "Show 4 one-liter pitchers: 4,000 mL. That is more than 400."], ["Write 2 L = 2,000 mL.", "Write 4 L = 4,000 mL. Compare 4,000 and 400."],
                 "“Change liters to mL, then check.”", [{"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}, CMP(4000, 400)])],
    "exit": [_cmp(5, "L", 200, "mL", ">"),
             _S(["Fill a 1 liter pitcher. Pour half into a second pitcher: 500 mL.", "Fill a third pitcher to 400 mL. Compare."], ["Draw a pitcher 0 to 1,000. Mark half: 500.", "Mark 400. 500 > 400."],
                "“Half of 1,000 mL is 500 mL.”", [JG(500), JG(400), CMP(500, 400)])],
})

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Liquid volume in mL and L (3 L > 300 mL, half a liter = 500 mL) is Grade 3 (3.MD.A.2) with L/mL conversion Grade 4 (4.MD.A.1)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 3 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'array', 'rows': 3, 'cols': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 56 + 32 with your number cards.', choices=[87, 88, 89], answer=88, correct_when='Shows 88 (the number cards): 88'),
        dict(mode='hold_up', card='number', prompt='Show the perimeter of a 5 cm by 3 cm rectangle with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 cm (the number cards): 16 cm', tool={'k': 'grid', 'cols': 7, 'rows': 5}),
        dict(mode='hold_up', card='word', prompt='Show the card: 10 inches or 12 inches?', choices=['10 inches', '12 inches'], answer='12 inches', correct_when='Shows 12 inches: 12 inches', tool={'k': 'ruler', 'unit': 'in', 'length': 12, 'start': 0, 'end': 12}),
    ],
    "prereq": [
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): <', tool={'k': 'compare', 'a': 350, 'b': 400, 'towers': False}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[900, 1000, 1100], answer=1000, correct_when='Shows 1000 (number cards, arrow cards or base ten): 1,000', tool={'k': 'jug', 'value': 1000, 'max': 1000, 'step': 100, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[200, 300, 400], answer=300, correct_when='Shows 300 mL (number cards, arrow cards or base ten): 300 mL', tool={'k': 'jug', 'value': 300, 'max': 500, 'step': 100, 'unit': 'ml'}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me your answer.', frame='My answer is ___.', correct_when='Says it (or points while the adult says it): capacity 1,000 mL; volume 600 mL', tool={'k': 'jug', 'value': 600, 'max': 1000, 'step': 100, 'unit': 'ml'}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): 400 mL < 700 mL', tool={'k': 'jug', 'value': 400, 'max': 1000, 'step': 100, 'unit': 'ml'}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): 3,000 mL. 3 L > 300 mL', tool={'k': 'compare', 'a': 3000, 'b': 300, 'towers': False}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[240, 250, 260], answer=250, correct_when='Shows 250 mL (number cards, arrow cards or base ten): 250 mL', tool={'k': 'jug', 'value': 250, 'max': 500, 'step': 50, 'unit': 'ml'}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): A > B (600 mL > 400 mL)', tool={'k': 'jug', 'value': 600, 'max': 1000, 'step': 100, 'unit': 'ml'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 1 L = 1,000 mL, so 1 L is more.', tool={'k': 'compare', 'a': 500, 'b': 1000, 'towers': False}),
        dict(mode='tap', card='word', prompt='Order 300 mL, 1 L and 750 mL from the greatest, one at a time.', steps=[{'prompt': 'The greatest is ___.', 'choices': ['300 mL', '1 L', '750 mL'], 'answer': '1 L', 'card': 'word'}, {'prompt': 'Then ___.', 'choices': ['300 mL', '1 L', '750 mL'], 'answer': '750 mL', 'card': 'word'}, {'prompt': 'Then ___.', 'choices': ['300 mL', '1 L', '750 mL'], 'answer': '300 mL', 'card': 'word'}], correct_when='Points to 1 L, then 750 mL, then 300 mL (1 L = 1,000 mL)', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 250, 'marks': [300, 750, 1000]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[300, 400, 500], answer=400, correct_when='Shows 400 mL (number cards, arrow cards or base ten): 400 mL', tool={'k': 'jug', 'value': 400, 'max': 500, 'step': 100, 'unit': 'ml'}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): 200 mL < 500 mL', tool={'k': 'compare', 'a': 200, 'b': 500, 'towers': False}),
        dict(mode='hold_up', card='number', prompt='Show the capacity of the pitcher, the top mark, with your number cards.', choices=[400, 500, 600], answer=500, correct_when='Shows 500 mL (number cards, arrow cards or base ten): 500 mL', tool={'k': 'jug', 'value': 300, 'max': 500, 'step': 100, 'unit': 'ml'}),
        dict(mode='tap', card='word', prompt='Pitcher A shows 700 mL and pitcher B shows 300 mL, so point to the pitcher with more water.', choices=['A', 'B'], answer='A', correct_when='Points to A (700 mL > 300 mL)', tool={'k': 'jug', 'value': 700, 'max': 1000, 'step': 100, 'unit': 'ml'}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): 1 L > 900 mL (1,000 mL > 900 mL)', tool={'k': 'compare', 'a': 1000, 'b': 900, 'towers': False}),
        dict(mode='tap', card='word', prompt='Point to the right answer.', choices=['450 mL', '1 L', '800 mL'], answer='1 L', correct_when='Points to or taps 1 L: b) 1 L', tool={'k': 'compare', 'a': 800, 'b': 1000, 'towers': False}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): half a liter < 600 mL, because half a liter is 500 mL', tool={'k': 'jug', 'value': 500, 'max': 1000, 'step': 100, 'unit': 'ml'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. False (4 L = 4,000 mL, so 4 L > 400 mL).', tool={'k': 'compare', 'a': 4000, 'b': 400, 'towers': False}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): 5 L > 200 mL', tool={'k': 'compare', 'a': 5000, 'b': 200, 'towers': False}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): half a liter, because half a liter is 500 mL', tool={'k': 'jug', 'value': 500, 'max': 1000, 'step': 100, 'unit': 'ml'}),
    ],
})
