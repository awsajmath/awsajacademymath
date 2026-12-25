"""Kindergarten · Represent objects. Support block lesson (K W24).
Sources: WRM Y1 Autumn Block 1 (Place value within 10) Step 4 teaching slides, worksheet, TA pre-teach, answers, true or
false and its Guide D teaching guide (Curriculum Hub). Pictures are our own: sets of objects beside a ten frame, ten
frames filled from the top left, dominoes. 1 counter for each object; the frame and the numeral show how many.
Test format added (CCSS K Counting & Cardinality test Q4): count the dots on both halves of a domino and write the
total. K rules: at most 2 frame lines a problem, 4-page sheet. Year build yb54 (24 Nov)."""
import svg
from defs._k_w09 import tfn, trk
from defs._yb01 import domino, group
from defs._yb43 import N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, nc, W, choices
from defs._yb54 import lettered, row

TF_ = lambda n, cell=56: nc(tfn(n, cell=cell))
EMPTY = lambda cell=60: W(tfn(0, cell=cell, frames=1))
NEED = "I need {B} counters."
WRITE = "{B}"


def set_and_frame(kind, n, s=50, per=5, cell=50):
    """a set of objects (top) and an empty ten frame (bottom) to draw counters in."""
    return W(svg.stack(nc(group(kind, n, s=s, per=per)), tfn(0, cell=cell, frames=1), gap=22))


def dom(a, b, s=40):
    return nc(domino(a, b, s=s))


WARM4 = [
    Wm(wq("Count the stars.", nc(group("star", 7, s=52, per=4)), "{B}"), "7", "Count the stars.", "Counting", "fluency"),
    Wm(wq("Count the corners.", nc(svg._svg(150, 150, '<rect x="15" y="15" width="120" height="120" fill="#e6f1fb" stroke="#1f4e8c" stroke-width="5"/>')), "{B}"),
       "4", "How many corners does a square have?", "Shape", "last term"),
    Wm(wq("What comes next?", trk([14, 15, 16, None], cell=64, h=60, fs=30)), "17", "14, 15, 16, ___", "Counting", "last month"),
    Wm(wq("Count them all.", row(nc(group("apple", 3, s=50, per=3)), nc(group("apple", 2, s=50, per=2)), gap=60), "{B}"), "5",
       "3 apples and 2 apples. How many in all?", "Add", "last week"),
]

L = dict(
    id="K_Represent_objects", warm_h=30, check_h=48,
    tools=["tenframe", "counters", "objects", "dotcards"],
    grade="Kindergarten",
    title="Represent objects",
    ican="I can show objects with counters on a ten frame.",
    ccss="K.CC.A.3, K.CC.B.4",
    wrm="WRM Year 1 · Autumn Block 1 · Step 4",
    prereq=[
        dict(q=wq("What comes after 7?", trk([5, 6, 7, None], cell=64, h=60, fs=30)), a="8", slide="5, 6, 7, ___"),
        dict(q=wq("Count the counters.", TF_(5, 48), "{B}"), a="5", slide="Count the counters on the ten frame."),
        dict(q=wq("Draw 4 counters.", W(svg._svg(300, 130, '<rect x="4" y="4" width="292" height="122" rx="12" fill="white" stroke="#222" stroke-width="2.4"/>'))),
             a="4 counters drawn", slide="Draw 4 counters."),
    ],
    intro=dict(
        vocab=[("represent", "show the same number another way"), ("counter", "a small round piece we count with"),
               ("ten frame", "a box with 10 spaces in 2 rows")],
        svg=row(nc(group("sheep", 5, s=56, per=5)), TF_(5, 48), gap=40),
        rule="Put 1 counter for each object. Start at the top left. Fill the top row first.",
        stem="There are ___ objects. I need ___ counters.",
    ),
    ido=[
        dict(wide=True, prompt="Draw 1 counter for each bird.", svg=set_and_frame("bird", 4), work=fr(NEED), a="4 counters (top row, from the left)"),
        dict(wide=True, prompt="Count the cars. Count the counters.", svg=row(nc(group("car", 7, s=56, per=4)), TF_(7, 48), gap=40),
             work=fr("There are {B} cars."), a="7 cars, 7 counters"),
    ],
    wedo=[
        dict(wide=True, prompt="Draw 1 counter for each apple.", svg=set_and_frame("apple", 6), work=fr(NEED), a="6 counters: 5 on top, 1 below"),
        dict(prompt="Count all the dots. Write the number.", svg=dom(4, 5), work=fr(WRITE), a="9"),
        dict(prompt="Circle the ten frame that shows 9.", svg=lettered([TF_(8, 40), TF_(9, 40)], gap=40), a="B"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Draw 1 counter for each star.", svg=set_and_frame("star", 5), work=fr(NEED), a="5 counters: the top row"),
        dict(stars=1, prompt="How many counters? Write the number.", svg=TF_(3), work=fr(WRITE), a="3"),
        dict(stars=1, prompt="Circle the ten frame that shows 6.", svg=lettered([TF_(6, 40), TF_(4, 40)], gap=40), a="A"),
        dict(stars=2, prompt="Count all the dots. Write the number.", svg=dom(6, 3), work=fr(WRITE), a="9"),
        dict(stars=2, wide=True, prompt="Draw 1 counter for each ball.", svg=set_and_frame("ball", 8, per=4), work=fr(NEED), a="8 counters: 5 on top, 3 below"),
        dict(stars=2, prompt="Maha says the ten frame shows 7. Circle True or False.", svg=TF_(8), work=TF, a="False. It shows 8."),
        dict(stars=3, prompt="Count all the dots. Write the number.", svg=dom(5, 6), work=fr(WRITE), a="11"),
        dict(stars=3, prompt="There are 10 cookies. Is the ten frame full? Circle Yes or No.", svg=row(nc(group("cookie", 10, s=44, per=5)), TF_(10, 40), gap=30),
             work=TF.replace("True", "Yes").replace("False", "No"), a="Yes. 10 counters fill the ten frame."),
    ],
    exit=[
        dict(wide=True, prompt="There are 7 cars. Draw 7 counters.", svg=set_and_frame("car", 7, s=50, per=7, cell=54), a="7 counters: 5 on top, 2 below"),
        dict(wide=True, prompt="How many counters? Write the number.", svg=TF_(5, 48), work=fr(WRITE), a="5"),
    ],
)
L["student_intro"] = "In this lesson we will show objects with counters on a ten frame. 1 counter for each object."

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 1 · Step 4 · Represent objects"
L["guide_url"] = "https://drive.google.com/file/d/1hH4lgBS1ZdNFQwjgFaSMs7O_JwwDe_rw/view"
L["guide"] = guide(
    one="Objects can be represented by counters on a ten frame, 1 counter for each object, so the frame shows how many: “There are ___, so I need ___ counters.”",
    dnm="1 counter for each object: match them one to one. Fill the ten frame from the top left, top row first. The number of counters = the number of objects.",
    model="Real objects, then real counters on a ten frame; then the picture and a drawn frame.",
    avoid="Number words in writing (not yet). Counters scattered on the frame in no order.",
    strands=["counting (fluency)", "shape (last term)", "counting (last month)", "add (last week)"],
    checks=["What comes after 7: 8.", "Count 5 counters on a ten frame.", "Draw 4 counters."],
    gate="if children cannot count a set to 10 with 1 number for each object, stay here. Run the instructional assistant pre-teach: match 1 counter to each toy.",
    vocab=[("represent", "show the same number another way"), ("counter", "a small round piece we count with"), ("ten frame", "a box with 10 spaces in 2 rows")],
    words=["“How many ___ are there?”", "“How many counters do you need?”", "“Where do we start on the ten frame?”", "“How do you know it is the same number?”"],
    routine="Count the objects, put 1 counter for each, fill the frame from the top left, say “There are ___, so I need ___ counters.”",
    route=["Recap: count a set.", "Put 1 counter on each object, then move the counters to the ten frame.", "Fill the top row first, from the left.",
           "Read the frame: 5 on top and some more.", "Dominoes: count all the dots.", "We Do 1, partly worked: 3 counters are drawn for 7 cookies; students draw the last 4."],
    ido_watch=["<b>Skips a space on the frame:</b> “Start at the top left. Fill each space in order.”", "<b>Counts an object twice:</b> “Put a counter ON each one as you count.”"],
    talk="Partner A shows a number of cubes. Partner B puts 1 counter for each on a ten frame and says “There are ___, so I need ___ counters.” Swap.",
    wedo_watch=["<b>Counts only 1 half of the domino:</b> “Count ALL the dots, both sides.”", "<b>Picks the frame that looks fuller:</b> “Count the counters. 5 on top and how many more?”"],
    stuck="Put a real counter on top of each picture, then slide each counter onto the ten frame.",
    indep="Check every child's first ★ problem within 2 minutes. Counters and ten frames on every table. Read each question aloud.",
    skip="Protect: 1 counter for each object, fill the frame from the top left. Leave the dominoes and the ★★★ problems until matching is secure.",
    exits=["Draw 7 counters: fills the frame in order, 1 for each car.", "Frame shows 5: writes the numeral."],
    show="Show a frame with 8. “Maha says 7. True or false? How do you know?” (5 on top and 3 more: 8.)",
    stems="“There are ___ objects.” “I need ___ counters.” “5 on top and ___ more is ___.”",
    support="Counters, ten frames, toy cars and cubes, a domino set.",
)
finish_warm(L, WARM4, "Touch each star; trace the square's corners; use a number track; push the 2 groups of apples together.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: represent, counter and ten frame.",
                      point="Each sheep gets 1 counter, so the counters show the same number as the sheep: 5 sheep, 5 counters. The ten frame keeps the counters in order so we can see 5 at once.",
                      ell="Point to a sheep, then a counter: “1 sheep, 1 counter.” Students echo. Gesture “fill the top row” with a sweep.",
                      student="“There are 5 sheep. I need 5 counters.” Choral, partner, alone.",
                      tier2="Put a real counter on each sheep picture, then slide them onto a ten frame one by one.",
                      watch="Scattering counters on the frame. Response: “Start at the top left. Fill in order.”")

TFK = lambda n: {"k": "tenframe", "count": n}
OB = lambda kind, n: {"k": "objects", "items": [dict(kind=kind, n=n)]}
CT = lambda n: {"k": "counters", "n": n}
DOT = lambda a, b: {"k": "dotcards", "n": a + b, "layout": "domino", "parts": [a, b]}
attach(L, {
    "prereq": [
        N("In this problem we find the number after 7.", "Counting on: after 7 comes 8.", ["Read 5, 6, 7.", "Say the next number: 8.", "Write 8."],
          "Frame: “After 7 comes 8.”", "Count on a number track.", "Writing 6. Response: “After means the next number.”", tools=[{"k": "numbertrack", "from": 1, "to": 10}]),
        N("In this problem we count counters on a ten frame.", "The top row is full: 5.", ["Touch each counter.", "Count: 5.", "Write 5."], "Frame: “There are 5 counters.”",
          "Touch each one.", "Counting the empty spaces. Response: “Count only the counters.”", tools=[TFK(5)]),
        N("In this problem we draw counters.", "4 counters: 1 circle for each number we say.", ["Say 1, draw 1.", "Keep going to 4."], "Frame: “I drew 4 counters.”",
          "Count aloud as you draw.", "Drawing 5. Response: “Count them. Stop at 4.”", stuck="Gate: if counting a set is not secure, run the instructional assistant pre-teach first.", tools=[CT(4)]),
    ],
    "ido": [
        N("In this problem we draw 1 counter for each bird.", "1 bird, 1 counter: the counters show the same number as the birds, 4.",
          ["Point to a bird. Draw 1 counter.", "Start at the top left.", "Do the next bird.", "Count: 4."], "Frame: “There are 4 birds. I need 4 counters.”",
          "Put a real counter on each bird first.", "Drawing more counters than birds. Response: “1 counter for each bird. Check each one.”",
          say="“How many counters do you need?”", tools=[OB("teddy", 4), TFK(4)]),
        N("In this problem we count cars and counters.", "7 cars and 7 counters: the same number. The frame shows 5 on top and 2 more.",
          ["Count the cars: 7.", "Count the counters: 5 and 2 more is 7.", "They match."], "Frame: “There are 7 cars. There are 7 counters.”",
          "Touch a car, then a counter.", "Counting 6. Response: “Touch each one once.”", say="“How do you know it is the same number?”", tools=[OB("car", 7), TFK(7)]),
    ],
    "wedo": [
        N("In this problem we show 6 apples.", "1 counter for each apple: 6 counters, 5 on top and 1 below.", ["Count the apples: 6.", "Fill the top row: 5.", "1 more below: 6."],
          "Frame: “There are 6 apples. I need 6 counters.”", "Put real counters on the apples first.", "Starting the bottom row first. Response: “Top row first.”", tools=[OB("apple", 6), TFK(6)]),
        N("In this problem we count a domino.", "Count all the dots on both halves: 4 and 5 is 9.", ["Count the left half: 4.", "Count on the right half: 5, 6, 7, 8, 9.", "Write 9."],
          "Frame: “There are 9 dots.”", "Put a counter on each dot.", "Counting 1 half. Response: “Count ALL the dots.”", tools=[DOT(4, 5)]),
        N("In this problem we find the frame that shows 9.", "A has 5 and 3 (8); B has 5 and 4 (9).", ["Count frame A.", "Count frame B.", "Circle 9."],
          "Frame: “Frame B shows 9.”", "Count the empty spaces: 1 empty means 9.", "Circling A. Response: “Count the counters in A.”", tools=[TFK(9)]),
    ],
    "youdo": [
        N("In this problem we draw 1 counter for each star.", "★ 5 stars, 5 counters: the top row.", ["Count the stars.", "Draw 1 counter for each.", "Start at the top left."],
          "Frame: “I need 5 counters.”", "Put real counters on the stars.", "Drawing 6. Response: “1 for each star.”", tell="“1 counter for each star.”", tools=[OB("star", 5), TFK(5)]),
        N("In this problem we write the number.", "★ 3 counters.", ["Touch each counter.", "Write 3."], "Frame: “There are 3 counters.”", "Touch each one.",
          "Writing 7 (the empty spaces). Response: “Count the counters, not the spaces.”", tell="“Count the counters only.”", tools=[TFK(3)]),
        N("In this problem we find the frame that shows 6.", "★ A is 5 and 1: 6. B is 4.", ["Count A.", "Count B.", "Circle 6."], "Frame: “Frame A shows 6.”",
          "Count each one.", "Circling B. Response: “Is the top row full in B?”", tell="“Count each frame.”", tools=[TFK(6)]),
        N("In this problem we count a domino.", "★★ 6 and 3: 9 dots.", ["Count the left: 6.", "Count on: 7, 8, 9.", "Write 9."], "Frame: “There are 9 dots.”",
          "Touch each dot.", "Writing 6. Response: “Both halves.”", tell="“Count both halves.”", tools=[DOT(6, 3)]),
        N("In this problem we show 8 balls.", "★★ 8 counters: 5 on top, 3 below.", ["Count the balls: 8.", "Fill the top row.", "3 more below."], "Frame: “I need 8 counters.”",
          "Cross off each ball as you draw.", "Drawing 7. Response: “Cross off each ball.”", tell="“Cross off each ball as you draw.”", tools=[OB("ball", 8), TFK(8)]),
        N("In this problem we check what Maha says.", "★★ 5 on top and 3 below: 8, not 7.", ["Count the top: 5.", "Count on: 6, 7, 8.", "Circle False."], "Teach True = right, False = not right.",
          "Touch each counter.", "Circling True. Response: “Count them all.”", tell="“Count every counter.”", tools=[TFK(8)]),
        N("In this problem we count a big domino.", "★★★ 5 and 6: 11 dots.", ["Count the left: 5.", "Count on: 6, 7, 8, 9, 10, 11.", "Write 11."], "Frame: “There are 11 dots.”",
          "Put a counter on each dot.", "Writing 10. Response: “Keep counting past 10.”", tell="“Count on past 10.”", reveals="Counts past 10. Skip if overloaded.", tools=[{"k": "tenframe", "count": 5, "count2": 6, "frames": 2}]),
        N("In this problem we check if the frame is full.", "★★★ 10 cookies, 10 counters: a full ten frame.", ["Count the cookies: 10.", "Count the counters: 10.", "Circle Yes."],
          "Frame: “The ten frame is full. There are 10.”", "Put a counter on each cookie.", "Circling No. Response: “Is there an empty space?”",
          tell="“A full ten frame is 10.”", reveals="Knows a full frame is 10. Skip if overloaded.", tools=[CT(10), TFK(10)]),
    ],
    "exit": [
        N("In this problem we draw 7 counters.", "7 counters: 5 on top, 2 below.", ["Fill the top row.", "2 more below."], "Read the question aloud.", "Read aloud.",
          "Scattered counters. Note it; reteach top left.", reveals="Represents 7 on a ten frame.", tools=[OB("car", 7), TFK(7)]),
        N("In this problem we write the number.", "5.", ["Count the counters."], "Read the question aloud.", "Read aloud.",
          "Writing 10. Note it for tomorrow.", reveals="Writes the numeral for a set.", tools=[TFK(5)]),
    ],
})

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False

# R7 (page cap: K pictures stay full size, so the I Do model is on the slides only)
L["ido"][0]["sheet"] = False

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw7)
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


NT = lambda a, b, **k: {"k": "numbertrack", "from": a, "to": b, **k}
add_support(L, {
    "prereq": [
        S(["Build cube towers of 5, 6 and 7 in a row.", "Build the next tower: 1 more cube. Count: 8."], ["Draw the track 5, 6, 7, ___.", "Jump a finger on 1 box: 8."],
          "“After 7 comes 8. Each number is 1 more.”", [NT(5, 8, hide=[8], marker=7)]),
        S(["Put 5 counters on a ten frame, top row.", "Touch each counter and count: 5."], ["Draw a ten frame. Draw 5 dots on the top row.", "Check off each dot as you count."],
          "“A full top row is 5.”", [TFK(5)]),
        S(["Put out 4 counters, 1 at a time: 1, 2, 3, 4.", "Stop at 4."], ["Draw 1 circle for each number you say.", "Stop at 4. Count the circles."],
          "“1 circle for each number. The last number is 4.”", [CT(4), {"k": "dotcards", "n": 4, "layout": "line"}]),
    ],
    "ido": [
        S(["Put 1 counter on each of 4 birds.", "Slide each counter to the ten frame, top left first.", "Count the counters: 4."], ["Draw a line from each bird to a box in the frame.", "Fill the top row from the left."],
          "“1 bird, 1 counter. The counters show the same number: 4.”", [OB("teddy", 4), TFK(4)]),
        S(["Put 1 counter on each of 7 toy cars.", "Move the counters to a ten frame: 5 on top, 2 below.", "Count both: 7 and 7."], ["Draw 7 dots for the cars.", "Draw a ten frame with 5 on top and 2 below."],
          "“7 cars, 7 counters: the same number.”", [OB("car", 7), TFK(7)]),
    ],
    "wedo": [
        S(["Put 1 counter on each of 6 apples.", "Move them to the ten frame: top row first.", "5 on top, 1 below: 6."], ["Draw a ten frame.", "Draw 5 dots on top, then 1 below. Count: 6."],
          "“The top row is 5. 1 more is 6.”", [OB("apple", 6), TFK(6)]),
        S(["Put a counter on each dot of the domino: 4 and 5.", "Count them all: 9."], ["Draw the domino 4 | 5.", "Count on from 4: 5, 6, 7, 8, 9."],
          "“Count both halves. 4 and 5 more is 9.”", [DOT(4, 5)]),
        S(["Make 8 and 9 on two ten frames with counters.", "Count each. Which has 9?"], ["Draw both frames.", "Ring the empty spaces: 9 has 1 empty space."],
          "“A full frame is 10. 1 empty space means 9.”", [TFK(9), TFK(8)]),
    ],
    "youdo": [
        S(["Put 1 counter on each star.", "Slide them to the top row: 5."], ["Draw a line from each star to a box.", "Count the dots: 5."], "“5 stars, 5 counters: the top row.”", [OB("star", 5), TFK(5)]),
        S(["Copy the frame with 3 counters.", "Touch each counter: 1, 2, 3."], ["Draw 3 dots in a row.", "Check off each dot as you count."], "“Count the counters, not the empty spaces.”", [TFK(3)]),
        S(["Make 6 and 4 on two ten frames.", "Count each frame."], ["Draw both frames.", "Ring the frame with a full top row and 1 more: 6."], "“5 and 1 more is 6.”", [TFK(6), TFK(4)]),
        S(["Put a counter on each dot: 6 and 3.", "Count on from 6: 7, 8, 9."], ["Draw the domino 6 | 3.", "Count on from 6: 7, 8, 9."], "“Start at 6. Count on 3 more: 9.”", [DOT(6, 3)]),
        S(["Put 1 counter on each of 8 balls.", "Move them to the frame: 5 on top, 3 below."], ["Draw a ten frame.", "Draw 5 dots on top and 3 below. Count: 8."], "“5 and 3 more is 8.”", [OB("ball", 8), TFK(8)]),
        S(["Copy the frame: 5 on top, 3 below.", "Count all: 8. Maha said 7."], ["Draw the frame.", "Number each dot 1 to 8."], "“There are 8 counters, not 7. Maha is wrong.”", [TFK(8)]),
        S(["Put a counter on each dot: 5 and 6.", "Fill one ten frame, then start a new one.", "10 and 1 more: 11."], ["Draw the domino 5 | 6.", "Count on from 5: 6, 7, 8, 9, 10, 11."],
          "“Keep counting past 10: 11.”", [{"k": "tenframe", "count": 10, "count2": 1, "frames": 2}]),
        S(["Put 1 counter for each of 10 cookies.", "Fill the ten frame. Is there an empty space?"], ["Draw a ten frame.", "Draw a dot for each cookie. No space is left."], "“10 fills the ten frame. It is full.”", [CT(10), TFK(10)]),
    ],
    "exit": [
        S(["Put 7 counters on a ten frame.", "Fill the top row, then 2 below."], ["Draw 5 dots on top and 2 below.", "Count: 7."], "“1 counter for each car: 7.”", [OB("car", 7), TFK(7)]),
        S(["Copy the frame with 5 counters.", "Touch and count: 5."], ["Draw a full top row of 5 dots.", "Count: 5."], "“A full top row is 5.”", [TFK(5)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count stars.", steps=["Touch each star.", "Say one number for each star.", "Write the last number: 7."],
        point="The last number we say tells how many: 7.", ell="Frame: “There are 7 stars.”", tier2="Put a counter on each star as you count.",
        watch="Counting a star twice. Response: “Touch each star once.”", tools=[{"k": "objects", "kind": "star", "n": 7}],
        support=S(["Put 7 counters in a line.", "Move each one as you count: 1 to 7."], ["Draw 7 dots.", "Check off each dot as you count."], "“The last number tells how many.”",
                  [{"k": "objects", "kind": "star", "n": 7}, TFK(7)])),
    _gd(intro="In this box we count the corners of a square.", steps=["Put a finger on 1 corner.", "Go around the square. Count each corner.", "Write 4."],
        point="A square has 4 corners, where 2 sides meet.", ell="Frame: “A square has 4 corners.”", tier2="Hold a square block. Touch each corner.",
        watch="Counting a corner twice. Response: “Start at the dot. Stop when you get back.”", tools=[{"k": "shapes2d", "shape": "square", "show": ["vertices"]}],
        support=S(["Hold a square block.", "Put a sticker on each corner. Count: 4."], ["Draw a square.", "Dot each corner. Count the dots: 4."], "“Each corner is where 2 sides meet.”",
                  [{"k": "shapes2d", "shape": "square", "show": ["vertices"]}])),
    _gd(intro="In this box we count on from 14.", steps=["Read 14, 15, 16.", "Say the next number.", "Write 17."],
        point="When we count, each number is 1 more: after 16 comes 17.", ell="Frame: “After 16 comes 17.”", tier2="Point along a number track from 14.",
        watch="Writing 71. Response: “1 ten and 7 ones: write 1 first, then 7.”", tools=[NT(14, 17, hide=[17], marker=16)],
        support=S(["Build towers of 14, 15, 16 cubes (10 and some more).", "Add 1 cube: 17."], ["Draw the track 14, 15, 16, ___.", "Jump on 1 box: 17."], "“Each step on is 1 more.”",
                  [NT(14, 17, hide=[17], marker=16)])),
    _gd(intro="In this box we count 2 groups of apples.", steps=["Count the 3 apples.", "Count on the 2 apples: 4, 5.", "Write 5."],
        point="When we put 2 groups together, we count them all: 3 and 2 is 5.", ell="Frame: “3 and 2 is 5.”", tier2="Push 3 counters and 2 counters together. Count.",
        watch="Writing 3 or 2. Response: “Count them all.”", tools=[{"k": "objects", "kind": "apple", "n": 5}],
        support=S(["Put 3 counters and 2 counters.", "Push them together. Count all: 5."], ["Draw 3 dots and 2 dots.", "Ring them all. Count: 5."], "“Put them together and count them all.”",
                  [{"k": "objects", "items": [{"kind": "apple", "n": 3, "color": "red"}, {"kind": "apple", "n": 2, "color": "green"}]}, {"k": "dotcards", "n": 5, "parts": [3, 2]}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Showing objects with counters on a ten frame: the ten frame (the lesson's model: fill the top row from the left, 5
# and some more) first; the objects themselves counted one to one (planned countmat: each tapped once, the last number
# says how many; built picture counters stand in) second; one counter matched to each object (planned matchline) or the
# dot card / quick look third.
from lessons import set_best, set_support_tools  # noqa: E402
TF = lambda n, **k: dict({"k": "tenframe", "count": n}, **k)
CM = lambda n, kind="cube", layout="line": {"k": "countmat", "n": n, "kind": kind, "layout": layout}
OB = lambda kind, n: {"k": "objects", "items": [{"kind": kind, "n": n}]}
ML = lambda n, kind: {"k": "matchline", "a": n, "b": n, "kind_a": kind, "kind_b": "counter", "spread": "even"}
REP = lambda n, kind: [TF(n), OB(kind, n), ML(n, kind)]
set_best(L, {
    "warm": [
        [CM(7, "star", "scatter"), {"k": "objects", "kind": "star", "n": 7}, TF(7)],
        [{"k": "shapes2d", "shape": "square", "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}],
        [{"k": "numbertrack", "from": 14, "to": 17, "hide": [17], "marker": 16}, TF(16, frames=2), {"k": "cube", "towers": [14, 15, 16, 17]}],
        [{"k": "objects", "items": [{"kind": "apple", "n": 3, "color": "red"}, {"kind": "apple", "n": 2, "color": "green"}]}, {"k": "dotcards", "n": 5, "layout": "dice", "parts": [3, 2]}, TF(3, count2=2)],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 5, "to": 8, "hide": [8], "marker": 7}, {"k": "cube", "towers": [5, 6, 7, 8]}, {"k": "numcards", "from": 5, "to": 8, "hide": [8]}],
        [TF(5), {"k": "flashdots", "n": 5, "style": "tenframe", "seconds": 2}, {"k": "fingers", "n": 5}],
        [CM(4, "counter"), {"k": "counters", "n": 4}, {"k": "dotcards", "n": 4, "layout": "line"}],
    ],
    "ido": [REP(4, "bird"), [OB("car", 7), TF(7), ML(7, "car")]],
    "wedo": [
        REP(6, "apple"),
        [{"k": "dotcards", "n": 9, "layout": "domino", "parts": [4, 5]}, TF(4, count2=5), CM(9, "counter", "scatter")],
        [TF(9), TF(8), {"k": "matchline", "a": 9, "b": 8, "kind_a": "counter", "kind_b": "counter", "spread": "even"}],
    ],
    "youdo": [
        REP(5, "star"),
        [TF(3), {"k": "flashdots", "n": 3, "style": "tenframe", "seconds": 2}, {"k": "fingers", "n": 3}],
        [TF(6), TF(4), {"k": "matchline", "a": 6, "b": 4, "kind_a": "counter", "kind_b": "counter", "spread": "even"}],
        [{"k": "dotcards", "n": 9, "layout": "domino", "parts": [6, 3]}, TF(6, count2=3), CM(9, "counter", "scatter")],
        REP(8, "ball"),
        [TF(8), CM(8, "counter", "array"), {"k": "fingers", "n": 8}],
        [TF(5, count2=6, frames=2), TF(10, count2=1, frames=2), CM(11, "counter", "scatter")],
        [TF(10), ML(10, "cookie"), {"k": "counters", "n": 10, "rows": 5}],
    ],
    "exit": [REP(7, "car"), [TF(5), {"k": "fingers", "n": 5}, {"k": "dotcards", "n": 5, "layout": "frame"}]],
})
set_support_tools(L, {
    "warm": [
        ({"k": "counters", "n": 7, "rows": 7}, CM(7, "star", "scatter")),
        ({"k": "shapes2d", "shape": "square", "show": ["vertices"]}, {"k": "shapes2d", "shape": "square", "show": ["vertices"]}),
        ({"k": "cube", "towers": [14, 15, 16]}, {"k": "numbertrack", "from": 14, "to": 17, "hide": [17]}),
        ({"k": "counters", "n": 5, "rows": 5}, {"k": "dotcards", "n": 5, "layout": "line", "parts": [3, 2]}),
    ],
    "prereq": [({"k": "cube", "towers": [5, 6, 7]}, {"k": "numbertrack", "from": 5, "to": 8, "hide": [8]}), (TF(5), TF(5)), ({"k": "counters", "n": 4}, {"k": "dotcards", "n": 4, "layout": "line"})],
    "ido": [(ML(4, "bird"), TF(4)), (ML(7, "car"), TF(7))],
    "wedo": [(ML(6, "apple"), TF(6)), (CM(9, "counter", "scatter"), {"k": "dotcards", "n": 9, "layout": "domino", "parts": [4, 5]}), ([TF(8), TF(9)], [TF(9), TF(8)])],
    "youdo": [(ML(5, "star"), TF(5)), (TF(3), {"k": "dotcards", "n": 3, "layout": "line"}), ([TF(6), TF(4)], [TF(6), TF(4)]), (CM(9, "counter", "scatter"), {"k": "dotcards", "n": 9, "layout": "domino", "parts": [6, 3]}),
              (ML(8, "ball"), TF(8)), (TF(8), CM(8, "counter", "array")), (TF(10, count2=1, frames=2), TF(5, count2=6, frames=2)), (ML(10, "cookie"), TF(10))],
    "exit": [(TF(7), TF(7)), (TF(5), TF(5))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stars with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'countmat', 'n': 7, 'kind': 'star', 'layout': 'scatter'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many corners with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['vertices']}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[16, 17, 18], answer=17, correct_when='Points to or taps 17: 17', tool={'k': 'numbertrack', 'from': 14, 'to': 17, 'hide': [17], 'marker': 16}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 3, 'color': 'red'}, {'kind': 'apple', 'n': 2, 'color': 'green'}]}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[7, 8, 9], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'numbertrack', 'from': 5, 'to': 8, 'hide': [8], 'marker': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 5}),
        dict(mode='build', prompt='Put 4 counters.', correct_when='Builds it: 4 counters drawn', tool={'k': 'countmat', 'n': 4, 'kind': 'counter', 'layout': 'line'}),
    ],
    "ido": [
        dict(mode='build', prompt='Put 1 counter for each bird.', correct_when='Builds it: 4 counters (top row, from the left)', tool={'k': 'tenframe', 'count': 4}),
        dict(mode='say', prompt='Count out loud.', frame='7 cars, ___ counters', correct_when='Says it (or points while the adult says it): 7 cars, 7 counters', tool={'k': 'objects', 'items': [{'kind': 'car', 'n': 7}]}),
    ],
    "wedo": [
        dict(mode='build', prompt='Put 1 counter for each apple.', correct_when='Builds it: 6 counters: 5 on top, 1 below', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'dotcards', 'n': 9, 'layout': 'domino', 'parts': [4, 5]}),
        dict(mode='point', prompt='Point to the ten frame that shows 9.', at=2, correct_when='Points to B', tool={'k': 'tenframe', 'count': 9}),
    ],
    "youdo": [
        dict(mode='build', prompt='Put 1 counter for each star.', correct_when='Builds it: 5 counters: the top row', tool={'k': 'tenframe', 'count': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 3}),
        dict(mode='point', prompt='Point to the ten frame that shows 6.', at=1, correct_when='Points to A', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'dotcards', 'n': 9, 'layout': 'domino', 'parts': [6, 3]}),
        dict(mode='build', prompt='Put 1 counter for each ball.', correct_when='Builds it: 8 counters: 5 on top, 3 below', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Maha right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. It shows 8.', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[10, 11, 12], answer=11, correct_when='Shows the 11 card: 11', tool={'k': 'tenframe', 'count': 5, 'count2': 6, 'frames': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the ten frame full?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. 10 counters fill the ten frame.', tool={'k': 'tenframe', 'count': 10}),
    ],
    "exit": [
        dict(mode='build', prompt='Put 7 counters.', correct_when='Builds it: 7 counters: 5 on top, 2 below', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 5}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402
# decision 7: a partly worked We Do 1 (the I Do 1 type): 3 counters are already drawn for the first 3 cookies; students draw the last 4
add_problem(L, "wedo", dict(wide=True, prompt="Draw 1 counter for each cookie.", svg=W(svg.stack(nc(group("cookie", 7, s=50, per=4)), tfn(3, cell=50, frames=1), gap=22)),
                            work=fr("3 counters are done.") + fr("I need {B} counters in all."), a="7 counters: 5 on top, 2 below",
                            notes="Partly worked: 3 counters are drawn for the first 3 cookies. Students draw the last 4 and write 7."),
            dict(intro="In this problem we finish the last step.", point="7 cookies need 7 counters. 3 are drawn, so 4 more: 2 to finish the top row and 2 below.",
                 steps=["Count the 3 counters that are done: 1 counter for each of 3 cookies.", "Point to the next cookie. Draw 1 counter. Keep going to the last cookie.", "Count all the counters: 7. Write 7."],
                 say="“3 counters are done. Draw 1 counter for each cookie that is left.”", student="“There are 7 cookies. I need 7 counters.”",
                 ell="Frame: “There are 7 cookies. I need 7 counters.”", tier2="Put a real counter on each cookie first.",
                 watch="Writing 4 (only the new counters). Response: “Count all the counters, the old ones too.”",
                 stuck="Reteach the prerequisite: 1 counter for each object. Put a real counter on each cookie, then slide them onto a ten frame.", tools=[OB("cookie", 7), TFK(7)]),
            S(["Put a real counter on each cookie.", "Slide 3 onto the ten frame: they are done.", "Slide the other 4: fill the top row, then 2 below."], ["Cross off a cookie for each counter you draw.", "Count all the counters: 7."],
              "“1 cookie, 1 counter. 5 on top and 2 more is 7.”", [OB("cookie", 7), TFK(7)]),
            best=REP(7, "cookie"), tools=(ML(7, "cookie"), TF(7)),
            nopencil=dict(mode='build', prompt='Put 1 counter for each cookie on the ten frame.', correct_when='Builds it: 7 counters: 5 on top, 2 below', tool={'k': 'tenframe', 'count': 3}), at=0)
# decision 7: 3 ★ problems of one type in a row (how many counters? write the number): 3, and new 7 and 4. Draw 1 counter for each star follows.
move(L, "youdo", 1, 0)
for _at, _n in ((1, 7), (2, 4)):
    add_problem(L, "youdo", dict(stars=1, prompt="How many counters? Write the number.", svg=TF_(_n), work=fr(WRITE), a=str(_n)),
                dict(intro="In this problem we write the number.", point=f"★ {_n} counters." + (" 5 on top and 2 more." if _n == 7 else " The top row is not full."),
                     steps=["Touch each counter.", f"Write {_n}."], tell="“Count the counters only.”", ell=f"Frame: “There are {_n} counters.”", tier2="Touch each one.",
                     watch=f"Writing {10 - _n} (the empty spaces). Response: “Count the counters, not the spaces.”",
                     stuck="Reteach the prerequisite: count with 1 touch for each object. Put a finger on each counter and say 1 number.", tools=[TFK(_n)]),
                S([f"Put {_n} real counters on a ten frame, top row first.", "Touch each one and count."], ["Cross each counter as you count.", f"Write {_n}."],
                  f"“The last number tells how many: {_n}.”", [TFK(_n)]),
                best=[TF(_n), {"k": "flashdots", "n": _n, "style": "tenframe", "seconds": 2}, {"k": "fingers", "n": _n}], tools=(TF(_n), {"k": "dotcards", "n": _n, "layout": "line"}),
                nopencil=dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[_n - 1, _n, _n + 1], answer=_n,
                              correct_when=f'Shows {_n} (fingers or the {_n} card): {_n}', tool={'k': 'tenframe', 'count': _n}), at=_at)
_C = "Reteach the prerequisite: count with 1 touch for each object. Put a finger on each counter and say 1 number."
_M = "Reteach the prerequisite: 1 counter for each object. Put a real counter on each picture, then slide them onto a ten frame."
_F = "Reteach the prerequisite: 5 on top. Fill the top row of a ten frame with real counters and say 5, then count on."
_D = "Reteach the prerequisite: count on. Count the left half of the domino, then keep counting on the right half."
fill_teacher(L, {
    "prereq": [("“5, 6, 7. What comes next?”", "Reteach the prerequisite: count to 10. Walk along a number track and say each number."),
               ("“Touch each counter. How many?”", _C), ("“Say 1, draw 1. Stop at 4.”", None)],
    "ido": [(None, _M), (None, _F)],
    "wedo": [(None, None), ("“How many apples? Fill the top row first.”", _M), ("“Count all the dots, both halves.”", _D), ("“Count each frame. Which shows 9?”", _F)],
    "youdo": [(None, _C), (None, None), (None, None), (None, _M), (None, _F), (None, _D), (None, _M), (None, _F), (None, _D),
              (None, "Reteach the prerequisite: a full ten frame is 10. Fill a frame with real counters and count them.")],
    "exit": [("“Read it yourself. Fill the top row first.”", _M), ("“Read it yourself. Write the number.”", _C)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "How many counters? Write the number." problems
