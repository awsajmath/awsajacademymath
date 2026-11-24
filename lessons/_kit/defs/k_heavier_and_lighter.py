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
        dict(prompt="Tiny says: “The balloon is heavier. It is bigger.” Circle True or False.", svg=balance("balloon", "can", "right"),
             work=TF, a="False. The can side went down: the can is heavier."),
        dict(prompt="Tiny says: “The ball is heavier. It is higher.” Circle True or False.", svg=balance("bottle", "ball", "left"),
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
        dict(stars=2, prompt="Tiny says: “The bag is heavier. It is bigger.” Circle True or False.", svg=balance("bag", "can", "right"),
             work=TF, a="False. The can side went down: the can is heavier."),
        dict(stars=3, prompt="Circle all the words for the paper clip.", svg=one("clip", s=130), work=WORDS, a="light, small"),
        dict(stars=3, prompt="A book and a pencil are on a scale. Circle the picture that is right.",
             svg=labeled([balance("book", "pencil", "left", s=70, W=280), balance("book", "pencil", "right", s=70, W=280)], gap=30),
             work=choices(["A", "B"]), a="A (the heavier book goes down)"),
    ],
    exit=[
        dict(wide=True, prompt="The apple side went down. Circle the word.", svg=balance("apple", "sweet", "left", s=80),
             work='<p class="frame">The apple is ' + pick("heavier", "lighter") + ' than the sweets.</p>', a="heavier"),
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
           "Add a cube: that side goes down, heavier.", "Say the rule: heavier down, lighter up.", "Tiny: bigger is not always heavier."],
    ido_watch=["<b>Says the high side is heavier:</b> “Heavier goes DOWN. Which side is lower?”",
               "<b>Thinks level means empty:</b> “Level means the same mass.”"],
    talk="Partner A points to the lower side and says “heavier”. Partner B points to the higher side and says “lighter”. Swap.",
    wedo_watch=["<b>Agrees with Tiny (bigger is heavier):</b> “Size is not mass. Look at the scale.”",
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
                      student="“The apple is heavier than the sweets.” Rehearse: choral, partner, on your own.",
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
          "Frame: “The apple is heavier than the sweets.”", "Use a real scale.", "Circling the sweets. Response: “Which side is lower?”",
          say="“Which side went down? So which is heavier?”", tools=[SC(["apple"], ["cube"])]),
        N("In this problem the pencil side went up.", "The higher side is lighter.", ["Find the higher side.", "Say “lighter”.", "Circle the pencil."],
          "Frame: “The pencil is lighter than the book.”", "Point up for lighter.", "Circling the book. Response: “Lighter goes up.”", tools=[SC(["cube", "cube"], ["cube"])]),
        N("In this problem the scale is level.", "Level means both sides have the same mass.", ["Is a side down?", "No: level.", "Circle “the same”."],
          "Frame: “They have the same mass.”", "Put 2 cubes on each side.", "Saying “empty”. Response: “Level means the same.”", tools=[SC(["cube", "cube"], ["cube", "cube"])]),
    ],
    "wedo": [
        N("In this problem the melon side went down.", "Down is heavier: the melon.", ["Find the lower side.", "Circle the melon."], "Partner says the stem.",
          "Point down then say heavier.", "Circling the can. Response: “Which side is lower?”", tools=[SC(["cube"], ["apple"])]),
        N("In this problem Tiny thinks bigger is heavier.", "The can side went down, so the can is heavier, even though the balloon is bigger.",
          ["Look at the scale.", "The can side is down.", "Circle False."], "Frame: “False. The can is heavier.”",
          "Hold a balloon and a can.", "Circling True. Response: “Size is not mass. Look at the scale.”", tools=[SC(["cube"], ["apple"])]),
        N("In this problem Tiny thinks higher is heavier.", "Higher is lighter: the ball is lighter.", ["The ball is up.", "Up is lighter.", "Circle False."],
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
        N("In this problem Tiny thinks bigger is heavier.", "The can side went down: the can is heavier.", ["Look at the scale.", "Circle False."],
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
        N("In this problem the apple side went down.", "Down is heavier.", ["Circle heavier."], "Read the sentence aloud.",
          "Read aloud; no prompting.", "Circling lighter. Note it.", reveals="Reads the tilt."),
        N("In this problem we describe a melon.", "A melon is heavy and large.", ["Read each word.", "Circle 2 words."], "Read each word aloud.",
          "Read aloud.", "Circling one word. Note it.", reveals="Describes an object with 2 attributes."),
    ],
})
