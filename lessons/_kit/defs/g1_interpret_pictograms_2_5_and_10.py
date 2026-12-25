"""Grade 1 · Interpret picture graphs (2, 5 and 10).
Sources: WRM Y2 Summer Block 3 (Statistics) Step 7 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Read a picture graph whose key is 2, 5 or 10: a row's value is found by skip
counting the symbols by the key, a half symbol is half the key; then compare (difference), total and find the most.
No multiplication sign. Test formats added: circle all that apply, explain why, how many in all. Pictures are our own
picture graphs with a key. Year build yb52 (24 Nov)."""
from lessons import yes_no
from defs._yb52 import (N, attach, finish_warm, guide, gd, finish, big, fr, wq, Wm, calc, choices, balance, pictogram, symrow, CT, CMP)

GOALS = pictogram(["Bilal", "Saad", "Tariq"], [2, 4, 5], key="2 goals", head=("Name", "Goals"), slots=5)
GOALS_S = pictogram(["Bilal", "Saad", "Tariq"], [2, 4, 5], key="2 goals", head=("Name", "Goals"), slots=5, slot=False)
SAND = pictogram(["tuna", "cheese", "egg"], [5, 4, 2], sym="triangle", key="5 children", head=("Filling", "Number of children"), slots=5)
SPORT = pictogram(["football", "tennis", "golf", "rugby"], [3, 2, 1.5, 2.5], key="10 children", head=("Sport", "Number of children"), slots=4)
SPORT_S = pictogram(["football", "tennis", "golf", "rugby"], [3, 2, 1.5, 2.5], key="10 children", head=("Sport", "Children"), slots=3, slot=False)
CATS = pictogram(["cheetah", "lion", "tiger"], [3, 2, 4], sym="star", key="2 big cats", head=("Big cat", "Number of big cats"), slots=4)
SC = lambda step, to: {"k": "numberline", "from": 0, "to": to, "step": step, "labels": "all", "label": f"Count in {step}s"}
PT = lambda parts: {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": parts, "answer": sum(parts)}

WARM4 = [
    calc("9 + 8 =", "17", "Addition", "fluency"),
    Wm(wq("Circle the heavier one.", balance("melon", "apple", "left", s=70, W=300)) + choices(["melon", "apple"]), "melon",
       "Which is heavier?", "Mass", "last week"),
    Wm(big("Half of 10 = {B}"), "5", "Half of 10 = ___", "Halves", "last month"),
    Wm(wq("Write the number.") + big("5 tens and 7 ones = {B}"), "57", "5 tens and 7 ones = ___", "Place value", "last term"),
]

L = dict(
    id="G1_Interpret_pictograms_2_5_and_10", warm_h=30, check_h=46,
    tools=["numbertrack", "counters", "barmodel", "grid"],
    grade="Grade 1",
    title="Interpret pictograms (2, 5 and 10)",
    ican="I can read a pictogram where 1 symbol is 2, 5 or 10.",
    ccss="1.MD.C.4, 2.MD.D.10",
    wrm="WRM Year 2 · Summer Block 3 · Step 7",
    prereq=[
        dict(q=wq("Count in 2s.") + fr("6, 8, {S}"), a="10", slide="Count in 2s: 6, 8, ___"),
        dict(q=wq("Count in 5s.") + fr("10, 15, {S}"), a="20", slide="Count in 5s: 10, 15, ___"),
        dict(q=big("7 − 4 = {B}"), a="3", slide="7 − 4 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("key", "tells what 1 symbol is worth"), ("represents", "stands for"), ("difference", "how many more or fewer")],
        svg=GOALS,
        rule="Read the key first. Skip count along the row by the key. Half a symbol is half of the key.",
        stem="1 circle = ___, so ___ circles represent ___.",
    ),
    ido=[
        dict(prompt="Find how many goals Saad scored.", svg=GOALS, work=big("{B} goals"), a="8 goals (2, 4, 6, 8)",
             notes="SAY: “The key shows 1 circle = 2 goals.” Touch each circle and count in 2s: 2, 4, 6, 8."),
        dict(prompt="Find how many more goals Tariq scored than Bilal.", svg=GOALS, work=big("{B} more"), a="10 − 4 = 6 more",
             notes="Tariq 10, Bilal 4. The gap is 3 extra circles: 2, 4, 6. Or 10 − 4 = 6."),
    ],
    wedo=[
        dict(prompt="Find how many children chose tuna.", svg=SAND, work=big("{B} children"), a="25 children",
             notes="Count in 5s: 5, 10, 15, 20, 25."),
        dict(prompt="Which filling is the most popular? Circle.", svg=SAND, work=choices(["tuna", "cheese", "egg"]), a="tuna",
             notes="The longest row is the most. Same key for every row."),
        dict(prompt="Find how many more chose tuna than egg.", svg=SAND, work=big("{B} more"), a="25 − 10 = 15 more",
             notes="3 extra triangles: 5, 10, 15."),
        dict(prompt="Find how many goals they scored altogether.", svg=GOALS_S, work=True, a="4 + 8 + 10 = 22 goals",
             notes="Find each row first (4, 8, 10), then add."),
    ],
    youdo=[
        dict(stars=1, prompt="Find how many children chose football.", svg=SPORT, work=big("{B}"), a="30"),
        dict(stars=1, prompt="Find how many children chose tennis.", svg=SPORT, work=big("{B}"), a="20"),
        dict(stars=1, prompt="Find how many children chose golf.", svg=SPORT, work=big("{B}"), a="15 (10 and half of 10)"),
        dict(stars=2, prompt="Find how many fewer chose tennis than football.", svg=SPORT, work=big("{B} fewer"), a="30 − 20 = 10 fewer"),
        dict(stars=2, prompt="Find how many more chose rugby than golf.", svg=SPORT, work=big("{B} more"), a="25 − 15 = 10 more"),
        dict(stars=2, prompt="Circle all the sports chosen by more than 20 children.", svg=SPORT, work=choices(["football", "tennis", "golf", "rugby"]),
             a="football and rugby"),
        dict(stars=3, prompt="Find how many children voted in total. Write the number sentence.", svg=SPORT_S, work=True, a="30 + 20 + 15 + 25 = 90 children"),
        dict(stars=3, prompt="Esraa says: “There are 4 tiger symbols, so there are 4 tigers.” Is Esraa right? Explain why.", svg=CATS,
             work=yes_no() + fr("4 symbols = {S} tigers"), a="No. 1 symbol = 2 big cats: 2, 4, 6, 8 tigers."),
    ],
    exit=[
        dict(prompt="Find how many children chose cheese.", svg=SAND, work=big("{B} children"), a="20 children"),
        dict(prompt="Find how many more chose tuna than cheese.", svg=SAND, work=big("{B} more"), a="25 − 20 = 5 more"),
    ],
)
L["student_intro"] = "In this lesson we will read pictograms where 1 symbol is 2, 5 or 10. We skip count by the key."
finish_warm(L, WARM4, "Make 10 first; act out box 2; fold 10 cubes into 2 equal towers; build 5 rods and 7 cubes.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 3 · Step 7 · Interpret pictograms (2, 5 and 10)"
L["guide_url"] = "https://drive.google.com/file/d/1jdwlOhCK5mnVd40yIeQ3She8pkmJfruU/view"
L["guide"] = guide(
    one="We read a pictogram whose key is 2, 5 or 10 by skip counting the symbols by the key (half a symbol is half the key), then compare, total and find the most: “1 symbol = ___, so ___ symbols represent ___.”",
    dnm="read the key before counting; never count symbols as 1s. How many more is the difference (extra symbols skip counted, or subtract). Put together: add the row values.",
    model="The pictogram and its key, with a number track in the key's steps; for how many more, ring the extra symbols in the gap.",
    avoid="The × sign; scaled bar charts (later).",
    strands=["addition (fluency)", "mass (last week)", "halves (last month)", "place value (last term)"],
    checks=["Count in 2s: 6, 8, 10.", "Count in 5s: 10, 15, 20.", "7 − 4 = 3."],
    gate="if students cannot read a row with the key, secure drawing with a key and skip counting first (instructional assistant pre-teach: one row, key 2, cubes alongside).",
    vocab=[("key", "tells what 1 symbol is worth"), ("represents", "stands for"), ("difference", "how many more or fewer")],
    words=["“What does the key show? What is 1 symbol worth?”", "“How many symbols? So how many altogether?”",
           "“Half a symbol: what is half of the key?”", "“Does the question want a total or a difference?”"],
    routine="Read the key, skip count the row, say the value; to compare, find the extra symbols.",
    route=["Read the key: 1 symbol is worth ___.", "Read one row by skip counting.", "Read a half symbol as half the key.",
           "Compare: how many more or fewer (the difference).", "Put together: add the row values."],
    ido_watch=["<b>Says Saad scored 4:</b> “Read the key. Each circle is 2 goals.”",
               "<b>Adds for how many more:</b> “More is the gap: the extra circles.”"],
    talk="Partner A reads the key. Partner B skip counts a row aloud. Swap for the next row.",
    wedo_watch=["<b>Counts triangles in 1s (5):</b> “1 triangle is 5 children: count in 5s.”",
                "<b>Adds only 2 rows for altogether:</b> “Altogether: every row.”"],
    stuck="Put cubes in groups of the key on each symbol and count the cubes, then skip count without them.",
    indep="Check every student's first ★ problem within 2 minutes. Number tracks in 2s, 5s and 10s on the tables. Read each key aloud.",
    skip="Protect: read the key and skip count whole symbols. Leave half symbols and totals until whole symbols are secure.",
    exits=["Cheese 20: skip counts in 5s.", "5 more: the difference."],
    show="Show the big cats pictogram. “4 tiger symbols: how many tigers? How do you know?” (8: the key is 2.)",
    stems="“The key shows 1 symbol = ___.” “So ___ symbols represent ___.” “Half a symbol represents ___.” “The difference is ___.”",
    support="Number tracks in 2s, 5s and 10s, cubes, paper circles to fold in half.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: key, represents, difference.",
                      point="Each symbol represents a group (2, 5 or 10), so we skip count to read a row; half a symbol is half a group.",
                      ell="Point to the key and say “1 circle represents 2 goals”. Students repeat, then skip count Saad's row together.",
                      student="“1 circle = 2 goals, so 4 circles represent 8 goals.” Rehearse: choral, partner, on your own.",
                      tier2="Put 2 cubes on each circle and count the cubes, then skip count.",
                      watch="Students who count symbols as 1s. Response: “What does the key say?”")

attach(L, {
    "prereq": [
        N("In this problem we count in 2s.", "6, 8, 10.", ["Say 6, 8.", "Next: 10."], "Frame: “After 8 comes 10.”", "Number track in 2s.",
          "Writing 9. Response: “Count in 2s.”", tools=[SC(2, 12)]),
        N("In this problem we count in 5s.", "10, 15, 20.", ["Say 10, 15.", "Next: 20."], "Frame: “After 15 comes 20.”", "Number track in 5s.",
          "Writing 16. Response: “Count in 5s.”", tools=[SC(5, 25)]),
        N("In this problem we subtract 4 from 7.", "Count on from 4 to 7: 3.", ["Start at 4.", "Count on: 5, 6, 7.", "3."], "Frame: “7 take away 4 is 3.”",
          "Cube towers.", "Writing 11. Response: “It is minus.”", tools=[CMP(7, 4, "7", "4")],
          stuck="Gate: if reading a row with the key is not secure, use the instructional assistant pre-teach with cubes."),
    ],
    "ido": [
        N("In this problem we read Saad's row.", "1 circle = 2 goals, so 4 circles represent 8 goals.", ["Read the key: 2.", "Touch each circle.", "Count in 2s: 2, 4, 6, 8."],
          "Frame: “1 circle = 2 goals, so 4 circles represent 8 goals.”", "2 cubes on each circle.", "Writing 4. Response: “What is 1 circle worth?”",
          say="“What does the key show?”", tools=[SC(2, 10)]),
        N("In this problem we compare Tariq and Bilal.", "Tariq 10, Bilal 4: the extra 3 circles are 6 goals.", ["Tariq: 10.", "Bilal: 4.", "10 − 4 = 6."],
          "Frame: “Tariq scored 6 more goals than Bilal.”", "Ring the extra circles; count in 2s.", "Writing 3 (circles, not goals). Response: “Use the key.”",
          tools=[CMP(10, 4, "Tariq", "Bilal")]),
    ],
    "wedo": [
        N("In this problem we read the tuna row.", "1 triangle = 5: 5, 10, 15, 20, 25.", ["Read the key: 5.", "Count in 5s along the row."], "Partner A counts; partner B checks.",
          "Number track in 5s.", "Writing 5. Response: “Count in 5s.”", tools=[SC(5, 25)]),
        N("In this problem we find the most popular.", "Same key, so the longest row is the most: tuna.", ["Find the longest row.", "Circle tuna."],
          "Frame: “Tuna is most popular.”", "Ruler along the rows.", "Circling egg. Response: “Most is the longest.”", tools=[SC(5, 25)]),
        N("In this problem we compare tuna and egg.", "25 − 10 = 15: the 3 extra triangles are 15.", ["Tuna 25.", "Egg 10.", "25 − 10 = 15."],
          "Frame: “15 more chose tuna.”", "Ring the extra triangles; count in 5s.", "Writing 3. Response: “Use the key.”", tools=[CMP(25, 10, "tuna", "egg")]),
        N("In this problem we add every row.", "Find each row (4, 8, 10), then add: 22.", ["Bilal 4, Saad 8, Tariq 10.", "4 + 8 = 12.", "12 + 10 = 22."],
          "Frame: “They scored 22 goals altogether.”", "Number track.", "Adding circles (11). Response: “Add goals, not circles.”", tools=[PT([4, 8, 10])]),
    ],
    "youdo": [
        N("In this problem we read football.", "3 circles: 10, 20, 30.", ["Read the key: 10.", "Count in 10s."], "Frame: “30 children chose football.”",
          "Number track in 10s.", "Writing 3. Response: “Use the key.”", tell="“Read the key first.”", tools=[SC(10, 40)]),
        N("In this problem we read tennis.", "2 circles: 20.", ["Count in 10s: 10, 20."], "Frame: “20 children chose tennis.”",
          "Number track.", "Writing 2. Response: “1 circle is 10.”", tell="“Count in 10s.”", tools=[SC(10, 40)]),
        N("In this problem we read a half symbol.", "1 circle and a half: 10 and 5 is 15.", ["1 circle: 10.", "Half a circle: 5.", "10 + 5 = 15."],
          "Frame: “Half a circle represents 5.”", "Fold a paper circle.", "Writing 20. Response: “Half of 10 is 5.”", tell="“Half a circle is half the key.”", tools=[SC(5, 20)]),
        N("In this problem we find how many fewer.", "★★ Football 30, tennis 20: 10 fewer.", ["Football 30.", "Tennis 20.", "30 − 20 = 10."],
          "Frame: “10 fewer chose tennis.”", "Ring the extra circle.", "Writing 1. Response: “1 circle is 10.”", tell="“Fewer: find the difference.”",
          tools=[CMP(30, 20, "football", "tennis")]),
        N("In this problem we compare rugby and golf.", "★★ Rugby 25, golf 15: 10 more.", ["Rugby 25.", "Golf 15.", "25 − 15 = 10."],
          "Frame: “10 more chose rugby.”", "Number track in 5s.", "Writing 40 (added). Response: “More is the gap.”", tell="“Read both half circles.”",
          tools=[CMP(25, 15, "rugby", "golf")]),
        N("In this problem we circle all sports more than 20.", "★★ Football 30 and rugby 25 are more than 20; tennis is 20, not more.",
          ["Read each row.", "Check: more than 20?", "Circle football and rugby."], "Frame: “Football and rugby are more than 20.”",
          "Write each value next to its row.", "Circling tennis. Response: “20 is not more than 20.”", tell="“Circle ALL the sports.”", tools=[SC(10, 40)]),
        N("In this problem we find the total.", "★★★ 30 + 20 + 15 + 25 = 90.", ["Write each row: 30, 20, 15, 25.", "30 + 20 = 50.", "15 + 25 = 40.", "50 + 40 = 90."],
          "Frame: “90 children voted.”", "Pair numbers that make 10s.", "Adding circles (9). Response: “Add children, not circles.”",
          tell="“Find each row first. Then add.”", reveals="Totals with a key. Skip if overloaded.", tools=[PT([30, 20, 15, 25])]),
        N("In this problem we check Esraa's idea.", "★★★ 1 symbol = 2 big cats, so 4 symbols represent 8 tigers.", ["Read the key: 2.", "Count in 2s: 2, 4, 6, 8.", "Circle No."],
          "Frame: “No. 4 symbols represent 8 tigers.”", "2 cubes on each star.", "Agreeing with Esraa. Response: “What does the key say?”",
          tell="“Always read the key.”", reveals="Uses the key, not the count of symbols. Skip if overloaded.", tools=[SC(2, 10)]),
    ],
    "exit": [
        N("In this problem we read cheese.", "4 triangles: 5, 10, 15, 20.", ["Count in 5s."], "Read the key aloud.", "Read aloud; no prompting.",
          "Writing 4. Note it.", reveals="Reads a row with key 5.", tools=[SC(5, 25)]),
        N("In this problem we compare tuna and cheese.", "25 − 20 = 5.", ["Tuna 25, cheese 20.", "25 − 20 = 5."], "Read the question aloud.", "Read aloud.",
          "Writing 1. Note it.", reveals="Finds the difference with a key.", tools=[CMP(25, 20, "tuna", "cheese")]),
    ],
})
# ---- 26 Nov: visual / concrete support card on every problem, warm-up teacher wording (def-only)
def SUP(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sp in zip(L[sec], lst):
            kw = dict(getattr(p["guide"], "kw", {}) or {})
            kw["support"] = sp
            p["guide"] = gd(**kw)


PG = lambda cats, vals, key, unit, icon="circle": {"k": "pictogram", "mode": "picture", "cats": cats, "vals": vals, "key": key, "unit": unit, "icon": icon}
P_GOAL = PG(["Bilal", "Saad", "Tariq"], [4, 8, 10], 2, "goals")
P_SAND = PG(["tuna", "cheese", "egg"], [25, 20, 10], 5, "children", "triangle")
P_SPORT = PG(["football", "tennis", "golf", "rugby"], [30, 20, 15, 25], 10, "children")
P_CATS = PG(["cheetah", "lion", "tiger"], [6, 4, 8], 2, "big cats", "star")
JL = lambda step, n: {"k": "numberline", "from": 0, "to": max(n, step), "step": step, "labels": "all",
                      "jumps": [[i, i + step, f"+{step}"] for i in range(0, n - n % step, step)] + ([[n - n % step, n, f"+{n % step}"]] if n % step else [])}


def ROW(syms, key, n, what, unit, pg, half=False):
    c = [f"Put {key} cubes on each {what} symbol.", f"Count the cubes in {key}s: {n}."]
    if half: c.append(f"Half a symbol gets {key // 2} cubes.")
    return SUP(c, [f"Draw a number line in {key}s.", f"Make 1 jump of {key} for each symbol.", f"Land on {n}."],
               f"“1 symbol represents {key}, so {syms} symbols represent {n} {unit}.”", [pg, JL(key, n)])


def DIFF(a, b, la, lb, key, pg):
    return SUP([f"Put {key} cubes on each symbol in the {la} and {lb} rows.", "Make 2 towers and stand them side by side.", f"Count the extra cubes: {a - b}."],
               [f"Ring the extra symbols in the {la} row.", f"Skip count them in {key}s: {a - b}.", f"Or {a} − {b} = {a - b}."],
               f"“The matching symbols are the same. The extra symbols are the difference: {a - b}.”", [CMP(a, b, la, lb), pg])


def TOT(parts, pg, unit):
    return SUP(["Find each row with cubes or a skip count.", "Write each number on a card: " + ", ".join(map(str, parts)) + ".", f"Add the cards: {sum(parts)}."],
               ["Draw a part-whole model.", "Write each row's value in a part.", f"The whole is {sum(parts)}."],
               f"“Add the values, not the symbols: {sum(parts)} {unit}.”", [PT(parts), pg])


add_support(L, {
    "prereq": [
        SUP(["Make towers of 2 cubes.", "Count the cubes in 2s: 2, 4, 6, 8, 10."], ["Draw a number line in 2s.", "Jump 6, 8, then 10."],
            "“Counting in 2s, each jump is 2 more. 8 and 2 more is 10.”", [JL(2, 10)]),
        SUP(["Hold up 5 fingers for each 5.", "Count: 5, 10, 15, 20."], ["Draw a number line in 5s.", "Jump 10, 15, then 20."],
            "“Counting in 5s, each jump is 5 more. 15 and 5 more is 20.”", [JL(5, 20)]),
        SUP(["Show 7 counters.", "Take away 4.", "Count what is left: 3."], ["Draw a number line from 4 to 7.", "Jump 5, 6, 7: 3 jumps."],
            "“Take 4 away from 7. 3 are left.”", [{"k": "numberline", "from": 0, "to": 10, "marks": [4, 7], "jumps": [[4, 5, "1"], [5, 6, "1"], [6, 7, "1"]]}, {"k": "counters", "n": 7}]),
    ],
    "ido": [ROW(4, 2, 8, "Saad", "goals", P_GOAL), DIFF(10, 4, "Tariq", "Bilal", 2, P_GOAL)],
    "wedo": [
        ROW(5, 5, 25, "tuna", "children", P_SAND),
        SUP(["Make a cube tower for each row, 1 cube a symbol.", "The tallest tower is tuna."], ["Point to the end of each row.", "Same key, so the longest row is the most."],
            "“Every row has the same key, so the longest row is the most.”", [P_SAND]),
        DIFF(25, 10, "tuna", "egg", 5, P_SAND),
        TOT([4, 8, 10], P_GOAL, "goals"),
    ],
    "youdo": [
        ROW(3, 10, 30, "football", "children", P_SPORT),
        ROW(2, 10, 20, "tennis", "children", P_SPORT),
        ROW("1 and a half", 10, 15, "golf", "children", P_SPORT, half=True),
        DIFF(30, 20, "football", "tennis", 10, P_SPORT),
        DIFF(25, 15, "rugby", "golf", 10, P_SPORT),
        SUP(["Write each sport's value on a card: 30, 20, 15, 25.", "Put the cards on a number line by 20.", "Cards past 20: football and rugby."],
            ["Draw a number line 0 to 30. Mark 20.", "Mark each sport.", "Past 20 is more than 20."], "“20 is not more than 20. More than 20 is past 20.”",
            [P_SPORT, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "marks": [15, 20, 25, 30]}]),
        TOT([30, 20, 15, 25], P_SPORT, "children"),
        ROW(4, 2, 8, "tiger", "tigers", P_CATS),
    ],
    "exit": [ROW(4, 5, 20, "cheese", "children", P_SAND), DIFF(25, 20, "tuna", "cheese", 5, P_SAND)],
})
L["warm4_guides"] = [
    gd(intro="In this box we add 9 and 8.", steps=["Take 1 from 8 to make 10 with 9.", "10 + 7 = 17."],
       point="9 needs 1 more to make 10, so we move 1 from the 8: 9 + 8 is the same as 10 + 7.", ell="Frame: “9 and 8 make 17.”",
       tier2="Use 2 ten frames: 9 red and 8 yellow counters.", watch="Writing 16. Response: “Count on from 9: 8 more.”",
       tools=[{"k": "tenframe", "count": 9, "count2": 8}],
       support=SUP(["Put 9 counters on one ten frame and 8 on another.", "Move 1 counter to fill the first frame.", "10 and 7: 17."],
                   ["Draw a number line from 9.", "Jump 1 to 10, then 7 to 17."], "“Make 10 first. 10 and 7 is 17.”",
                   [{"k": "numberline", "from": 5, "to": 20, "marks": [9, 17], "jumps": [[9, 10, "+1"], [10, 17, "+7"]]}])),
    gd(intro="In this box we find the heavier one.", steps=["Look at the scale.", "The lower side is heavier.", "Circle melon."],
       point="The heavier side pushes the scale down, so the lower side is heavier.", ell="Frame: “The melon is heavier than the apple.”",
       tier2="Hold a heavy and a light object, one in each hand.", watch="Circling the higher side. Response: “Which side goes down?”",
       tools=[{"k": "scale", "mode": "balance", "left": ["ball"], "right": ["apple"], "label": "Balance: the heavier side goes down"}],
       support=SUP(["Put a big and a small fruit on a balance.", "The big one goes down: it is heavier."], ["Point to the low side.", "Low side = heavier."],
                   "“The heavier one makes its side go down.”", [{"k": "scale", "mode": "balance", "left": ["ball"], "right": ["apple"]}])),
    gd(intro="In this box we find half of 10.", steps=["Share 10 into 2 equal groups.", "Each group has 5."],
       point="Half means 2 equal parts, so half of 10 is 5 because 5 and 5 make 10.", ell="Frame: “Half of 10 is 5.”",
       tier2="Share 10 cubes onto 2 plates.", watch="Writing 2. Response: “How many in each group?”",
       tools=[{"k": "equalgroups", "groups": 2, "each": 5, "total": 10}],
       support=SUP(["Share 10 cubes onto 2 plates, 1 at a time.", "Count one plate: 5."], ["Draw 10 dots.", "Draw a line to split them into 2 equal groups.", "Count one group: 5."],
                   "“Half is one of 2 equal parts. 5 and 5 make 10.”", [{"k": "tenframe", "count": 10}])),
    gd(intro="In this box we write a number from tens and ones.", steps=["5 tens is 50.", "7 ones is 7.", "Write 57."],
       point="The tens digit tells how many tens and the ones digit how many ones, so 5 tens and 7 ones is 57.",
       ell="Frame: “5 tens and 7 ones is 57.”", tier2="Build 5 rods and 7 cubes.", watch="Writing 75. Response: “Tens digit first.”",
       tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 57}],
       support=SUP(["Build 5 ten rods and 7 cubes.", "Count the rods in 10s: 10, 20, 30, 40, 50.", "Count on the cubes: 51 to 57."],
                   ["Draw 5 lines (tens) and 7 dots (ones).", "Count: 50, then on to 57."], "“5 tens is 50. 7 more ones make 57.”",
                   [{"k": "bundles", "tens": 5, "ones": 7}])),
]

finish(L)

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Scaled picture graphs (1 symbol = 2, 5 or 10) are Grade 3 (3.MD.B.3)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 8 with your number cards.', choices=[16, 17, 18], answer=17, correct_when='Shows 17 (the number cards): 17', tool={'k': 'tenframe', 'count': 9, 'count2': 8}),
        dict(mode='tap', card='word', prompt='Point to the heavier one.', choices=['melon', 'apple'], answer='melon', correct_when='Points to or taps melon: melon', tool={'k': 'scale', 'mode': 'balance', 'left': ['ball'], 'right': ['apple'], 'label': 'Balance: the heavier side goes down'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'total': 10}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[56, 57, 58], answer=57, correct_when='Shows 57 (the number cards): 57', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 57}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the next number on your fingers or a card.', choices=[8, 10, 12], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'numberline', 'from': 0, 'to': 12, 'step': 2, 'labels': 'all', 'label': 'Count in 2s'}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[15, 20, 25], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'numberline', 'from': 0, 'to': 25, 'step': 5, 'labels': 'all', 'label': 'Count in 5s'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 7 − 4 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '7', 'value': 7}, {'label': '4', 'value': 4}], 'diff': '?', 'answer': 3}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many goals on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8 goals (2, 4, 6, 8)', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 2, 'labels': 'all', 'label': 'Count in 2s'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 after the steps: 10 − 4 = 6 more', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Tariq', 'value': 10}, {'label': 'Bilal', 'value': 4}], 'diff': '?', 'answer': 6}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show how many children chose tuna with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): 25 children', tool={'k': 'numberline', 'from': 0, 'to': 25, 'step': 5, 'labels': 'all', 'label': 'Count in 5s'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['tuna', 'cheese', 'egg'], answer='tuna', correct_when='Points to or taps tuna: tuna', tool={'k': 'numberline', 'from': 0, 'to': 25, 'step': 5, 'labels': 'all', 'label': 'Count in 5s'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 after the steps: 25 − 10 = 15 more', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'tuna', 'value': 25}, {'label': 'egg', 'value': 10}], 'diff': '?', 'answer': 15}),
        dict(mode='hold_up', card='number', prompt='Show how many goals they scored with your number cards.', choices=[21, 22, 23], answer=22, correct_when='Shows 22 after the steps: 4 + 8 + 10 = 22 goals', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [4, 8, 10], 'answer': 22}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show how many children chose football with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'numberline', 'from': 0, 'to': 40, 'step': 10, 'labels': 'all', 'label': 'Count in 10s'}),
        dict(mode='hold_up', card='number', prompt='Show how many children chose tennis with your number cards.', choices=[19, 20, 21], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'numberline', 'from': 0, 'to': 40, 'step': 10, 'labels': 'all', 'label': 'Count in 10s'}),
        dict(mode='hold_up', card='number', prompt='Show how many children chose golf with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15 (10 and half of 10)', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 5, 'labels': 'all', 'label': 'Count in 5s'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 after the steps: 30 − 20 = 10 fewer', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'football', 'value': 30}, {'label': 'tennis', 'value': 20}], 'diff': '?', 'answer': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 after the steps: 25 − 15 = 10 more', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'rugby', 'value': 25}, {'label': 'golf', 'value': 15}], 'diff': '?', 'answer': 10}),
        dict(mode='tap', card='word', prompt='Point to all the sports chosen by more than 20 children.', choices=['football', 'tennis', 'golf', 'rugby'], answers=['football', 'rugby'], correct_when='Points to football and rugby', tool={'k': 'numberline', 'from': 0, 'to': 40, 'step': 10, 'labels': 'all', 'label': 'Count in 10s'}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[89, 90, 91], answer=90, correct_when='Shows 90 after the steps: 30 + 20 + 15 + 25 = 90 children', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [30, 20, 15, 25], 'answer': 90}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Esraa right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 1 symbol = 2 big cats: 2, 4, 6, 8 tigers.', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 2, 'labels': 'all', 'label': 'Count in 2s'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show how many children chose cheese with your number cards.', choices=[19, 20, 21], answer=20, correct_when='Shows 20 (the number cards): 20 children', tool={'k': 'numberline', 'from': 0, 'to': 25, 'step': 5, 'labels': 'all', 'label': 'Count in 5s'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 after the steps: 25 − 20 = 5 more', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'tuna', 'value': 25}, {'label': 'cheese', 'value': 20}], 'diff': '?', 'answer': 5}),
    ],
})
