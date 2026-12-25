"""Kindergarten · Measure mass (support block).
Sources: WRM Y1 Spring Block 5 (Mass and volume) Step 2 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Mass is measured in cubes on a balance scale: add cubes until the scale is
level, then count the cubes on the other side: “The mass of the apple is 3 cubes.” A tilted scale shows heavier or
lighter, not the mass. One kind of cube all the way through. No grams yet. Pictures are our own: balance scales with
everyday objects and red cubes. Test formats: True / False, "circle all that apply". At most 2 number lines per
problem (K). Year build yb45 (24 Nov)."""
from defs._yb45 import fr, big_boxes, N, attach, finish_warm, guide, gd, wq, Wm, TF, choices, pick, balance, labeled, W, finish
from defs._yb01 import group, domino
from defs._yb18 import towers
from defs._k_w09 import trk
from defs._k_picfix import kbalance as balance  # picture fixes (4 Dec): objects rest in the pans

C = lambda n: ["cube"] * n
YN = choices(["Yes", "No"])
SC = lambda l, r: {"k": "scale", "mode": "balance", "left": l, "right": r}


def lv(obj, n, s=92, Wd=380):
    """an object balanced by n cubes (level)."""
    return balance(obj, C(n), "level", s=s, W=Wd)


WARM4 = [
    Wm(wq("How many apples?", group("apple", 7, s=48, per=4), "{B}"), "7", "Count the apples.", "Count", "fluency"),
    Wm(wq("What comes next?", trk([16, 17, 18, None], cell=64, h=60, fs=30)), "19", "16, 17, 18, ___", "Count to 20", "last week"),
    Wm(wq("Circle the heavier one.", balance("melon", "clip", "left", s=70, W=300)) + choices(["melon", "clip"]), "melon",
       "Which is heavier: the melon or the clip?", "Heavier and lighter", "last month"),
    Wm(wq("Add.", domino(3, 4, s=36), "3 + 4 = {B}"), "7", "3 + 4 = ___", "Add within 10", "last term"),
]

L = dict(
    id="K_Measure_mass", warm_h=30, check_h=48,
    tools=["scale", "cube", "counters"],
    grade="Kindergarten",
    title="Measure mass",
    ican="I can measure mass with cubes on a balance scale.",
    ccss="K.MD.A.1, K.MD.A.2 (readiness)",
    wrm="WRM Year 1 · Spring Block 5 · Step 2",
    prereq=[
        dict(q=wq("Circle the heavier one.", balance("book", "pencil", "left", s=70, W=300)) + choices(["book", "pencil"]), a="the book",
             slide="Which is heavier: the book or the pencil?"),
        dict(q=wq("Is the scale level?", balance(C(2), C(2), "level", s=70, W=300)) + YN, a="Yes", slide="Is the scale level?"),
        dict(q=wq("How many cubes?", towers(6, s=34), "{B}"), a="6", slide="Count the cubes."),
    ],
    intro=dict(
        vocab=[("mass", "how heavy something is"), ("balance scale", "the tool we put things on to compare"),
               ("level", "both sides are the same height")],
        svg=lv("apple", 3, s=86),
        rule="Add cubes until the scale is level. Count the cubes. That is the mass.",
        stem="The mass of the ___ is ___ cubes.",
    ),
    ido=[
        dict(prompt="The scale is level. Count the cubes.", svg=lv("apple", 3), work=fr("{B} cubes"), a="3",
             notes="Level: the apple and 3 cubes have the same mass."),
        dict(prompt="The scale is level. Count the cubes.", svg=lv("bottle", 9), work=fr("{B} cubes"), a="9"),
    ],
    wedo=[
        dict(prompt="The scale is level. Count the cubes.", svg=lv("book", 6), work=fr("{B} cubes"), a="6"),
        dict(prompt="The apple side is down. Is the mass 2 cubes?", svg=balance("apple", C(2), "left"), work=YN,
             a="No. The apple is heavier than 2 cubes. Add more cubes until it is level."),
        dict(prompt="The mass of the car is 5 cubes. Draw 5 cubes on the scale.", svg=W(balance("car", [], "left")), work="",
             a="5 cubes drawn on the empty side."),
        dict(wide=True, prompt="Circle the heavier one.", svg=labeled([lv("pencil", 2, s=70, Wd=300), lv("book", 7, s=70, Wd=300)], gap=30),
             work=choices(["pencil", "book"]), a="the book (7 cubes is more than 2 cubes)"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the cubes.", svg=lv("bottle", 4), work=fr("{B} cubes"), a="4"),
        dict(stars=1, prompt="Count the cubes.", svg=lv("ball", 2), work=fr("{B} cubes"), a="2"),
        dict(stars=1, prompt="Count the cubes.", svg=lv("melon", 8), work=fr("{B} cubes"), a="8"),
        dict(stars=2, prompt="The mass of the pencil is 3 cubes. Draw 3 cubes on the scale.", svg=W(balance("pencil", [], "left")), work="",
             a="3 cubes drawn on the empty side."),
        dict(stars=2, prompt="Faisal says: “The mass of the bag is 5 cubes.” Circle True or False.", svg=balance("bag", C(5), "left"), work=TF,
             a="False. The bag side is down: the bag is heavier."),
        dict(wide=True, stars=2, prompt="Circle the heavier one.", svg=labeled([lv("apple", 3, s=70, Wd=300), lv("can", 6, s=70, Wd=300)], gap=30),
             work=choices(["apple", "can"]), a="the can (6 cubes)"),
        dict(wide=True, stars=3, prompt="Circle all the scales that show a mass of 4 cubes.",
             svg=labeled([lv("cup", 4, s=62, Wd=260), balance("cup", C(4), "left", s=62, W=260), lv("ball", 4, s=62, Wd=260)], gap=24),
             work=choices(["A", "B", "C"]), a="A and C (level). Not B (tilted)."),
        dict(stars=3, prompt="The book balances 7 cubes. Ali takes away 2 cubes. Which side goes down?", svg=lv("book", 7, s=80),
             work=choices(["the book", "the cubes"]), a="the book (it is now heavier than 5 cubes)"),
    ],
    exit=[
        dict(wide=True, prompt="The scale is level. Count the cubes.", svg=lv("can", 7, s=80), work=fr("{B} cubes"), a="7"),
        dict(wide=True, prompt="The ball side is down. Is the mass of the ball 4 cubes?", svg=balance("ball", C(4), "left", s=80), work=YN,
             a="No. The ball is heavier than 4 cubes."),
    ],
)
L["student_intro"] = "In this lesson we will measure mass with cubes on a balance scale."
finish_warm(L, WARM4, "Give counters for box 1, a number track for box 2, a balance scale for box 3 and cubes for box 4.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 5 · Step 2 · Measure mass"
L["guide_url"] = ""
L["guide"] = guide(
    one="We measure mass by adding cubes until the scale is level: “The mass of the apple is 3 cubes.”",
    dnm="only a level scale gives the mass. A tilted scale tells heavier or lighter. Count only the cubes on the other side, all the same kind of cube.",
    model="A real balance scale and one kind of cube (multilink) all lesson.",
    avoid="Grams, kilograms and dial scales: mass is in cubes only.",
    strands=["count (fluency)", "count to 20 (last week)", "heavier and lighter (last month)", "add within 10 (last term)"],
    checks=["The book is heavier.", "The scale is level.", "6 cubes."],
    gate="if a student cannot tell a level scale from a tilted one, stay on that first: an empty scale, then add one object at a time.",
    vocab=[("mass", "how heavy something is"), ("balance scale", "the tool we put things on to compare"), ("level", "both sides are the same height")],
    words=["“How many cubes balance it?”", "“Is the scale level? Then the mass is that many cubes.”", "“Is it down? Add more cubes.”"],
    routine="Object on one side → add cubes one at a time → stop when level → count the cubes → say the stem.",
    route=["Apple and 3 cubes: level, so 3 cubes.", "Bottle and 9 cubes: level, so 9 cubes."],
    ido_watch=["<b>Reads a tilted scale as the mass:</b> “Is it level? Not yet. Add cubes.”",
               "<b>Counts the apple too:</b> “Count only the cubes.”"],
    talk="A puts an object on the scale. B adds cubes one at a time and says “level?” each time. Both say the stem.",
    wedo_watch=["<b>Says the apple is 2 cubes on a tilted scale:</b> “The apple side is down. Is it level?”",
                "<b>Draws the wrong number of cubes:</b> “Touch and count each cube you drew.”"],
    stuck="Use a real scale and real cubes. Add one cube at a time and say “down, down, level!”",
    indep="Check every student's first ★ problem within 2 minutes. A balance scale and cubes on every table. Read each problem aloud.",
    skip="Protect: count the cubes on a level scale and say the stem. Leave the ★★★ problems until level is secure.",
    exits=["Can = 7 cubes: reads a level scale.", "Ball down against 4: not 4, heavier than 4 (level vs tilted)."],
    show="Show an orange that balances 5 cubes. “Faisal says the mass is 6 cubes. True or false? How do you know?” (False: 5.)",
    stems="“The mass of the ___ is ___ cubes.” “The ___ is heavier than ___ cubes.”",
    support="A balance scale, multilink cubes, an apple, a book, a cup, a spoon, a can.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: mass, balance scale, level.",
                      point="When the scale is level, both sides have the same mass, so the cubes tell us the mass of the object.",
                      ell="Act it out: arms as a scale. One arm down (“heavier”), both arms flat (“level”). Students copy and say the word.",
                      student="“The mass of the apple is 3 cubes.” Choral, partner, on your own.",
                      tier2="Add real cubes one at a time to a real scale; stop at level and count together.",
                      watch="Students who count cubes on a tilted scale. Response: “Is it level yet?”")

attach(L, {
    "prereq": [
        N("In this problem we find the heavier one.", "The book side went down: the book is heavier.", ["Find the lower side.", "Circle the book."],
          "Frame: “The book is heavier.”", "Hold a book and a pencil.", "Circling the pencil. Response: “Which side is down?”", tools=[SC(["apple"], ["cube"])]),
        N("In this problem we look for level.", "Both sides are the same height: level.", ["Look at both sides.", "Same height? Circle Yes."],
          "Frame: “The scale is level.”", "Hold arms flat: level.", "Circling No. Response: “Is one side down?”", tools=[SC(["cube", "cube"], ["cube", "cube"])]),
        N("In this problem we count cubes.", "Touch each cube once: 6.", ["Touch and count.", "Write 6."], "Frame: “There are 6 cubes.”",
          "Move each cube as you count.", "Counting a cube twice. Response: “Touch, count, move.”",
          stuck="Gate: if level vs tilted is not secure, play with an empty scale first.", tools=[{"k": "counters", "n": 6, "rows": 3}]),
    ],
    "ido": [
        N("In this problem the scale is level.", "Level means the same mass: the apple has the same mass as 3 cubes.", ["Is it level? Yes.", "Count the cubes: 3.", "Say the stem."],
          "Frame: “The mass of the apple is 3 cubes.”", "Real apple and cubes.", "Counting the apple too. Response: “Count only the cubes.”",
          say="“How many cubes balance it?”", tools=[SC(["apple"], ["cube"] * 3)]),
        N("In this problem the bottle is level with 9 cubes.", "Level, so the mass is 9 cubes.", ["Is it level?", "Count the cubes: 9."],
          "Frame: “The mass of the bottle is 9 cubes.”", "Count the cubes in rows of 3.", "Losing count. Response: “Count each row: 3, 6, 9.”",
          tools=[SC(["cup"], ["cube"] * 9)]),
    ],
    "wedo": [
        N("In this problem the book is level with 6 cubes.", "Level: 6 cubes.", ["Is it level?", "Count: 6."], "Partner says the stem.",
          "Count with a finger.", "Writing 5. Response: “Touch each cube.”", tools=[SC(["apple"], ["cube"] * 6)]),
        N("In this problem the scale is not level.", "The apple side is down: the apple is heavier than 2 cubes, so its mass is more than 2.",
          ["Is it level? No.", "The apple is down: heavier.", "Circle No."], "Frame: “The apple is heavier than 2 cubes.”",
          "Add one cube at a time on a real scale.", "Saying 2. Response: “It is not level. Add more cubes.”", tools=[SC(["apple"], ["cube", "cube"])]),
        N("In this problem we draw cubes.", "The mass is 5 cubes, so 5 cubes make it level.", ["Draw 1 cube.", "Count as you draw to 5."],
          "Frame: “I drew 5 cubes.”", "Put 5 real cubes on first, then draw them.", "Drawing too many. Response: “Count each one you drew.”",
          tools=[SC(["car"], ["cube"] * 5)]),
        N("In this problem we compare 2 masses.", "The book is 7 cubes, the pencil 2 cubes: 7 is more, so the book is heavier.",
          ["Read each mass.", "Which is more cubes?", "Circle the book."], "Frame: “The book is heavier. 7 is more than 2.”",
          "Build 2 towers: 2 cubes and 7 cubes.", "Circling the pencil. Response: “Which needs more cubes?”", tools=[SC(["apple"], ["cube"] * 7)]),
    ],
    "youdo": [
        N("In this problem the bottle is level with 4 cubes.", "★ Level: 4 cubes.", ["Is it level?", "Count the cubes.", "Write 4."],
          "Frame: “The mass of the bottle is 4 cubes.”", "Real scale and cubes.", "Counting the bottle. Response: “Only the cubes.”",
          tell="“Count only the cubes.”", tools=[SC(["cup"], ["cube"] * 4)]),
        N("In this problem the ball is level with 2 cubes.", "★ Level: 2 cubes.", ["Is it level?", "Count: 2."], "Frame: “The mass of the ball is 2 cubes.”",
          "Count with a finger.", "Writing 1. Response: “Touch each cube.”", tell="“Check it is level.”", tools=[SC(["cup"], ["cube"] * 2)]),
        N("In this problem the melon is level with 8 cubes.", "★ Level: 8 cubes.", ["Count the rows: 3, 6.", "Count on: 7, 8."],
          "Frame: “The mass of the melon is 8 cubes.”", "Cross off each cube as you count.", "Writing 6. Response: “Count the top row too.”",
          tell="“Cross off each cube.”", tools=[SC(["apple"], ["cube"] * 8)]),
        N("In this problem we draw 3 cubes.", "★★ The mass is 3 cubes: 3 cubes make it level.", ["Draw 1, 2, 3 cubes.", "Stop at 3."],
          "Frame: “I drew 3 cubes.”", "Put 3 real cubes first.", "Drawing 4. Response: “Count the cubes you drew.”", tell="“Count as you draw.”",
          tools=[SC(["cup"], ["cube"] * 3)]),
        N("In this problem we check Faisal.", "★★ The bag side is down: heavier than 5 cubes, so not 5.", ["Is it level? No.", "Circle False."],
          "Frame: “False. The bag is heavier.”", "Show it on a real scale.", "Circling True. Response: “Level means the mass. Is it level?”",
          tell="“Only a level scale shows the mass.”", tools=[SC(["apple"], ["cube"] * 5)]),
        N("In this problem we compare 2 masses.", "★★ The can is 6 cubes, the apple 3 cubes: the can is heavier.", ["Read each mass.", "Circle the one with more cubes."],
          "Frame: “The can is heavier. 6 is more than 3.”", "Build towers of 3 and 6.", "Circling the apple. Response: “Which needs more cubes?”",
          tell="“More cubes means heavier.”", tools=[SC(["apple"], ["cube"] * 6)]),
        N("In this problem we find every scale that shows 4 cubes.", "★★★ A and C are level with 4 cubes. B is tilted: not 4.",
          ["Look at each scale.", "Is it level?", "Circle all the level ones."], "Frame: “A is level, so the mass is 4 cubes.”",
          "Cover the other pictures.", "Circling B. Response: “Is B level?”", tell="“Circle all that apply.”", reveals="Level vs tilted. Skip if overloaded.",
          tools=[SC(["cup"], ["cube"] * 4)]),
        N("In this problem we take cubes away.", "★★★ 7 cubes balance the book. Take 2 away: 5 cubes are lighter, so the book side goes down.",
          ["Take 2 away: 5 cubes.", "Which is heavier now?", "That side goes down."], "Frame: “The book goes down.”",
          "Do it on a real scale.", "Circling the cubes. Response: “Fewer cubes: lighter. Lighter goes up.”", reveals="Reasons about the tilt. Skip if overloaded.",
          tell="“Fewer cubes are lighter.”", tools=[SC(["apple"], ["cube"] * 5)]),
    ],
    "exit": [
        N("In this problem the can is level with 7 cubes.", "Level: 7 cubes.", ["Count the cubes."], "Read the sentence aloud.", "Read aloud; no prompting.",
          "Writing 6 or 8. Note it.", reveals="Reads a level scale."),
        N("In this problem the ball side is down.", "Not level, so not 4: heavier than 4 cubes.", ["Is it level?", "Circle No."], "Read aloud.",
          "Read aloud.", "Circling Yes. Note it; reteach level.", reveals="Level vs tilted."),
    ],
})
big_boxes(L)
finish(L)


# ---------- QA qw1 (27 Nov): visual / concrete support cards, warm-up teacher notes, tools preloaded ----------
from lessons import _gd as _lgd


def _set(p, **upd):
    kw = dict(getattr(p.get("guide"), "kw", None) or {})
    assert kw, p.get("prompt") or p.get("q")
    kw.update(upd); p["guide"] = gd(**kw)


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


KIND = {"apple": "apple", "ball": "ball", "cup": "cup", "car": "car", "teddy": "teddy"}   # scale tool pictures; other objects use the cup


def lvl(obj, n):                       # level scale: mass is n cubes
    k = KIND.get(obj, "cup")
    return _S([f"Put a real {obj} (or a classroom object) in one pan of a balance scale.", "Add cubes to the other pan, 1 at a time. Count each one.",
               f"Stop when the pans are level. Count the cubes: {n}.", f"Say: “The mass of the {obj} is {n} cubes.”"],
              [f"Draw the scale with the {obj} on one side and {n} cubes on the other.", "Draw the beam flat: level means the same mass.", f"Number the cubes 1 to {n}."],
              f"“Level means both sides have the same mass, so the {obj} is as heavy as {n} cubes.”", [SC([k], ["cube"] * n)])


def tilt(obj, n):                      # the object side is down: not n cubes
    k = KIND.get(obj, "cup")
    return _S([f"Put the {obj} in one pan and {n} cubes in the other.", f"The {obj} side goes down: the {obj} is heavier.", "Add more cubes until the pans are level.",
               f"The mass is more than {n} cubes."],
              ["Draw the scale tipped: the heavy side is down.", "Draw an arrow: add more cubes to the up side."],
              f"“A tilted scale shows heavier, not the mass. We need a level scale to count the mass.”", [SC([k], ["cube"] * n)])


def draw(obj, n):
    k = KIND.get(obj, "cup")
    return _S([f"Put the {obj} in one pan.", f"Put {n} cubes in the other pan, counting 1 to {n}.", "Check: the pans are level."],
              [f"Draw {n} cubes in the empty pan. Number them 1 to {n}."], f"“The mass is {n} cubes, so {n} cubes make the scale level.”", [SC([k], ["cube"] * n)])


def heavier(a, na, b, nb):
    big = a if na > nb else b
    return _S([f"Measure the {a}: {na} cubes. Measure the {b}: {nb} cubes.", f"Build 2 cube towers: {na} and {nb}.", f"The taller tower is more cubes: the {big} is heavier."],
              [f"Write the 2 masses: {a} {na} cubes, {b} {nb} cubes.", f"Ring the bigger number: {max(na, nb)}."],
              f"“More cubes means more mass. {max(na, nb)} cubes is more than {min(na, nb)} cubes, so the {big} is heavier.”",
              [SC([KIND.get(a, "cup")], [KIND.get(b, "ball")]), {"k": "compare", "a": na, "b": nb}])


for p, s in zip(L["prereq"], [
    _S(["Hold a book in one hand and a pencil in the other.", "Put them in the 2 pans of a balance scale.", "The book side goes down: the book is heavier."],
       ["Draw the scale tipped to the book side. Draw an arrow down: heavier."], "“The heavier side goes down.”", [SC(["teddy"], ["cube"])]),
    _S(["Put 2 cubes in each pan.", "Look: the pans are level.", "Take 1 cube off: the scale tips."], ["Draw the beam flat with 2 cubes on each side."],
       "“Level means both sides have the same mass.”", [SC(["cube", "cube"], ["cube", "cube"])]),
    _S(["Build a tower of 6 cubes.", "Touch each cube as you count: 1 to 6."], ["Draw the tower and number the cubes."], "“The last number tells how many cubes: 6.”",
       [{"k": "counters", "n": 6, "rows": 3}]),
]): _set(p, support=s, tools=s["tools"])
for p, s in zip(L["ido"], [lvl("apple", 3), lvl("bottle", 9)]): _set(p, support=s)
for p, s in zip(L["wedo"], [lvl("book", 6), tilt("apple", 2), draw("car", 5), heavier("pencil", 2, "book", 7)]): _set(p, support=s)
four = _S(["Put a cup with 4 cubes on 3 scales.", "Look at each scale: level or tipped?", "Only a level scale shows the mass: A and C."],
          ["Draw a tick mark under each level scale and a cross under the tipped one."], "“A tipped scale shows heavier, not the mass. Level scales A and C show 4 cubes.”",
          [SC(["cup"], ["cube"] * 4), SC(["ball"], ["cube"] * 4)])
ali = _S(["Balance a book with 7 cubes: level.", "Take away 2 cubes: 5 are left.", "Watch: the book side goes down."],
         ["Draw the scale tipped to the book side. Cross out 2 cubes."], "“The book still has the mass of 7 cubes. 5 cubes are lighter, so the book side goes down.”",
         [SC(["cup"], ["cube"] * 5)])
for p, s in zip(L["youdo"], [lvl("bottle", 4), lvl("ball", 2), lvl("melon", 8), draw("pencil", 3), tilt("bag", 5), heavier("apple", 3, "can", 6), four, ali]):
    _set(p, support=s)
for p, s in zip(L["exit"], [lvl("can", 7), tilt("ball", 4)]): _set(p, support=s)

L["warm4_guides"] = [
    _lgd(intro="In this box we count the apples.", steps=["Touch each apple once.", "Count: 1 to 7.", "Write 7."], point="The last number we say is how many apples.",
         ell="Frame: “There are ___ apples.”", tier2="Put a counter on each apple.", watch="Counting one twice. Response: “Touch each one once.”",
         tools=[{"k": "objects", "kind": "apple", "n": 7}],
         support=_S(["Put 7 counters in a line. Move each one as you count."], ["Draw a dot on each apple: 4 and 3."], "“The last number tells how many: 7.”",
                    [{"k": "objects", "kind": "apple", "n": 7}, {"k": "tenframe", "count": 7}])),
    _lgd(intro="In this box we count on to 19.", steps=["Read 16, 17, 18.", "Say the next number: 19.", "Write 19."], point="Counting on, each number is 1 more.",
         ell="Frame: “After 18 comes ___.”", tier2="Count along a number track with a finger.", watch="Writing 20. Response: “Say each number. Touch each box.”",
         tools=[{"k": "numbertrack", "from": 14, "to": 20, "marker": 18}],
         support=_S(["Put 18 counters on 2 ten frames. Add 1 more: 19."], ["Number track 14 to 20: step 1 right from 18."], "“1 more than 18 is 19.”",
                    [{"k": "numbertrack", "from": 14, "to": 20, "marker": 18}, {"k": "tenframe", "count": 18}])),
    _lgd(intro="In this box we find the heavier one.", steps=["Look at the scale.", "The melon side is down.", "Circle the melon."], point="The heavier side of a balance goes down.",
         ell="Frame: “The ___ is heavier.”", tier2="Hold a heavy and a light object, one in each hand.", watch="Circling the clip. Response: “Which side is down?”",
         tools=[{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["leaf"]}],
         support=_S(["Hold a heavy thing in one hand and a paper clip in the other.", "Put them on a balance: the heavy side goes down."], ["Draw an arrow down on the heavy side."],
                    "“Heavier things push their side down.”", [{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["leaf"]}])),
    _lgd(intro="In this box we add 3 and 4.", steps=["Count 3 dots.", "Count on 4: 4, 5, 6, 7.", "Write 7."], point="Adding puts the 2 parts together: 3 and 4 make 7.",
         ell="Frame: “3 and 4 make ___.”", tier2="Use 3 red and 4 yellow counters.", watch="Writing 34 or 6. Response: “Count all the dots.”",
         tools=[{"k": "tenframe", "count": 3, "count2": 4}],
         support=_S(["Put 3 red and 4 yellow counters on a ten frame.", "Count them all: 7."], ["Draw the domino: 3 dots and 4 dots. Count on from 4: 5, 6, 7."],
                    "“3 and 4 make 7. We can start with the bigger part and count on.”", [{"k": "tenframe", "count": 3, "count2": 4}, {"k": "dotcards", "n": 7, "parts": [3, 4]}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The balance scale with cubes (the lesson's model: level means the same mass) first; then the cubes stacked as a tower
# (the mass as a count you can see); then counting the cubes one by one, or two towers to compare which is heavier.
from lessons import set_best, set_support_tools  # noqa: E402
BAL = lambda obj, n: {"k": "scale", "mode": "balance", "left": [obj], "right": ["cube"] * n}
TW = lambda n: {"k": "cube", "n": n}
CM = lambda n: {"k": "countmat", "n": n, "kind": "cube", "layout": "line"}
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 7, "kind": "apple", "layout": "line"}, {"k": "objects", "kind": "apple", "n": 7}, {"k": "tenframe", "count": 7}],
        [{"k": "numbertrack", "from": 14, "to": 20, "marker": 18, "hide": [19]}, {"k": "tenframe", "count": 18, "frames": 2}, {"k": "numcards", "from": 14, "to": 20, "hide": [19]}],
        [{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["leaf"]}, {"k": "objects", "items": [{"kind": "apple", "n": 1}, {"kind": "leaf", "n": 1}]}],
        [{"k": "tenframe", "count": 3, "count2": 4}, {"k": "dotcards", "n": 7, "layout": "domino", "parts": [3, 4]}, {"k": "partwhole", "whole": "?", "parts": [3, 4], "answer": 7}],
    ],
    "prereq": [
        [{"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["cube"]}, {"k": "objects", "items": [{"kind": "teddy", "n": 1}, {"kind": "cube", "n": 1}]}],
        [{"k": "scale", "mode": "balance", "left": ["cube", "cube"], "right": ["cube", "cube"]}, {"k": "cube", "towers": [2, 2]}, {"k": "equationbalance", "left": "2", "right": "2", "show": "cubes"}],
        [CM(6), TW(6), {"k": "counters", "n": 6, "rows": 3}],
    ],
    "ido": [[BAL("apple", 3), TW(3), CM(3)], [BAL("cup", 9), TW(9), CM(9)]],
    "wedo": [
        [BAL("cup", 6), TW(6), CM(6)],
        [BAL("apple", 2), {"k": "cube", "towers": [2, 3]}],
        [BAL("car", 5), TW(5), {"k": "numbertrack", "from": 1, "to": 10, "marker": 5}],
        [{"k": "cube", "towers": [2, 7]}, BAL("cup", 7), {"k": "compare", "a": 2, "b": 7}],
    ],
    "youdo": [
        [BAL("cup", 4), TW(4), CM(4)],
        [BAL("ball", 2), TW(2), CM(2)],
        [BAL("apple", 8), TW(8), CM(8)],
        [BAL("cup", 3), TW(3), {"k": "numbertrack", "from": 1, "to": 10, "marker": 3}],
        [BAL("cup", 5), {"k": "cube", "towers": [5, 6]}],
        [{"k": "cube", "towers": [3, 6]}, BAL("apple", 6), {"k": "compare", "a": 3, "b": 6}],
        [BAL("cup", 4), BAL("ball", 4), TW(4)],
        [BAL("apple", 5), {"k": "cube", "towers": [7, 5]}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 6, "-1"], [6, 5, "-1"]]}],
    ],
    "exit": [[BAL("cup", 7), TW(7), CM(7)], [BAL("ball", 4), {"k": "cube", "towers": [4, 5]}]],
})
set_support_tools(L, {
    "warm": [
        ({"k": "counters", "n": 7, "rows": 7}, {"k": "objects", "kind": "apple", "n": 7}),
        ({"k": "tenframe", "count": 18, "frames": 2}, {"k": "numbertrack", "from": 14, "to": 20, "marker": 18}),
        ({"k": "scale", "mode": "balance", "left": ["apple"], "right": ["leaf"]}, {"k": "scale", "mode": "balance", "left": ["apple"], "right": ["leaf"]}),
        ({"k": "tenframe", "count": 3, "count2": 4}, {"k": "dotcards", "n": 7, "layout": "domino", "parts": [3, 4]}),
    ],
    "prereq": [({"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["cube"]}, {"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["cube"]}),
               ({"k": "scale", "mode": "balance", "left": ["cube", "cube"], "right": ["cube", "cube"]}, {"k": "cube", "towers": [2, 2]}),
               (TW(6), CM(6))],
    "ido": [(BAL("apple", 3), TW(3)), (BAL("cup", 9), TW(9))],
    "wedo": [(BAL("cup", 6), TW(6)), (BAL("apple", 2), {"k": "cube", "towers": [2, 3]}), (BAL("car", 5), TW(5)),
             ({"k": "cube", "towers": [2, 7]}, {"k": "compare", "a": 2, "b": 7})],
    "youdo": [(BAL("cup", 4), TW(4)), (BAL("ball", 2), TW(2)), (BAL("apple", 8), TW(8)), (BAL("cup", 3), TW(3)),
              (BAL("cup", 5), {"k": "cube", "towers": [5, 6]}), ({"k": "cube", "towers": [3, 6]}, {"k": "compare", "a": 3, "b": 6}),
              ([BAL("cup", 4), BAL("ball", 4)], TW(4)), (BAL("apple", 5), {"k": "cube", "towers": [7, 5]})],
    "exit": [(BAL("cup", 7), TW(7)), (BAL("ball", 4), {"k": "cube", "towers": [4, 5]})],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'countmat', 'n': 7, 'kind': 'apple', 'layout': 'line'}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[18, 19, 20], answer=19, correct_when='Points to or taps 19: 19', tool={'k': 'numbertrack', 'from': 14, 'to': 20, 'marker': 18, 'hide': [19]}),
        dict(mode='hold_up', card='word', prompt='Show the melon card or the clip card.', choices=['melon', 'clip'], answer='melon', correct_when='Shows melon: melon', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['leaf']}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 3, 'count2': 4}),
    ],
    "prereq": [
        dict(mode='hold_up', card='word', prompt='Show the book card or the pencil card.', choices=['book', 'pencil'], answer='book', correct_when='Shows book: the book', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['cube']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the scale level?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube', 'cube'], 'right': ['cube', 'cube']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'cube', 'layout': 'line'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube', 'cube', 'cube']}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'scale', 'mode': 'balance', 'left': ['cup'], 'right': ['cube', 'cube', 'cube', 'cube', 'cube', 'cube', 'cube', 'cube', 'cube']}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'scale', 'mode': 'balance', 'left': ['cup'], 'right': ['cube', 'cube', 'cube', 'cube', 'cube', 'cube']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the mass 2 cubes?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. The apple is heavier than 2 cubes. Add more cubes until it is level.', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube', 'cube']}),
        dict(mode='build', prompt='Put 5 cubes on the scale.', correct_when='Builds it: 5 cubes drawn on the empty side.', tool={'k': 'scale', 'mode': 'balance', 'left': ['car'], 'right': ['cube', 'cube', 'cube', 'cube', 'cube']}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the book (7 cubes is more than 2 cubes)', tool={'k': 'cube', 'towers': [2, 7]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'scale', 'mode': 'balance', 'left': ['cup'], 'right': ['cube', 'cube', 'cube', 'cube']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'scale', 'mode': 'balance', 'left': ['ball'], 'right': ['cube', 'cube']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube', 'cube', 'cube', 'cube', 'cube', 'cube', 'cube', 'cube']}),
        dict(mode='build', prompt='Put 3 cubes on the scale.', correct_when='Builds it: 3 cubes drawn on the empty side.', tool={'k': 'scale', 'mode': 'balance', 'left': ['cup'], 'right': ['cube', 'cube', 'cube']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Faisal right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. The bag side is down: the bag is heavier.', tool={'k': 'scale', 'mode': 'balance', 'left': ['cup'], 'right': ['cube', 'cube', 'cube', 'cube', 'cube']}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the can (6 cubes)', tool={'k': 'cube', 'towers': [3, 6]}),
        dict(mode='point', prompt='Point to all the scales that show a mass of 4 cubes.', correct_when='Points to A and C (level). Not B (tilted).', tool={'k': 'scale', 'mode': 'balance', 'left': ['cup'], 'right': ['cube', 'cube', 'cube', 'cube']}),
        dict(mode='point', prompt='Point to the answer.', correct_when='Points to the book (it is now heavier than 5 cubes)', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube', 'cube', 'cube', 'cube', 'cube']}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'scale', 'mode': 'balance', 'left': ['cup'], 'right': ['cube', 'cube', 'cube', 'cube', 'cube', 'cube', 'cube']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the mass of the ball 4 cubes?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. The ball is heavier than 4 cubes.', tool={'k': 'scale', 'mode': 'balance', 'left': ['ball'], 'right': ['cube', 'cube', 'cube', 'cube']}),
    ],
})
