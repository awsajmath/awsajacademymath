"""Kindergarten · Compare capacity.
Sources: WRM Y1 Spring Block 5 (Mass and volume) Step 7 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). Fill 2 containers with the same cup and compare the counts: more cups means a greater
capacity. The unit must be the same. A tall container does not always hold more. No mL or L. Simplified for
Kindergarten (SPED / ELL): at most 2 short lines per problem. Test formats practised: compare with &lt;, &gt;, =,
True / False. Year build yb55. The site lists this title in K W25 (the PK lessons with the same title are separate)."""
import svg
from defs._yb55 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, nc, W, choices, glasses, holds, holds_row)
from defs._yb40 import frames_v, balance

AB = choices(["A", "B"])
JUG = lambda *lv: {"k": "jug", "scale": False, "jugs": list(lv)}
CT = lambda n: {"k": "counters", "n": n, "rows": 5}
NT = lambda: {"k": "numbertrack", "from": 0, "to": 10}

WARM4 = [
    Wm(wq("Count the dots.", nc(svg.dots(8, per_row=4, r=16, gap=42)), "{B}"), "8", "Count the dots.", "Counting", "fluency"),
    calc("5 + 2 =", "7", "Addition", "last term"),
    Wm(wq("Circle the heavier one.", balance("cube", "melon", tip="right")) + fr(pick("cube", "melon")), "melon", "Which is heavier?", "Mass", "last week"),
    Wm(wq("Write the number.", frames_v([10, 6], cell=40), "{B}"), "16", "1 full ten frame and 6. Write the number.", "Place value", "last month"),
]


def holds_units(items, gap=60):
    """picture fixes (4 Dec): [(n, unit, label), ...] an empty glass with the n units that fill it drawn under it
    (unit "marble": round marbles; "cube": cubes), so the picture shows the two different units."""
    from defs._yb55 import glass, place, svgw, T, _wh, INK
    pics = []
    for n, unit, lab in items:
        g = glass(0, "glass", 1.0)
        gw, gh = _wh(g)
        cw, per = 50, 3
        rows = (n + per - 1) // per
        Wd = max(gw, per * cw + 10)
        inner, _ = place(g, (Wd - gw) / 2, 0, gw)
        b = inner
        y = gh + 16
        for i in range(n):
            r, c = divmod(i, per)
            k = min(per, n - r * per)
            x = (Wd - k * cw) / 2 + c * cw + cw / 2
            yy = y + r * cw + cw / 2
            if unit == "marble":
                b += (f'<circle cx="{x}" cy="{yy}" r="19" fill="#4f9be0" stroke="{INK}" stroke-width="2.4"/>'
                      f'<circle cx="{x-6}" cy="{yy-6}" r="5" fill="#d8ecfb"/>')
            else:
                b += f'<rect x="{x-19}" y="{yy-19}" width="38" height="38" rx="3" fill="#d62828" stroke="{INK}" stroke-width="2.4"/>'
        y += rows * cw + 6
        b += T(Wd / 2, y + 34, lab, 34)
        pics.append((Wd + 4, y + 44, b))
    H = max(h for _, h, _ in pics)
    x, out = 0, ""
    for w, h, b in pics:
        out += f'<g transform="translate({x},{H - h})">{b}</g>'
        x += w + gap
    return svgw(x - gap, H, out)

L = dict(
    id="K_Compare_capacity", warm_h=30, check_h=48,
    tools=["jug", "counters", "numbertrack", "compare"],
    grade="Kindergarten",
    title="Compare capacity",
    ican="I can find which container holds more.",
    ccss="K.MD.A.2",
    wrm="WRM Year 1 · Spring Block 5 · Step 7",
    prereq=[
        dict(q=wq("Circle the full glass.", glasses([1.0, 0.0])) + AB, a="A", slide="Which glass is full?"),
        dict(q=wq("How many cups fill the glass?", holds("glass", 3, per=3), "{B} cups"), a="3", slide="Count the cups."),
        dict(q=big("Circle the greater number.") + choices(["5", "3"]), a="5", slide="5 or 3: which is greater?"),
    ],
    intro=dict(
        vocab=[("capacity", "how much a container can hold"), ("greater capacity", "holds more"), ("same cup", "the same unit for both")],
        svg=holds_row([("jug", 5, "A"), ("glass", 3, "B")]),
        rule="Fill each one with the same cup. More cups: greater capacity.",
        stem="Container ___ has a greater capacity than container ___.",
    ),
    ido=[
        dict(prompt="Which has the greater capacity? Circle A or B.", svg=holds_row([("jug", 5, "A"), ("glass", 3, "B")]), work=AB, a="A",
             notes="5 cups fill A. 3 cups fill B. 5 is more than 3, so A holds more."),
        dict(prompt="Which has the greater capacity? Circle A or B.", svg=holds_row([("tall", 2, "A"), ("wide", 4, "B")]), work=AB, a="B",
             notes="A is taller, but only 2 cups fill it. 4 cups fill B. Count, do not look at the height."),
    ],
    wedo=[
        dict(prompt="Circle the container with the greater capacity.", svg=holds_row([("bottle", 3, "A"), ("pot", 6, "B")]), work=AB, a="B"),
        dict(prompt="Count the cups. Write &lt;, &gt; or =.", svg=holds_row([("mug", 4, "A"), ("bucket", 6, "B")]), work=fr("4 {B} 6"), a="&lt;"),
        dict(prompt="Circle the container with the smaller capacity.", svg=holds_row([("mug", 2, "A"), ("jug", 5, "B")]), work=AB, a="A"),
        dict(prompt="A holds 6 marbles. B holds 4 cubes. Can we compare? Circle Yes or No.", svg=holds_units([(6, "marble", "A"), (4, "cube", "B")]),
             work=fr(pick("Yes", "No")), a="No. They did not use the same unit."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the container with the greater capacity.", svg=holds_row([("glass", 2, "A"), ("jug", 5, "B")]), work=AB, a="B"),
        dict(stars=1, prompt="Circle the container with the greater capacity.", svg=holds_row([("bucket", 6, "A"), ("mug", 3, "B")]), work=AB, a="A"),
        dict(stars=1, prompt="Circle the container with the smaller capacity.", svg=holds_row([("tall", 4, "A"), ("wide", 2, "B")]), work=AB, a="B"),
        dict(stars=2, prompt="Count the cups. Write &lt;, &gt; or =.", svg=holds_row([("bottle", 5, "A"), ("jug", 5, "B")]), work=fr("5 {B} 5"), a="="),
        dict(stars=2, prompt="Count the cups. Write &lt;, &gt; or =.", svg=holds_row([("glass", 3, "A"), ("pot", 6, "B")]), work=fr("3 {B} 6"), a="&lt;"),
        dict(stars=2, wide=True, prompt="Circle the container with the greatest capacity.",
             svg=holds_row([("mug", 3, "A"), ("bucket", 7, "B"), ("jug", 5, "C")]), work=choices(["A", "B", "C"]), a="B"),
        dict(stars=3, prompt="B holds the same as A. Draw the cups for B.", svg=W(holds_row([("jug", 4, "A"), ("pot", 0, "B")])), work="",
             a="4 cups under B"),
        dict(stars=3, prompt="Circle True or False. The tall one always holds more.", svg=holds_row([("tall", 3, "A"), ("wide", 5, "B")]), work=TF,
             a="False. B is shorter but holds 5 cups."),
    ],
    exit=[
        dict(wide=True, prompt="Circle the container with the greater capacity.", svg=holds_row([("jug", 5, "A"), ("cup", 2, "B")]), work=AB, a="A"),
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=fr("7 cups {B} 2 cups"), a="&gt;"),
    ],
)
L["student_intro"] = "In this lesson we will compare capacity. We fill containers with the same cup and count."
finish_warm(L, WARM4, "Give counters for boxes 1 and 2, a real balance for box 3 and ten frames for box 4.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 5 · Step 7 · Compare capacity"
L["guide_url"] = "https://drive.google.com/file/d/1L50DgB0wclQrqqmkygan8J6vuWYG_8NG/view"
L["guide"] = guide(
    one="Compare the capacity of 2 containers by filling each with the same cup and comparing the counts: “Container ___ has a greater capacity than container ___.”",
    dnm="more cups to fill it means it holds more. Use the same cup for both. A tall container does not always hold more.",
    model="2 real containers filled with the same cup; the cups lined up under each one so the counts can be seen.",
    avoid="mL and L; deciding by the look only; comparing counts of different units.",
    strands=["counting (fluency)", "addition (last term)", "mass (last week)", "place value (last month)"],
    checks=["Finds the full glass.", "Counts 3 cups.", "5 is greater than 3."],
    gate="if measuring one container in cups is shaky, fill one container together and count the cups first.",
    vocab=[("capacity", "how much it can hold"), ("greater capacity", "holds more"), ("same cup", "the same unit")],
    words=["“Which container has the greater capacity? How can we check?”", "“Use the same cup for both.”", "“5 cups or 3 cups: which is more?”"],
    routine="See it, count the cups, compare the numbers, say it, write it.",
    route=["Recall capacity: fill to the top.", "Pour one into the other: which overflows?", "Fill both with the same cup and count.",
           "More cups: greater capacity. Fewer cups: smaller capacity.", "Write &lt;, &gt; or = for the counts.", "Same unit only: marbles and cubes cannot be compared."],
    ido_watch=["<b>Picks the taller one:</b> “Count the cups. Do not look at the height.”",
               "<b>Says more cups means smaller:</b> “More cups to fill it: it holds more.”"],
    talk="Partner A counts the cups for A, partner B for B; together: “Container ___ has a greater capacity than container ___.”",
    wedo_watch=["<b>Writes &gt; for 4 and 6:</b> “Say it first: 4 is less than 6.”",
                "<b>Compares marbles and cubes:</b> “Is it the same unit?”"],
    stuck="Pour with real water and a cup. Line up the cups under each container.",
    indep="Check every student's first ★ problem within 2 minutes. Water, cups and 2 containers at the table if possible.",
    skip="Protect: count the cups and circle the greater capacity. Leave &lt; &gt; = and the drawing item until it is secure.",
    exits=["A: 5 cups.", "7 cups &gt; 2 cups."],
    show="Show a tall thin bottle (3 cups) and a short wide bowl (5 cups). “Which holds more? How do you know?” (The bowl: 5 cups.)",
    stems="“Container ___ has a greater capacity than container ___.” “5 is greater than 3, so A holds more.”",
    support="Real containers, one scoop cup, water or rice, counters, number track.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: capacity, greater capacity, same cup.",
                      point="We measure capacity by counting the same cup, so the count tells which container holds more.",
                      ell="Fill a cup to the top: “full”. Show 2 containers: “This one holds more: greater capacity.”",
                      student="“Container A has a greater capacity than container B.” Rehearse: choral, partner, on your own.",
                      tier2="Pour real water with one cup; put a counter down for each cup.",
                      watch="Students who choose the taller one. Response: “Count the cups.”")

attach(L, {
    "prereq": [
        N("In this problem we find the full glass.", "Full means water to the top.", ["Look at the water.", "Circle A."], "Frame: “A is full.”",
          "Fill a real cup to the top.", "Circling B. Response: “Where is the water?”", tools=[JUG(1.0, 0.0)]),
        N("In this problem we count cups.", "3 cups fill the glass: its capacity is 3 cups.", ["Count the cups.", "Write 3."], "Frame: “3 cups fill the glass.”",
          "Touch each cup.", "Counting the glass too. Response: “Count the cups only.”", tools=[CT(3)]),
        N("In this problem we compare numbers.", "5 is greater than 3: it comes later when we count.", ["Count to 5.", "Circle 5."], "Frame: “5 is greater than 3.”",
          "Build towers of 5 and 3.", "Circling 3. Response: “Which tower is taller?”", tools=[{"k": "compare", "a": 5, "b": 3}]),
    ],
    "ido": [
        N("In this problem we compare by counting cups.", "5 cups fill A, 3 fill B. More cups means A holds more.", ["Count A: 5.", "Count B: 3.", "5 is more: circle A."],
          "Frame: “Container A has a greater capacity than container B.”", "Pour real water with one cup.", "Counting only one container. Response: “Count both.”",
          say="“Which container has the greater capacity? How can we check?”", tools=[JUG(0.9, 0.5), CT(5)]),
        N("In this problem the tall one holds less.", "A is tall but holds 2 cups. B holds 4. Count, not height.", ["Count A: 2.", "Count B: 4.", "Circle B."],
          "Frame: “B has a greater capacity. 4 is more than 2.”", "Fill a tall thin bottle and a wide bowl.", "Circling A. Response: “Count the cups.”",
          student="“4 cups is more than 2 cups.”", tools=[JUG(0.4, 0.8)]),
    ],
    "wedo": [
        N("In this problem we circle the greater capacity.", "B takes 6 cups, A takes 3.", ["Count each.", "Circle the one with more cups."],
          "Frame: “Container B has a greater capacity than container A.”", "Line up counters under each.", "Circling A. Response: “Which took more cups?”",
          tools=[JUG(0.5, 1.0)]),
        N("In this problem we write a sign.", "4 is less than 6: 4 &lt; 6.", ["Count: 4 and 6.", "Say: 4 is less than 6.", "Write &lt;."],
          "Frame: “4 is less than 6.”", "Build towers of 4 and 6 cubes.", "Writing &gt;. Response: “Say it first, then write it.”", tools=[{"k": "compare", "a": 4, "b": 6}]),
        N("In this problem we circle the smaller capacity.", "A takes 2 cups, B takes 5: A holds less.", ["Count each.", "Circle the one with fewer cups."],
          "Frame: “A has a smaller capacity.”", "Point to the shorter row of cups.", "Circling B. Response: “Smaller: fewer cups.”", tools=[JUG(0.3, 0.9)]),
        N("In this problem the units are different.", "Marbles and cubes are not the same unit, so we cannot compare.", ["Look at the units.", "Different: circle No."],
          "Frame: “We cannot compare. The units are not the same.”", "Show a marble and a cube side by side.", "Circling Yes. Response: “Same cup for both?”",
          tools=[CT(6)]),
    ],
    "youdo": [
        N("In this problem we circle the greater capacity.", "B takes 5 cups, A takes 2.", ["Count A.", "Count B.", "Circle more cups."],
          "Frame: “B has a greater capacity.”", "Put counters on the cups.", "Circling A. Response: “Count the cups.”", tell="“Count the cups.”", tools=[JUG(0.4, 0.9)]),
        N("In this problem we circle the greater capacity.", "A takes 6 cups, B takes 3.", ["Count A.", "Count B.", "Circle more cups."],
          "Frame: “A has a greater capacity.”", "Put counters on the cups.", "Circling B. Response: “Which took more cups?”", tell="“More cups: holds more.”", tools=[JUG(1.0, 0.5)]),
        N("In this problem we circle the smaller capacity.", "B looks wide but takes 2 cups; A takes 4.", ["Count A.", "Count B.", "Circle fewer cups."],
          "Frame: “B has a smaller capacity.”", "Point to the shorter row of cups.", "Circling A because it is tall. Response: “Count, do not look.”",
          tell="“Smaller: fewer cups.”", tools=[JUG(0.8, 0.4)]),
        N("In this problem both hold the same.", "5 and 5: equal, so =.", ["Count A: 5.", "Count B: 5.", "Write =."], "Frame: “5 is equal to 5.”",
          "Pair the cups with lines.", "Writing &lt;. Response: “Are the counts the same?”", tell="“Same count: write =.”", tools=[{"k": "compare", "a": 5, "b": 5}]),
        N("In this problem we write a sign.", "3 is less than 6: 3 &lt; 6.", ["Count each.", "Say: 3 is less than 6.", "Write &lt;."],
          "Frame: “3 is less than 6.”", "Build towers.", "Writing &gt;. Response: “Say it first.”", tell="“Say it, then write it.”", tools=[{"k": "compare", "a": 3, "b": 6}]),
        N("In this problem there are 3 containers.", "B takes 7 cups: the most.", ["Count A, B and C.", "Find the most cups.", "Circle B."],
          "Frame: “B has the greatest capacity.”", "Write the count under each.", "Circling C. Response: “Which number is the greatest?”",
          tell="“Count all 3.”", tools=[CT(7)]),
        N("In this problem we draw cups.", "The same capacity means the same number of cups: 4.", ["Count A: 4.", "Draw 4 cups under B."],
          "Frame: “B holds 4 cups, the same as A.”", "Put 4 counters under B first.", "Drawing 5. Response: “The same as A.”",
          tell="“Same: draw the same number.”", reveals="Links equal capacity to equal counts. Skip if overloaded.", tools=[CT(4)]),
        N("In this problem we check a statement.", "A is tall but holds 3 cups. B holds 5. Tall does not always hold more.",
          ["Count A and B.", "B holds more.", "Circle False."], "Frame: “It is false. B holds more.”", "Fill a tall glass and a wide bowl.",
          "Circling True. Response: “Count the cups.”", tell="“Count, do not look at the height.”", reveals="Ignores height when comparing. Skip if overloaded.",
          tools=[JUG(0.5, 0.9)]),
    ],
    "exit": [
        N("In this problem we circle the greater capacity.", "A takes 5 cups, B takes 2.", ["Count the cups."], "Read the question aloud.",
          "Read aloud; no prompting.", "Circling B. Note it.", reveals="Compares by counting the same unit."),
        N("In this problem we write a sign.", "7 is greater than 2: &gt;.", ["Say it first."], "Read the question aloud.",
          "Read aloud.", "Writing &lt;. Note it.", reveals="Records the comparison with a sign."),
    ],
})

# ---------- 26 Nov (Tim 1, 2, 3, 9): Visual / concrete support card on every problem, warm-up guides, pre-loaded tools ----------
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None, ptools=None):
    """one support card; ptools (optional) replaces the problem's own tools with pre-loaded ones."""
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    if ptools: d["_ptools"] = ptools
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            kw = dict(p["guide"].kw)
            c = dict(c)
            if "_ptools" in c: kw["tools"] = c.pop("_ptools")
            kw["support"] = c
            p["guide"] = gd(**kw)


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)


CUPS = "Fill it with one small cup of rice or water. Count each cup."
add_support(L, {
    "prereq": [
        S(["Show 2 real cups: one full of water, one empty.", "Touch the top of the water.", "Say: “Full: water to the top.”"],
          ["Draw 2 glasses.", "Color one to the top.", "Circle the colored one: full."],
          "“Full means it cannot hold any more.”", [JUG(1.0, 0.0)]),
        S(["Fill a glass with 3 small cups of rice.", "Put a counter down for each cup.", "Count the counters: 3."],
          ["Draw the glass.", "Draw 3 cups under it.", "Touch and count: 3."],
          "“3 cups fill the glass. Its capacity is 3 cups.”", [CT(3)]),
        S(["Build a tower of 5 cubes and a tower of 3.", "Stand them side by side.", "The taller tower is 5: 5 is greater."],
          ["Draw 5 dots in a row and 3 dots under them.", "Match the dots with lines.", "5 has dots left over: 5 is greater."],
          "“5 comes after 3 when we count, so 5 is greater.”", [{"k": "compare", "a": 5, "b": 3}]),
    ],
    "ido": [
        S([CUPS, "Pitcher A: 5 cups. Glass B: 3 cups.", "Line up 5 counters and 3 counters. A has more."],
          ["Draw A and B.", "Draw 5 cups under A and 3 under B.", "Match cup to cup: A has 2 left over."],
          "“More cups to fill it means it holds more.”", [JUG(0.9, 0.5), {"k": "compare", "a": 5, "b": 3}]),
        S(["Fill a tall thin bottle (2 cups) and a wide bowl (4 cups).", "Put a counter down for each cup.", "4 counters beat 2: the bowl holds more."],
          ["Draw the tall one and the wide one.", "Draw 2 cups and 4 cups under them.", "Circle the longer row: B."],
          "“Tall does not mean more. We count the cups.”", [JUG(0.4, 0.8), {"k": "compare", "a": 2, "b": 4}]),
    ],
    "wedo": [
        S([CUPS, "Bottle A: 3 cups. Pot B: 6 cups.", "Line up the counters: B has more."],
          ["Draw 3 cups under A and 6 under B.", "Match them with lines.", "B has 3 left over: circle B."],
          "“6 cups is more than 3 cups. B holds more.”", [JUG(0.5, 1.0), {"k": "compare", "a": 3, "b": 6}]),
        S(["Build a tower of 4 and a tower of 6 cubes.", "The 4 tower is shorter.", "Say: “4 is less than 6.” Write &lt;."],
          ["Draw 4 cups and 6 cups in 2 rows.", "Match them with lines.", "The open side of &lt; faces the 6."],
          "“The mug holds less than the bucket: 4 &lt; 6.”", [{"k": "compare", "a": 4, "b": 6}, CT(10)]),
        S([CUPS, "Mug A: 2 cups. Pitcher B: 5 cups.", "Fewer cups: A holds less."],
          ["Draw 2 cups and 5 cups in 2 rows.", "Match them with lines.", "Circle the shorter row: A."],
          "“Smaller capacity means fewer cups.”", [JUG(0.3, 0.9), {"k": "compare", "a": 2, "b": 5}]),
        S(["Fill one glass with marbles, one with cubes.", "Show a marble and a cube: not the same size.", "Say: “Not the same unit. We cannot compare.”"],
          ["Draw a marble and a cube.", "Draw an X between them: different.", "Circle No."],
          "“We must use the same cup for both.”", [{"k": "objects", "items": [{"kind": "ball", "n": 6, "color": "blue"}, {"kind": "cube", "n": 4, "color": "red"}]}]),
    ],
    "youdo": [
        S([CUPS, "Glass A: 2 cups. Pitcher B: 5 cups.", "More cups: B."],
          ["Draw 2 cups and 5 cups in 2 rows.", "Match with lines.", "Circle the longer row: B."],
          "“5 cups is more than 2. B holds more.”", [JUG(0.4, 0.9), {"k": "compare", "a": 2, "b": 5}]),
        S([CUPS, "Bucket A: 6 cups. Mug B: 3 cups.", "More cups: A."],
          ["Draw 6 cups and 3 cups in 2 rows.", "Match with lines.", "Circle the longer row: A."],
          "“6 cups is more than 3. A holds more.”", [JUG(1.0, 0.5), {"k": "compare", "a": 6, "b": 3}]),
        S([CUPS, "Tall A: 4 cups. Wide B: 2 cups.", "Fewer cups: B holds less."],
          ["Draw 4 cups and 2 cups in 2 rows.", "Match with lines.", "Circle the shorter row: B."],
          "“Smaller capacity: fewer cups.”", [JUG(0.8, 0.4), {"k": "compare", "a": 4, "b": 2}]),
        S(["Build 2 towers of 5 cubes.", "Stand them side by side: same height.", "Write =."],
          ["Draw 5 cups and 5 cups in 2 rows.", "Match with lines: none left over.", "Write =."],
          "“5 is equal to 5. They hold the same.”", [{"k": "compare", "a": 5, "b": 5}, CT(10)]),
        S(["Build towers of 3 and 6 cubes.", "3 is shorter.", "Say: “3 is less than 6.” Write &lt;."],
          ["Draw 3 cups and 6 cups in 2 rows.", "Match with lines.", "The open side of &lt; faces the 6."],
          "“3 cups is less than 6 cups.”", [{"k": "compare", "a": 3, "b": 6}]),
        S(["Make 3 towers: 3, 7 and 5 cubes.", "Stand them side by side.", "The tallest is 7: B."],
          ["Write 3, 7, 5 under A, B, C.", "Draw a dot row for each.", "Circle the longest row: B."],
          "“Greatest capacity: the most cups.”", [CT(7), {"k": "jug", "scale": False, "jugs": [0.4, 1.0, 0.7]}]),
        S(["Put 4 counters under A.", "Put the same number under B: 4.", "Draw the 4 cups."],
          ["Draw A's 4 cups.", "Draw lines down to B.", "Draw one cup at the end of each line: 4."],
          "“The same capacity means the same number of cups.”", [CT(4)]),
        S(["Fill a tall thin glass (3 cups) and a short wide bowl (5 cups).", "Count the cups for each.", "The short bowl holds more: False."],
          ["Draw 3 cups and 5 cups in 2 rows.", "The tall one has fewer.", "Circle False."],
          "“We check by counting, not by looking at the height.”", [JUG(0.5, 0.9), {"k": "compare", "a": 3, "b": 5}]),
    ],
    "exit": [
        S([CUPS, "Pitcher A: 5 cups. Cup B: 2 cups.", "More cups: A. (Reteach after the exit ticket.)"],
          ["Draw 5 cups and 2 cups.", "Match with lines.", "Circle A."], "“5 cups is more than 2 cups.”", [JUG(0.9, 0.3), {"k": "compare", "a": 5, "b": 2}],
          ptools=[JUG(0.9, 0.3)]),
        S(["Build towers of 7 and 2 cubes.", "7 is taller.", "Write &gt;. (Reteach after the exit ticket.)"],
          ["Draw 7 dots and 2 dots.", "Match with lines.", "The open side of &gt; faces the 7."], "“7 is greater than 2.”", [{"k": "compare", "a": 7, "b": 2}],
          ptools=[{"k": "compare", "a": 7, "b": 2}]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we count dots.", ["Touch each dot once.", "Say one number for each dot.", "Write 8."],
       "Each dot gets one number. The last number tells how many.", "Frame: “There are ___ dots.”", "Cross out each dot as you count.",
       "Counting a dot twice. Response: “Touch, say, cross out.”", [{"k": "dotcards", "n": 8, "layout": "frame"}],
       S(["Put 8 counters in 2 rows of 4.", "Touch and count each one.", "Say: “8.”"], ["Draw 2 rows of 4 dots.", "Count 4, then 5, 6, 7, 8."],
         "“The last number tells how many.”", [CT(8)])),
    WG("In this box we add 2 to 5.", ["Show 5.", "Count on 2: 6, 7.", "Write 7."],
       "Adding 2 more makes the group bigger: we count on from 5.", "Frame: “5 and 2 more is ___.”", "Use 5 fingers and 2 more.",
       "Writing 6. Response: “Count on 2: 6, 7.”", [{"k": "tenframe", "count": 7, "frames": 1}],
       S(["Put 5 red and 2 yellow counters on a ten frame.", "Touch 5. Count on: 6, 7."], ["Draw 5 dots and 2 dots.", "Count on from 5: 7."],
         "“5 and 2 more make 7.”", [{"k": "tenframe", "count": 7, "frames": 1}, {"k": "fingers", "n": 7}])),
    WG("In this box we find the heavier one.", ["Look at the balance.", "The low side is heavier.", "Circle melon."],
       "The heavier thing pulls its side of the balance down.", "Frame: “The ___ is heavier.”", "Push down on a real balance with a hand.",
       "Circling the cube (it is up). Response: “Which side went down?”", [{"k": "scale", "mode": "balance", "left": ["cube"], "right": ["ball"]}],
       S(["Hold a cube in one hand and a melon (or a big book) in the other.", "Feel which pulls down more.", "Put both on a balance."],
         ["Draw the balance.", "Draw an arrow on the side that goes down.", "That one is heavier."],
         "“Heavier goes down.”", [{"k": "scale", "mode": "balance", "left": ["cube"], "right": ["ball"]}])),
    WG("In this box we write the number for 1 full ten frame and 6.", ["The full frame is 10.", "Count on: 11, 12 ... 16.", "Write 16."],
       "A full ten frame is one ten, so we start at 10 and count on the 6 ones.", "Frame: “10 and 6 is ___.”", "Real ten frames and counters.",
       "Writing 61 or 6. Response: “10 and 6 more: 16.”", [{"k": "tenframe", "count": 10, "frames": 2, "count2": 6}],
       S(["Fill one ten frame. Put 6 in the next.", "Touch the full one: 10.", "Count on: 11 ... 16."], ["Draw a full frame: write 10.", "Draw 6 dots: count on to 16."],
         "“10 and 6 make 16.”", [{"k": "tenframe", "count": 10, "frames": 2, "count2": 6}, {"k": "bundles", "tens": 1, "ones": 6}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "dotcards", "n": 8, "layout": "frame"}, {"k": "flashdots", "n": 8, "style": "tenframe", "seconds": 2}, {"k": "tenframe", "count": 8}],
        [{"k": "tenframe", "count": 7, "frames": 1}, {"k": "dotcards", "n": 7, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 7}],
        [{"k": "scale", "mode": "balance", "left": ["cube"], "right": ["ball"]}, {"k": "cube", "n": 1}, {"k": "sorter", "items": ["cube", "ball"], "groups": ["heavier", "lighter"]}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 6}, {"k": "rekenrek", "beads": 20, "show": 16}, {"k": "cube", "towers": [10, 6]}],
    ],
    "prereq": [
        [{"k": "jug", "scale": False, "jugs": [1.0, 0.0]}, {"k": "pour", "containers": ["pitcher", "cup"], "levels": [1.0, 0.0], "mode": "pour"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 10, "color": "blue"}, {"name": "B", "len": 0, "color": "blue"}]}],
        [{"k": "cube", "n": 3}, {"k": "pour", "containers": ["cup"], "levels": [0.3], "mode": "scoops", "holds": [3], "scoop": "cup"}, {"k": "jug", "value": 3, "max": 10, "step": 1, "unit": "cups"}],
        [{"k": "compare", "a": 5, "b": 3}, {"k": "matchline", "a": 5, "b": 3, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}, {"k": "cube", "towers": [5, 3]}],
    ],
    "ido": [
        [{"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.9, 0.5], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.9, 0.5]}, {"k": "cube", "towers": [9, 5]}],
        [{"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.4, 0.8], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.4, 0.8]}, {"k": "cube", "towers": [4, 8]}],
    ],
    "wedo": [
        [{"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.5, 1.0], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.5, 1.0]}, {"k": "cube", "towers": [5, 10]}],
        [{"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.4, 0.6], "mode": "scoops", "holds": [4, 6], "scoop": "cup"}, {"k": "compare", "a": 4, "b": 6}, {"k": "cube", "towers": [4, 6]}],
        [{"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.3, 0.9], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.3, 0.9]}, {"k": "cube", "towers": [3, 9]}],
        [{"k": "jug", "scale": False, "jugs": [0.6, 0.4]}, {"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.6, 0.4], "mode": "scoops", "holds": [6, 4], "scoop": "cup"}, {"k": "cube", "towers": [6, 4]}],
    ],
    "youdo": [
        [{"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.4, 0.9], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.4, 0.9]}, {"k": "cube", "towers": [4, 9]}],
        [{"k": "pour", "containers": ["pitcher", "cup"], "levels": [1.0, 0.5], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [1.0, 0.5]}, {"k": "cube", "towers": [10, 5]}],
        [{"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.8, 0.4], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.8, 0.4]}, {"k": "cube", "towers": [8, 4]}],
        [{"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.5, 0.5], "mode": "scoops", "holds": [5, 5], "scoop": "cup"}, {"k": "compare", "a": 5, "b": 5}, {"k": "cube", "towers": [5, 5]}],
        [{"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.3, 0.6], "mode": "scoops", "holds": [3, 6], "scoop": "cup"}, {"k": "compare", "a": 3, "b": 6}, {"k": "cube", "towers": [3, 6]}],
        [{"k": "cube", "n": 7}, {"k": "pour", "containers": ["cup"], "levels": [0.7], "mode": "scoops", "holds": [7], "scoop": "cup"}, {"k": "jug", "value": 7, "max": 10, "step": 1, "unit": "cups"}],
        [{"k": "cube", "n": 4}, {"k": "pour", "containers": ["cup"], "levels": [0.4], "mode": "scoops", "holds": [4], "scoop": "cup"}, {"k": "jug", "value": 4, "max": 10, "step": 1, "unit": "cups"}],
        [{"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.5, 0.9], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.5, 0.9]}, {"k": "cube", "towers": [5, 9]}],
    ],
    "exit": [
        [{"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.9, 0.3], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.9, 0.3]}, {"k": "cube", "towers": [9, 3]}],
        [{"k": "compare", "a": 7, "b": 2}, {"k": "matchline", "a": 7, "b": 2, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}, {"k": "cube", "towers": [7, 2]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 8, "kind": "counter", "layout": "line"}, {"k": "dotcards", "n": 2, "layout": "line"}),
        ({"k": "tenframe", "count": 5, "count2": 2}, {"k": "dotcards", "n": 5, "layout": "line", "parts": [5, 2]}),
        ({"k": "scale", "mode": "balance", "left": ["cube"], "right": ["ball"]}, {"k": "cube", "n": 1}),
        ({"k": "tenframe", "count": 6}, {"k": "dotcards", "n": 10, "layout": "line"}),
    ],
    "prereq": [
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [1.0, 0.0], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [1.0, 0.0]}),
        ({"k": "pour", "containers": ["cup"], "levels": [0.3], "mode": "scoops", "holds": [3], "scoop": "cup"}, {"k": "jug", "value": 3, "max": 10, "step": 1, "unit": "cups"}),
        ({"k": "cube", "n": 5}, {"k": "compare", "a": 5, "b": 3}),
    ],
    "ido": [
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.9, 0.5], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.9, 0.5]}),
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.4, 0.8], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.4, 0.8]}),
    ],
    "wedo": [
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.5, 1.0], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.5, 1.0]}),
        ({"k": "cube", "n": 4}, {"k": "jug", "scale": False, "jugs": [0.8, 0.3]}),
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.3, 0.9], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.3, 0.9]}),
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.6, 0.4], "mode": "scoops", "holds": [6, 4], "scoop": "cup"}, {"k": "cube", "towers": [6, 4]}),
    ],
    "youdo": [
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.4, 0.9], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.4, 0.9]}),
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [1.0, 0.5], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [1.0, 0.5]}),
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.8, 0.4], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.8, 0.4]}),
        ({"k": "cube", "towers": [2, 5]}, {"k": "jug", "scale": False, "jugs": [0.8, 0.3]}),
        ({"k": "cube", "towers": [3, 6]}, {"k": "jug", "scale": False, "jugs": [0.8, 0.3]}),
        ({"k": "cube", "towers": [7, 5]}, {"k": "dotcards", "n": 3, "layout": "line"}),
        ({"k": "pour", "containers": ["cup"], "levels": [0.4], "mode": "scoops", "holds": [4], "scoop": "cup"}, {"k": "jug", "value": 4, "max": 10, "step": 1, "unit": "cups"}),
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.5, 0.9], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.5, 0.9]}),
    ],
    "exit": [
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.9, 0.3], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.9, 0.3]}),
        ({"k": "cube", "towers": [7, 2]}, {"k": "compare", "a": 7, "b": 2}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'dotcards', 'n': 8, 'layout': 'frame'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 7, 'frames': 1}),
        dict(mode='tap', card='picture', prompt='Point to the heavier one.', choices=['cube', 'melon'], answer='melon', correct_when='Points to or taps melon: melon', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube'], 'right': ['ball']}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[15, 16, 17], answer=16, correct_when='Shows the 16 card: 16', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 6}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the full glass.', at=1, correct_when='Points to A', tool={'k': 'jug', 'scale': False, 'jugs': [1.0, 0.0]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cups with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'cube', 'n': 3}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[5, 3], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'compare', 'a': 5, 'b': 3}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the one that has the greater capacity.', at=1, correct_when='Points to A', tool={'k': 'jug', 'scale': False, 'jugs': [0.9, 0.5]}),
        dict(mode='point', prompt='Point to the one that has the greater capacity.', at=2, correct_when='Points to B', tool={'k': 'jug', 'scale': False, 'jugs': [0.4, 0.8]}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the container with the greater capacity.', at=2, correct_when='Points to B', tool={'k': 'jug', 'scale': False, 'jugs': [0.5, 1.0]}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='It is ___.', correct_when='Says it: <', tool={'k': 'compare', 'a': 4, 'b': 6}),
        dict(mode='point', prompt='Point to the container with the smaller capacity.', at=1, correct_when='Points to A', tool={'k': 'jug', 'scale': False, 'jugs': [0.3, 0.9]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can we compare?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. They did not use the same unit.', tool={'k': 'jug', 'scale': False, 'jugs': [0.6, 0.4]}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the container with the greater capacity.', at=2, correct_when='Points to B', tool={'k': 'jug', 'scale': False, 'jugs': [0.4, 0.9]}),
        dict(mode='point', prompt='Point to the container with the greater capacity.', at=1, correct_when='Points to A', tool={'k': 'jug', 'scale': False, 'jugs': [1.0, 0.5]}),
        dict(mode='point', prompt='Point to the container with the smaller capacity.', at=2, correct_when='Points to B', tool={'k': 'jug', 'scale': False, 'jugs': [0.8, 0.4]}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='It is ___.', correct_when='Says it: =', tool={'k': 'compare', 'a': 5, 'b': 5}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='It is ___.', correct_when='Says it: <', tool={'k': 'compare', 'a': 3, 'b': 6}),
        dict(mode='point', prompt='Point to the container with the greatest capacity.', at=2, correct_when='Points to B', tool={'k': 'cube', 'n': 7}),
        dict(mode='build', prompt='Use cubes to show the cups for B.', correct_when='Builds it: 4 cups under B', tool={'k': 'cube', 'n': 4}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. B is shorter but holds 5 cups.', tool={'k': 'jug', 'scale': False, 'jugs': [0.5, 0.9]}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the container with the greater capacity.', at=1, correct_when='Points to A', tool={'k': 'jug', 'scale': False, 'jugs': [0.9, 0.3]}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='It is ___.', correct_when='Says it: >', tool={'k': 'compare', 'a': 7, 'b': 2}),
    ],
})
