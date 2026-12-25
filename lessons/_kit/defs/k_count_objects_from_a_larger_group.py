"""Kindergarten · Count objects from a larger group.
Sources: WRM Y1 Autumn Block 1 (Place value within 10) Step 3 teaching slides, instructional assistant pre-teach and its Guide D teaching
guide (Curriculum Hub). Count out a given number of objects from a bigger group: touch each one once, stop at the
number, and the last number said is how many. Count only the red cubes in a mixed row; circle 3 cars from 8; how many
are not circled. Test format added (CCSS K Counting & Cardinality test Q3): count a picture set and WRITE the numeral.
Pictures are our own (mixed cube rows, cars, balls, apples, frogs, a ten frame with 2 colors). Year build yb77."""
from defs._k_w09 import trk
from defs._yb77 import (N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, nc, choices, calc, group, mixcubes, ten_mix,
                        RED, YEL, BLU, GRN)


def row(kind, n, s=70, per=None, gap=14):
    """n pictures in one row (or rows of `per`) to count or circle from."""
    return nc(group(kind, n, s=s, per=per or n, gap=gap))


def ringed(kind, n, ring, s=70, gap=12):
    """n pictures in one row with a red ring drawn around the pictures at the 1-based places in `ring`
    (picture fixes, 4 Dec: shows what the character circled, so the claim can be checked)."""
    import svg
    from defs._cc_b1 import obj
    body = "".join(obj(kind, 6 + s / 2 + i * (s + gap), 12 + s / 2, s * 0.9, None) for i in range(n))
    a, b = min(ring) - 1, max(ring) - 1
    x0, x1 = 6 + a * (s + gap) - 4, 6 + b * (s + gap) + s + 4
    body += (f'<ellipse cx="{(x0 + x1) / 2}" cy="{12 + s / 2}" rx="{(x1 - x0) / 2}" ry="{s / 2 + 9}" fill="none" '
             f'stroke="{RED}" stroke-width="4"/>')
    return nc(svg._svg(12 + n * (s + gap) - gap, s + 24, body))


R, Y, B, G = RED, YEL, BLU, GRN
LAST = "The last number I said was {B}."

# warm-up: 4 strands from before, none of them counting (today's skill) (QA qw1: all 4 boxes were counting)
from defs._yb40 import row as shrow, balance
from defs._w07_k import pencils
WARM4 = [
    calc("3 + 1 =", "4", "Addition", "fluency"),
    Wm(wq("Circle the circle.", shrow(["triangle", "circle", "square"], s=80, gap=30)), "the circle", "Which shape is the circle?", "Shape", "earlier grade"),
    Wm(wq("Circle the longer pencil.", nc(pencils(300, 170, h=30, gap=30))), "the top pencil", "Which pencil is longer?", "Length", "earlier grade"),
    Wm(wq("Circle the heavier one.", balance("cup", "book", tip="right", s=80, W=330)), "the book",
       "Which is heavier: the cup or the book?", "Mass", "earlier grade"),
]

L = dict(
    id="K_Count_objects_from_a_larger_group", warm_h=30, check_h=48,
    tools=["objects", "counters", "tenframe", "numbertrack"],
    grade="Kindergarten",
    title="Count objects from a larger group",
    ican="I can count out some objects from a bigger group.",
    ccss="K.CC.B.5",
    wrm="WRM Year 1 · Autumn Block 1 · Step 3",
    prereq=[
        dict(q=wq("Count the balls.", row("ball", 5, s=60), "{B}"), a="5", slide="Count the balls."),
        dict(q=wq("What comes after 5?", trk([3, 4, 5, None], cell=64, h=60, fs=30)), a="6", slide="3, 4, 5, ___"),
        dict(q=wq("Count the cubes.", mixcubes([R] * 4, s=58), "{B}"), a="4", slide="Count the cubes."),
    ],
    intro=dict(
        vocab=[("count out", "take that many"), ("group", "all the objects together"), ("left", "still in the group")],
        svg=mixcubes([R, Y, R, R, Y, R, Y], s=62),
        rule="Count only the red cubes. Touch each red cube once. The last number you say is how many: 4 red cubes.",
        stem="I need to count ___. The last number I said was ___, so there are ___.",
    ),
    ido=[
        dict(wide=True, prompt="Count only the red cubes.", svg=mixcubes([R, Y, R, R, Y, R, Y], s=70), work=fr("There are {B} red cubes."), a="4",
             notes="Touch only the red cubes: 1, 2, 3, 4. Skip the yellow ones. The last number is 4."),
        dict(wide=True, prompt="Circle 3 cars.", svg=row("car", 8, s=74, per=8, gap=10), work=fr(LAST), a="3 cars circled; 3",
             notes="Say 1, 2, 3 as you put each car in the ring. Stop at 3. A group of 3, not the 3rd car."),
    ],
    wedo=[
        dict(wide=True, prompt="Count only the yellow cubes.", svg=mixcubes([Y, R, Y, Y, R, R, Y, R, Y], s=62), work=fr("There are {B} yellow cubes."), a="5",
             notes="Touch only the yellow cubes: 1 to 5. The red cubes are not counted."),
        dict(wide=True, prompt="Circle 3 apples. How many apples are not circled?", svg=row("apple", 8, s=70, per=8, gap=10),
             work=fr("{B} are not circled."), a="3 circled; 5 not circled",
             notes="Circle 3: 1, 2, 3. Then count the rest: 1 to 5. 5 are not circled."),
        dict(wide=True, prompt="Ebtisam must circle 5 frogs. Ebtisam circles 1 frog. Ebtisam says: “I am done.” Circle True or False.",
             svg=ringed("frog", 7, [5], s=70, gap=12),
             work=TF, a="False. Ebtisam circled only 1 frog. Circle a group of 5 frogs.",
             notes="“Circle 5” means a group of 5, not the 5th frog. Count 1 to 5 inside the ring."),
        dict(prompt="Count the bears. Write the number.", svg=row("bear", 6, s=62, per=3), work=fr("{B}"), a="6",
             notes="This is an assessment question. Touch each bear once. The last number is 6. Write 6."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Circle 4 balls.", svg=row("ball", 7, s=72, per=7, gap=14), work=fr(LAST), a="4 balls circled; 4"),
        dict(stars=1, wide=True, prompt="Count only the red cubes.", svg=mixcubes([R, R, Y, R, Y, R, R, Y], s=64), work=fr("There are {B} red cubes."), a="5"),
        dict(stars=1, prompt="Count the apples. Write the number.", svg=row("apple", 7, s=60, per=4), work=fr("{B}"), a="7"),
        dict(stars=2, prompt="Count only the yellow counters.", svg=ten_mix(6, R, 3, YEL, cell=58), work=fr("{B} yellow"), a="3"),
        dict(stars=2, wide=True, prompt="Circle 6 cars.", svg=row("car", 9, s=68, per=9, gap=8), work=fr(LAST), a="6 cars circled; 6"),
        dict(stars=3, wide=True, prompt="Circle 2 frogs. How many frogs are not circled?", svg=row("frog", 6, s=72, per=6, gap=14),
             work=fr("{B} are not circled."), a="2 circled; 4 not circled"),
        dict(stars=3, wide=True, prompt="Noor must count out 4 cubes. Noor takes all the cubes. Noor says: “I have 4 cubes.” Circle True or False.",
             svg=mixcubes([B] * 7, s=62), work=TF + fr("Noor needs {B} cubes."), a="False. Noor has 7 cubes. Noor needs only 4 cubes."),
    ],
    exit=[
        dict(wide=True, prompt="Circle 5 apples.", svg=row("apple", 7, s=62, per=7, gap=10), work=fr(LAST), a="5 apples circled; 5"),
        dict(wide=True, prompt="Circle 4 balls. How many balls are not circled?", svg=row("ball", 9, s=62, per=9, gap=10),
             work=fr("{B} are not circled."), a="4 circled; 5 not circled"),
    ],
)
L["student_intro"] = "In this lesson we will count out some objects from a bigger group. We stop when we say the number."
finish_warm(L, WARM4, "Show 3 fingers and 1 more; trace each shape with a finger; lay 2 real pencils side by side; hold a cup and a book.")

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 1 · Step 3 · Count objects from a larger group"
L["guide_url"] = ""
L["guide"] = guide(
    one="We count out a set number from a bigger group: touch each one once, stop at the number, and “The last number I said was ___, so there are ___.”",
    dnm="stop at the number: do not count the whole group. “Circle 3” means a group of 3, not the 3rd one. Keep the counted ones apart from the rest.",
    model="Real cubes and counters slid onto a mat; in pictures, a ring drawn around the counted ones.",
    avoid="Recounting the whole group to answer “how many?”. Letting counted objects mix back into the pile.",
    strands=["addition (fluency)", "shape (earlier grade)", "length (earlier grade)", "mass (earlier grade)"],
    checks=["Count 5 balls.", "6 comes after 5.", "Count 4 cubes."],
    gate="if a child recounts the whole group when asked “how many?”, the last-number idea is not secure. Count a set, then ask “how many?” without starting again.",
    vocab=[("count out", "take that many"), ("group", "all the objects together"), ("left", "still in the group")],
    words=["“Count only the red cubes. Touch each one.”", "“What was the last number you said?”", "“Did you need to count them all?”",
           "“How many are left?”"],
    routine="Say the number you need, touch and say each one, stop at the number, ring or move them, say the total.",
    route=["Recap: count all in a small set.", "Count only the red cubes in a mixed row.", "Say the stem: the last number is how many.",
           "Circle 3 cars from 8: a group of 3.", "How many are not circled?", "Partner: count out a number of cubes from 10."],
    ido_watch=["<b>Counts the yellow cubes too:</b> “Touch only the red ones. Skip the yellow.”",
               "<b>Circles only the 3rd car:</b> “Circle a group. Say 1, 2, 3 as you go around them.”"],
    talk="Partner A says a number (up to 6). Partner B counts out that many cubes onto a mat. A checks: “The last number you said was ___.” Swap.",
    wedo_watch=["<b>Says 8 for “not circled”:</b> “Count only the ones outside the ring.”",
                "<b>Agrees with Ebtisam:</b> “Circle 5 means 5 frogs inside the ring. Count them.”"],
    stuck="Start with 3 from a group of 6. Slide each counted cube onto a mat so it cannot mix back in.",
    indep="Check every child's first ★ problem within 2 minutes. Read each question aloud. Cubes and a counting mat on every table.",
    skip="Protect: count out a number from a group and say how many. Leave “how many are not circled” and Noor (★★★) until counting out is secure.",
    exits=["Circles a group of 5 apples from 7 and says “The last number I said was 5.”", "Circles 4 of 9 balls; 5 are not circled."],
    show="Show a pile of counters. “Count out 4. How do you know you have 4? How many are left?”",
    stems="“I need to count ___.” “The last number I said was ___, so there are ___.” “There are ___ left.”",
    support="Cubes in 2 colors, counters, a counting mat or tray, a ten frame.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: count out, group and left.",
                      point="We touch only the red cubes and say one number for each, so the last number tells how many red cubes there are: 4. The yellow cubes are not part of this count.",
                      ell="Hold up a real group of cubes: “group.” Slide 4 out: “count out.” Point to the rest: “left.” Students echo each word.",
                      student="“I need to count the red cubes. The last number I said was 4, so there are 4.” Choral, partner, alone.",
                      tier2="Real red and yellow cubes in a line. Slide each red cube onto a mat as you count it.",
                      watch="Children who count every cube. Response: “Only the red ones. Touch the red cubes.”")

OB = lambda kind, n: {"k": "objects", "kind": kind, "n": n}
TFR = lambda n: {"k": "tenframe", "count": n}
CT = lambda n: {"k": "counters", "n": n}
NT = lambda a, b: {"k": "numbertrack", "from": a, "to": b}
CUBES = lambda r, y: {"k": "objects", "items": [{"kind": "cube", "n": r, "color": "red"}, {"kind": "cube", "n": y, "color": "yellow"}]}
attach(L, {
    "prereq": [
        N("In this problem we count 5 balls.", "One touch, one number: the last number, 5, is how many.", ["Touch each ball.", "Say 1 to 5.", "Write 5."],
          "Frame: “There are 5 balls.”", "Put a counter on each ball.", "Counting a ball twice. Response: “One touch, one number.”", tools=[OB("ball", 5)]),
        N("In this problem we say the number after 5.", "Numbers go in order: after 5 comes 6.", ["Say 3, 4, 5.", "Say the next number.", "Write 6."],
          "Frame: “After 5 comes 6.”", "Point along a number track.", "Writing 4. Response: “After means the next one.”", tools=[NT(1, 10)]),
        N("In this problem we count 4 cubes.", "Count from the first cube to the last: 4.", ["Start at the first cube.", "Touch each one.", "Write 4."],
          "Frame: “There are 4 cubes.”", "Line up real cubes.", "Saying 5. Response: “Stop at the last cube.”", tools=[OB("cube", 4)],
          stuck="Gate: if a child recounts to answer “how many?”, practice: count, then say the last number."),
    ],
    "ido": [
        N("In this problem we count only the red cubes.", "We touch only the red cubes, one number each. The last number, 4, is how many red cubes. Yellow cubes are not counted.",
          ["Say: “I need to count the red cubes.”", "Touch each red cube: 1, 2, 3, 4.", "Skip the yellow cubes.", "Say: “There are 4 red cubes.”"],
          "Point to red, then yellow. Frame: “The last number I said was 4, so there are 4.”", "Real cubes: slide each red cube onto a mat.",
          "Counting all 7 cubes. Response: “Only the red ones. Is this one red?”",
          say="“Did we count all the cubes? No, only the red ones.”", student="“There are 4 red cubes.”", tools=[CUBES(4, 3)]),
        N("In this problem we circle 3 cars.", "“Circle 3” means a group of 3 cars. We count 1, 2, 3 as the ring goes around them, then stop.",
          ["Touch the first car: 1.", "Touch the next: 2, 3.", "Stop at 3.", "Draw a ring around the 3 cars."],
          "Gesture: a ring with your arms. Frame: “I circled 3 cars.”", "Move 3 toy cars onto a mat first, then circle on the sheet.",
          "Circling only the 3rd car. Response: “3 cars inside the ring. Count them.”", tools=[OB("car", 8)]),
    ],
    "wedo": [
        N("In this problem we count only the yellow cubes.", "We touch only the yellow cubes: 1 to 5. Red cubes are part of the group, but not part of this count.",
          ["Touch each yellow cube.", "Say 1 to 5.", "Write 5."], "Frame: “There are 5 yellow cubes.”", "Real cubes: move the yellow ones onto a mat.",
          "Writing 9 (all cubes). Response: “Only yellow. Touch the yellow ones.”", tools=[CUBES(4, 5)]),
        N("In this problem we circle 3 apples and count the rest.", "8 apples: 3 in the ring, so the ones outside are left. Count them: 5.",
          ["Circle 3 apples: 1, 2, 3.", "Count the apples outside the ring: 1 to 5.", "Write 5."],
          "Frame: “5 are not circled.” Teach “not circled” = outside the ring.", "Use 8 real counters: move 3 away, count the rest.",
          "Writing 8 or 3. Response: “Count only the apples outside the ring.”", tools=[CT(8)]),
        N("In this problem Ebtisam circles 1 frog.", "Circle 5 means a group of 5 frogs inside the ring, not the 5th frog.",
          ["Count 5 frogs: 1 to 5.", "A ring goes around all 5.", "Ebtisam is wrong: circle False."], "Frame: “Ebtisam is wrong. I circle 5 frogs.”",
          "Act it out: 5 children stand inside a hoop.", "Agreeing with Ebtisam. Response: “How many frogs are inside Ebtisam's ring? 1.”", tools=[CT(7)]),
        N("In this problem we count bears and write the number. This is an assessment question.", "Touch each bear once; the last number is 6. We write 6.",
          ["Count the top row: 1, 2, 3.", "Go on: 4, 5, 6.", "Write 6."], "Frame: “There are 6 bears.” Write 6.",
          "Cross each bear lightly as you count.", "Starting again on row 2. Response: “Keep going: 4, 5, 6.”", tools=[OB("teddy", 6)]),
    ],
    "youdo": [
        N("In this problem we circle 4 balls.", "A group of 4: count 1 to 4 as you ring them, then stop.", ["Touch 1, 2, 3, 4.", "Stop at 4.", "Ring the 4 balls.", "Write 4."],
          "Frame: “The last number I said was 4.”", "Move 4 counters onto the balls first.", "Circling all 7. Response: “Stop at 4.”",
          tell="“Stop when you say 4.”", tools=[OB("ball", 7)]),
        N("In this problem we count only the red cubes.", "Touch only the red cubes: 5.", ["Touch each red cube.", "Skip the yellow.", "Write 5."],
          "Frame: “There are 5 red cubes.”", "Real cubes, red and yellow.", "Writing 8. Response: “Only red.”", tell="“Only the red cubes.”", tools=[CUBES(5, 3)]),
        N("In this problem we count apples and write the number. This is an assessment question.", "Touch each apple once: 7. Write the numeral 7.",
          ["Count the top row.", "Keep going on the next row.", "Write 7."], "Frame: “There are 7 apples.”", "Cross each apple as you count.",
          "Writing 4 (one row). Response: “Count both rows.”", tell="“Count both rows. Write the number.”", tools=[OB("apple", 7)]),
        N("In this problem we count only the yellow counters.", "The frame has red and yellow counters. Touch only yellow: 3.", ["Find the yellow counters.", "Touch each one: 1, 2, 3.", "Write 3."],
          "Frame: “There are 3 yellow counters.”", "Real ten frame with 2 colors.", "Writing 9. Response: “Only yellow.”",
          tell="“Count only the yellow ones.”", tools=[{"k": "counters", "n": 9, "rows": 5}, {"k": "dotcards", "n": 9, "parts": [6, 3], "layout": "frame"}]),
        N("In this problem we circle 6 cars.", "★★ A group of 6 from 9: count 1 to 6 and stop.", ["Touch 1 to 6.", "Stop at 6.", "Ring the 6 cars.", "Write 6."],
          "Frame: “The last number I said was 6.”", "Put a counter on each car as you count.", "Circling 9. Response: “Stop at 6.”",
          tell="“Stop when you say 6.”", tools=[OB("car", 9)]),
        N("In this problem we circle 2 frogs and count the rest.", "★★★ 6 frogs: 2 in the ring, 4 left outside.", ["Circle 2 frogs.", "Count the frogs outside the ring.", "Write 4."],
          "Frame: “4 are not circled.”", "6 counters: move 2 away, count the rest.", "Writing 6. Response: “Only the ones outside the ring.”",
          tell="“Count the frogs outside the ring.”", reveals="Finds how many are left. Skip if overloaded.", tools=[CT(6)]),
        N("In this problem Noor takes all the cubes.", "★★★ Count out 4 means take only 4, not the whole group.", ["Count 4 cubes.", "Noor takes 7: circle False.", "Write 4."],
          "Frame: “Noor needs 4 cubes.”", "Act it out with 7 real cubes.", "Circling True. Response: “How many does Noor need? Stop at 4.”",
          tell="“Count out 4 means stop at 4.”", reveals="Knows to stop at the number. Skip if overloaded.", tools=[CT(7)]),
    ],
    "exit": [
        N("In this problem we circle 5 apples.", "A group of 5 from 7; the last number is 5.", ["Touch 1 to 5.", "Ring them.", "Write 5."], "Read the question aloud.",
          "Read aloud; no prompting.", "Circling 7. Note it.", reveals="Counts out a set number and says how many.", tools=[OB("apple", 7)]),
        N("In this problem we circle 4 balls and count the rest.", "4 in the ring, 5 outside.", ["Circle 4.", "Count the rest.", "Write 5."], "Read the question aloud.",
          "Read aloud.", "Writing 9. Note it.", reveals="Selects an amount and finds how many are left.", tools=[OB("ball", 9)]),
    ],
})

# ---------- Visual / concrete support cards + warm-up wording and tools (QA qw1, 26 Nov additions) ----------
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            kw = dict(getattr(p["guide"], "kw", {}) or {}); kw["support"] = c; p["guide"] = gd(**kw)


def ALL(n, thing, tool):
    return S([f"Put {n} real {thing} in a line.", "Slide each one onto a mat as you count it.", f"The last number is how many: {n}."],
             [f"Cross off each {thing[:-1] if thing.endswith('s') else thing} as you count.", f"Write {n}."],
             "“One touch, one number. The last number tells how many.”", [tool])


def ONLY(n, col, other, total, tool):
    return S([f"Make the row with real {col} and {other} cubes ({total} cubes).", f"Slide only the {col} cubes onto a mat: 1 to {n}.",
              f"Count the cubes on the mat: {n}."],
             [f"Put a dot on each {col} cube.", f"Count only the dots: {n}."], f"“Only {col}. Skip the {other} ones.”", [tool])


def OUT(k, n, thing, tool, left=False):
    conc = [f"Put {n} counters (or toy {thing}) in a line.", f"Count out {k}: 1 to {k}. Stop.", f"Push the {k} into a hoop."]
    vis = [f"Touch and say 1 to {k}.", f"Draw a ring round those {k} {thing}."]
    if left:
        conc.append(f"Count the ones outside the hoop: {n - k}.")
        vis.append(f"Count the {thing} outside the ring: {n - k}.")
    say = f"“Stop at {k}. {k} {thing} inside the ring.”" + (f" “{n - k} are left outside.”" if left else "")
    return S(conc, vis, say, [tool, {"k": "numbertrack", "from": 1, "to": n, "marker": k}])


_support(L, {
    "prereq": [ALL(5, "balls", OB("ball", 5)),
               S(["Stand on a floor number track at 3.", "Step forward: 4, 5.", "One more step: 6."], ["Point to 3, 4, 5 on the track.", "The next box is 6."],
                 "“After 5 comes 6.”", [{"k": "numbertrack", "from": 1, "to": 10, "marker": 5, "hide": [6]}]),
               ALL(4, "cubes", OB("cube", 4))],
    "ido": [ONLY(4, "red", "yellow", 7, CUBES(4, 3)), OUT(3, 8, "cars", OB("car", 8))],
    "wedo": [ONLY(5, "yellow", "red", 9, CUBES(4, 5)), OUT(3, 8, "apples", OB("apple", 8), left=True),
             S(["5 children stand inside a hoop on the floor.", "Count them: 1 to 5.", "1 child in the hoop is not 5."],
               ["Count 5 frogs: 1 to 5.", "Draw 1 ring around all 5.", "Count inside the ring: 5."], "“Circle 5 means 5 inside the ring.”",
               [CT(7), {"k": "numbertrack", "from": 1, "to": 7, "marker": 5}]),
             ALL(6, "bears", OB("teddy", 6))],
    "youdo": [OUT(4, 7, "balls", OB("ball", 7)), ONLY(5, "red", "yellow", 8, CUBES(5, 3)), ALL(7, "apples", OB("apple", 7)),
              S(["Fill a ten frame: 6 red and 3 yellow counters.", "Lift off only the yellow ones: 1, 2, 3."], ["Put a tick mark on each yellow counter.", "Count the tick marks: 3."],
                "“Only yellow. Skip the red.”", [{"k": "dotcards", "n": 9, "parts": [6, 3], "layout": "frame"}]),
              OUT(6, 9, "cars", OB("car", 9)), OUT(2, 6, "frogs", CT(6), left=True),
              S(["Put 7 cubes on the table.", "Count out 4: 1, 2, 3, 4. Stop.", "Noor takes 7: too many."], ["Draw a ring around 4 cubes.", "Cross out the 3 Noor did not need."],
                "“Count out 4 means stop at 4.”", [CT(7), {"k": "numbertrack", "from": 1, "to": 7, "marker": 4}])],
    "exit": [OUT(5, 7, "apples", OB("apple", 7)), OUT(4, 9, "balls", OB("ball", 9), left=True)],
})

L["warm4_guides"] = [
    _gd(intro="Add 3 and 1.", steps=["Show 3 fingers.", "Put up 1 more.", "Count: 4.", "Write 4."], point="Adding 1 gives the next number: 1 more than 3 is 4.",
        ell="Frame: “3 and 1 make 4.”", tier2="Use 3 cubes and 1 more cube.", watch="Writing 31. Response: “3 and 1 more. Count them.”",
        tools=[{"k": "fingers", "n": 4}, {"k": "numbertrack", "from": 0, "to": 5, "marker": 3}],
        support=S(["Put 3 cubes in a tower.", "Add 1 cube.", "Count the tower: 4."], ["Draw 3 dots and 1 more dot.", "Count all the dots: 4."],
                  "“3, and 1 more is 4.”", [{"k": "tenframe", "count": 4}])),
    _gd(intro="Find the circle.", steps=["Look at each shape.", "A circle is round with no corners.", "Circle it."],
        point="A circle is round. It has no straight sides and no corners.", ell="Frame: “This is a circle. It is round.”",
        tier2="Hold a real round plate and a square block.", watch="Circling the square. Response: “Does it have corners?”",
        tools=[{"k": "shapes2d", "shapes": ["triangle", "circle", "square"]}],
        support=S(["Feel a plate, a triangle and a square block.", "Find the one with no corners."], ["Trace each shape. Put a dot on every corner.", "The circle has no dots."],
                  "“Round, no corners: a circle.”", [{"k": "shapes2d", "shape": "circle"}])),
    _gd(intro="Which pencil is longer?", steps=["The pencils start at the same place.", "Look at the other end.", "Circle the one that goes further."],
        point="Line up the ends. The longer one goes further.", ell="Frame: “The top pencil is longer.”", tier2="Lay 2 real pencils side by side.",
        watch="Circling the shorter one. Response: “Which one goes further?”",
        tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "top pencil", "len": 10, "color": "yellow"}, {"name": "bottom pencil", "len": 6, "color": "blue"}]}],
        support=S(["Lay 2 pencils with the ends lined up.", "Run a finger to the other end of each.", "The one that goes further is longer."],
                  ["Draw a line down from the end of the short pencil.", "The top pencil goes past the line."], "“Ends lined up. Which goes further?”",
                  [{"k": "unitmeasure", "mode": "length", "items": [{"name": "top pencil", "len": 10, "color": "yellow"}, {"name": "bottom pencil", "len": 6, "color": "blue"}], "units": True}])),
    _gd(intro="Which is heavier: the cup or the book?", steps=["Look at the scale.", "The heavy side goes down.", "Circle the book."],
        point="On a balance the heavier object goes down.", ell="Frame: “The book is heavier.” Gesture: hands up and down.",
        tier2="Hold a cup in one hand and a book in the other.", watch="Circling the side that is up. Response: “Heavy goes down.”",
        tools=[{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["teddy"]}],
        support=S(["Hold a cup and a book, one in each hand.", "Which hand goes down? The book: heavier."], ["Point to the low pan.", "Draw a down arrow by the book."],
                  "“The heavier one goes down.”", [{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["teddy"]}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "fingers", "n": 4}, {"k": "tenframe", "count": 4}, {"k": "flashdots", "n": 4, "style": "fingers", "seconds": 2}],
        [{"k": "shapes2d", "shapes": ["triangle", "circle", "square"]}, {"k": "sorter", "items": ["triangle", "circle", "square"], "groups": ["curved", "straight sides"]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "top pencil", "len": 10, "color": "yellow"}, {"name": "bottom pencil", "len": 6, "color": "blue"}]}, {"k": "matchline", "a": 10, "b": 6, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [10, 6]}],
        [{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["teddy"]}, {"k": "sorter", "items": ["cup", "teddy"], "groups": ["heavier", "lighter"]}],
    ],
    "prereq": [
        [{"k": "countmat", "n": 5, "kind": "ball", "layout": "line"}, {"k": "objects", "kind": "ball", "n": 5}, {"k": "tenframe", "count": 5}],
        [{"k": "numbertrack", "from": 1, "to": 10}, {"k": "numberline", "from": 1, "to": 10, "labels": "all"}, {"k": "numcards", "from": 1, "to": 10}],
        [{"k": "countmat", "n": 4, "kind": "cube", "layout": "line"}, {"k": "objects", "kind": "cube", "n": 4}, {"k": "tenframe", "count": 4}],
    ],
    "ido": [
        [{"k": "countmat", "n": 7, "kind": "cube", "layout": "scatter", "target": 4}, {"k": "objects", "items": [{"kind": "cube", "n": 4, "color": "red"}, {"kind": "cube", "n": 3, "color": "yellow"}]}, {"k": "tenframe", "count": 4}],
        [{"k": "countmat", "n": 8, "kind": "car", "layout": "scatter", "target": 3}, {"k": "objects", "kind": "car", "n": 8}, {"k": "tenframe", "count": 3}],
    ],
    "wedo": [
        [{"k": "countmat", "n": 9, "kind": "cube", "layout": "scatter", "target": 5}, {"k": "objects", "items": [{"kind": "cube", "n": 4, "color": "red"}, {"kind": "cube", "n": 5, "color": "yellow"}]}, {"k": "tenframe", "count": 5}],
        [{"k": "countmat", "n": 8, "kind": "apple", "layout": "scatter", "target": 3}, {"k": "counters", "n": 8}, {"k": "partwhole", "whole": 8, "parts": [3, 5]}],
        [{"k": "countmat", "n": 7, "kind": "frog", "layout": "scatter", "target": 5}, {"k": "counters", "n": 7}, {"k": "tenframe", "count": 5}],
        [{"k": "countmat", "n": 6, "kind": "teddy", "layout": "scatter"}, {"k": "objects", "kind": "teddy", "n": 6}, {"k": "tenframe", "count": 6}],
    ],
    "youdo": [
        [{"k": "countmat", "n": 7, "kind": "ball", "layout": "scatter", "target": 4}, {"k": "objects", "kind": "ball", "n": 7}, {"k": "tenframe", "count": 4}],
        [{"k": "countmat", "n": 8, "kind": "cube", "layout": "scatter", "target": 5}, {"k": "objects", "items": [{"kind": "cube", "n": 5, "color": "red"}, {"kind": "cube", "n": 3, "color": "yellow"}]}, {"k": "tenframe", "count": 5}],
        [{"k": "countmat", "n": 7, "kind": "apple", "layout": "scatter"}, {"k": "objects", "kind": "apple", "n": 7}, {"k": "tenframe", "count": 7}],
        [{"k": "countmat", "n": 9, "kind": "counter", "layout": "scatter", "target": 3}, {"k": "counters", "n": 9, "rows": 5}, {"k": "tenframe", "count": 3}],
        [{"k": "countmat", "n": 9, "kind": "car", "layout": "scatter", "target": 6}, {"k": "objects", "kind": "car", "n": 9}, {"k": "tenframe", "count": 6}],
        [{"k": "countmat", "n": 6, "kind": "frog", "layout": "scatter", "target": 2}, {"k": "counters", "n": 6}, {"k": "partwhole", "whole": 6, "parts": [2, 4]}],
        [{"k": "countmat", "n": 7, "kind": "counter", "layout": "scatter", "target": 4}, {"k": "counters", "n": 7}, {"k": "tenframe", "count": 4}],
    ],
    "exit": [
        [{"k": "countmat", "n": 7, "kind": "apple", "layout": "scatter", "target": 5}, {"k": "objects", "kind": "apple", "n": 7}, {"k": "tenframe", "count": 5}],
        [{"k": "countmat", "n": 9, "kind": "ball", "layout": "scatter", "target": 4}, {"k": "objects", "kind": "ball", "n": 9}, {"k": "partwhole", "whole": 9, "parts": [4, 5]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "n": 3}, {"k": "dotcards", "n": 3, "layout": "line"}),
        ({"k": "shapes2d", "shapes": ["triangle", "circle", "square"]}, {"k": "sorter", "items": ["triangle", "circle", "square"], "groups": ["curved", "straight sides"]}),
        ({"k": "unitmeasure", "mode": "length", "items": [{"name": "top pencil", "len": 10, "color": "yellow"}, {"name": "bottom pencil", "len": 6, "color": "blue"}]}, {"k": "matchline", "a": 10, "b": 6, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}),
        ({"k": "scale", "mode": "balance", "left": ["cup"], "right": ["teddy"]}, {"k": "sorter", "items": ["cup", "teddy"], "groups": ["heavier", "lighter"]}),
    ],
    "prereq": [
        ({"k": "countmat", "n": 5, "kind": "ball", "layout": "line"}, {"k": "counters", "n": 5}),
        ({"k": "numbertrack", "from": 1, "to": 10}, {"k": "numbertrack", "from": 3, "to": 5}),
        ({"k": "cube", "n": 4}, {"k": "countmat", "n": 4, "kind": "cube", "layout": "line"}),
    ],
    "ido": [
        ({"k": "cube", "towers": [1, 2, 3, 4]}, {"k": "cube", "n": 4}),
        ({"k": "countmat", "n": 8, "kind": "car", "layout": "line"}, {"k": "counters", "n": 1}),
    ],
    "wedo": [
        ({"k": "cube", "towers": [1, 2, 3, 4, 5]}, {"k": "cube", "n": 5}),
        ({"k": "countmat", "n": 8, "kind": "apple", "layout": "line"}, {"k": "counters", "n": 1}),
        ({"k": "counters", "n": 7}, {"k": "countmat", "n": 7, "kind": "frog", "layout": "scatter", "target": 5}),
        ({"k": "countmat", "n": 6, "kind": "counter", "layout": "line"}, {"k": "countmat", "n": 6, "kind": "teddy", "layout": "scatter"}),
    ],
    "youdo": [
        ({"k": "countmat", "n": 7, "kind": "ball", "layout": "line"}, {"k": "counters", "n": 1}),
        ({"k": "cube", "towers": [1, 2, 3, 4, 5]}, {"k": "cube", "n": 5}),
        ({"k": "countmat", "n": 7, "kind": "apple", "layout": "line"}, {"k": "counters", "n": 7}),
        ({"k": "tenframe", "count": 6, "count2": 3}, {"k": "counters", "n": 3}),
        ({"k": "countmat", "n": 9, "kind": "car", "layout": "line"}, {"k": "counters", "n": 1}),
        ({"k": "countmat", "n": 6, "kind": "counter", "layout": "line"}, {"k": "countmat", "n": 6, "kind": "frog", "layout": "scatter", "target": 2}),
        ({"k": "cube", "n": 7}, {"k": "cube", "n": 4}),
    ],
    "exit": [
        ({"k": "countmat", "n": 7, "kind": "apple", "layout": "line"}, {"k": "counters", "n": 1}),
        ({"k": "countmat", "n": 9, "kind": "ball", "layout": "line"}, {"k": "counters", "n": 1}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'fingers', 'n': 4}),
        dict(mode='point', prompt='Point to the circle.', correct_when='Points to the circle', tool={'k': 'shapes2d', 'shapes': ['triangle', 'circle', 'square']}),
        dict(mode='point', prompt='Point to the longer pencil.', at='top', correct_when='Points to the top pencil', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'top pencil', 'len': 10, 'color': 'yellow'}, {'name': 'bottom pencil', 'len': 6, 'color': 'blue'}]}),
        dict(mode='hold_up', card='word', prompt='Show the cup card or the book card.', choices=['cup', 'book'], answer='book', correct_when='Shows book: the book', tool={'k': 'scale', 'mode': 'balance', 'left': ['cup'], 'right': ['teddy']}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many balls with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'countmat', 'n': 5, 'kind': 'ball', 'layout': 'line'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6', tool={'k': 'numbertrack', 'from': 1, 'to': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'countmat', 'n': 4, 'kind': 'cube', 'layout': 'line'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'countmat', 'n': 7, 'kind': 'cube', 'layout': 'scatter', 'target': 4}),
        dict(mode='point', prompt='Point to 3 cars.', correct_when='Points to 3 cars circled; 3', tool={'k': 'countmat', 'n': 8, 'kind': 'car', 'layout': 'scatter', 'target': 3}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'countmat', 'n': 9, 'kind': 'cube', 'layout': 'scatter', 'target': 5}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 3 circled; 5 not circled', tool={'k': 'countmat', 'n': 8, 'kind': 'apple', 'layout': 'scatter', 'target': 3}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. Circle a group of 5 frogs.', tool={'k': 'countmat', 'n': 7, 'kind': 'frog', 'layout': 'scatter', 'target': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show how many bears with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'teddy', 'layout': 'scatter'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to 4 balls.', correct_when='Points to 4 balls circled; 4', tool={'k': 'countmat', 'n': 7, 'kind': 'ball', 'layout': 'scatter', 'target': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'countmat', 'n': 8, 'kind': 'cube', 'layout': 'scatter', 'target': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'countmat', 'n': 7, 'kind': 'apple', 'layout': 'scatter'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'countmat', 'n': 9, 'kind': 'counter', 'layout': 'scatter', 'target': 3}),
        dict(mode='point', prompt='Point to 6 cars.', correct_when='Points to 6 cars circled; 6', tool={'k': 'countmat', 'n': 9, 'kind': 'car', 'layout': 'scatter', 'target': 6}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 2 circled; 4 not circled', tool={'k': 'countmat', 'n': 6, 'kind': 'frog', 'layout': 'scatter', 'target': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. Noor needs only 4 cubes.', tool={'k': 'countmat', 'n': 7, 'kind': 'counter', 'layout': 'scatter', 'target': 4}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to 5 apples.', correct_when='Points to 5 apples circled; 5', tool={'k': 'countmat', 'n': 7, 'kind': 'apple', 'layout': 'scatter', 'target': 5}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 4 circled; 5 not circled', tool={'k': 'countmat', 'n': 9, 'kind': 'ball', 'layout': 'scatter', 'target': 4}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
import svg  # noqa: E402
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402



def mixcubes_counted(cols, col, k, s=60, gap=6):
    """a row of colored cubes (like mixcubes); the first k cubes of color `col` are already counted (blue numbers under them)."""
    b, c = "", 0
    for i, cc in enumerate(cols):
        x = 4 + i * (s + gap)
        b += f'<rect x="{x}" y="4" width="{s}" height="{s}" fill="{cc}" stroke="#222" stroke-width="2.6" data-cell="0"/>'
        if cc == col:
            c += 1
            if c <= k:
                b += f'<text x="{x + s / 2}" y="{s + 38}" font-family="Andika, sans-serif" font-size="28" font-weight="700" fill="#1f5fbf" text-anchor="middle">{c}</text>'
    return nc(svg._svg(8 + len(cols) * (s + gap) - gap, s + 48, b))


_CNT = lambda k, n, tool: dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[k - 1, k, k + 1], answer=k,
                               correct_when=f'Shows {k} (fingers or the {k} card): {k}', tool=tool)
# decision 7: a partly worked We Do 1 (the I Do 1 type): the first 2 red cubes are counted; students count on to 5 and write it
add_problem(L, "wedo", dict(wide=True, prompt="Count only the red cubes. 1 and 2 are counted.", svg=mixcubes_counted([R, Y, R, Y, R, R, Y, R], R, 2, s=58),
                            work=fr("There are {B} red cubes."), a="5",
                            notes="Partly worked: the first 2 red cubes are counted (1 and 2 under them). Students count on the red cubes: 3, 4, 5, and write 5."),
            dict(intro="In this problem we finish the last step.", point="2 red cubes are counted. We touch only the next red cubes: 3, 4, 5. The last number, 5, is how many red cubes.",
                 steps=["Read the blue numbers: 1, 2.", "Find the next red cube: 3.", "Skip the yellow. Go on: 4, 5.", "Write 5."],
                 say="“1 and 2 are counted. Find the next red cube. What number? Keep going. Skip the yellow.”", student="“There are 5 red cubes.”",
                 ell="Frame: “The last number I said was ___, so there are ___ red cubes.”", tier2="Real cubes: slide each red cube onto a mat as you count.",
                 watch="Counting a yellow cube, or starting again at 1. Response: “Only red. 2 are done. The next red cube is 3.”",
                 stuck="Reteach the prerequisite: one touch, one number. Count 5 cubes in a line, moving each one as you count.", tools=[CUBES(5, 3)]),
            ONLY(5, "red", "yellow", 8, CUBES(5, 3)),
            best=[{"k": "countmat", "n": 8, "kind": "cube", "layout": "scatter", "target": 5}, {"k": "objects", "items": [{"kind": "cube", "n": 5, "color": "red"}, {"kind": "cube", "n": 3, "color": "yellow"}]}, {"k": "tenframe", "count": 5}],
            tools=({"k": "countmat", "n": 8, "kind": "cube", "layout": "line", "target": 5}, {"k": "tenframe", "count": 5}),
            nopencil=_CNT(5, 8, {'k': 'countmat', 'n': 8, 'kind': 'cube', 'layout': 'scatter', 'target': 5}), at=0)
# decision 7: 3 ★ of one type in a row (count only one color, the I Do 1 type): red cubes, a new yellow cubes row, the yellow counters
move(L, "youdo", 1, 0)          # count only the red cubes
move(L, "youdo", 3, 1)          # count only the yellow counters (★★ before)
set_stars(L["youdo"][1], 1)
add_problem(L, "youdo", dict(stars=1, wide=True, prompt="Count only the yellow cubes.", svg=mixcubes([Y, R, Y, R, R, Y, Y, R], s=64), work=fr("There are {B} yellow cubes."), a="4"),
            dict(intro="In this problem we count only the yellow cubes.", point="★ Touch only the yellow cubes: 4. The red cubes are not counted.",
                 steps=["Touch each yellow cube.", "Skip the red.", "Write 4."], tell="“Only the yellow cubes.”", ell="Frame: “There are 4 yellow cubes.”",
                 tier2="Real cubes, red and yellow.", watch="Writing 8 (all the cubes). Response: “Only yellow.”",
                 stuck="Reteach the prerequisite: sort by color. Put the red cubes in one pile and the yellow cubes in another, then count the yellow pile.",
                 tools=[{"k": "objects", "items": [{"kind": "cube", "n": 4, "color": "red"}, {"kind": "cube", "n": 4, "color": "yellow"}]}]),
            ONLY(4, "yellow", "red", 8, {"k": "objects", "items": [{"kind": "cube", "n": 4, "color": "red"}, {"kind": "cube", "n": 4, "color": "yellow"}]}),
            best=[{"k": "countmat", "n": 8, "kind": "cube", "layout": "scatter", "target": 4}, {"k": "objects", "items": [{"kind": "cube", "n": 4, "color": "red"}, {"kind": "cube", "n": 4, "color": "yellow"}]}, {"k": "tenframe", "count": 4}],
            tools=({"k": "countmat", "n": 8, "kind": "cube", "layout": "line", "target": 4}, {"k": "tenframe", "count": 4}),
            nopencil=_CNT(4, 8, {'k': 'countmat', 'n': 8, 'kind': 'cube', 'layout': 'scatter', 'target': 4}), at=1)
_1 = "Reteach the prerequisite: one touch, one number. Count 5 cubes in a line, moving each one as you count."
_C = "Reteach the prerequisite: sort by color first. Put the red cubes in one pile and the yellow in another, then count one pile."
_S = "Reteach the prerequisite: stop at the number. Count out 3 cubes from a pile onto a mat: 1, 2, 3, stop."
_L = "Reteach the prerequisite: the last number is how many. Count 4 cubes, then ask “How many?” and answer with the last number."
fill_teacher(L, {
    "prereq": [("“Touch each ball. Say a number.”", _1), ("“3, 4, 5. What comes next?”", "Reteach the prerequisite: say 1 to 10 in order along a number track."),
               ("“Start at the first cube. Touch each one.”", None)],
    "ido": [(None, _C), ("“Count 1, 2, 3 as the ring goes around. Stop at 3.”", _S)],
    "wedo": [(None, None), ("“Touch only the yellow cubes.”", _C), ("“Circle 3. Then count the apples outside the ring.”", _S),
             ("“How many frogs are inside Ebtisam's ring?”", _S), ("“Touch each bear. Write the last number.”", _L)],
    "youdo": [(None, _C), (None, None), (None, _C), (None, _S), (None, _L), (None, _S), (None, _S), (None, _S)],
    "exit": [("“Read it yourself. Stop at 5.”", _S), ("“Read it yourself. Count the balls outside the ring.”", _S)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Count only the ___" problems
