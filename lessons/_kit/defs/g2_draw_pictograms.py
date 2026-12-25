"""Grade 2 · Draw picture graphs.
Sources: WRM Y3 Summer Block 5 (Statistics) Step 2 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Draw picture graphs from a table with a key of 1, 2, 5 or 10 (half symbols),
find the key from a row, choose a sensible key, and draw from clues. CCSS test type added (gaps_by_lesson.md, MD test
Q11, 2.MD.D.10): draw a picture graph from a table (1 symbol = 1 vote), then find how many voted and how many more, in
We Do and You Do. Pictures are our own picture graphs with a key and a data column. Year build yb52 (24 Nov)."""
from lessons import yes_no
from defs._yb52 import (N, attach, finish_warm, guide, gd, finish, big, fr, wq, Wm, calc, choices, pictogram, CT, CMP)

SC = lambda step, to: {"k": "numbertrack", "from": 0, "to": to, "label": f"Count in {step}s"}
PT = lambda parts: {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": parts, "answer": sum(parts)}


def blank(cats, head, key, given, ghead="Number", slots=None, sym="circle", **k):
    return pictogram(cats, [None] * len(cats), sym=sym, key=key, head=head, slots=slots or 6, given=given, ghead=ghead, **k)


VOTE_T = pictogram(["blue", "yellow", "green", "red"], [6, 7, 5, 2], key="1 vote", head=("Color", "Votes"), slots=7, slot=False)
FRUIT_T = pictogram(["apple", "banana", "grapes", "melon"], [8, 4, 6, 3], sym="square", key="1 vote", head=("Fruit", "Votes"), slots=8, slot=False)

WARM4 = [
    calc("2 × 7 =", "14", "Multiply by 2", "fluency"),
    Wm(wq("Write the time 30 minutes later.") + fr("4:00 → {S}"), "4:30", "What time is 30 minutes after 4:00?", "Time", "last week"),
    calc("63 − 20 =", "43", "Subtract tens", "last month"),
    Wm(wq("Write how much money.") + fr("50 dh + 25 dh") + fr("= {S} dh"), "75", "50 dh + 25 dh = ___ dh", "Money", "last term"),
]

L = dict(
    id="G2_Draw_pictograms", warm_h=30, check_h=46,
    tools=["numbertrack", "barmodel", "counters", "grid"],
    grade="Grade 2",
    title="Draw pictograms",
    ican="I can draw a pictogram with a key. I can choose a good key.",
    ccss="2.MD.D.10",
    wrm="WRM Year 3 · Summer Block 5 · Step 2",
    prereq=[
        dict(q=big("5 × 4 = {B}"), a="20", slide="5 × 4 = ___", calc=True),
        dict(q=big("Half of 2 = {B}"), a="1", slide="Half of 2 = ___"),
        dict(q=wq("Count in 10s.") + fr("50, 60, {S}"), a="70", slide="Count in 10s: 50, 60, ___"),
    ],
    intro=dict(
        vocab=[("key", "tells what 1 symbol is worth"), ("symbol", "the picture we draw again and again"), ("half symbol", "half of the key")],
        svg=pictogram(["apple", "orange", "banana"], [3, 4, 1.5], key="2 pieces", head=("Fruit", "Pictogram"), given=[6, 8, 3], slots=5),
        rule="Choose a key. Skip count by the key to find how many symbols. A leftover half of the key is half a symbol.",
        stem="The key shows 1 circle = ___. To show ___, I draw ___ circles.",
    ),
    ido=[
        dict(prompt="Complete the pictogram. 1 circle = 1 piece of fruit.", wide=True,
             svg=blank(["apple", "orange", "banana", "pear"], ("Fruit", "Pictogram"), "1 piece", [6, 8, 3, 5], slots=8), a="6, 8, 3 and 5 circles",
             notes="Key 1: 1 circle for each piece. Draw from the left, same size."),
        dict(prompt="Complete the pictogram. 1 circle = 2 pieces of fruit.", wide=True,
             svg=blank(["apple", "orange", "banana", "pear"], ("Fruit", "Pictogram"), "2 pieces", [6, 8, 3, 5], slots=5),
             a="apple 3, orange 4, banana 1 and a half, pear 2 and a half circles",
             notes="Same data, key 2: count in 2s. 3 is 2 and 1 more: the 1 is half a circle. Compare with I Do 1: fewer circles to draw."),
    ],
    wedo=[
        dict(prompt="Eman drew 4 triangles for 8 children. Write the key.", wide=True,
             svg=pictogram(["0 pets"], [4], sym="triangle", key_blank=True, key="children", head=("Pets", "Number of children"), given=[8], slots=5),
             a="1 triangle = 2 children", notes="8 shared into 4 symbols: 2 each. Count in 2s to check: 2, 4, 6, 8."),
        dict(prompt="Complete the pictogram. 1 circle = 2 children.", wide=True,
             svg=blank(["0 pets", "1 pet", "2 pets", "3 pets"], ("Pets", "Pictogram"), "2 children", [8, 14, 9, 5], "Children", slots=7),
             a="4, 7, 4 and a half, 2 and a half circles", notes="9 is 8 and 1 more: 4 circles and half a circle."),
        dict(prompt="Draw a picture graph. 1 circle = 1 vote.", wide=True,
             svg=blank(["blue", "yellow", "green", "red"], ("Color", "Picture graph"), "1 vote", [6, 7, 5, 2], "Votes", slots=7),
             a="blue 6, yellow 7, green 5, red 2 circles", notes="Assessment format: draw 1 circle for each vote, lined up from the left."),
        dict(prompt="Use the picture graph. 1. Find how many children voted. 2. Find how many more chose yellow than red.", svg=VOTE_T, work=fr("1. {S} children") + fr("2. {S} more"), multistep=True,
             a="1. 6 + 7 + 5 + 2 = 20 children. 2. 7 − 2 = 5 more", notes="2 steps: total first (add every row), then the difference (7 − 2)."),
    ],
    youdo=[
        dict(stars=1, prompt="1 circle = 10. How many circles show 30?", work=big("{B} circles"), a="3 circles"),
        dict(stars=1, prompt="1 circle = 5. How many circles show 15?", work=big("{B} circles"), a="3 circles"),
        dict(stars=1, prompt="Draw 12 cars. 1 circle = 2 cars.", svg=pictogram(["cars"], [None], key="2 cars", head=("Item", "Pictogram"), given=[12], slots=6),
             a="6 circles"),
        dict(stars=2, prompt="Complete the pictogram. 1 circle = 10 minutes.", wide=True,
             svg=blank(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], ("Day", "Pictogram"), "10 minutes", [60, 20, 50, 50, 80], "Minutes", slots=8),
             a="6, 2, 5, 5 and 8 circles"),
        dict(stars=2, prompt="The data is 10, 20 and 45. Which key is best? Circle.", work=choices(["1 circle = 1", "1 circle = 5", "1 circle = 20"]),
             a="1 circle = 5 (2, 4 and 9 circles)"),
        dict(stars=2, prompt="Draw a picture graph. 1 square = 1 vote.", wide=True,
             svg=blank(["apple", "banana", "grapes", "melon"], ("Fruit", "Picture graph"), "1 vote", [8, 4, 6, 3], "Votes", sym="square", slots=8),
             a="apple 8, banana 4, grapes 6, melon 3 squares"),
        dict(stars=3, prompt="Use the picture graph. 1. Find how many children voted. 2. Find how many more chose apple than melon.", svg=FRUIT_T, wide=True,
             work=fr("1. {S} children") + fr("2. {S} more"), multistep=False, a="1. 8 + 4 + 6 + 3 = 21 children. 2. 8 − 3 = 5 more"),
        dict(stars=3, prompt="10 people voted for red. Twice as many voted for blue. Half as many as red voted for green. Complete the pictogram. 1 circle = 5 people.",
             svg=pictogram(["red", "blue", "green"], [None, None, None], key="5 people", head=("Color", "Pictogram"), slots=5), work=True,
             a="red 10: 2 circles. blue 20: 4 circles. green 5: 1 circle."),
    ],
    exit=[
        dict(prompt="Complete the pictogram. 1 circle = 2 pets.", svg=blank(["cats", "dogs", "fish"], ("Pet", "Pictogram"), "2 pets", [4, 10, 7], slots=5),
             a="cats 2, dogs 5, fish 3 and a half circles"),
        dict(prompt="5 squares show 50 children. Write the key.", work=fr("1 square = {S} children"), a="10"),
    ],
)
L["student_intro"] = "In this lesson we will draw pictograms with a key. We will choose a good key."
finish_warm(L, WARM4, "Count in 2s on a number track; use a clock for box 2; take the tens first; count real dirham coins.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 5 · Step 2 · Draw pictograms"
L["guide_url"] = "https://drive.google.com/file/d/1peWPV6FpxYNnVLKwPgqui3lVIj8UjaPu/view"
L["guide"] = guide(
    one="We draw pictograms with a key of 1, 2, 5 or 10 by skip counting each value by the key (a leftover half of the key is half a symbol), and we choose a key that keeps the pictogram easy to draw and read.",
    dnm="decide the key first and write it. Same symbol, same size, lined up. A good key fits the data: big numbers need a big key, an odd number with key 2 needs a half symbol.",
    model="A table beside an empty pictogram; skip count on a number track and draw a symbol at each count.",
    avoid="Keys that make awkward parts (a quarter of a symbol); different symbols in different rows.",
    strands=["multiply by 2 (fluency)", "time (last week)", "subtract tens (last month)", "money (last term)"],
    checks=["5 × 4 = 20.", "Half of 2 = 1.", "Count in 10s: 50, 60, 70."],
    gate="if skip counting by 2, 5 and 10 is not secure, practice on a number track first (instructional assistant pre-teach: laps with a key of 5).",
    vocab=[("key", "tells what 1 symbol is worth"), ("symbol", "the picture we draw again and again"), ("half symbol", "half of the key")],
    words=["“What key will you use? Why?”", "“How many symbols for ___? Skip count to check.”", "“Is there a leftover? Is it half the key?”",
           "“What is the same and what is different about the 2 picture graphs?”"],
    routine="Write the key, skip count each value, draw a symbol at each count, check by reading it back.",
    route=["Draw with key 1 (a symbol for each one).", "Same data with key 2: fewer symbols, half symbols.", "Find the key from a row (8 is 4 symbols: key 2).",
           "Draw a picture graph, then answer total and how many more.", "Choose a sensible key.", "Draw from clues (twice as many, half as many)."],
    ido_watch=["<b>Draws 6 circles for 6 with key 2:</b> “Read the key: 1 circle is 2.”", "<b>Leaves out the half circle:</b> “Is there 1 left? Half of 2 is 1.”"],
    talk="Partner A says a value and the key. Partner B says how many symbols and draws them. Swap.",
    wedo_watch=["<b>Adds for how many more:</b> “How many more is the difference: 7 − 2.”", "<b>Forgets a row in the total:</b> “Tick each row as you add.”"],
    stuck="Use a number track in the key's steps: put a counter on each jump, then draw a symbol for each counter.",
    indep="Check every student's first ★ problem within 2 minutes. Number tracks in 2s, 5s and 10s on the tables.",
    skip="Protect: draw with a given key and the picture graph with total and how many more. Leave choosing a key and the clue problem until drawing is secure.",
    exits=["Cats 2, dogs 5, fish 3 and a half: draws with key 2.", "10: finds the key from a row."],
    show="Show the fruit drawn with key 1 and with key 2. “Which is quicker to draw? Which is easier to read exactly?”",
    stems="“The key shows 1 circle = ___.” “To show ___, I draw ___ circles.” “A good key is ___ because ___.”",
    support="Number tracks in 2s, 5s and 10s, counters, paper circles to fold in half, a printed pictogram frame.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: key, symbol, half symbol.",
                      point="A symbol stands for a group the size of the key, so the number of symbols is how many groups fit in the value; a leftover half group is half a symbol.",
                      ell="Point to the key: “1 circle represents 2 pieces of fruit.” Students repeat and skip count the apple row together.",
                      student="“The key shows 1 circle = 2. To show 6, I draw 3 circles.” Rehearse: choral, partner, on your own.",
                      tier2="Group cubes in 2s next to each value before drawing.",
                      watch="Students who draw 1 circle for each one with key 2. Response: “What does the key say?”")

attach(L, {
    "prereq": [
        N("In this problem we multiply 5 by 4.", "4 fives: 5, 10, 15, 20.", ["Count in 5s 4 times.", "20."], "Frame: “5 times 4 is 20.”",
          "Number track in 5s.", "Writing 9. Response: “4 groups of 5.”", tools=[SC(5, 25)]),
        N("In this problem we halve 2.", "2 in 2 equal parts: 1 and 1.", ["Share 2 into 2.", "1 each."], "Frame: “Half of 2 is 1.”",
          "2 cubes.", "Writing 4. Response: “Half: share.”", tools=[CT(2)]),
        N("In this problem we count in 10s.", "50, 60, 70.", ["Say 50, 60.", "Next: 70."], "Frame: “After 60 comes 70.”",
          "Number track in 10s.", "Writing 61. Response: “Count in 10s.”", tools=[SC(10, 80)],
          stuck="Gate: if skip counting is not secure, practice on a number track first."),
    ],
    "ido": [
        N("In this problem the key is 1.", "1 circle for each piece: 6, 8, 3, 5.", ["Read the key: 1.", "Draw 6 circles for apple.", "Then 8, 3, 5."],
          "Frame: “To show 6, I draw 6 circles.”", "Counters first.", "Different sizes. Response: “Same size, lined up.”",
          say="“What key are we using?”", tools=[CT(8)]),
        N("In this problem the key is 2.", "Count in 2s: 6 is 3 circles, 8 is 4, 3 is 1 and a half, 5 is 2 and a half.",
          ["Apple 6: 2, 4, 6: 3 circles.", "Orange 8: 4 circles.", "Banana 3: 1 circle and half.", "Pear 5: 2 and a half."],
          "Frame: “To show 3, I draw 1 and a half circles.”", "Group cubes in 2s.", "Drawing 3 circles for 3. Response: “1 circle is 2.”", tools=[SC(2, 10)]),
    ],
    "wedo": [
        N("In this problem we find the key.", "8 children in 4 triangles: each triangle is 2.", ["8 shared into 4.", "2 each.", "Key: 1 triangle = 2."],
          "Partner checks: count in 2s to 8.", "8 cubes on 4 triangles.", "Writing 4 or 8. Response: “What is 1 triangle worth?”",
          tools=[{"k": "equalgroups", "groups": 4, "each": "?", "total": 8, "answer": 2}]),
        N("In this problem the key is 2.", "8 is 4, 14 is 7, 9 is 4 and a half, 5 is 2 and a half.", ["Count in 2s for each row.", "Leftover 1: half a circle."],
          "Frame: “9 is 4 and a half circles.”", "Number track in 2s.", "Rounding 9 to 5 circles. Response: “Is there 1 left over?”", tools=[SC(2, 16)]),
        N("In this problem we draw a picture graph.", "1 circle = 1 vote: 6, 7, 5, 2 circles.", ["Read each number.", "Draw that many circles.", "Line them up."],
          "Frame: “6 children chose blue, so I draw 6 circles.”", "Counters first.", "Uneven rows. Response: “Start each row at the left.”", tools=[CT(7)]),
        N("In this problem we answer 2 questions.", "Total first: 6 + 7 + 5 + 2 = 20. Then the difference: 7 − 2 = 5.",
          ["1. Add every row: 20.", "2. Yellow 7, red 2.", "7 − 2 = 5."], "Frame: “20 children voted. 5 more chose yellow.”",
          "Number track; ring the extra circles.", "Adding for how many more. Response: “More is the difference.”", tools=[PT([6, 7, 5, 2]), CMP(7, 2, "yellow", "red")]),
    ],
    "youdo": [
        N("In this problem we count in 10s to 30.", "10, 20, 30: 3 circles.", ["Count in 10s.", "3."], "Frame: “30 is 3 circles.”",
          "Number track.", "Writing 30. Response: “How many circles?”", tell="“Count the jumps.”", tools=[SC(10, 40)]),
        N("In this problem we count in 5s to 15.", "5, 10, 15: 3 circles.", ["Count in 5s.", "3."], "Frame: “15 is 3 circles.”",
          "Number track.", "Writing 15. Response: “How many circles?”", tell="“Use the key.”", tools=[SC(5, 20)]),
        N("In this problem we draw 12 with key 2.", "2, 4, 6, 8, 10, 12: 6 circles.", ["Count in 2s to 12.", "Draw 6 circles."], "Frame: “12 is 6 circles.”",
          "Number track in 2s.", "Drawing 12 circles. Response: “1 circle is 2.”", tell="“Read the key first.”", tools=[SC(2, 12)]),
        N("In this problem the key is 10.", "★★ 60 is 6, 20 is 2, 50 is 5, 80 is 8.", ["Count in 10s for each day.", "Draw the circles."],
          "Frame: “60 minutes is 6 circles.”", "Number track in 10s.", "Drawing 60 circles. Response: “1 circle is 10.”",
          tell="“Count in 10s.”", tools=[SC(10, 80)]),
        N("In this problem we choose a key.", "★★ Key 5 gives 2, 4 and 9 circles; key 1 is too many; key 20 makes awkward parts.",
          ["Try key 1: 45 circles. Too many.", "Try key 20: 10 is half, 45 is hard.", "Key 5: 2, 4, 9."], "Frame: “Key 5 is best because ___.”",
          "Test each key with a number track.", "Choosing key 1. Response: “Would you draw 45?”", tell="“A good key is easy to draw.”", tools=[SC(5, 45)]),
        N("In this problem we draw a picture graph.", "★★ 1 square = 1 vote: 8, 4, 6, 3 squares.", ["Read each number.", "Draw that many squares."],
          "Frame: “8 children chose apple, so I draw 8 squares.”", "Counters.", "Different sizes. Response: “Same size, lined up.”",
          tell="“1 square for each vote.”", tools=[CT(8)]),
        N("In this problem we answer 2 questions.", "★★★ Total 8 + 4 + 6 + 3 = 21; difference 8 − 3 = 5.", ["1. Add every row: 21.", "2. Apple 8, melon 3.", "8 − 3 = 5."],
          "Frame: “21 children voted. 5 more chose apple.”", "Write each row's number first.", "Adding for how many more. Response: “More is the difference.”",
          tell="“Do step 1. Then step 2.”", reveals="Solves a 2-step graph problem. Skip if overloaded.", tools=[PT([8, 4, 6, 3]), CMP(8, 3, "apple", "melon")]),
        N("In this problem we use clues.", "★★★ Red 10; blue twice as many is 20; green half as many is 5. Key 5: 2, 4, 1 circles.",
          ["Red 10: 2 circles.", "Blue: double 10 = 20: 4 circles.", "Green: half of 10 = 5: 1 circle."], "Frame: “Twice as many as 10 is 20.”",
          "Cubes: build 10, double it, halve it.", "Blue 12 (added 2). Response: “Twice as many is double.”",
          tell="“Find each number first. Then draw.”", reveals="Uses clues to make data. Skip if overloaded.", tools=[SC(5, 25)]),
    ],
    "exit": [
        N("In this problem the key is 2.", "4 is 2, 10 is 5, 7 is 3 and a half.", ["Count in 2s.", "Draw the circles."], "Read the key aloud.",
          "Read aloud; no prompting.", "No half circle for 7. Note it.", reveals="Draws with key 2 and a half symbol.", tools=[SC(2, 10)]),
        N("In this problem we find the key.", "50 in 5 squares: 10 each.", ["Share 50 into 5.", "Write 10."], "Read aloud.", "Read aloud.",
          "Writing 5. Note it.", reveals="Finds the key from a row.", tools=[SC(10, 50)]),
    ],
})
finish(L)

# ---------- qw3 (27 Nov): visual / concrete support card on every problem, warm-up guides, tools preloaded ----------
from lessons import _gd as _g0  # noqa: E402


def _S(c, v, s, *t, i=None):
    d = dict(concrete=c, visual=v, say=s, tools=list(t))
    if i: d["ideas"] = i
    return d


def _sup(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = getattr(p.get("guide"), "kw", None)
            if kw is not None:
                kw = dict(kw); kw.setdefault("tools", s["tools"])
                p["guide"] = _g0(**{**kw, "support": s})
            else:
                p["guide"] = p.get("guide", "") + _g0(support=s)


def _pg(cats, vals, key, unit, sym="circle"):
    """support card: draw a picture graph of vals with key (1 symbol = key)"""
    eg = next((v for v in vals if v % key), vals[0])
    half = eg % key
    return _S([f"For each row, make the number with cubes in towers of {key}." if key > 1 else "For each row, put 1 cube for each one.",
               f"Put 1 paper {sym} on each tower." + (f" A tower of {half} (half of {key}) gets half a {sym}." if half else ""),
               "Line the symbols up from the left, the same size."],
              [f"Skip count by {key} along the row and draw a {sym} at each count.", f"Example: {eg} is " + (f"{eg // key} and a half {sym}s." if half else f"{eg // key} {sym}s.")],
              f"“The key says 1 {sym} is {key} {unit}. So we count in {key}s.”",
              {"k": "pictogram", "mode": "picture", "cats": cats, "vals": [0] * len(cats), "key": key, "unit": unit, "icon": sym, "answers": vals},
              {"k": "numbertrack", "from": 0, "to": max(vals), "label": f"Count in {key}s"})


def _tot(cats, vals, a, b, unit="children"):
    i, j = cats.index(a), cats.index(b)
    return _S(["Make each row with cubes: one tower for each row.", "Join all the towers. Count them all.", f"Stand the {a} and {b} towers side by side. Count the extra cubes."],
              ["Write the number at the end of each row.", "Add the numbers for the total.", f"Ring the extra {a} symbols: that is how many more."],
              "“Put together every row: add. Compare: find the gap.”",
              {"k": "barchart", "cats": cats, "vals": vals, "showValues": True}, {"k": "barmodel", "mode": "compare", "bars": [{"label": a, "value": vals[i]}, {"label": b, "value": vals[j]}], "diff": "?", "answer": vals[i] - vals[j], "unit": unit})


def _key(n, k, sym, unit):
    return _S([f"Count out {n} cubes. Share them onto {n // k} paper {sym}s.", f"Count 1 {sym}'s cubes: {k}."],
              [f"Draw {n // k} {sym}s. Count in {k}s under them to {n}."], f"“{n} shared into {n // k} {sym}s is {k} each: 1 {sym} = {k} {unit}.”",
              {"k": "equalgroups", "groups": n // k, "each": "?", "total": n, "answer": k})


def _skip(n, k):
    return _S([f"Make {n} with towers of {k} cubes.", "Count the towers."], [f"Draw a number track. Jump in {k}s to {n}.", "Count the jumps."],
              f"“Each circle is {k}. {n // k} jumps of {k} make {n}.”", {"k": "numberline", "from": 0, "to": n, "step": k, "labels": "all", "jumps": [[i, i + k, f"+{k}"] for i in range(0, n, k)]})


FR = ["apple", "orange", "banana", "pear"]
_sup(L, {
    "prereq": [_S(["Make 4 towers of 5 cubes.", "Count in 5s: 5, 10, 15, 20."], ["Draw 4 groups of 5 dots.", "Count in 5s."], "“4 groups of 5 is 20.”", {"k": "equalgroups", "groups": 4, "each": 5, "total": 20}),
               _S(["Share 2 cubes into 2 cups.", "1 in each."], ["Draw a circle. Cut it in 2 equal parts."], "“Half of 2 is 1, because 2 equal parts of 2 are 1 each.”", {"k": "counters", "n": 2}),
               _skip(70, 10)],
    "ido": [_pg(FR, [6, 8, 3, 5], 1, "piece"), _pg(FR, [6, 8, 3, 5], 2, "pieces")],
    "wedo": [_key(8, 2, "triangle", "children"), _pg(["0 pets", "1 pet", "2 pets", "3 pets"], [8, 14, 9, 5], 2, "children"),
             _pg(["blue", "yellow", "green", "red"], [6, 7, 5, 2], 1, "vote"), _tot(["blue", "yellow", "green", "red"], [6, 7, 5, 2], "yellow", "red")],
    "youdo": [_skip(30, 10), _skip(15, 5), _pg(["cars"], [12], 2, "cars"), _pg(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], [60, 20, 50, 50, 80], 10, "minutes"),
              _S(["Try each key with cubes: towers of 1, 5 and 20 for 45.", "Which gives a small number of whole or half towers?"], ["Skip count 10, 20 and 45 in 5s on a number line.", "2, 4 and 9 jumps: easy to draw."],
                 "“A good key gives few symbols and no small bits.”", {"k": "numberline", "from": 0, "to": 45, "step": 5, "labels": "all", "marks": [10, 20, 45]}),
              _pg(["apple", "banana", "grapes", "melon"], [8, 4, 6, 3], 1, "vote", "square"), _tot(["apple", "banana", "grapes", "melon"], [8, 4, 6, 3], "apple", "melon"),
              _S(["Make red: 10 cubes.", "Blue: make 2 towers of 10 (twice as many): 20.", "Green: share 10 into 2: 5.", "Put cubes in towers of 5. 1 circle for each tower."],
                 ["Draw bars: red 10, blue 2 bars of 10, green half of red.", "Count each in 5s."], "“Twice as many is double. Half as many is share into 2.”",
                 {"k": "pictogram", "mode": "picture", "cats": ["red", "blue", "green"], "vals": [0, 0, 0], "key": 5, "unit": "people", "answers": [10, 20, 5]},
                 {"k": "barmodel", "mode": "compare", "bars": [{"label": "red", "value": 10}, {"label": "blue", "value": 20}], "diff": "?", "answer": 10})],
    "exit": [_pg(["cats", "dogs", "fish"], [4, 10, 7], 2, "pets"), _key(50, 10, "square", "children")],
})

L["warm4_guides"] = [
    gd(intro="We multiply by 2.", steps=["2 × 7 is 2 groups of 7, or 7 groups of 2.", "Count in 2s 7 times: 2, 4 ... 14.", "Write 14."],
       point="2 × 7 is double 7: 7 and 7 more is 14.", ell="Frame: “Double 7 is ___.”", tier2="Count 7 pairs of cubes in 2s.",
       watch="Writing 9 (added). Response: “× means groups.”", tools=[{"k": "array", "rows": 2, "cols": 7, "showTotal": True}],
       support=_S(["Make 2 rows of 7 cubes.", "Count them all."], ["Draw 2 rows of 7 dots.", "Count in 2s down the columns."], "“2 groups of 7 is 14.”", {"k": "equalgroups", "groups": 2, "each": 7, "total": 14})),
    gd(intro="We find the time 30 minutes later.", steps=["Start at 4:00.", "Move the minute hand half way around: 30 minutes.", "It is 4:30."],
       point="30 minutes is half an hour, so the minute hand goes half way around the clock.", ell="Frame: “30 minutes after 4:00 is ___.”",
       tier2="Use a real clock and move the hand.", watch="Writing 34:00 or 7:00. Response: “Minutes change, not the hour.”",
       tools=[{"k": "clock", "time": "4:00", "to": "4:30"}],
       support=_S(["Set a clock to 4:00.", "Turn the minute hand 6 big numbers: 5, 10 ... 30 minutes."], ["Draw a time line from 4:00 to 5:00.", "Jump 30 minutes."],
                  "“Half way around the clock is 30 minutes.”", {"k": "clock", "time": "4:00", "to": "4:30"})),
    gd(intro="We take away tens.", steps=["63 is 6 tens and 3 ones.", "Take away 2 tens: 4 tens.", "4 tens and 3 ones is 43."],
       point="Taking tens changes only the tens digit, because the ones stay the same.", ell="Frame: “63 take away 2 tens is ___.”",
       tier2="Use a 100 square: go up 2 rows from 63.", watch="Writing 61. Response: “20 is 2 tens.”",
       tools=[{"k": "hundred", "shade": [63, 43]}],
       support=_S(["Make 63: 6 rods, 3 cubes.", "Take away 2 rods. Count what is left."], ["Draw 6 sticks and 3 dots.", "Cross out 2 sticks."], "“6 tens take away 2 tens is 4 tens.”",
                  {"k": "bundles", "tens": 6, "ones": 3})),
    gd(intro="We add money.", steps=["Start at 50 dh.", "Count on 25: 60, 70, 75.", "Write 75."],
       point="We add the values of the coins, not how many coins there are.", ell="Frame: “50 dh and 25 dh is ___ dh.”", tier2="Use real coins.",
       watch="Writing 2 (counted coins). Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [50, 25]}],
       support=_S(["Put down a 50 dh coin and a 25 dh coin.", "Count on from 50: 75."], ["Draw a number line from 50. Jump +25 to 75."], "“50 and 25 more is 75.”",
                  {"k": "numberline", "from": 50, "to": 80, "step": 5, "labels": "all", "jumps": [[50, 75, "+25"]]})),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The picture graph with its key first, then the tally, then counting in steps of the key.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 2, "cols": 7, "showTotal": True}, {"k": "equalgroups", "groups": 2, "each": 7, "total": 14}, {"k": "grid", "cols": 7, "rows": 2}],
        [{"k": "clock", "time": "4:00", "to": "4:30"}, {"k": "timeline", "start": "4:00", "end": "4:30", "ticks": 5}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [4]}],
        [{"k": "hundred", "shade": [63, 43]}, {"k": "bundles", "tens": 6, "ones": 3}, {"k": "base10", "a": 63, "b": 20, "op": "-"}],
        [{"k": "coins", "coins": [50, 25]}, {"k": "numberline", "from": 50, "to": 80, "step": 5, "labels": "all", "jumps": [[50, 75, "+25"]]}, {"k": "base10", "a": 50, "b": 25, "op": "+"}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 0, "to": 25, "label": "Count in 5s"}, {"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "barmodel", "mode": "equal", "total": "?", "groups": 4, "each": 5, "answer": 20}],
        [{"k": "counters", "n": 2, "rows": 5}, {"k": "tenframe", "count": 2}],
        [{"k": "numbertrack", "from": 0, "to": 80, "label": "Count in 10s"}, {"k": "equalgroups", "groups": 7, "each": 10, "total": "?", "answer": 70}, {"k": "numberline", "from": 0, "to": 70, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"]]}],
    ],
    "ido": [
        [{"k": "pictogram", "mode": "picture", "cats": ["apple", "orange", "banana", "pear"], "vals": [0, 0, 0, 0], "key": 1, "unit": "piece", "icon": "circle", "answers": [6, 8, 3, 5]}, {"k": "tally", "cats": ["apple", "orange", "banana", "pear"], "counts": [0, 0, 0, 0]}, {"k": "numbertrack", "from": 0, "to": 8, "label": "Count in 1s"}],
        [{"k": "pictogram", "mode": "picture", "cats": ["apple", "orange", "banana", "pear"], "vals": [0, 0, 0, 0], "key": 2, "unit": "pieces", "icon": "circle", "answers": [6, 8, 3, 5]}, {"k": "tally", "cats": ["apple", "orange", "banana", "pear"], "counts": [0, 0, 0, 0]}, {"k": "numbertrack", "from": 0, "to": 10, "label": "Count in 2s"}],
    ],
    "wedo": [
        [{"k": "equalgroups", "groups": 4, "each": "?", "total": 8, "answer": 2}, {"k": "barmodel", "mode": "equal", "total": "?", "groups": 4, "each": 2, "answer": 8}],
        [{"k": "pictogram", "mode": "picture", "cats": ["0 pets", "1 pet", "2 pets", "3 pets"], "vals": [0, 0, 0, 0], "key": 2, "unit": "children", "icon": "circle", "answers": [8, 14, 9, 5]}, {"k": "tally", "cats": ["0 pets", "1 pet", "2 pets", "3 pets"], "counts": [0, 0, 0, 0]}, {"k": "numbertrack", "from": 0, "to": 16, "label": "Count in 2s"}],
        [{"k": "pictogram", "mode": "picture", "cats": ["blue", "yellow", "green", "red"], "vals": [0, 0, 0, 0], "key": 1, "unit": "vote", "icon": "circle", "answers": [6, 7, 5, 2]}, {"k": "tally", "cats": ["blue", "yellow", "green", "red"], "counts": [0, 0, 0, 0]}, {"k": "numbertrack", "from": 0, "to": 7, "label": "Count in 1s"}],
        [{"k": "pictogram", "cats": ["blue", "yellow", "green", "red"], "vals": [6, 7, 5, 2], "key": 1}, {"k": "tally", "cats": ["blue", "yellow", "green", "red"], "counts": [6, 7, 5, 2]}, {"k": "barchart", "cats": ["blue", "yellow", "green", "red"], "vals": [6, 7, 5, 2], "showValues": True}],
    ],
    "youdo": [
        [{"k": "numbertrack", "from": 0, "to": 40, "label": "Count in 10s"}, {"k": "equalgroups", "groups": 3, "each": 10, "total": "?", "answer": 30}, {"k": "numberline", "from": 0, "to": 30, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"]]}],
        [{"k": "numbertrack", "from": 0, "to": 20, "label": "Count in 5s"}, {"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15}, {"k": "numberline", "from": 0, "to": 15, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"]]}],
        [{"k": "pictogram", "mode": "picture", "cats": ["cars"], "vals": [0], "key": 2, "unit": "cars", "icon": "circle", "answers": [12]}, {"k": "tally", "cats": ["cars"], "counts": [0]}, {"k": "numbertrack", "from": 0, "to": 12, "label": "Count in 2s"}],
        [{"k": "pictogram", "mode": "picture", "cats": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "vals": [0, 0, 0, 0, 0], "key": 10, "unit": "minutes", "icon": "circle", "answers": [60, 20, 50, 50, 80]}, {"k": "tally", "cats": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "counts": [0, 0, 0, 0, 0]}, {"k": "numbertrack", "from": 0, "to": 80, "label": "Count in 10s"}],
        [{"k": "numbertrack", "from": 0, "to": 45, "label": "Count in 5s"}, {"k": "numberline", "from": 0, "to": 45, "step": 5, "labels": "all", "marks": [10, 20, 45]}],
        [{"k": "pictogram", "mode": "picture", "cats": ["apple", "banana", "grapes", "melon"], "vals": [0, 0, 0, 0], "key": 1, "unit": "vote", "icon": "square", "answers": [8, 4, 6, 3]}, {"k": "tally", "cats": ["apple", "banana", "grapes", "melon"], "counts": [0, 0, 0, 0]}, {"k": "numbertrack", "from": 0, "to": 8, "label": "Count in 1s"}],
        [{"k": "pictogram", "cats": ["apple", "banana", "grapes", "melon"], "vals": [8, 4, 6, 3], "key": 1}, {"k": "tally", "cats": ["apple", "banana", "grapes", "melon"], "counts": [8, 4, 6, 3]}, {"k": "barchart", "cats": ["apple", "banana", "grapes", "melon"], "vals": [8, 4, 6, 3], "showValues": True}],
        [{"k": "pictogram", "mode": "picture", "cats": ["red", "blue", "green"], "vals": [0, 0, 0], "key": 5, "unit": "people", "answers": [10, 20, 5]}, {"k": "tally", "cats": ["red", "blue", "green"], "counts": [0, 0, 0]}, {"k": "numbertrack", "from": 0, "to": 25, "label": "Count in 5s"}],
    ],
    "exit": [
        [{"k": "pictogram", "mode": "picture", "cats": ["cats", "dogs", "fish"], "vals": [0, 0, 0], "key": 2, "unit": "pets", "icon": "circle", "answers": [4, 10, 7]}, {"k": "tally", "cats": ["cats", "dogs", "fish"], "counts": [0, 0, 0]}, {"k": "numbertrack", "from": 0, "to": 10, "label": "Count in 2s"}],
        [{"k": "numbertrack", "from": 0, "to": 50, "label": "Count in 10s"}, {"k": "equalgroups", "groups": 5, "each": "?", "total": 50, "answer": 10}, {"k": "barmodel", "mode": "equal", "total": "?", "groups": 5, "each": 10, "answer": 50}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 2, "cols": 7, "showTotal": True}, {"k": "equalgroups", "groups": 2, "each": 7, "total": 14}),
        ({"k": "clock", "time": "4:00", "to": "4:30"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [4]}),
        ([{"k": "base10", "a": 63, "b": 20, "op": "-"}, {"k": "pvchart", "digits": 63}], {"k": "bundles", "tens": 6, "ones": 3}),
        ({"k": "coins", "coins": [50, 25]}, {"k": "numberline", "from": 50, "to": 80, "step": 5, "labels": "all", "jumps": [[50, 75, "+25"]]}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "numbertrack", "from": 0, "to": 25, "label": "Count in 5s"}),
        ([{"k": "sharemat", "total": 2, "groups": 2, "mode": "share", "pairs": True}, {"k": "cube", "towers": [1, 1]}], {"k": "counters", "n": 2}),
        ({"k": "equalgroups", "groups": 7, "each": 10, "total": "?", "answer": 70}, {"k": "numberline", "from": 0, "to": 70, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"]]}),
    ],
    "ido": [
        ({"k": "cube", "towers": [4, 4]}, {"k": "pictogram", "mode": "picture", "cats": ["apple", "orange", "banana", "pear"], "vals": [0, 0, 0, 0], "key": 1, "unit": "piece", "icon": "circle", "answers": [6, 8, 3, 5]}),
        ({"k": "pictogram", "mode": "picture", "cats": ["apple", "orange", "banana", "pear"], "vals": [0, 0, 0, 0], "key": 2, "unit": "pieces", "icon": "circle", "answers": [6, 8, 3, 5]}, {"k": "numbertrack", "from": 0, "to": 8, "label": "Count in 2s"}),
    ],
    "wedo": [
        ({"k": "equalgroups", "groups": 4, "each": "?", "total": 8, "answer": 2}, {"k": "barmodel", "mode": "equal", "total": "?", "groups": 4, "each": 2, "answer": 8}),
        ({"k": "pictogram", "mode": "picture", "cats": ["0 pets", "1 pet", "2 pets", "3 pets"], "vals": [0, 0, 0, 0], "key": 2, "unit": "children", "icon": "circle", "answers": [8, 14, 9, 5]}, {"k": "numbertrack", "from": 0, "to": 14, "label": "Count in 2s"}),
        ({"k": "cube", "towers": [4, 3]}, {"k": "pictogram", "mode": "picture", "cats": ["blue", "yellow", "green", "red"], "vals": [0, 0, 0, 0], "key": 1, "unit": "vote", "icon": "circle", "answers": [6, 7, 5, 2]}),
        ({"k": "barchart", "cats": ["blue", "yellow", "green", "red"], "vals": [6, 7, 5, 2], "showValues": True}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "yellow", "value": 7}, {"label": "red", "value": 2}], "diff": "?", "answer": 5, "unit": "children"}),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 3, "each": 10, "total": "?", "answer": 30}, {"k": "numberline", "from": 0, "to": 30, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"]]}),
        ({"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15}, {"k": "numberline", "from": 0, "to": 15, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"]]}),
        ({"k": "pictogram", "mode": "picture", "cats": ["cars"], "vals": [0], "key": 2, "unit": "cars", "icon": "circle", "answers": [12]}, {"k": "numbertrack", "from": 0, "to": 12, "label": "Count in 2s"}),
        ({"k": "pictogram", "mode": "picture", "cats": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "vals": [0, 0, 0, 0, 0], "key": 10, "unit": "minutes", "icon": "circle", "answers": [60, 20, 50, 50, 80]}, {"k": "numbertrack", "from": 0, "to": 80, "label": "Count in 10s"}),
        ({"k": "numberline", "from": 0, "to": 45, "step": 5, "labels": "all", "marks": [10, 20, 45]}, {"k": "numbertrack", "from": 0, "to": 45, "label": "Count in 5s"}),
        ({"k": "cube", "towers": [4, 4]}, {"k": "pictogram", "mode": "picture", "cats": ["apple", "banana", "grapes", "melon"], "vals": [0, 0, 0, 0], "key": 1, "unit": "vote", "icon": "square", "answers": [8, 4, 6, 3]}),
        ({"k": "barchart", "cats": ["apple", "banana", "grapes", "melon"], "vals": [8, 4, 6, 3], "showValues": True}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "apple", "value": 8}, {"label": "melon", "value": 3}], "diff": "?", "answer": 5, "unit": "children"}),
        ({"k": "pictogram", "mode": "picture", "cats": ["red", "blue", "green"], "vals": [0, 0, 0], "key": 5, "unit": "people", "answers": [10, 20, 5]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "red", "value": 10}, {"label": "blue", "value": 20}], "diff": "?", "answer": 10}),
    ],
    "exit": [
        ({"k": "pictogram", "mode": "picture", "cats": ["cats", "dogs", "fish"], "vals": [0, 0, 0], "key": 2, "unit": "pets", "icon": "circle", "answers": [4, 10, 7]}, {"k": "numbertrack", "from": 0, "to": 10, "label": "Count in 2s"}),
        ({"k": "equalgroups", "groups": 5, "each": "?", "total": 50, "answer": 10}, {"k": "numbertrack", "from": 0, "to": 50, "label": "Count in 10s"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 2 × 7 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'array', 'rows': 2, 'cols': 7, 'showTotal': True}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['3:30', '4:30', '5:30'], answer='4:30', correct_when='Points to or taps 4:30: 4:30', tool={'k': 'clock', 'time': '4:00', 'to': '4:30'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 63 − 20 with your number cards.', choices=[42, 43, 44], answer=43, correct_when='Shows 43 (the number cards): 43', tool={'k': 'hundred', 'shade': [63, 43]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 50 dh + 25 dh with your number cards.', choices=[74, 75, 76], answer=75, correct_when='Shows 75 (the number cards): 75', tool={'k': 'coins', 'coins': [50, 25]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 4 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'numbertrack', 'from': 0, 'to': 25, 'label': 'Count in 5s'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1', tool={'k': 'counters', 'n': 2, 'rows': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'numbertrack', 'from': 0, 'to': 80, 'label': 'Count in 10s'}),
    ],
    "ido": [
        dict(mode='build', prompt='Use the picture graph to complete the pictogram.', correct_when='Builds it: 6, 8, 3 and 5 circles', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['apple', 'orange', 'banana', 'pear'], 'vals': [0, 0, 0, 0], 'key': 1, 'unit': 'piece', 'icon': 'circle', 'answers': [6, 8, 3, 5]}),
        dict(mode='build', prompt='Use the picture graph to complete the pictogram.', correct_when='Builds it: apple 3, orange 4, banana 1 and a half, pear 2 and a half circles', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['apple', 'orange', 'banana', 'pear'], 'vals': [0, 0, 0, 0], 'key': 2, 'unit': 'pieces', 'icon': 'circle', 'answers': [6, 8, 3, 5]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Eman drew 4 triangles for 8 children, so show how many children 1 triangle stands for.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 1 triangle = 2 children', tool={'k': 'equalgroups', 'groups': 4, 'each': '?', 'total': 8, 'answer': 2}),
        dict(mode='build', prompt='Use the picture graph to complete the pictogram.', correct_when='Builds it: 4, 7, 4 and a half, 2 and a half circles', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['0 pets', '1 pet', '2 pets', '3 pets'], 'vals': [0, 0, 0, 0], 'key': 2, 'unit': 'children', 'icon': 'circle', 'answers': [8, 14, 9, 5]}),
        dict(mode='build', prompt='Use the tool to make a picture graph.', correct_when='Builds it: blue 6, yellow 7, green 5, red 2 circles', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['blue', 'yellow', 'green', 'red'], 'vals': [0, 0, 0, 0], 'key': 1, 'unit': 'vote', 'icon': 'circle', 'answers': [6, 7, 5, 2]}),
        dict(mode='hold_up', card='number', prompt='Blue 6, yellow 7, green 5 and red 2 votes: show each answer, one at a time.', steps=[{'prompt': 'How many children voted?', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'How many more chose yellow than red?', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Shows 20, then 5: 1. 6 + 7 + 5 + 2 = 20 children. 2. 7 − 2 = 5 more', tool={'k': 'pictogram', 'cats': ['blue', 'yellow', 'green', 'red'], 'vals': [6, 7, 5, 2], 'key': 1}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many circles show 30 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 circles (fingers or the 3 card): 3 circles', tool={'k': 'numbertrack', 'from': 0, 'to': 40, 'label': 'Count in 10s'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many circles show 15 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 circles (fingers or the 3 card): 3 circles', tool={'k': 'numbertrack', 'from': 0, 'to': 20, 'label': 'Count in 5s'}),
        dict(mode='build', prompt='Use the picture graph to show 12 cars.', correct_when='Builds it: 6 circles', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['cars'], 'vals': [0], 'key': 2, 'unit': 'cars', 'icon': 'circle', 'answers': [12]}),
        dict(mode='build', prompt='Use the picture graph to complete the pictogram.', correct_when='Builds it: 6, 2, 5, 5 and 8 circles', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], 'vals': [0, 0, 0, 0, 0], 'key': 10, 'unit': 'minutes', 'icon': 'circle', 'answers': [60, 20, 50, 50, 80]}),
        dict(mode='tap', card='word', prompt='The data is 10, 20 and 45, so point to the best key.', choices=['1 circle = 1', '1 circle = 5', '1 circle = 20'], answer='1 circle = 5', correct_when='Points to or taps 1 circle = 5: 1 circle = 5 (2, 4 and 9 circles)', tool={'k': 'numbertrack', 'from': 0, 'to': 45, 'label': 'Count in 5s'}),
        dict(mode='build', prompt='Use the tool to make a picture graph.', correct_when='Builds it: apple 8, banana 4, grapes 6, melon 3 squares', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['apple', 'banana', 'grapes', 'melon'], 'vals': [0, 0, 0, 0], 'key': 1, 'unit': 'vote', 'icon': 'square', 'answers': [8, 4, 6, 3]}),
        dict(mode='hold_up', card='number', prompt='Apple 8, banana 4, grapes 6 and melon 3 votes: show each answer, one at a time.', steps=[{'prompt': 'How many children voted?', 'choices': [20, 21, 22], 'answer': 21, 'card': 'number'}, {'prompt': 'How many more chose apple than melon?', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Shows 21, then 5: 1. 8 + 4 + 6 + 3 = 21 children. 2. 8 − 3 = 5 more', tool={'k': 'pictogram', 'cats': ['apple', 'banana', 'grapes', 'melon'], 'vals': [8, 4, 6, 3], 'key': 1}),
        dict(mode='build', prompt='Use the picture graph to complete the pictogram.', correct_when='Builds it: red 10: 2 circles. blue 20: 4 circles. green 5: 1 circle.', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['red', 'blue', 'green'], 'vals': [0, 0, 0], 'key': 5, 'unit': 'people', 'answers': [10, 20, 5]}),
    ],
    "exit": [
        dict(mode='build', prompt='Use the picture graph to complete the pictogram.', correct_when='Builds it: cats 2, dogs 5, fish 3 and a half circles', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['cats', 'dogs', 'fish'], 'vals': [0, 0, 0], 'key': 2, 'unit': 'pets', 'icon': 'circle', 'answers': [4, 10, 7]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'numbertrack', 'from': 0, 'to': 50, 'label': 'Count in 10s'}),
    ],
})
