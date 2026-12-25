"""Grade 2 · Interpret picture graphs.
Sources: WRM Y3 Summer Block 5 (Statistics) Step 1 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Read picture graphs with keys of 1, 2, 5 and 10 (half symbols): find a value,
the most and least, the difference, the total, and check a claim. Two picture graphs with different keys can look the same
and show different amounts. Test formats added (2.MD.D.10): true or false, circle all that apply, explain why, multi-step
total and difference. Pictures are our own picture graphs with a key. Year build yb52 (24 Nov)."""
from lessons import yes_no
from defs._yb52 import (N, attach, finish_warm, guide, gd, finish, big, fr, wq, Wm, calc, choices, TF, pictogram, labeled, CT, CMP)

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
ICE = pictogram(DAYS, [3, 2, 4, 1.5, 2.5], sym="star", key="10 ice creams", head=("Day", "Ice creams sold"), slots=4)
ICE_S = pictogram(DAYS, [3, 2, 4, 1.5, 2.5], sym="star", key="10 ice creams", head=("Day", "Ice creams"), slots=4, slot=False)
CARS = pictogram(["red", "blue", "white", "yellow"], [5, 3.5, 6, 1.5], sym="square", key="2 cars", head=("Color", "Number of cars"), slots=6)
CARS_S = pictogram(["red", "blue", "white", "yellow"], [5, 3.5, 6, 1.5], sym="square", key="2 cars", head=("Color", "Cars"), slots=6, slot=False)
PETS = pictogram(["0 pets", "1 pet", "2 pets", "3 pets"], [4, 6, 5, 2], key="1 child", head=("Pets", "Number of children"), slots=6)
CL3 = pictogram(["Wednesday"], [4], key="5 stickers", head=("Class 3", "Stickers"), slots=4, slot=False, sym="circle")
CL4 = pictogram(["Wednesday"], [4], key="10 stickers", head=("Class 4", "Stickers"), slots=4, slot=False, sym="circle")
PT = lambda parts: {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": parts, "answer": sum(parts)}
SC = lambda step, to: {"k": "numbertrack", "from": 0, "to": to, "label": f"Count in {step}s"}

WARM4 = [
    calc("5 × 6 =", "30", "Multiply by 5", "fluency"),
    Wm(wq("Write the time 1 hour later.") + fr("3:15 → {S}"), "4:15", "What time is 1 hour after 3:15?", "Time", "last week"),
    calc("45 + 30 =", "75", "Add tens", "last month"),
    Wm(wq("Write how much money.") + fr("25 dh + 25 dh") + fr("+ 10 dh = {S} dh"), "60", "25 dh + 25 dh + 10 dh = ___ dh", "Money", "last term"),
]

L = dict(
    id="G2_Interpret_pictograms", warm_h=30, check_h=46,
    tools=["numbertrack", "barmodel", "counters", "grid"],
    grade="Grade 2",
    title="Interpret pictograms",
    ican="I can read a pictogram with a key. I can compare and find totals.",
    ccss="2.MD.D.10",
    wrm="WRM Year 3 · Summer Block 5 · Step 1",
    prereq=[
        dict(q=big("10 × 4 = {B}"), a="40", slide="10 × 4 = ___", calc=True),
        dict(q=big("Half of 10") + big("= {B}"), a="5", slide="Half of 10 = ___"),
        dict(q=big("40 − 15 = {B}"), a="25", slide="40 − 15 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("pictogram", "a chart that uses symbols to show data"), ("key", "tells what 1 symbol is worth"),
               ("difference", "how many more or fewer")],
        svg=ICE,
        rule="Read the key first. Skip count each row by the key. Half a symbol is half of the key.",
        stem="The key shows 1 star = ___. ___ stars represent ___. ___ more were sold on ___ than on ___.",
    ),
    ido=[
        dict(prompt="Find how many ice creams were sold on Wednesday.", svg=ICE, work=big("{B}"), a="40 ice creams",
             notes="SAY: “1 star = 10 ice creams.” Skip count: 10, 20, 30, 40."),
        dict(prompt="Find how many ice creams were sold on Thursday.", svg=ICE, work=big("{B}"), a="15 ice creams",
             notes="1 star is 10. Half a star is half of 10: 5. 10 + 5 = 15."),
    ],
    wedo=[
        dict(prompt="On which day were the most ice creams sold? Circle.", svg=ICE, work=choices(DAYS), a="Wednesday",
             notes="Same key in every row, so the longest row is the most."),
        dict(prompt="Find how many more were sold on Wednesday than on Tuesday.", svg=ICE, work=big("{B} more"), a="40 − 20 = 20 more",
             notes="2 extra stars: 10, 20. Or 40 − 20 = 20."),
        dict(prompt="True or false? More ice creams were sold on Monday and Tuesday together than on Wednesday.", svg=ICE, work=TF,
             a="True. 30 + 20 = 50. 50 is more than 40.", notes="Find each day, add Monday and Tuesday, then compare."),
        dict(prompt="Find how many ice creams were sold in total.", svg=ICE_S, work=True, a="30 + 20 + 40 + 15 + 25 = 130 ice creams",
             notes="Write each day's value first: 30, 20, 40, 15, 25. Add tens first: 30 + 20 + 40 = 90; 15 + 25 = 40; 90 + 40 = 130."),
    ],
    youdo=[
        dict(stars=1, prompt="Find how many cars are red.", svg=CARS, work=big("{B} cars"), a="10 cars"),
        dict(stars=1, prompt="Find how many cars are blue.", svg=CARS, work=big("{B} cars"), a="7 cars (6 and 1)"),
        dict(stars=1, prompt="Which color has the fewest cars? Circle.", svg=CARS, work=choices(["red", "blue", "white", "yellow"]), a="yellow"),
        dict(stars=2, prompt="Find how many more white cars than red cars.", svg=CARS, work=big("{B} more"), a="12 − 10 = 2 more"),
        dict(stars=2, prompt="Circle all the colors with more than 8 cars.", svg=CARS, work=choices(["red", "blue", "white", "yellow"]), a="red and white"),
        dict(stars=2, prompt="Majid says: “Blue and yellow together are the same as white.” Is Majid right? Explain why.", svg=CARS,
             work=yes_no() + fr("7 + 3 = {S}"), a="No. 7 + 3 = 10, but white is 12."),
        dict(stars=3, prompt="Find how many cars there are in total.", svg=CARS_S, work=True, a="10 + 7 + 12 + 3 = 32 cars"),
        dict(stars=3, wide=True, prompt="Joud says: “Both classes got the same number of stickers on Wednesday.” Is Joud right? Explain why.",
             svg=labeled([CL3, CL4], gap=40), work=yes_no() + fr("Class 3: {S}") + fr("Class 4: {S}"), a="No. Class 3: 20. Class 4: 40."),
    ],
    exit=[
        dict(prompt="Find how many ice creams were sold on Friday.", svg=ICE, work=big("{B}"), a="25 ice creams"),
        dict(prompt="Find how many more were sold on Wednesday than on Thursday.", svg=ICE, work=big("{B} more"), a="40 − 15 = 25 more"),
    ],
)
L["student_intro"] = "In this lesson we will read pictograms with a key. We will compare rows and find totals."
finish_warm(L, WARM4, "Count in 5s on a number track; use a clock for box 2; add the tens first; count the coins with real dirham coins.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 5 · Step 1 · Interpret pictograms"
L["guide_url"] = "https://drive.google.com/file/d/1xe7RY0IoDrT1uEmsbEfFhRB_03TzpRBs/view"
L["guide"] = guide(
    one="We read pictograms with keys of 1, 2, 5 and 10 by skip counting each row by the key (half a symbol is half the key), then compare, total and check claims: “1 star = ___, so ___ stars represent ___.”",
    dnm="read the key before anything else. Same number of symbols with different keys shows different amounts. Compare: find the gap; put together every row: add.",
    model="The pictogram and key with each row's value written at its end; ring the extra symbols for a difference.",
    avoid="Counting symbols as 1s; mixing up the 2 keys when comparing 2 pictograms.",
    strands=["multiply by 5 (fluency)", "time (last week)", "add tens (last month)", "money (last term)"],
    checks=["10 × 4 = 40.", "Half of 10 = 5.", "40 − 15 = 25."],
    gate="if students cannot skip count by 2, 5 and 10 or halve the key, practice that first (instructional assistant pre-teach: one row, full symbols, key 2).",
    vocab=[("pictogram", "a chart that uses symbols to show data"), ("key", "tells what 1 symbol is worth"), ("difference", "how many more or fewer")],
    words=["“What does the key show?”", "“How many symbols? So how many altogether?”", "“Half a symbol: what is half of the key?”",
           "“Does the question want a total or a difference?”"],
    routine="Read the key, write each row's value, then answer: compare, total or check.",
    route=["Read the key.", "Read one row by skip counting (Wednesday 40).", "Read a half symbol (Thursday 15).", "Most and least.",
           "Compare: subtract or count the extra symbols.", "Put together every row: add.", "Check a claim: true or false."],
    ido_watch=["<b>Says 4 for Wednesday:</b> “Read the key: 1 star is 10.”", "<b>Reads half a star as 1:</b> “Half of the key: half of 10.”"],
    talk="Partner A reads the key and one row. Partner B checks by skip counting. Then they ask each other a how many more question.",
    wedo_watch=["<b>Compares stars, not values:</b> “Write the value at the end of each row first.”",
                "<b>Adds only some days for the total:</b> “Check off each day as you add it.”"],
    stuck="Write the key's skip count above each symbol (10, 20, 30 ...) and read the last number.",
    indep="Check every student's first ★ problem within 2 minutes. Number tracks in 2s, 5s and 10s on the tables. Read each key aloud.",
    skip="Protect: read a row with the key, the difference. Leave the 2-pictogram claim and the total until reading rows is secure.",
    exits=["Friday 25: reads a half symbol.", "25 more: finds the difference."],
    show="Show the 2 sticker pictograms. “Same 4 circles. Same amount? How do you know?” (No: the keys are different.)",
    stems="“The key shows 1 ___ = ___.” “___ symbols represent ___.” “___ more were sold on ___ than on ___.” “In total there are ___.”",
    support="Number tracks in 2s, 5s and 10s, cubes, the pictogram printed big.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: pictogram, key, difference.",
                      point="Each symbol is worth the key, so skip counting a row gives its value; the same symbols with a different key show a different amount.",
                      ell="Point to the key: “1 star represents 10 ice creams.” Students repeat. Skip count Monday together.",
                      student="“1 star = 10, so 3 stars represent 30 ice creams.” Rehearse: choral, partner, on your own.",
                      tier2="Write 10, 20, 30 above the stars in the first row.",
                      watch="Students who count stars as 1s. Response: “What is 1 star worth?”")

attach(L, {
    "prereq": [
        N("In this problem we multiply 10 by 4.", "10 × 4 is 4 groups of 10, and 4 tens is 40.", ["Count in 10s 4 times.", "40."], "Frame: “10 times 4 is 40.”",
          "4 ten rods.", "Writing 14. Response: “4 groups of 10.”", tools=[SC(10, 50)]),
        N("In this problem we halve 10.", "Half means 2 equal parts, so 10 shared into 2 is 5 and 5.", ["Share 10 into 2.", "5 each."], "Frame: “Half of 10 is 5.”",
          "10 cubes, 2 plates.", "Writing 20. Response: “Half: share into 2.”", tools=[CT(10)]),
        N("In this problem we subtract 15 from 40.", "15 is 10 and 5, so we take away the 10, then the 5: 40 − 10 = 30, 30 − 5 = 25.", ["Take 10: 30.", "Take 5: 25."], "Frame: “40 take away 15 is 25.”",
          "Number line jumps.", "Writing 35. Response: “Take the 10 and the 5.”", tools=[CMP(40, 15, "40", "15")],
          stuck="Gate: if skip counting by the key is not secure, practice on a number track first."),
    ],
    "ido": [
        N("In this problem we read Wednesday.", "1 star = 10, so 4 stars represent 40.", ["Read the key: 10.", "Count the stars: 4.", "Count in 10s: 40."],
          "Frame: “4 stars represent 40 ice creams.”", "Write 10, 20, 30, 40 above the stars.", "Writing 4. Response: “What is 1 star worth?”",
          say="“What does the key show?”", tools=[SC(10, 50)]),
        N("In this problem we read a half star.", "Half a star is half of 10: 5, so 1 and a half stars is 15.", ["1 star: 10.", "Half a star: 5.", "10 + 5 = 15."],
          "Frame: “Half a star represents 5.”", "Fold a paper star or circle.", "Writing 11. Response: “Half of the key.”", tools=[SC(5, 20)]),
    ],
    "wedo": [
        N("In this problem we find the most.", "Same key, so the longest row is the most: Wednesday.", ["Find the longest row.", "Circle Wednesday."],
          "Partner says the frame: “Wednesday has the most.”", "Ruler along the rows.", "Circling Monday (first). Response: “Look for the longest.”", tools=[SC(10, 50)]),
        N("In this problem we compare Wednesday and Tuesday.", "40 − 20 = 20: the 2 extra stars.", ["Wednesday 40.", "Tuesday 20.", "40 − 20 = 20."],
          "Frame: “20 more were sold on Wednesday.”", "Ring the extra stars.", "Writing 2. Response: “Use the key.”", tools=[CMP(40, 20, "Wednesday", "Tuesday")]),
        N("In this problem we check a statement.", "Monday and Tuesday: 30 + 20 = 50. 50 is more than 40, so true.", ["Monday 30, Tuesday 20.", "30 + 20 = 50.", "Wednesday 40.", "50 > 40: True."],
          "Frame: “True. 50 is more than 40.”", "Write each value at the end of its row.", "Comparing stars only. Response: “Find the values first.”",
          tools=[CMP(50, 40, "Mon + Tue", "Wed")]),
        N("In this problem we find the total.", "Put together every day: add all 5 values: 130.", ["Write 30, 20, 40, 15, 25.", "30 + 20 + 40 = 90.", "15 + 25 = 40.", "90 + 40 = 130."],
          "Frame: “In total 130 ice creams were sold.”", "Pair numbers that make tens.", "Missing a day. Response: “Check off each day.”",
          tools=[PT([30, 20, 40, 15, 25])]),
    ],
    "youdo": [
        N("In this problem we read red.", "1 square = 2 cars: 5 squares is 10.", ["Read the key: 2.", "Count in 2s: 10."], "Frame: “5 squares represent 10 cars.”",
          "Number track in 2s.", "Writing 5. Response: “Read the key.”", tell="“Read the key first.”", tools=[SC(2, 12)]),
        N("In this problem we read blue.", "3 squares (6) and half a square (1): 7.", ["3 squares: 6.", "Half a square: 1.", "6 + 1 = 7."],
          "Frame: “Half a square represents 1 car.”", "Fold a paper square.", "Writing 8. Response: “Half of 2 is 1.”", tell="“Half a symbol is half the key.”",
          tools=[SC(2, 12)]),
        N("In this problem we find the fewest.", "The shortest row: yellow.", ["Find the shortest row.", "Circle yellow."], "Frame: “Yellow has the fewest cars.”",
          "Ruler along the rows.", "Circling white. Response: “Fewest is the shortest.”", tell="“Fewest: the shortest row.”", tools=[SC(2, 12)]),
        N("In this problem we compare white and red.", "★★ Compare: find the gap: white 6 squares is 12 cars, red 5 squares is 10 cars, so 12 − 10 = 2.", ["White 12.", "Red 10.", "12 − 10 = 2."], "Frame: “There are 2 more white cars.”",
          "Ring the extra square.", "Writing 1 (squares). Response: “1 square is 2 cars.”", tell="“Find values, then the difference.”",
          tools=[CMP(12, 10, "white", "red")]),
        N("In this problem we circle all colors more than 8.", "★★ We must change squares into cars with the key first: red 10 and white 12 are more than 8; blue 7 and yellow 3 are not.", ["Write each value.", "Check: more than 8?", "Circle red and white."],
          "Frame: “Red and white have more than 8.”", "Write values at the row ends.", "Circling blue (7). Response: “Is 7 more than 8?”",
          tell="“Circle ALL the colors.”", tools=[SC(2, 12)]),
        N("In this problem we check Majid's idea.", "★★ Blue 7 + yellow 3 = 10, but white is 12: Majid is wrong.", ["Blue 7.", "Yellow 3.", "7 + 3 = 10.", "White 12: No."],
          "Frame: “No. 7 + 3 = 10, not 12.”", "Write each value first.", "Agreeing because the rows look close. Response: “Find the values.”",
          tell="“Check with numbers.”", tools=[CMP(12, 10, "white", "blue + yellow")]),
        N("In this problem we find the total.", "★★★ Put together all the colors: add every value: 10 + 7 + 12 + 3 = 32.", ["Write 10, 7, 12, 3.", "7 + 3 = 10.", "10 + 10 + 12 = 32."],
          "Frame: “There are 32 cars in total.”", "Make 10 first (7 + 3).", "Adding squares (16). Response: “Add cars, not squares.”",
          tell="“Find each value. Then add.”", reveals="Totals with a key of 2. Skip if overloaded.", tools=[PT([10, 7, 12, 3])]),
        N("In this problem we compare 2 pictograms.", "★★★ Same 4 circles, different keys: 4 × 5 = 20, 4 × 10 = 40.", ["Class 3 key 5: 20.", "Class 4 key 10: 40.", "Circle No."],
          "Frame: “No. Class 3 got 20. Class 4 got 40.”", "Skip count each row with its own key.", "Agreeing with Joud. Response: “Read both keys.”",
          tell="“Check each key.”", reveals="Reads 2 different keys. Skip if overloaded.", tools=[CMP(40, 20, "Class 4", "Class 3")]),
    ],
    "exit": [
        N("In this problem we read Friday.", "Each star is 10 and half a star is half of 10, so 2 and a half stars is 10 + 10 + 5 = 25.", ["20 and 5: 25."], "Read the key aloud.", "Read aloud; no prompting.",
          "Writing 21 or 30. Note it.", reveals="Reads a half symbol.", tools=[SC(5, 30)]),
        N("In this problem we compare Wednesday and Thursday.", "How many more is the difference, so we find both values with the key and subtract: 40 − 15 = 25.", ["Wednesday 40, Thursday 15.", "40 − 15 = 25."], "Read the question aloud.",
          "Read aloud.", "Writing 55. Note it.", reveals="Finds a difference with a key.", tools=[CMP(40, 15, "Wednesday", "Thursday")]),
    ],
})
# ---------------------------------------------------------------- qw3 (27 Nov): every problem on paper
# The renderer left We Do 4, You Do 3 and You Do 6 on the slides only (Extra Practice full). Red and blue become one ★
# problem, and the ★ fewest problem goes (We Do 1, the most, is the same type).
L["youdo"][0].update(prompt="Find how many cars are red and how many are blue.", work=fr("red: {S} cars") + fr("blue: {S} cars"), a="red 10 cars; blue 7 cars (6 and 1)")
L["youdo"][0]["guide"] = gd(**{**L["youdo"][0]["guide"].kw,
    "intro": "In this problem we read red and blue.",
    "point": "1 square = 2 cars, so we count in 2s: red 5 squares is 10; blue 3 squares is 6 and half a square is half of 2, 1: 7.",
    "steps": ["Read the key: 2.", "Red: count in 2s, 10.", "Blue: 6, and half a square is 1: 7."]})
L["youdo"].pop(5)   # Majid: blue + yellow = white? (the same check-a-claim type as We Do 3 and Joud)
L["youdo"].pop(2)
L["youdo"].pop(1)
L["exit"].pop(1)    # the exit ticket fits only 1 problem on the sheet; the difference is in We Do 2 and You Do 2
L["guide"]["Exit"] = L["guide"]["Exit"].replace("<li>25 more: finds the difference.</li>", "")

# ---------------------------------------------------------------- 26 Nov: support card on every problem + warm-up guides
from lessons import _gd as _gd0


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = p["guide"] + _gd0(support=s)


PIC_ICE = {"k": "pictogram", "mode": "picture", "cats": DAYS, "vals": [30, 20, 40, 15, 25], "key": 10, "unit": "ice creams", "icon": "star"}
PIC_CAR = {"k": "pictogram", "mode": "picture", "cats": ["red", "blue", "white", "yellow"], "vals": [10, 7, 12, 3], "key": 2, "unit": "cars", "icon": "square"}
ROW = lambda n, key, what: [f"Give {n} paper symbols. Each one is a bag of {key} cubes.", f"Lay out the bags for the row and count in {key}s.", "A half symbol is half a bag."]
_add_support(L, {
    "prereq": [
        _S(["Lay out 4 tens rods.", "Count in 10s: 10, 20, 30, 40."], ["Draw 4 bars of 10.", "Count in 10s."], "“4 groups of 10 is 40.”", [SC(10, 50), {"k": "bundles", "tens": 4, "ones": 0}]),
        _S(["Put 10 cubes on 2 plates, 1 at a time.", "Count 1 plate: 5."], ["Draw a bar of 10 split into 2 equal parts.", "Each part is 5."], "“Half is 1 of 2 equal parts.”",
           [{"k": "barmodel", "mode": "share", "total": 10, "groups": 2, "each": "?", "answer": 5}]),
        _S(["Make 40 with 4 rods.", "Take away 1 rod: 30.", "Swap 1 rod for 10 cubes; take away 5: 25."], ["Number line 0 to 40: start at 40, jump back 10, then back 5: 25."],
           "“Take away the 10, then the 5.”", [{"k": "numberline", "from": 20, "to": 40, "step": 5, "labels": "all", "jumps": [[40, 30, "−10"], [30, 25, "−5"]]}]),
    ],
    "ido": [
        _S(["Put 4 paper stars on the table. Put 10 cubes on each star.", "Count the cubes in 10s: 40."], ["Write 10, 20, 30, 40 above the 4 stars."], "“1 star is 10, so 4 stars is 40.”", [PIC_ICE, SC(10, 50)]),
        _S(["Put 1 star with 10 cubes on it.", "Cut a star in half: put 5 cubes on it.", "10 + 5 = 15."], ["Write 10 above the full star and 5 above the half star."], "“Half a star is half of 10.”",
           [PIC_ICE, SC(5, 20)]),
    ],
    "wedo": [
        _S(["Make a cube tower for each day (1 cube = 1 star).", "Stand the towers side by side.", "The tallest tower: Wednesday."], ["Run a finger along each row.", "The longest row is the most."],
           "“Same key, so the longest row is the most.”", [PIC_ICE, {"k": "barchart", "cats": DAYS, "vals": [30, 20, 40, 15, 25], "step": 10}]),
        _S(["Make Wednesday with 4 rods (40) and Tuesday with 2 rods (20).", "Line them up. The extra is 2 rods: 20."], ["Ring the 2 extra stars on Wednesday.", "2 stars × 10: 20 more."],
           "“How many more? Look at the extra.”", [PIC_ICE, CMP(40, 20, "Wednesday", "Tuesday")]),
        _S(["Make Monday (3 rods) and Tuesday (2 rods) into one tower: 5 rods, 50.", "Make Wednesday: 4 rods, 40.", "50 is taller: true."], ["Bar: 30 + 20 = 50 above a bar of 40."],
           "“Add the 2 days first. Then compare.”", [PIC_ICE, CMP(50, 40, "Mon + Tue", "Wed")]),
        _S(["Make each day with tens rods and fives: 30, 20, 40, 15, 25.", "Push the rods together: 9 tens. 15 + 25 makes 4 tens.", "13 tens: 130."], ["Write each value at the end of its row.", "Add tens first: 30 + 20 + 40 = 90. 15 + 25 = 40. 90 + 40 = 130."],
           "“Total: every day together. Tick each day.”", [PIC_ICE, PT([30, 20, 40, 15, 25])]),
    ],
    "youdo": [
        _S(["Give each square 2 cubes.", "Red: 5 squares, count in 2s: 10.", "Blue: 3 squares and a half square (1 cube): 7."], ["Write 2, 4, 6 ... above the squares."], "“1 square is 2 cars.”",
           [PIC_CAR, SC(2, 12)]),
        _S(["Make white: 6 pairs of cubes (12). Make red: 5 pairs (10).", "Line them up: 2 cubes extra."], ["Ring the extra square on white: 1 square = 2 cars."], "“The extra is the difference.”",
           [PIC_CAR, CMP(12, 10, "white", "red")]),
        _S(["Make each color with pairs of cubes: 10, 7, 12, 3.", "Put a ruler at 8 cubes.", "Taller than 8: red, white."], ["Write each value at the end of the row.", "Circle the values more than 8."],
           "“Change squares into cars first.”", [PIC_CAR, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [3, 7, 8, 10, 12]}]),
        _S(["Make each color with cubes: 10, 7, 12, 3.", "Put 7 and 3 together: 10.", "10 + 10 + 12 = 32."], ["Write the 4 values. Make 10 first: 7 + 3.", "Add the rest."],
           "“Put together every color: add.”", [PIC_CAR, PT([10, 7, 12, 3])]),
        _S(["Class 3: 4 circles, put 5 cubes on each: 20.", "Class 4: 4 circles, put 10 cubes on each: 40.", "Not the same."], ["Write 5, 10, 15, 20 over Class 3 and 10, 20, 30, 40 over Class 4."],
           "“Same circles, different keys.”", [CMP(40, 20, "Class 4", "Class 3"), SC(5, 20), SC(10, 40)]),
    ],
    "exit": [
        _S(["Put 10 cubes on each full star and 5 on the half star.", "Count: 10, 20, 25."], ["Write 10, 20, 25 above the stars."], "“Half a star is 5.”", [PIC_ICE, SC(5, 30)])
    ],
})

L["warm4_guides"] = [
    _gd0(intro="Box 1: we multiply 5 by 6.", steps=["5 × 6 is 6 groups of 5.", "Count in 5s 6 times: 30."], point="6 groups of 5: counting in 5s 6 times gives 30.", ell="Frame: “6 groups of 5 is ___.”",
         tier2="Use 6 hands.", watch="Writing 11. Response: “× means groups.”", tools=[{"k": "equalgroups", "groups": 6, "each": 5, "total": 30}],
         support=_S(["Make 6 towers of 5 cubes.", "Count in 5s: 30."], ["Draw 6 rings of 5 dots."], "“6 fives is 30.”", [{"k": "equalgroups", "groups": 6, "each": 5, "total": 30}])),
    _gd0(intro="Box 2: we find 1 hour later.", steps=["The hour goes up by 1: 3 to 4.", "The minutes stay: 15.", "4:15."], point="In 1 hour the minute hand goes all the way around, so the minutes stay the same and the hour is 1 more.",
         ell="Frame: “1 hour after 3:15 is ___.”", tier2="Turn a geared clock 1 hour.", watch="Writing 3:16. Response: “1 hour, not 1 minute.”", tools=[{"k": "clock", "time": "3:15", "to": "4:15"}],
         support=_S(["Set a clock to 3:15.", "Turn the minute hand once all the way around.", "Read: 4:15."], ["Draw a time line 3:15 to 4:15 with one jump of 1 hour."], "“One turn of the minute hand is 1 hour.”",
                    [{"k": "clock", "time": "3:15", "to": "4:15"}])),
    _gd0(intro="Box 3: we add tens.", steps=["45 and 3 tens.", "Count on in 10s: 55, 65, 75."], point="30 is 3 tens, so only the tens digit changes: 4 tens + 3 tens = 7 tens.", ell="Frame: “45 + 30 = ___.”",
         tier2="Use a hundred square.", watch="Writing 48. Response: “30 is 3 tens.”", tools=[{"k": "numberline", "from": 40, "to": 80, "step": 5, "labels": "all", "jumps": [[45, 55, "+10"], [55, 65, "+10"], [65, 75, "+10"]]}],
         support=_S(["Make 45 with 4 rods and 5 cubes.", "Add 3 rods.", "7 rods and 5 cubes: 75."], ["Hundred square: start at 45, go down 3 rows: 75."], "“Add the tens.”",
                    [{"k": "hundred", "shade": [45, 55, 65, 75]}])),
    _gd0(intro="Box 4: we count money.", steps=["25 + 25 = 50.", "50 + 10 = 60.", "60 dh."], point="Two 25s make 50, then 10 more is 60.", ell="Frame: “There are ___ dirhams.”",
         tier2="Use play coins.", watch="Writing 3 (coins). Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [25, 25, 10]}],
         support=_S(["Lay out play coins 25, 25, 10.", "Count on: 25, 50, 60."], ["Draw the 3 coins. Write 25, 50, 60 under them."], "“Count on from the biggest coin.”", [{"k": "coins", "coins": [25, 25, 10]}])),
]

finish(L)

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The picture graph with its key first, then a bar model to compare, then counting in steps.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "equalgroups", "groups": 6, "each": 5, "total": 30}, {"k": "array", "rows": 6, "cols": 5}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"]]}],
        [{"k": "clock", "time": "3:15", "to": "4:15"}, {"k": "timeline", "start": "3:15", "end": "4:15", "ticks": 5}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "numberline", "from": 40, "to": 80, "step": 5, "labels": "all", "jumps": [[45, 55, "+10"], [55, 65, "+10"], [65, 75, "+10"]]}, {"k": "hundred", "shade": [45, 55, 65, 75]}, {"k": "base10", "a": 45, "b": 30, "op": "+"}],
        [{"k": "coins", "coins": [25, 25, 10]}, {"k": "numberline", "from": 25, "to": 60, "step": 5, "labels": [25, 50, 60], "jumps": [[25, 50, "+25"], [50, 60, "+10"]]}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 0, "to": 50, "label": "Count in 10s"}, {"k": "numberline", "from": 0, "to": 50, "step": 1, "labels": "all"}, {"k": "bundles", "tens": 4, "ones": 0}],
        [{"k": "barmodel", "mode": "share", "total": 10, "groups": 2, "each": "?", "answer": 5}, {"k": "counters", "n": 10, "rows": 5}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "40", "value": 40}, {"label": "15", "value": 15}], "diff": "?", "answer": 25}, {"k": "numberline", "from": 20, "to": 40, "step": 5, "labels": "all", "jumps": [[40, 30, "−10"], [30, 25, "−5"]]}],
    ],
    "ido": [
        [{"k": "pictogram", "mode": "picture", "cats": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "vals": [30, 20, 40, 15, 25], "key": 10, "unit": "ice creams", "icon": "star"}, {"k": "numbertrack", "from": 0, "to": 50, "label": "Count in 10s"}, {"k": "numberline", "from": 0, "to": 50, "step": 1, "labels": "all"}],
        [{"k": "pictogram", "mode": "picture", "cats": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "vals": [30, 20, 40, 15, 25], "key": 10, "unit": "ice creams", "icon": "star"}, {"k": "numbertrack", "from": 0, "to": 20, "label": "Count in 5s"}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all"}],
    ],
    "wedo": [
        [{"k": "pictogram", "mode": "picture", "cats": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "vals": [30, 20, 40, 15, 25], "key": 10, "unit": "ice creams", "icon": "star"}, {"k": "numbertrack", "from": 0, "to": 50, "label": "Count in 10s"}, {"k": "numberline", "from": 0, "to": 50, "step": 1, "labels": "all"}],
        [{"k": "pictogram", "mode": "picture", "cats": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "vals": [30, 20, 40, 15, 25], "key": 10, "unit": "ice creams", "icon": "star"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Wednesday", "value": 40}, {"label": "Tuesday", "value": 20}], "diff": "?", "answer": 20}, {"k": "tally", "cats": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "counts": [30, 20, 40, 15, 25]}],
        [{"k": "pictogram", "mode": "picture", "cats": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "vals": [30, 20, 40, 15, 25], "key": 10, "unit": "ice creams", "icon": "star"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Mon + Tue", "value": 50}, {"label": "Wed", "value": 40}], "diff": "?", "answer": 10}, {"k": "tally", "cats": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "counts": [30, 20, 40, 15, 25]}],
        [{"k": "pictogram", "mode": "picture", "cats": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "vals": [30, 20, 40, 15, 25], "key": 10, "unit": "ice creams", "icon": "star"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [30, 20, 40, 15, 25], "answer": 130}, {"k": "tally", "cats": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "counts": [30, 20, 40, 15, 25]}],
    ],
    "youdo": [
        [{"k": "pictogram", "mode": "picture", "cats": ["red", "blue", "white", "yellow"], "vals": [10, 7, 12, 3], "key": 2, "unit": "cars", "icon": "square"}, {"k": "numbertrack", "from": 0, "to": 12, "label": "Count in 2s"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all"}],
        [{"k": "pictogram", "mode": "picture", "cats": ["red", "blue", "white", "yellow"], "vals": [10, 7, 12, 3], "key": 2, "unit": "cars", "icon": "square"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "white", "value": 12}, {"label": "red", "value": 10}], "diff": "?", "answer": 2}, {"k": "tally", "cats": ["red", "blue", "white", "yellow"], "counts": [10, 7, 12, 3]}],
        [{"k": "pictogram", "mode": "picture", "cats": ["red", "blue", "white", "yellow"], "vals": [10, 7, 12, 3], "key": 2, "unit": "cars", "icon": "square"}, {"k": "numbertrack", "from": 0, "to": 12, "label": "Count in 2s"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [3, 7, 8, 10, 12]}],
        [{"k": "pictogram", "mode": "picture", "cats": ["red", "blue", "white", "yellow"], "vals": [10, 7, 12, 3], "key": 2, "unit": "cars", "icon": "square"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [10, 7, 12, 3], "answer": 32}, {"k": "tally", "cats": ["red", "blue", "white", "yellow"], "counts": [10, 7, 12, 3]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Class 4", "value": 40}, {"label": "Class 3", "value": 20}], "diff": "?", "answer": 20}, {"k": "numbertrack", "from": 0, "to": 20, "label": "Count in 5s"}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all"}],
    ],
    "exit": [
        [{"k": "pictogram", "mode": "picture", "cats": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "vals": [30, 20, 40, 15, 25], "key": 10, "unit": "ice creams", "icon": "star"}, {"k": "numbertrack", "from": 0, "to": 30, "label": "Count in 5s"}, {"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": "all"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 6, "each": 5, "total": 30}, {"k": "array", "rows": 6, "cols": 5}),
        ({"k": "clock", "time": "3:15", "to": "4:15"}, {"k": "fractioncircles", "den": 4, "shaded": 1}),
        ([{"k": "base10", "a": 45, "b": 30, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 5}], {"k": "hundred", "shade": [45, 55, 65, 75]}),
        ({"k": "coins", "coins": [25, 25, 10]}, {"k": "numberline", "from": 25, "to": 60, "step": 5, "labels": [25, 50, 60], "jumps": [[25, 50, "+25"], [50, 60, "+10"]]}),
    ],
    "prereq": [
        ({"k": "bundles", "tens": 4, "ones": 0}, {"k": "numbertrack", "from": 0, "to": 50, "label": "Count in 10s"}),
        ([{"k": "sharemat", "total": 10, "groups": 2, "mode": "share", "pairs": True}, {"k": "counters", "n": 10, "rows": 5}], {"k": "barmodel", "mode": "share", "total": 10, "groups": 2, "each": "?", "answer": 5}),
        ({"k": "numberline", "from": 20, "to": 40, "step": 5, "labels": "all", "jumps": [[40, 30, "−10"], [30, 25, "−5"]]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "40", "value": 40}, {"label": "15", "value": 15}], "diff": "?", "answer": 25}),
    ],
    "ido": [
        ({"k": "pictogram", "mode": "picture", "cats": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "vals": [30, 20, 40, 15, 25], "key": 10, "unit": "ice creams", "icon": "star"}, {"k": "numbertrack", "from": 0, "to": 50, "label": "Count in 10s"}),
        ({"k": "pictogram", "mode": "picture", "cats": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "vals": [30, 20, 40, 15, 25], "key": 10, "unit": "ice creams", "icon": "star"}, {"k": "numbertrack", "from": 0, "to": 20, "label": "Count in 5s"}),
    ],
    "wedo": [
        ({"k": "pictogram", "mode": "picture", "cats": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "vals": [30, 20, 40, 15, 25], "key": 10, "unit": "ice creams", "icon": "star"}, {"k": "barchart", "cats": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "vals": [30, 20, 40, 15, 25], "step": 10}),
        ({"k": "pictogram", "mode": "picture", "cats": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "vals": [30, 20, 40, 15, 25], "key": 10, "unit": "ice creams", "icon": "star"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Wednesday", "value": 40}, {"label": "Tuesday", "value": 20}], "diff": "?", "answer": 20}),
        ({"k": "pictogram", "mode": "picture", "cats": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "vals": [30, 20, 40, 15, 25], "key": 10, "unit": "ice creams", "icon": "star"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Mon + Tue", "value": 50}, {"label": "Wed", "value": 40}], "diff": "?", "answer": 10}),
        ({"k": "pictogram", "mode": "picture", "cats": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "vals": [30, 20, 40, 15, 25], "key": 10, "unit": "ice creams", "icon": "star"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [30, 20, 40, 15, 25], "answer": 130}),
    ],
    "youdo": [
        ({"k": "pictogram", "mode": "picture", "cats": ["red", "blue", "white", "yellow"], "vals": [10, 7, 12, 3], "key": 2, "unit": "cars", "icon": "square"}, {"k": "numbertrack", "from": 0, "to": 12, "label": "Count in 2s"}),
        ({"k": "pictogram", "mode": "picture", "cats": ["red", "blue", "white", "yellow"], "vals": [10, 7, 12, 3], "key": 2, "unit": "cars", "icon": "square"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "white", "value": 12}, {"label": "red", "value": 10}], "diff": "?", "answer": 2}),
        ({"k": "pictogram", "mode": "picture", "cats": ["red", "blue", "white", "yellow"], "vals": [10, 7, 12, 3], "key": 2, "unit": "cars", "icon": "square"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [3, 7, 8, 10, 12]}),
        ({"k": "pictogram", "mode": "picture", "cats": ["red", "blue", "white", "yellow"], "vals": [10, 7, 12, 3], "key": 2, "unit": "cars", "icon": "square"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [10, 7, 12, 3], "answer": 32}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Class 4", "value": 40}, {"label": "Class 3", "value": 20}], "diff": "?", "answer": 20}, {"k": "numbertrack", "from": 0, "to": 20, "label": "Count in 5s"}),
    ],
    "exit": [
        ({"k": "pictogram", "mode": "picture", "cats": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "vals": [30, 20, 40, 15, 25], "key": 10, "unit": "ice creams", "icon": "star"}, {"k": "numbertrack", "from": 0, "to": 30, "label": "Count in 5s"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 6 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'equalgroups', 'groups': 6, 'each': 5, 'total': 30}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['4:10', '4:15', '4:20'], answer='4:15', correct_when='Points to or taps 4:15: 4:15', tool={'k': 'clock', 'time': '3:15', 'to': '4:15'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 + 30 with your number cards.', choices=[74, 75, 76], answer=75, correct_when='Shows 75 (the number cards): 75', tool={'k': 'numberline', 'from': 40, 'to': 80, 'step': 5, 'labels': 'all', 'jumps': [[45, 55, '+10'], [55, 65, '+10'], [65, 75, '+10']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 25 dh + 25 dh + 10 dh with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'coins', 'coins': [25, 25, 10]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 10 × 4 with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'numbertrack', 'from': 0, 'to': 50, 'label': 'Count in 10s'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'barmodel', 'mode': 'share', 'total': 10, 'groups': 2, 'each': '?', 'answer': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 40 − 15 with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): 25', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '40', 'value': 40}, {'label': '15', 'value': 15}], 'diff': '?', 'answer': 25}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 ice creams (the number cards): 40 ice creams', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], 'vals': [30, 20, 40, 15, 25], 'key': 10, 'unit': 'ice creams', 'icon': 'star'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 ice creams (the number cards): 15 ice creams', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], 'vals': [30, 20, 40, 15, 25], 'key': 10, 'unit': 'ice creams', 'icon': 'star'}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me your answer.', frame='It is ___.', correct_when='Says it (or points while the adult says it): Wednesday', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], 'vals': [30, 20, 40, 15, 25], 'key': 10, 'unit': 'ice creams', 'icon': 'star'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 more (the number cards): 40 − 20 = 20 more', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], 'vals': [30, 20, 40, 15, 25], 'key': 10, 'unit': 'ice creams', 'icon': 'star'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. 30 + 20 = 50. 50 is more than 40.', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], 'vals': [30, 20, 40, 15, 25], 'key': 10, 'unit': 'ice creams', 'icon': 'star'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[120, 130, 140], answer=130, correct_when='Shows 130 ice creams (number cards, arrow cards or base ten): 30 + 20 + 40 + 15 + 25 = 130 ice creams', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], 'vals': [30, 20, 40, 15, 25], 'key': 10, 'unit': 'ice creams', 'icon': 'star'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to how many cars are red and how many are blue.', correct_when='Points to red 10 cars; blue 7 cars (6 and 1)', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['red', 'blue', 'white', 'yellow'], 'vals': [10, 7, 12, 3], 'key': 2, 'unit': 'cars', 'icon': 'square'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 more (fingers or the 2 card): 12 − 10 = 2 more', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['red', 'blue', 'white', 'yellow'], 'vals': [10, 7, 12, 3], 'key': 2, 'unit': 'cars', 'icon': 'square'}),
        dict(mode='tap', card='word', prompt='Point to all the colors with more than 8 cars.', choices=['red', 'blue', 'white', 'yellow'], answers=['red', 'white'], correct_when='Points to red and white', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['red', 'blue', 'white', 'yellow'], 'vals': [10, 7, 12, 3], 'key': 2, 'unit': 'cars', 'icon': 'square'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[31, 32, 33], answer=32, correct_when='Shows 32 cars (the number cards): 10 + 7 + 12 + 3 = 32 cars', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['red', 'blue', 'white', 'yellow'], 'vals': [10, 7, 12, 3], 'key': 2, 'unit': 'cars', 'icon': 'square'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Joud right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Class 3: 20. Class 4: 40.', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Class 4', 'value': 40}, {'label': 'Class 3', 'value': 20}], 'diff': '?', 'answer': 20}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 ice creams (the number cards): 25 ice creams', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], 'vals': [30, 20, 40, 15, 25], 'key': 10, 'unit': 'ice creams', 'icon': 'star'}),
    ],
})
