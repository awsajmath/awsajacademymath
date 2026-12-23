"""Kindergarten · Heavier and lighter (support block).
Sources: WRM Y1 Spring Block 5 (Mass and volume) Step 1 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). A balance scale compares mass: the heavier side goes down, the lighter side
goes up, a level scale means the same mass. Bigger is not always heavier. No grams yet. CCSS test type added
(gaps_by_lesson.md, MD Q1/Q2): "Circle all the words for the ___" (heavy, light, large, small), in You Do and the
exit ticket. Pictures are our own: a balance scale with everyday objects. Year build yb38 (24 Nov)."""
from defs._yb38 import (N, attach, finish_warm, guide, gd, vis, big, fr, choices, pick, TF, wq, Wm, nc, labeled, towers,
                        balance, pics, thing, two_rows, domino, group, svg)
from defs._k_w09 import trk

HL = '<p class="frame">' + pick("heavier", "lighter") + '</p>'
SAME = '<p class="frame">' + pick("the same", "not the same") + '</p>'
WORDS = '<p class="frame">' + pick("heavy", "light", "large", "small") + '</p>'


def one(kind, s=150):
    return nc(svg._svg(s + 20, s + 10, thing(kind, (s + 20) / 2, s + 4, s)))


WARM4 = [
    Wm(wq("Add.", domino(2, 2), "2 + 2 = {B}"), "4", "2 + 2 = ___", "Add within 5", "fluency"),
    Wm(wq("What comes next?", trk([47, 48, 49, None], cell=64, h=60, fs=30)), "50", "47, 48, 49, ___", "Count to 50", "last term"),
    Wm(wq("Count. Cross out 1.", group("ball", 6, s=46, per=3), "6 − 1 = {B}"), "5", "6 balls. Cross out 1. 6 − 1 = ___", "Subtract", "last month"),
    Wm(wq("Find the difference.", towers(7, 4, s=26, nums=True), "{B}"), "3", "7 cubes and 4 cubes. The difference is ___.", "Difference", "last week"),
]

L = dict(
    id="K_Heavier_and_lighter", warm_h=30, check_h=48,
    tools=["scale", "objects", "cube"],
    grade="Kindergarten",
    title="Heavier and lighter",
    ican="I can use a balance scale. I can say which is heavier and which is lighter.",
    ccss="K.MD.A.1, K.MD.A.2 (readiness)",
    wrm="WRM Year 1 · Spring Block 5 · Step 1",
    prereq=[
        dict(q=wq("Circle the heavy one.", pics(["melon", "clip"], s=80)), a="A (the melon)", slide="Which one is heavy: the melon or the paper clip?"),
        dict(q=wq("Circle the row with more.", two_rows(5, 3, r=16, gap=40)) + '<p class="frame">' + pick("red", "blue") + '</p>', a="red", slide="Which row has more: red or blue?"),
        dict(q=wq("Circle the light one.", pics(["book", "pencil"], s=80)), a="B (the pencil)", slide="Which one is light: the book or the pencil?"),
    ],
    intro=dict(
        vocab=[("heavier", "has more mass: goes down"), ("lighter", "has less mass: goes up"), ("balance scale", "the tool that tips to the heavier side")],
        svg=balance("apple", "sweet", "left", s=86),
        rule="The heavier side goes down. The lighter side goes up. Level means the same.",
        stem="The ___ is heavier than the ___. The ___ is lighter.",
    ),
    ido=[
        dict(prompt="Circle the heavier one.", svg=balance("apple", "sweet", "left"), work=choices(["apple", "sweet"]), a="the apple",
             notes="The apple side went down, so the apple is heavier."),
        dict(prompt="Circle the lighter one.", svg=balance("book", "pencil", "left"), work=choices(["book", "pencil"]), a="the pencil",
             notes="The pencil side went up, so the pencil is lighter."),
        dict(prompt="The scale is level. Circle the words.", svg=balance(["cube", "cube"], ["cube", "cube"], "level"), work=SAME, a="the same",
             notes="Level: neither side went down. They have the same mass."),
    ],
    wedo=[
        dict(prompt="Circle the heavier one.", svg=balance("can", "melon", "right"), work=choices(["can", "melon"]), a="the melon"),
        dict(prompt="Majid says: “The balloon is heavier. It is bigger.” Circle True or False.", svg=balance("balloon", "can", "right"),
             work=TF, a="False. The can side went down: the can is heavier."),
        dict(prompt="Majid says: “The ball is heavier. It is higher.” Circle True or False.", svg=balance("bottle", "ball", "left"),
             work=TF, a="False. The ball is higher, so it is lighter."),
        dict(prompt="Circle all the words for the car.", svg=one("car"), work=WORDS, a="heavy, large"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the heavier one.", svg=balance("book", "clip", "left"), work=choices(["book", "clip"]), a="the book"),
        dict(stars=1, prompt="Circle the lighter one.", svg=balance("bucket", "spoon", "left"), work=choices(["bucket", "spoon"]), a="the spoon"),
        dict(stars=1, prompt="The scale is level. Circle the words.", svg=balance(["cube", "cube", "cube"], ["cube", "cube", "cube"], "level"),
             work=SAME, a="the same"),
        dict(stars=2, prompt="Circle the word.", svg=balance("car", "ball", "left"),
             work='<p class="frame">The car is ' + pick("heavier", "lighter") + ' than the ball.</p>', a="heavier"),
        dict(stars=2, prompt="The ball is lighter than the bottle. Circle the picture that shows this.",
             svg=labeled([balance("ball", "bottle", "right", s=70, W=280), balance("ball", "bottle", "left", s=70, W=280)], gap=30),
             work=choices(["A", "B"]), a="A (the ball side is up)"),
        dict(stars=2, prompt="Majid says: “The bag is heavier. It is bigger.” Circle True or False.", svg=balance("bag", "can", "right"),
             work=TF, a="False. The can side went down: the can is heavier."),
        dict(stars=3, prompt="Circle all the words for the paper clip.", svg=one("clip", s=130), work=WORDS, a="light, small"),
        dict(stars=3, prompt="A book and a pencil are on a scale. Circle the picture that is right.",
             svg=labeled([balance("book", "pencil", "left", s=70, W=280), balance("book", "pencil", "right", s=70, W=280)], gap=30),
             work=choices(["A", "B"]), a="A (the heavier book goes down)"),
    ],
    exit=[
        dict(wide=True, prompt="The bucket side went down. Circle the word.", svg=balance("bucket", "ball", "left", s=80),
             work='<p class="frame">The bucket is ' + pick("heavier", "lighter") + ' than the ball.</p>', a="heavier"),
        dict(wide=True, prompt="Circle all the words for the melon.", svg=one("melon", s=120), work=WORDS, a="heavy, large"),
    ],
)
L["student_intro"] = "In this lesson we will use a balance scale. The heavier side goes down. The lighter side goes up."
finish_warm(L, WARM4, "Give cubes for boxes 1, 3 and 4 and a number track for box 2.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 5 · Step 1 · Heavier and lighter"
L["guide_url"] = "https://drive.google.com/file/d/1aqkwNWffi5gNjUfG-w6wvYyLO1NSTTMz/view"
L["guide"] = guide(
    one="A balance scale compares mass: the heavier side goes down, the lighter side goes up, and level means the same mass.",
    dnm="read the tilt, not the size. A big balloon can be lighter than a small can. The higher side is the lighter side.",
    model="A real balance scale: hold two objects first (“Which pulls down?”), then check on the scale.",
    avoid="Grams and numbers; guessing mass by size.",
    strands=["add within 5 (fluency)", "count to 50 (last term)", "subtract (last month)", "difference (last week)"],
    checks=["Name something heavy (melon).", "Which row has more?", "Name something light (pencil)."],
    gate="if a student cannot say which of two held objects pulls down more, stop: hold-and-compare before any scale work.",
    vocab=[("heavier", "has more mass: goes down"), ("lighter", "has less mass: goes up"), ("balance scale", "the tool that tips to the heavier side")],
    words=["“Which side went down? So which is heavier?”", "“Which is higher? So which is lighter?”",
           "“Is it bigger, or is it heavier? Let the scale decide.”"],
    routine="Hold it, feel it, watch the scale, say the stem.",
    route=["Hold two objects: which pulls down?", "Put one object on the scale: it tips.", "Two equal cubes: level.",
           "Add a cube: that side goes down, heavier.", "Say the rule: heavier down, lighter up.", "Majid: bigger is not always heavier."],
    ido_watch=["<b>Says the high side is heavier:</b> “Heavier goes DOWN. Which side is lower?”",
               "<b>Thinks level means empty:</b> “Level means the same mass.”"],
    talk="Partner A points to the lower side and says “heavier”. Partner B points to the higher side and says “lighter”. Swap.",
    wedo_watch=["<b>Agrees with Majid (bigger is heavier):</b> “Size is not mass. Look at the scale.”",
                "<b>Circles “small” for the car:</b> “A real car: is it small?”"],
    stuck="Give a forced choice: “Which side is lower, this or that?” Then “So which is heavier?”",
    indep="Check every student's first ★ problem within 2 minutes. A balance scale and objects on the tables. Read each question and word aloud.",
    skip="Protect: heavier goes down, lighter goes up, the stem. Leave the ★★★ word problems until the tilt is secure.",
    exits=["Heavier: reads the tilt (down = heavier).", "Heavy, large: describes a melon with more than one word."],
    show="Show a scale with a bottle up and a ball down. “True or false: the bottle is heavier?” (False.)",
    stems="“The ___ is heavier than the ___.” “The ___ is lighter than the ___.” “They have the same mass.”",
    support="A balance scale, cubes, a melon or big fruit, a paper clip, a book, a pencil, a balloon.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: heavier, lighter, balance scale.",
                      point="On a balance scale the heavier side goes down and the lighter side goes up, because the heavier object pulls more.",
                      ell="Act it out: arms as a scale, one hand drops (“heavier”), one hand rises (“lighter”). Students copy and say the word.",
                      student="“The apple is heavier than the candies.” Rehearse: choral, partner, on your own.",
                      tier2="Students hold a heavy and a light object, one in each hand, and drop the heavy hand.",
                      watch="Students who think the higher side is heavier. Response: “Heavier goes down.”")

SC = lambda l, r: {"k": "scale", "mode": "balance", "left": l, "right": r}
attach(L, {
    "prereq": [
        N("In this problem we find the heavy thing.", "A melon is hard to lift; a paper clip is easy.", ["Look at both.", "Think: which is hard to lift?", "Circle the melon."],
          "Frame: “The melon is heavy.”", "Hold a real heavy and light object.", "Circling the clip. Response: “Which is hard to lift?”", tools=[SC(["apple"], ["cube"])]),
        N("In this problem we find the row with more.", "Line up and match: red has 2 extra.", ["Match red to blue.", "Red has extra.", "Circle red."],
          "Frame: “Red has more.”", "Match counters 1 to 1.", "Circling blue. Response: “Which row has extra?”", tools=[{"k": "counters", "n": 8}]),
        N("In this problem we find the light thing.", "A pencil is easy to lift.", ["Look at both.", "Circle the pencil."],
          "Frame: “The pencil is light.”", "Hold a real book and pencil.", "Circling the book. Response: “Which is easy to lift?”", tools=[SC(["cube"], ["apple"])]),
    ],
    "ido": [
        N("In this problem the apple side went down.", "The side that goes down is heavier: the apple pulls more.", ["Find the lower side.", "Say “heavier”.", "Circle the apple."],
          "Frame: “The apple is heavier than the candies.”", "Use a real scale.", "Circling the candies. Response: “Which side is lower?”",
          say="“Which side went down? So which is heavier?”", tools=[SC(["apple"], ["cube"])]),
        N("In this problem the pencil side went up.", "The higher side is lighter.", ["Find the higher side.", "Say “lighter”.", "Circle the pencil."],
          "Frame: “The pencil is lighter than the book.”", "Point up for lighter.", "Circling the book. Response: “Lighter goes up.”", tools=[SC(["cube", "cube"], ["cube"])]),
        N("In this problem the scale is level.", "Level means both sides have the same mass.", ["Is a side down?", "No: level.", "Circle “the same”."],
          "Frame: “They have the same mass.”", "Put 2 cubes on each side.", "Saying “empty”. Response: “Level means the same.”", tools=[SC(["cube", "cube"], ["cube", "cube"])]),
    ],
    "wedo": [
        N("In this problem the melon side went down.", "Down is heavier: the melon.", ["Find the lower side.", "Circle the melon."], "Partner says the stem.",
          "Point down then say heavier.", "Circling the can. Response: “Which side is lower?”", tools=[SC(["cube"], ["apple"])]),
        N("In this problem Majid thinks bigger is heavier.", "The can side went down, so the can is heavier, even though the balloon is bigger.",
          ["Look at the scale.", "The can side is down.", "Circle False."], "Frame: “False. The can is heavier.”",
          "Hold a balloon and a can.", "Circling True. Response: “Size is not mass. Look at the scale.”", tools=[SC(["cube"], ["apple"])]),
        N("In this problem Majid thinks higher is heavier.", "Higher is lighter: the ball is lighter.", ["The ball is up.", "Up is lighter.", "Circle False."],
          "Frame: “False. The ball is lighter.”", "Arms as a scale.", "Circling True. Response: “Heavier goes down.”", tools=[SC(["apple"], ["ball"])]),
        N("In this problem we describe a car.", "A real car is heavy and large; there are 2 words.", ["Read each word.", "Is a car heavy? Yes.", "Is it large? Yes.", "Circle both."],
          "Frame: “A car is heavy. A car is large.”", "Show pictures of heavy and light things.", "Circling one word only. Response: “Check every word.”",
          tools=[SC(["car"], ["ball"])]),
    ],
    "youdo": [
        N("In this problem the book side went down.", "Down is heavier.", ["Find the lower side.", "Circle the book."], "Frame: “The book is heavier.”",
          "Point to the low side.", "Circling the clip. Response: “Which side is lower?”", tell="“Heavier goes down.”", tools=[SC(["apple"], ["cube"])]),
        N("In this problem the spoon side went up.", "Up is lighter.", ["Find the higher side.", "Circle the spoon."], "Frame: “The spoon is lighter.”",
          "Point up.", "Circling the bucket. Response: “Lighter goes up.”", tell="“Lighter goes up.”", tools=[SC(["apple"], ["cube"])]),
        N("In this problem the scale is level.", "Level: the same mass.", ["Is a side down?", "Circle “the same”."], "Frame: “They have the same mass.”",
          "Put cubes on a real scale.", "Circling “not the same”. Response: “Is one side lower?”", tell="“Level means the same.”",
          tools=[SC(["cube", "cube", "cube"], ["cube", "cube", "cube"])]),
        N("In this problem we complete a sentence.", "The car side is down: the car is heavier.", ["Find the lower side.", "Circle heavier."],
          "Frame: “The car is heavier than the ball.”", "Point down then say heavier.", "Circling lighter. Response: “Which side is lower?”",
          tell="“Look at the car side.”", tools=[SC(["car"], ["ball"])]),
        N("In this problem we match a sentence to a scale.", "The ball is lighter, so the ball side is up: A.", ["Find the ball in A.", "Is it up? Yes.", "Circle A."],
          "Frame: “In A the ball is up.”", "Cover one picture at a time.", "Circling B. Response: “Lighter goes up.”", tell="“Lighter goes up.”",
          tools=[SC(["ball"], ["apple"])]),
        N("In this problem Majid thinks bigger is heavier.", "The can side went down: the can is heavier.", ["Look at the scale.", "Circle False."],
          "Frame: “False. The can is heavier.”", "Hold a big empty bag and a can.", "Circling True. Response: “Let the scale decide.”",
          tell="“Bigger is not always heavier.”", tools=[SC(["cube"], ["apple"])]),
        N("In this problem we describe a paper clip.", "A paper clip is light and small.", ["Read each word.", "Circle light.", "Circle small."],
          "Frame: “A paper clip is light. It is small.”", "Hold a real paper clip.", "Circling one word only. Response: “Check every word.”",
          tell="“There can be more than 1 word.”", reveals="Describes mass and size. Skip if overloaded.", tools=[SC(["cube"], ["apple"])]),
        N("In this problem we think about a real book and pencil.", "A book is heavier than a pencil, so the book side goes down: A.",
          ["Which is heavier: book or pencil?", "Find the book side down.", "Circle A."], "Frame: “The book is heavier, so it goes down.”",
          "Hold a book and a pencil.", "Circling B. Response: “Which side goes down?”", tell="“Heavier goes down.”",
          reveals="Predicts the tilt. Skip if overloaded.", tools=[SC(["apple"], ["cube"])]),
    ],
    "exit": [
        N("In this problem the bucket side went down.", "The heavier side pulls down, so the bucket is heavier.", ["Find the lower side.", "Circle heavier."], "Read the sentence aloud.",
          "Read aloud; no prompting.", "Circling lighter. Note it.", reveals="Reads the tilt."),
        N("In this problem we describe a melon.", "A melon is heavy and large.", ["Read each word.", "Circle 2 words."], "Read each word aloud.",
          "Read aloud.", "Circling one word. Note it.", reveals="Describes an object with 2 attributes."),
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


ARMS = "Stand with arms out like a scale."


def HOLD(a, b, down):
    """hands-on: hold the two things, then put them on a real balance."""
    return [f"Hold a real {a} in one hand and a {b} in the other.", f"Feel which pulls your hand down: the {down}.",
            f"Put both on a real balance scale: the {down} side goes down."]


def DRAW(down, up):
    return ["Draw the balance: a triangle and a line on top.", f"Draw the {down} on the low end and the {up} on the high end.",
            f"Draw an arrow ↓ on the {down} side: heavier. Draw ↑ on the {up} side: lighter."]


add_support(L, {
    "prereq": [
        S(HOLD("melon (or a big bottle of water)", "paper clip", "melon"), ["Draw the melon and the clip.", "Draw a big arrow ↓ under the melon: heavy."],
          "“Heavy is hard to lift.”", [SC(["apple"], ["leaf"])]),
        S(["Put out 5 red and 3 blue counters in 2 rows.", "Match each blue to a red.", "Red has 2 extra: more."], ["Draw lines from each blue dot to a red dot.", "Ring the red dots left over."],
          "“The row with extra has more.”", [{"k": "compare", "a": 5, "b": 3}]),
        S(HOLD("book", "pencil", "book"), ["Draw the book and the pencil.", "Draw a small arrow ↑ over the pencil: light."], "“Light is easy to lift.”", [SC(["cube"], ["leaf"])]),
    ],
    "ido": [
        S(HOLD("apple", "sweet", "apple"), DRAW("apple", "sweet"), "“The apple pulls more, so its side goes down. The apple is heavier.”", [SC(["apple"], ["leaf"])]),
        S(HOLD("book", "pencil", "book"), DRAW("book", "pencil"), "“The pencil side went up, so the pencil is lighter.”", [SC(["cube", "cube", "cube"], ["leaf"])]),
        S(["Put 2 cubes on each side of a real balance.", "Look: neither side goes down.", "Add 1 cube to one side: now it goes down."], ["Draw the balance flat.", "Draw 2 cubes on each side.", "Write = between them."],
          "“Level means the same mass.”", [SC(["cube", "cube"], ["cube", "cube"])]),
    ],
    "wedo": [
        S(HOLD("can", "melon", "melon"), DRAW("melon", "can"), "“The melon side is lower: the melon is heavier.”", [SC(["cube"], ["apple"])]),
        S(HOLD("blown-up balloon", "full can", "can"), DRAW("can", "balloon"), "“The balloon is bigger but lighter. The scale decides, not the size.”", [SC(["leaf"], ["cup"])]),
        S(HOLD("bottle of water", "small ball", "bottle"), DRAW("bottle", "ball"), "“The ball is higher, so it is lighter.”", [SC(["cup"], ["ball"])]),
        S(["Show a toy car and a real car picture.", "Ask: can you lift a real car? Is it big?", "Hold up a card for each word that fits: heavy, large."], ["Draw a car.", "Write heavy and large next to it.", "Cross out light and small."],
          "“A real car is heavy and large: 2 words fit.”", [SC(["car"], ["ball"])]),
    ],
    "youdo": [
        S(HOLD("book", "paper clip", "book"), DRAW("book", "clip"), "“Heavier goes down: the book.”", [SC(["cube", "cube", "cube"], ["leaf"])]),
        S(HOLD("bucket of sand", "spoon", "bucket"), DRAW("bucket", "spoon"), "“Lighter goes up: the spoon.”", [SC(["cup", "cup"], ["leaf"])]),
        S(["Put 3 cubes on each side of a real balance.", "Neither side goes down.", "Say: “the same”."], ["Draw the balance flat.", "Draw 3 cubes each side.", "Write = between them."],
          "“Level means the same mass.”", [SC(["cube", "cube", "cube"], ["cube", "cube", "cube"])]),
        S(HOLD("toy car", "ball", "car"), DRAW("car", "ball"), "“The car side is lower: the car is heavier than the ball.”", [SC(["car"], ["ball"])]),
        S([ARMS, "Hold a ball in one hand and a bottle of water in the other.", "Let the bottle hand drop: the ball hand goes up. Match to picture A."], ["Draw the ball high and the bottle low.", "Find the picture that looks the same: A."],
          "“Lighter goes up: in A the ball is up.”", [SC(["ball"], ["cup", "cup"])]),
        S(HOLD("big empty bag", "full can", "can"), DRAW("can", "bag"), "“Bigger is not always heavier. The can side went down.”", [SC(["leaf"], ["cup"])]),
        S(["Hold a real paper clip.", "Is it easy to lift? Is it small?", "Hold up the cards light and small."], ["Draw a paper clip.", "Write light and small next to it."],
          "“A paper clip is light and small.”", [SC(["leaf"], ["cube"])]),
        S(HOLD("book", "pencil", "book"), DRAW("book", "pencil") + ["Find the picture with the book low: A."], "“The heavier book goes down.”", [SC(["cube", "cube", "cube"], ["leaf"])]),
    ],
    "exit": [
        S(HOLD("bucket of sand", "ball", "bucket") + ["(Reteach after the exit ticket.)"], DRAW("bucket", "ball"), "“Down is heavier: the bucket.”", [SC(["cup", "cup"], ["ball"])],
          ptools=[SC(["cup", "cup"], ["ball"])]),
        S(["Hold a real melon (or show one).", "Hard to lift? Big?", "Hold up heavy and large. (Reteach after the exit ticket.)"], ["Draw a melon.", "Write heavy and large next to it."],
          "“A melon is heavy and large.”", [SC(["apple", "apple"], ["leaf"])], ptools=[SC(["apple", "apple"], ["leaf"])]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we add 2 and 2.", ["Count the dots on one side: 2.", "Count on the other side: 3, 4.", "Write 4."], "Adding puts the two parts together: 2 and 2 make 4.",
       "Frame: “2 and 2 make ___.”", "Put a cube on each dot.", "Writing 2. Response: “Count both sides.”", [{"k": "dotcards", "n": 4, "layout": "domino", "parts": [2, 2]}],
       S(["Put 2 cubes and 2 cubes together.", "Count all: 4."], ["Draw 2 dots and 2 dots.", "Count all: 4."], "“2 and 2 make 4.”", [{"k": "fingers", "n": 4}])),
    WG("In this box we count on to 50.", ["Read 47, 48, 49.", "Say the next number: 50.", "Write 50."], "After 49 the tens change: 4 tens and 9 ones, then 5 tens.",
       "Frame: “After 49 comes ___.”", "Point along the hundred square.", "Writing 410. Response: “After 49 comes 50.”", [{"k": "hundred", "window": [41, 50], "hide": [50]}],
       S(["Stand on 47 on a floor track.", "Step and say 48, 49, 50."], ["Draw boxes 47, 48, 49 and an empty box.", "Write 50."], "“49 and 1 more is 50.”", [{"k": "numbertrack", "from": 45, "to": 50, "hide": [50], "marker": 49}])),
    WG("In this box we take 1 away from 6.", ["Count the balls: 6.", "Cross out 1.", "Count what is left: 5.", "Write 5."], "Taking away 1 leaves the number before: 5.",
       "Frame: “6 take away 1 is ___.”", "Use 6 real counters and push 1 away.", "Writing 7. Response: “Take away makes it smaller.”", [{"k": "tenframe", "count": 6, "frames": 1}],
       S(["Put 6 counters out.", "Take 1 away.", "Count what is left: 5."], ["Draw 6 dots.", "Cross out 1.", "Count the dots left: 5."], "“6 take away 1 leaves 5.”", [{"k": "fingers", "n": 6}])),
    WG("In this box we find the difference between 7 and 4.", ["Line up the towers.", "Count the extra cubes on 7: 3.", "Write 3."], "The difference is how many more one tower has: the extra cubes.",
       "Frame: “The difference is ___.”", "Build real towers of 7 and 4.", "Writing 7 or 11. Response: “Count only the extra cubes.”", [{"k": "compare", "a": 7, "b": 4}],
       S(["Build towers of 7 and 4 cubes.", "Stand them side by side.", "Count the cubes sticking up: 3."], ["Draw 7 dots and 4 dots in 2 rows.", "Match them with lines.", "Count the dots left over: 3."],
         "“7 is 3 more than 4.”", [{"k": "compare", "a": 7, "b": 4}, {"k": "counters", "n": 11}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "dotcards", "n": 4, "layout": "domino", "parts": [2, 2]}, {"k": "flashdots", "n": 4, "style": "tenframe", "seconds": 2, "parts": [2, 2]}, {"k": "tenframe", "count": 4}],
        [{"k": "hundred", "window": [41, 50], "hide": [50]}, {"k": "numberline", "from": 41, "to": 50, "labels": "all"}],
        [{"k": "tenframe", "count": 6, "frames": 1}, {"k": "numberline", "from": 3, "to": 7, "labels": "all", "marks": [6], "jumps": [[6, 5, "-1"]]}, {"k": "storymat", "scene": "beach", "item": "ball", "start": 6, "change": 1, "action": "leave"}],
        [{"k": "compare", "a": 7, "b": 4}, {"k": "matchline", "a": 7, "b": 4, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}, {"k": "cube", "towers": [7, 4]}],
    ],
    "prereq": [
        [{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube"]}, {"k": "sorter", "items": ["melon", "paper clip"], "groups": ["heavy", "light"]}, {"k": "scale", "mode": "dial", "value": 6, "max": 10, "step": 1, "unit": "cubes"}],
        [{"k": "counters", "n": 8}, {"k": "countmat", "n": 8, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 8}],
        [{"k": "scale", "mode": "balance", "left": ["cube"], "right": ["apple"]}, {"k": "sorter", "items": ["book", "pencil"], "groups": ["heavy", "light"]}, {"k": "scale", "mode": "dial", "value": 6, "max": 10, "step": 1, "unit": "cubes"}],
    ],
    "ido": [
        [{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube"]}, {"k": "sorter", "items": ["apple", "feather"], "groups": ["heavy", "light"]}, {"k": "scale", "mode": "dial", "value": 6, "max": 10, "step": 1, "unit": "cubes"}],
        [{"k": "scale", "mode": "balance", "left": ["cube", "cube"], "right": ["cube"]}, {"k": "sorter", "items": ["pencil", "feather"], "groups": ["heavy", "light"]}, {"k": "scale", "mode": "dial", "value": 6, "max": 10, "step": 1, "unit": "cubes"}],
        [{"k": "scale", "mode": "balance", "left": ["cube", "cube"], "right": ["cube", "cube"]}, {"k": "sorter", "items": ["heavy", "light", "large", "small"], "groups": ["fits", "does not fit"]}, {"k": "cube", "towers": [2, 2]}],
    ],
    "wedo": [
        [{"k": "scale", "mode": "balance", "left": ["cube"], "right": ["apple"]}, {"k": "sorter", "items": ["melon", "feather"], "groups": ["heavy", "light"]}, {"k": "scale", "mode": "dial", "value": 6, "max": 10, "step": 1, "unit": "cubes"}],
        [{"k": "scale", "mode": "balance", "left": ["cube"], "right": ["apple"]}, {"k": "sorter", "items": ["balloon", "can", "ball"], "groups": ["heavy", "light"]}, {"k": "scale", "mode": "dial", "value": 6, "max": 10, "step": 1, "unit": "cubes"}],
        [{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["ball"]}, {"k": "sorter", "items": ["ball", "feather"], "groups": ["heavy", "light"]}, {"k": "scale", "mode": "dial", "value": 6, "max": 10, "step": 1, "unit": "cubes"}],
        [{"k": "scale", "mode": "balance", "left": ["car"], "right": ["ball"]}, {"k": "sorter", "items": ["heavy", "light", "large", "small"], "groups": ["fits", "does not fit"]}, {"k": "scale", "mode": "dial", "value": 6, "max": 10, "step": 1, "unit": "cubes"}],
    ],
    "youdo": [
        [{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube"]}, {"k": "sorter", "items": ["book", "feather"], "groups": ["heavy", "light"]}, {"k": "scale", "mode": "dial", "value": 6, "max": 10, "step": 1, "unit": "cubes"}],
        [{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube"]}, {"k": "sorter", "items": ["spoon", "feather"], "groups": ["heavy", "light"]}, {"k": "scale", "mode": "dial", "value": 6, "max": 10, "step": 1, "unit": "cubes"}],
        [{"k": "scale", "mode": "balance", "left": ["cube", "cube", "cube"], "right": ["cube", "cube", "cube"]}, {"k": "sorter", "items": ["heavy", "light", "large", "small"], "groups": ["fits", "does not fit"]}, {"k": "cube", "towers": [3, 3]}],
        [{"k": "scale", "mode": "balance", "left": ["car"], "right": ["ball"]}, {"k": "sorter", "items": ["book", "pencil"], "groups": ["heavy", "light"]}, {"k": "scale", "mode": "dial", "value": 6, "max": 10, "step": 1, "unit": "cubes"}],
        [{"k": "scale", "mode": "balance", "left": ["ball"], "right": ["apple"]}, {"k": "sorter", "items": ["ball", "bottle"], "groups": ["heavy", "light"]}, {"k": "scale", "mode": "dial", "value": 6, "max": 10, "step": 1, "unit": "cubes"}],
        [{"k": "scale", "mode": "balance", "left": ["cube"], "right": ["apple"]}, {"k": "sorter", "items": ["can", "bag"], "groups": ["heavy", "light"]}, {"k": "scale", "mode": "dial", "value": 6, "max": 10, "step": 1, "unit": "cubes"}],
        [{"k": "scale", "mode": "balance", "left": ["cube"], "right": ["apple"]}, {"k": "sorter", "items": ["heavy", "light", "large", "small"], "groups": ["fits", "does not fit"]}, {"k": "scale", "mode": "dial", "value": 6, "max": 10, "step": 1, "unit": "cubes"}],
        [{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube"]}, {"k": "sorter", "items": ["book", "pencil"], "groups": ["heavy", "light"]}, {"k": "scale", "mode": "dial", "value": 6, "max": 10, "step": 1, "unit": "cubes"}],
    ],
    "exit": [
        [{"k": "scale", "mode": "balance", "left": ["cup", "cup"], "right": ["ball"]}, {"k": "sorter", "items": ["bucket", "feather"], "groups": ["heavy", "light"]}, {"k": "scale", "mode": "dial", "value": 6, "max": 10, "step": 1, "unit": "cubes"}],
        [{"k": "scale", "mode": "balance", "left": ["apple", "apple"], "right": ["leaf"]}, {"k": "sorter", "items": ["heavy", "light", "large", "small"], "groups": ["fits", "does not fit"]}, {"k": "scale", "mode": "dial", "value": 6, "max": 10, "step": 1, "unit": "cubes"}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "n": 2}, {"k": "dotcards", "n": 2, "layout": "line", "parts": [2, 2]}),
        ({"k": "numbertrack", "from": 45, "to": 50, "hide": [50], "marker": 49}, {"k": "hundred", "window": [41, 50], "hide": [50]}),
        ({"k": "countmat", "n": 6, "kind": "counter", "layout": "scatter"}, {"k": "dotcards", "n": 6, "layout": "line"}),
        ({"k": "cube", "towers": [7, 4]}, {"k": "compare", "a": 7, "b": 4}),
    ],
    "prereq": [
        ({"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube"]}, {"k": "sorter", "items": ["melon", "paper clip"], "groups": ["heavy", "light"]}),
        ({"k": "compare", "a": 5, "b": 3}, {"k": "counters", "n": 8}),
        ({"k": "scale", "mode": "balance", "left": ["cube"], "right": ["apple"]}, {"k": "sorter", "items": ["book", "pencil"], "groups": ["heavy", "light"]}),
    ],
    "ido": [
        ({"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube"]}, {"k": "sorter", "items": ["apple", "feather"], "groups": ["heavy", "light"]}),
        ({"k": "scale", "mode": "balance", "left": ["cube", "cube"], "right": ["cube"]}, {"k": "sorter", "items": ["pencil", "feather"], "groups": ["heavy", "light"]}),
        ({"k": "scale", "mode": "balance", "left": ["cube", "cube"], "right": ["cube", "cube"]}, {"k": "sorter", "items": ["heavy", "light", "large", "small"], "groups": ["fits", "does not fit"]}),
    ],
    "wedo": [
        ({"k": "scale", "mode": "balance", "left": ["cube"], "right": ["apple"]}, {"k": "sorter", "items": ["melon", "feather"], "groups": ["heavy", "light"]}),
        ({"k": "scale", "mode": "balance", "left": ["cube"], "right": ["apple"]}, {"k": "sorter", "items": ["balloon", "can", "ball"], "groups": ["heavy", "light"]}),
        ({"k": "scale", "mode": "balance", "left": ["apple"], "right": ["ball"]}, {"k": "sorter", "items": ["ball", "feather"], "groups": ["heavy", "light"]}),
        ({"k": "fingers", "n": 5}, {"k": "scale", "mode": "balance", "left": ["car"], "right": ["ball"]}),
    ],
    "youdo": [
        ({"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube"]}, {"k": "sorter", "items": ["book", "feather"], "groups": ["heavy", "light"]}),
        ({"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube"]}, {"k": "sorter", "items": ["spoon", "feather"], "groups": ["heavy", "light"]}),
        ({"k": "scale", "mode": "balance", "left": ["cube", "cube", "cube"], "right": ["cube", "cube", "cube"]}, {"k": "sorter", "items": ["heavy", "light", "large", "small"], "groups": ["fits", "does not fit"]}),
        ({"k": "scale", "mode": "balance", "left": ["car"], "right": ["ball"]}, {"k": "sorter", "items": ["book", "pencil"], "groups": ["heavy", "light"]}),
        ({"k": "scale", "mode": "balance", "left": ["ball"], "right": ["apple"]}, {"k": "jug", "scale": False, "jugs": [0.8, 0.3]}),
        ({"k": "scale", "mode": "balance", "left": ["cube"], "right": ["apple"]}, {"k": "sorter", "items": ["can", "bag"], "groups": ["heavy", "light"]}),
        ({"k": "fingers", "n": 5}, {"k": "scale", "mode": "balance", "left": ["cube"], "right": ["apple"]}),
        ({"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube"]}, {"k": "sorter", "items": ["book", "pencil"], "groups": ["heavy", "light"]}),
    ],
    "exit": [
        ({"k": "scale", "mode": "balance", "left": ["cup", "cup"], "right": ["ball"]}, {"k": "sorter", "items": ["bucket", "feather"], "groups": ["heavy", "light"]}),
        ({"k": "fingers", "n": 5}, {"k": "scale", "mode": "balance", "left": ["apple", "apple"], "right": ["leaf"]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'dotcards', 'n': 4, 'layout': 'domino', 'parts': [2, 2]}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[49, 50, 51], answer=50, correct_when='Points to or taps 50: 50', tool={'k': 'hundred', 'window': [41, 50], 'hide': [50]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 6, 'frames': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'compare', 'a': 7, 'b': 4}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the heavy one.', at=1, correct_when='Points to A (the melon)', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube']}),
        dict(mode='hold_up', card='word', prompt='Show the red card or the blue card.', choices=['red', 'blue'], answer='red', correct_when='Shows red: red', tool={'k': 'counters', 'n': 8}),
        dict(mode='point', prompt='Point to the light one.', at=2, correct_when='Points to B (the pencil)', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube'], 'right': ['apple']}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the apple', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube']}),
        dict(mode='point', prompt='Point to the lighter one.', correct_when='Points to the pencil', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube', 'cube'], 'right': ['cube']}),
        dict(mode='hold_up', card='word', prompt='Show the heavier card, the lighter card or the same card.', choices=['heavier', 'lighter', 'same'], answer='same', correct_when='Shows same: the same', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube', 'cube'], 'right': ['cube', 'cube']}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the melon', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube'], 'right': ['apple']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Majid right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. The can side went down: the can is heavier.', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube'], 'right': ['apple']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Majid right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. The ball is higher, so it is lighter.', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['ball']}),
        dict(mode='tap', card='word', prompt='Point to all the words for the car.', choices=['heavy', 'light', 'large', 'small'], answers=['heavy', 'large'], correct_when='Points to heavy, large', tool={'k': 'scale', 'mode': 'balance', 'left': ['car'], 'right': ['ball']}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the book', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube']}),
        dict(mode='point', prompt='Point to the lighter one.', correct_when='Points to the spoon', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube']}),
        dict(mode='hold_up', card='word', prompt='Show the heavier card, the lighter card or the same card.', choices=['heavier', 'lighter', 'same'], answer='same', correct_when='Shows same: the same', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube', 'cube', 'cube'], 'right': ['cube', 'cube', 'cube']}),
        dict(mode='hold_up', card='word', prompt='Show the heavier card or the lighter card.', choices=['heavier', 'lighter'], answer='heavier', correct_when='Shows heavier: heavier', tool={'k': 'scale', 'mode': 'balance', 'left': ['car'], 'right': ['ball']}),
        dict(mode='point', prompt='Point to the picture that shows this.', at=1, correct_when='Points to A (the ball side is up)', tool={'k': 'scale', 'mode': 'balance', 'left': ['ball'], 'right': ['apple']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Majid right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. The can side went down: the can is heavier.', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube'], 'right': ['apple']}),
        dict(mode='tap', card='word', prompt='Point to all the words for the paper clip.', choices=['heavy', 'light', 'large', 'small'], answers=['light', 'small'], correct_when='Points to light, small', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube'], 'right': ['apple']}),
        dict(mode='point', prompt='Point to the picture that is right.', at=1, correct_when='Points to A (the heavier book goes down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube']}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show the heavier card or the lighter card.', choices=['heavier', 'lighter'], answer='heavier', correct_when='Shows heavier: heavier', tool={'k': 'scale', 'mode': 'balance', 'left': ['cup', 'cup'], 'right': ['ball']}),
        dict(mode='tap', card='word', prompt='Point to all the words for the melon.', choices=['heavy', 'light', 'large', 'small'], answers=['heavy', 'large'], correct_when='Points to heavy, large', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple', 'apple'], 'right': ['leaf']}),
    ],
})
