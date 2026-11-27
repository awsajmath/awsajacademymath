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
        dict(stars=2, prompt="Tiny says the ten frame shows 7. Circle True or False.", svg=TF_(8), work=TF, a="False. It shows 8."),
        dict(stars=3, prompt="Count all the dots. Write the number.", svg=dom(5, 6), work=fr(WRITE), a="11"),
        dict(stars=3, prompt="There are 10 cookies. Is the ten frame full? Circle Yes or No.", svg=row(nc(group("cookie", 10, s=44, per=5)), TF_(10, 40), gap=30),
             work=TF.replace("True", "Yes").replace("False", "No"), a="Yes. 10 counters fill the ten frame."),
    ],
    exit=[
        dict(wide=True, prompt="There are 7 cars. Draw 7 counters.", svg=EMPTY(54), a="7 counters: 5 on top, 2 below"),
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
    gate="if children cannot count a set to 10 with 1 number for each object, stay here. Run the TA pre-teach: match 1 counter to each toy.",
    vocab=[("represent", "show the same number another way"), ("counter", "a small round piece we count with"), ("ten frame", "a box with 10 spaces in 2 rows")],
    words=["“How many ___ are there?”", "“How many counters do you need?”", "“Where do we start on the ten frame?”", "“How do you know it is the same number?”"],
    routine="Count the objects, put 1 counter for each, fill the frame from the top left, say “There are ___, so I need ___ counters.”",
    route=["Recap: count a set.", "Put 1 counter on each object, then move the counters to the ten frame.", "Fill the top row first, from the left.",
           "Read the frame: 5 on top and some more.", "Dominoes: count all the dots."],
    ido_watch=["<b>Skips a space on the frame:</b> “Start at the top left. Fill each space in order.”", "<b>Counts an object twice:</b> “Put a counter ON each one as you count.”"],
    talk="Partner A shows a number of cubes. Partner B puts 1 counter for each on a ten frame and says “There are ___, so I need ___ counters.” Swap.",
    wedo_watch=["<b>Counts only 1 half of the domino:</b> “Count ALL the dots, both sides.”", "<b>Picks the frame that looks fuller:</b> “Count the counters. 5 on top and how many more?”"],
    stuck="Put a real counter on top of each picture, then slide each counter onto the ten frame.",
    indep="Check every child's first ★ problem within 2 minutes. Counters and ten frames on every table. Read each question aloud.",
    skip="Protect: 1 counter for each object, fill the frame from the top left. Leave the dominoes and the ★★★ problems until matching is secure.",
    exits=["Draw 7 counters: fills the frame in order, 1 for each car.", "Frame shows 5: writes the numeral."],
    show="Show a frame with 8. “Tiny says 7. True or false? How do you know?” (5 on top and 3 more: 8.)",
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
          "Count aloud as you draw.", "Drawing 5. Response: “Count them. Stop at 4.”", stuck="Gate: if counting a set is not secure, run the TA pre-teach first.", tools=[CT(4)]),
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
        N("In this problem we check what Tiny says.", "★★ 5 on top and 3 below: 8, not 7.", ["Count the top: 5.", "Count on: 6, 7, 8.", "Circle False."], "Teach True = right, False = not right.",
          "Touch each counter.", "Circling True. Response: “Count them all.”", tell="“Count every counter.”", tools=[TFK(8)]),
        N("In this problem we count a big domino.", "★★★ 5 and 6: 11 dots.", ["Count the left: 5.", "Count on: 6, 7, 8, 9, 10, 11.", "Write 11."], "Frame: “There are 11 dots.”",
          "Put a counter on each dot.", "Writing 10. Response: “Keep counting past 10.”", tell="“Count on past 10.”", reveals="Counts past 10. Skip if overloaded.", tools=[DOT(5, 6)]),
        N("In this problem we check if the frame is full.", "★★★ 10 cookies, 10 counters: a full ten frame.", ["Count the cookies: 10.", "Count the counters: 10.", "Circle Yes."],
          "Frame: “The ten frame is full. There are 10.”", "Put a counter on each cookie.", "Circling No. Response: “Is there an empty space?”",
          tell="“A full ten frame is 10.”", reveals="Knows a full frame is 10. Skip if overloaded.", tools=[OB("cookie", 10), TFK(10)]),
    ],
    "exit": [
        N("In this problem we draw 7 counters.", "7 counters: 5 on top, 2 below.", ["Fill the top row.", "2 more below."], "Read the question aloud.", "Read aloud.",
          "Scattered counters. Note it; reteach top left.", reveals="Represents 7 on a ten frame."),
        N("In this problem we write the number.", "5.", ["Count the counters."], "Read the question aloud.", "Read aloud.",
          "Writing 10. Note it for tomorrow.", reveals="Writes the numeral for a set."),
    ],
})

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False

# R7 (page cap: K pictures stay full size, so the I Do model is on the slides only)
L["ido"][0]["sheet"] = False
