"""Grade 1 · Compare mass.
Sources: WRM Y2 Spring Block 4 (Mass, capacity and temperature) Step 1 teaching slides, worksheet, answers, TA
pre-teach and its Guide D teaching guide (Curriculum Hub). A balance scale compares mass: the heavier object pushes its
side down, the lighter side goes up, level means the same mass. Measure mass in cubes (the book balances 5 cubes) and
compare by the number of cubes. Bigger is not always heavier. Simplified for Grade 1 (SPED / ELL). CCSS K.MD.A.2 as
listed on the site. Test formats practised: "circle all that apply", True / False with "Explain why", 3-option
choices, a 2-step word problem with a working grid. Pictures are our own: balance scales with plain objects and
cubes. Year build yb49."""
import svg  # off-grade audit: base10 pictures for the warm-up
from defs._yb49 import (N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, finish, W)
from defs._yb49 import balance as _bal
from defs._k_w09 import trk
from defs.g1_count_money_pence import C

SC = lambda l, r: {"k": "scale", "mode": "balance", "left": l, "right": r}
GR = {"k": "grid", "cols": 8, "rows": 5}
CUBES = lambda n: ["cube"] * n


def balance(left, right, tip, w=360):
    """a big balance scale (marked as a picture to look at closely, so the sheet gives it room)."""
    return W(_bal(left, right, tip, W=w))

WARM4 = [
    calc("9 + 6 =", "15", "Add within 20", "fluency"),
    Wm(wq("Count the tens and ones.", svg.base10(2, 5)) + big("{B}"), "25", "Count the tens and ones: 2 tens and 5 ones.", "Place value", "last month"),   # off-grade audit 27 Nov: was a money box (money is 2.MD.C.8)
    Wm(wq("Count in 5s.", trk([30, 35, 40, None, None], cell=64, h=60, fs=30)), "45, 50", "Count in 5s: 30, 35, 40, ___, ___", "Count in 5s", "last week"),
    Wm(wq("Compare. Write &lt;, &gt; or =.", None, None) + big("45 {B} 54"), "<", "45 ___ 54", "Compare numbers", "last term"),
]

L = dict(
    id="G1_Compare_mass", warm_h=30, check_h=46,
    tools=["scale", "cube", "counters", "numbertrack"],
    grade="Grade 1",
    title="Compare mass",
    ican="I can use a balance to find which is heavier or lighter.",
    ccss="K.MD.A.2",
    wrm="WRM Year 2 · Spring Block 4 · Step 1",
    prereq=[
        dict(q=wq("Circle the bigger number.", None, None) + choices(["7", "4"]), a="7", slide="Circle the bigger number: 7 or 4."),
        calc("5 + 3 =", "8", "Add", "check"),
        dict(q=wq("Circle the word that means harder to lift.", None, None) + choices(["heavy", "light"]), a="heavy", slide="Circle the word that means harder to lift: heavy or light."),
    ],
    intro=dict(
        vocab=[("heavier", "harder to lift: its side goes down"), ("lighter", "easier to lift: its side goes up"),
               ("balance", "level: they have the same mass")],
        svg=_bal("melon", "apple", "left", W=380),
        rule="The heavier side goes down. The lighter side goes up. Level means the same mass.",
        stem="The ___ is heavier than the ___. The ___ is lighter than the ___.",
    ),
    ido=[
        dict(prompt="Circle the heavier object.", svg=balance("melon", "apple", "left"), work=choices(["melon", "apple"]), a="melon",
             notes="The melon side is down, so the melon is heavier. The apple side is up: it is lighter."),
        dict(prompt="Count the cubes.", svg=balance("book", CUBES(5), "level", w=372), work=fr("The book balances {B} cubes."), a="5",
             notes="The scale is level, so the book and the cubes have the same mass. 5 cubes."),
        dict(prompt="The cup balances 2 cubes. The can balances 4 cubes. Circle the heavier.", svg=None, work=choices(["cup", "can"]), a="can",
             notes="4 cubes is more than 2 cubes, so the can is heavier. More cubes, more mass."),
    ],
    wedo=[
        dict(prompt="Complete. Circle the word.", svg=balance("apple", "pencil", "left"), work=fr("The pencil is ___ than the apple.") + choices(["heavier", "lighter"]),
             a="lighter"),
        dict(prompt="Count the cubes.", svg=balance("cup", CUBES(4), "level"), work=fr("The cup balances {B} cubes."), a="4"),
        dict(prompt="Circle True or False. The can is heavier than 3 cubes.", svg=balance("can", CUBES(3), "right"), work=TF, a="False (the cubes go down)"),
        dict(prompt="The apple balances 3 cubes. The ball balances 5 cubes. Circle the lighter.", svg=None, work=choices(["apple", "ball"]), a="apple"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the heavier object.", svg=balance("melon", "spoon", "left"), work=choices(["melon", "spoon"]), a="melon"),
        dict(stars=1, prompt="Circle the lighter object.", svg=balance("book", "pencil", "left"), work=choices(["book", "pencil"]), a="pencil"),
        dict(stars=1, prompt="Count the cubes.", svg=balance("car", CUBES(6), "level"), work=fr("The car balances {B} cubes."), a="6"),
        dict(stars=2, prompt="Look at the scale. Circle the words that match the cup.", svg=balance("cup", "apple", "level"), work=choices(["heavier", "lighter", "the same mass"]), a="the same mass"),
        dict(stars=2, prompt="The bag balances 6 cubes. The cup balances 2 cubes. Circle the lighter.", svg=None, work=choices(["bag", "cup"]), a="cup"),
        dict(stars=2, prompt="Circle all that are true.", svg=balance("bottle", "pencil", "left"),
             work=choices(["The bottle is heavier.", "The pencil is lighter.", "The pencil is heavier."]), a="The bottle is heavier. The pencil is lighter."),
        dict(stars=3, prompt="The bag balances 7 cubes. The book balances 4 cubes. 1. Circle the heavier. 2. Find how many more cubes.",
             multistep=True, work=True, a="the bag; 3 more cubes (7 − 4 = 3)"),
        dict(stars=3, prompt="Khawla says: “The ball is heavier. Its side is up.” Circle Yes or No. Explain why.", svg=balance("ball", "book", "right"),
             work=choices(["Yes", "No"]) + fr("I know because ___."), a="No: the book side is down, so the book is heavier"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the heavier object. Explain why.", svg=balance("ball", "apple", "left"), work=choices(["ball", "apple"]) + fr("I know because ___."),
             a="ball: its side is down"),
        dict(wide=True, prompt="The apple balances 3 cubes. The melon balances 5 cubes. Circle the heavier.", svg=None, work=choices(["apple", "melon"]),
             a="melon (5 cubes is more than 3)"),
    ],
)
L["student_intro"] = "In this lesson we will use a balance. We will find which is heavier and which is lighter."
finish_warm(L, WARM4, "Give cubes for box 1, rods and cubes for box 2, a number track for box 3 and base 10 for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 4 · Step 1 · Compare mass"
L["guide_url"] = "https://drive.google.com/file/d/128E8XUZPI5YeffvHwh4yOCRqBHhijBh6/view"
L["guide"] = guide(
    one="A balance scale compares mass: the heavier object pushes its side down, the lighter side goes up, and level means the same mass: “The ___ is heavier than the ___.”",
    dnm="down means heavier. Bigger is not always heavier: look at the scale, not the size.",
    model="A real balance scale with classroom objects and cubes; the pictures show the same.",
    avoid="Grams and kilograms (later); judging mass by size.",
    strands=["add within 20 (fluency)", "tens and ones (last month)", "count in 5s (last week)", "compare numbers (last term)"],
    checks=["7 is bigger than 4.", "5 + 3 = 8.", "Heavy means harder to lift."],
    gate="if heavier and lighter are not secure, stay here: lift 2 real objects, one in each hand, and say “heavier” and “lighter”.",
    vocab=[("heavier", "harder to lift: its side goes down"), ("lighter", "easier to lift: its side goes up"), ("balance", "level: the same mass")],
    words=["“Which side is down? So which is heavier?”", "“Is the scale level? What does that tell us?”", "“How many cubes balance the book?”"],
    routine="Look at the scale, find the side that is down, say the sentence, circle or write.",
    route=["Hold 2 objects: say heavier and lighter.", "Put them on a real balance: the heavier side goes down.",
           "Level: the 2 sides have the same mass.", "Measure with cubes: add cubes until the scale is level, count them.",
           "Compare by cubes: more cubes, heavier.", "Khawla’s mistake: a small object can be heavier."],
    ido_watch=["<b>Says the side that is up is heavier:</b> “Push down on one pan. Which side goes down? The heavy side.”",
               "<b>Counts cubes when the scale is not level:</b> “Is it level? Only level means the same.”"],
    talk="Partner A points to the side that is down, partner B says “The ___ is heavier than the ___.” Swap.",
    wedo_watch=["<b>Says heavier for the pencil:</b> “Its side is up. Up is lighter.”",
                "<b>Picks the object with fewer cubes as heavier:</b> “More cubes means more mass.”"],
    stuck="Use a real balance and real objects. Forced choice: “Down or up?” before “Heavier or lighter?”",
    indep="Check every student's first ★ problem within 2 minutes. A real balance on the table. Read each question aloud.",
    skip="Protect: down = heavier, up = lighter, level = same mass. Leave the 2-step cube problem and Explain item until reading the scale is secure.",
    exits=["ball: reads the scale and explains with “its side is down”.", "melon: compares with cube counts (5 &gt; 3)."],
    show="Show the ball and apple scale. “Which side is down? How do you know it is heavier?”",
    stems="“The ___ is heavier than the ___.” “The ___ is lighter than the ___.” “The ___ balances ___ cubes.”",
    support="A real balance scale, cubes, classroom objects (a book, a cup, an apple).",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: heavier, lighter, balance.",
                      point="The heavier object pushes its side down; level means both sides have the same mass.",
                      ell="Push one hand down: “heavier”. Lift the other hand up: “lighter”. Hold both level: “balance”.",
                      student="“The melon is heavier than the apple.” Rehearse: choral, partner, on your own.",
                      tier2="Students hold a book and a pencil, one in each hand, then put them on a real balance.",
                      watch="Students who think up means heavier. Response: “The heavy one pulls its side down.”")

attach(L, {
    "prereq": [
        N("In this problem we find the bigger number.", "7 is more than 4.", ["Count to 7.", "Count to 4.", "Circle 7."],
          "Frame: “7 is bigger than 4.”", "Build 2 cube towers.", "Circling 4. Response: “Which tower is taller?”"),
        N("In this problem we add 5 and 3.", "5 and 3 more is 8.", ["Start at 5.", "Count on 3.", "Write 8."],
          "Frame: “5 + 3 = 8.”", "Use cubes.", "Writing 7. Response: “Count on from 5.”", tools=[GR]),
        N("In this problem we use the word heavy.", "Heavy things are harder to lift.", ["Lift a book.", "Lift a pencil.", "Circle heavy."],
          "Frame: “Heavy means harder to lift.”", "Hold 2 real objects.", "Circling light. Response: “Which is harder to lift?”"),
    ],
    "ido": [
        N("In this problem we read a balance.", "The melon pushes its side down because it is heavier.", ["Find the side that is down.", "It is the melon.", "Circle melon."],
          "Frame: “The melon is heavier than the apple.”", "Use a real balance.", "Circling apple. Response: “Which side is down?”",
          say="“Which side is down? So which is heavier?”", tools=[SC(["apple"], ["cube"])]),
        N("In this problem we measure with cubes.", "The scale is level, so the book has the same mass as 5 cubes.", ["Is it level? Yes.", "Count the cubes.", "Write 5."],
          "Frame: “The book balances 5 cubes.”", "Add cubes to a real balance until it is level.", "Counting before it is level. Response: “Only level means the same.”",
          tools=[SC(["teddy"], CUBES(5))]),
        N("In this problem we compare cube counts.", "The can balances more cubes (4 &gt; 2), so it is heavier.", ["Cup: 2 cubes.", "Can: 4 cubes.", "4 is more: circle can."],
          "Frame: “The can is heavier because 4 is more than 2.”", "Build 2 towers: 2 and 4.", "Circling cup. Response: “Which has more cubes?”"),
    ],
    "wedo": [
        N("In this problem we use the word lighter.", "The pencil side is up, so the pencil is lighter.", ["Find the side that is up.", "It is the pencil.", "Circle lighter."],
          "Frame: “The pencil is lighter than the apple.”", "Use a real balance.", "Circling heavier. Response: “Up is lighter.”", tools=[SC(["apple"], ["leaf"])]),
        N("In this problem we measure with cubes.", "Level means the same mass: the cup has the mass of 4 cubes.", ["Is it level? Yes.", "Count the cubes.", "Write 4."],
          "Frame: “The cup balances 4 cubes.”", "Use a real balance.", "Writing 3. Response: “Touch each cube as you count.”", tools=[SC(["cup"], CUBES(4))]),
        N("In this problem we check a fact.", "The cubes side is down, so the cubes are heavier and the can is lighter.", ["Find the side that is down.", "It is the cubes.", "Circle False."],
          "Frame: “The can is lighter than 3 cubes.”", "Use a real balance.", "Circling True. Response: “Which side is down?”", tools=[SC(["cup"], CUBES(3))]),
        N("In this problem we compare cube counts.", "The apple balances fewer cubes (3 &lt; 5), so it is lighter.", ["Apple: 3.", "Ball: 5.", "Fewer cubes: circle apple."],
          "Frame: “The apple is lighter because 3 is less than 5.”", "Build 2 towers.", "Circling ball. Response: “Lighter has fewer cubes.”"),
    ],
    "youdo": [
        N("In this problem we read a balance.", "The melon side is down: it is heavier.", ["Find the side that is down.", "Circle it."], "Frame: “The melon is heavier.”",
          "Use a real balance.", "Circling spoon. Response: “Which side is down?”", tell="“Down is heavier.”"),
        N("In this problem we find the lighter object.", "The pencil side is up: it is lighter.", ["Find the side that is up.", "Circle it."], "Frame: “The pencil is lighter.”",
          "Use a real balance.", "Circling book. Response: “Lighter goes up.”", tell="“Up is lighter.”"),
        N("In this problem we measure with cubes.", "Level: the car has the mass of 6 cubes.", ["Check it is level.", "Count the cubes.", "Write 6."], "Frame: “The car balances 6 cubes.”",
          "Touch each cube.", "Writing 5. Response: “Count again.”", tell="“Touch each cube as you count.”", tools=[SC(["car"], CUBES(6))]),
        N("In this problem we read a level scale.", "Level means the same mass.", ["Is a side down? No.", "It is level.", "Circle the same mass."],
          "Frame: “The cup and the apple have the same mass.”", "Use a real balance.", "Circling heavier. Response: “Is one side down?”",
          tell="“Level means the same.”", tools=[SC(["cup"], ["apple"])]),
        N("In this problem we compare cube counts.", "2 is fewer than 6, so the cup is lighter.", ["Bag: 6.", "Cup: 2.", "Circle cup."],
          "Frame: “The cup is lighter because 2 is less than 6.”", "Build 2 towers.", "Circling bag. Response: “Lighter has fewer cubes.”",
          tell="“Fewer cubes is lighter.”"),
        N("In this problem we circle all that are true.", "The bottle is down (heavier) and the pencil is up (lighter): 2 are true.",
          ["Read each sentence.", "Check the scale.", "Circle all the true ones."], "Frame: “The bottle is heavier.”", "Read each sentence aloud.",
          "Circling only 1. Response: “Circle all that are true.”", tell="“There can be more than 1 answer.”"),
        N("In this problem we do 2 steps.", "7 cubes is more than 4, so the bag is heavier; 7 − 4 = 3 more cubes.",
          ["Compare 7 and 4.", "Circle the bag.", "Find the difference: 7 − 4 = 3."], "Frame: “The bag is heavier by 3 cubes.”",
          "Build towers of 7 and 4 on the grid.", "Writing 11 (7 + 4). Response: “How many more? Find the difference.”",
          tell="“Do step 1, then step 2.”", reveals="Compares mass with cubes. Skip if overloaded.", tools=[GR]),
        N("In this problem we check Khawla’s idea.", "Up means lighter: the ball side is up, so the book is heavier.", ["Find the side that is down: the book.", "So the ball is lighter.", "Circle No."],
          "Frame: “Khawla is wrong because the book side is down.”", "Use a real balance.", "Circling Yes. Response: “Is up heavier or lighter?”",
          tell="“Look at which side is down.”", tools=[SC(["ball"], ["teddy"])]),
    ],
    "exit": [
        N("In this problem we read a balance and explain.", "The ball side is down, so the ball is heavier.", ["Find the side that is down.", "Circle ball.", "Say why."],
          "Read the question aloud.", "Read aloud; no prompting.", "Circling apple. Note it.", reveals="Reads the scale and explains."),
        N("In this problem we compare cube counts.", "5 is more than 3, so the melon is heavier.", ["Compare 3 and 5.", "Circle melon."],
          "Read the question aloud.", "Read aloud.", "Circling apple. Note it.", reveals="Compares mass with cubes."),
    ],
})
finish(L)


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): tools on every problem, support card on every problem, warm-up guides ----------
import re as _re  # noqa: E402
from lessons import _gd  # noqa: E402


def _settools(p, tools):
    import json as _j, html as _h
    new = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>'
    g = p.get("guide", "")
    p["guide"] = _re.sub(r'^<div class="gtools" data-tools="[^"]*"></div>', lambda m: new, g, 1) if g.startswith('<div class="gtools"') else new + g


def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gd(support=d)


SCL = lambda l, r, lab: dict(SC(l, r), label=f"Scale: {lab}")
TW = lambda a, b, la, lb: {"k": "barmodel", "mode": "compare", "bars": [{"label": la, "value": a}, {"label": lb, "value": b}], "diff": "?", "unit": "cubes", "answer": abs(a - b)}


def _bal(h, l, tool, level=False):
    if level:
        return dict(concrete=[f"Put a real {h} and a {l} (or cubes) on a balance.", "Watch the pans: they stop level.", "Level: neither side is down."],
                    visual=["Draw a ruler across both pans.", "The line is flat: same mass."], say="“Level means the same mass.”", tools=[tool])
    return dict(concrete=[f"Hold the {h} in one hand and the {l} in the other.", "Which hand feels pulled down?", f"Put them on a real balance: the {h} side goes down."],
                visual=["Draw an arrow down on the low pan and up on the high pan.", f"Write “heavier” under the {h}, “lighter” under the {l}."],
                say=f"“The {h} side is down, so the {h} is heavier than the {l}.”", tools=[tool])


def _cubes(obj, n, tool):
    return dict(concrete=[f"Put the {obj} on one pan of a real balance.", "Add cubes to the other pan, 1 at a time.", f"Stop when it is level. Count: {n} cubes."],
                visual=[f"Touch and number each cube in the picture: 1 to {n}.", "Check the scale is level first."],
                say=f"“Level, so the {obj} has the same mass as {n} cubes.”", tools=[tool, {"k": "counters", "n": n}])


def _cmp(a, la, b, lb, want):
    h, l = (la, lb) if a > b else (lb, la)
    return dict(concrete=[f"Build a tower of {a} cubes for the {la} and {b} cubes for the {lb}.", "Stand them side by side.", f"The taller tower is heavier: the {h}."],
                visual=[f"Draw 2 bars: {a} and {b} squares.", f"Circle the {'longer' if want == 'heavier' else 'shorter'} bar."],
                say=f"“{max(a, b)} cubes is more than {min(a, b)}, so the {h} is heavier and the {l} is lighter.”", tools=[TW(a, b, la, lb)])


_settools(L["prereq"][0], [{"k": "compare", "a": 7, "b": 4}])
_sup(L["prereq"][0], concrete=["Build towers of 7 and 4 cubes.", "The taller tower is bigger."], visual=["Mark 4 and 7 on a number track.", "7 comes later: it is bigger."],
     say="“7 is more than 4.”", tools=[{"k": "compare", "a": 7, "b": 4}, {"k": "numbertrack", "from": 0, "to": 10}])
_settools(L["prereq"][1], [{"k": "tenframe", "count": 5, "count2": 3}])
_sup(L["prereq"][1], concrete=["Put 5 counters and 3 more on a ten frame.", "Count on from 5: 6, 7, 8."], visual=["Draw a number line 0 to 10.", "Jump 3 from 5: 8."],
     say="“5, then 6, 7, 8.”", tools=[{"k": "tenframe", "count": 5, "count2": 3}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[5, 8, "+3"]]}])
_settools(L["prereq"][2], [SCL(["teddy"], ["leaf"], "heavy and light")])
_sup(L["prereq"][2], concrete=["Lift a book, then a pencil.", "The book is harder to lift: heavy."], visual=["Draw a person lifting a big box: heavy.", "Draw a feather: light."],
     say="“Heavy means harder to lift.”", tools=[SCL(["teddy"], ["leaf"], "heavy and light")])
_settools(L["ido"][0], [SCL(["ball", "ball"], ["apple"], "melon and apple")])
_sup(L["ido"][0], **_bal("melon", "apple", SCL(["ball", "ball"], ["apple"], "melon and apple")))
_settools(L["ido"][1], [SCL(["teddy"], CUBES(5), "book and 5 cubes")])
_sup(L["ido"][1], **_cubes("book", 5, SCL(["teddy"], CUBES(5), "book and 5 cubes")))
_settools(L["ido"][2], [TW(4, 2, "can", "cup")])
_sup(L["ido"][2], **_cmp(2, "cup", 4, "can", "heavier"))
_settools(L["wedo"][0], [SCL(["apple"], ["leaf"], "apple and pencil")])
_sup(L["wedo"][0], **_bal("apple", "pencil", SCL(["apple"], ["leaf"], "apple and pencil")))
_sup(L["wedo"][1], **_cubes("cup", 4, SC(["cup"], CUBES(4))))
_settools(L["wedo"][2], [SCL(["cup"], CUBES(3), "can and 3 cubes")])
_sup(L["wedo"][2], **_bal("3 cubes", "can", SCL(["cup"], CUBES(3), "can and 3 cubes")) | dict(say="“The cubes side is down, so the can is lighter. False.”"))
_settools(L["wedo"][3], [TW(3, 5, "apple", "ball")])
_sup(L["wedo"][3], **_cmp(3, "apple", 5, "ball", "lighter"))
_settools(L["youdo"][0], [SCL(["ball", "ball"], ["leaf"], "melon and spoon")])
_sup(L["youdo"][0], **_bal("melon", "spoon", SCL(["ball", "ball"], ["leaf"], "melon and spoon")))
_settools(L["youdo"][1], [SCL(["teddy"], ["leaf"], "book and pencil")])
_sup(L["youdo"][1], **_bal("book", "pencil", SCL(["teddy"], ["leaf"], "book and pencil")))
_sup(L["youdo"][2], **_cubes("car", 6, SC(["car"], CUBES(6))))
_sup(L["youdo"][3], **_bal("cup", "apple", SC(["cup"], ["apple"]), level=True))
_settools(L["youdo"][4], [TW(6, 2, "bag", "cup")])
_sup(L["youdo"][4], **_cmp(6, "bag", 2, "cup", "lighter"))
_settools(L["youdo"][5], [SCL(["cup"], ["leaf"], "bottle and pencil")])
_sup(L["youdo"][5], **_bal("bottle", "pencil", SCL(["cup"], ["leaf"], "bottle and pencil")) | dict(ideas="Read each sentence and point to the scale. 2 sentences are true."))
_settools(L["youdo"][6], [TW(7, 4, "bag", "book"), GR])
_sup(L["youdo"][6], **_cmp(7, "bag", 4, "book", "heavier") | dict(ideas="How many more: count the cubes above the shorter tower: 3."))
_sup(L["youdo"][7], **_bal("book", "ball", SC(["ball"], ["teddy"])) | dict(say="“The ball side is up, so the ball is lighter. Khawla is wrong.”"))
_settools(L["exit"][0], [SCL(["ball"], ["apple"], "ball and apple")])
_sup(L["exit"][0], **_bal("ball", "apple", SCL(["ball"], ["apple"], "ball and apple")))
_settools(L["exit"][1], [TW(3, 5, "apple", "melon")])
_sup(L["exit"][1], **_cmp(3, "apple", 5, "melon", "heavier"))

L["warm4_guides"] = [
    _gd(intro="In this box we add 9 and 6.", steps=["Show 9 on a ten frame.", "Move 1 from the 6 to make 10.", "10 and 5 is 15."], point="Make 10 first: 6 is 1 and 5.",
        ell="Frame: “9 + 6 = ___.”", tier2="Use two ten frames.", watch="Writing 14 or 16. Response: “Fill the frame first.”",
        tools=[{"k": "tenframe", "count": 9, "count2": 6}],
        support=dict(concrete=["Put 9 and 6 counters on two ten frames.", "Move 1 to fill the first frame.", "10 and 5 is 15."], visual=["Draw a number line 0 to 20.", "Jump 1 to 10, then 5 more."],
                     say="“Make 10. 10 and 5 is 15.”", tools=[{"k": "tenframe", "count": 9, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}])),
    _gd(intro="In this box we count tens and ones.", steps=["Count the rods in 10s: 10, 20.", "Count on the ones to 25.", "Write 25."],
        point="A rod is 1 ten. Count the tens first, then count on the ones.", ell="Frame: “2 tens and 5 ones is 25.”",
        tier2="Lay real rods and cubes on the picture.", watch="Counting every cube in a rod as 1. Response: “A rod is 1 ten. Say 10, 20.”",
        tools=[{"k": "bundles", "tens": 2, "ones": 5}],
        support=dict(concrete=["Take 2 ten rods and 5 cubes.", "Count the rods in 10s, then count on the cubes."], visual=["Draw 2 sticks and 5 dots.", "Count 10, 20, then the dots."],
                     say="“2 tens and 5 ones is 25.”", tools=[{"k": "bundles", "tens": 2, "ones": 5}])),
    _gd(intro="In this box we count in 5s.", steps=["Say 30, 35, 40.", "5 more: 45.", "5 more: 50."], point="Each count is 5 more.",
        ell="Count aloud in 5s.", tier2="Use a hundred square.", watch="Writing 41, 42. Response: “Jump 5 each time.”",
        tools=[{"k": "hundred", "window": [21, 50], "multiples": 5, "hide": [45, 50]}],
        support=dict(concrete=["Lay towers of 5 cubes: 6 towers is 30.", "Add a tower: 35, 40, 45, 50."], visual=["Shade the 5s on a hundred square.", "Read on from 40: 45, 50."],
                     say="“5 more each time.”", tools=[{"k": "hundred", "window": [21, 50], "multiples": 5, "hide": [45, 50]}, {"k": "numbertrack", "from": 30, "to": 50}])),
    _gd(intro="In this box we compare 45 and 54.", steps=["45 has 4 tens. 54 has 5 tens.", "4 tens is less.", "Write &lt;."], point="Compare the tens first.",
        ell="Frame: “45 is less than 54.”", tier2="Build both with base 10.", watch="Writing &gt; (same digits). Response: “Count the tens.”",
        tools=[{"k": "compare", "a": 45, "b": 54}],
        support=dict(concrete=["Build 45 and 54 with rods and cubes.", "Count the rods: 4 and 5."], visual=["Mark 45 and 54 on a number line.", "45 comes first: less."],
                     say="“The open side faces the greater number.”", tools=[{"k": "compare", "a": 45, "b": 54}, {"k": "bundles", "tens": 5, "ones": 4}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 9, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}, {"k": "partwhole", "whole": "?", "parts": [9, 6], "answer": 15}],
        [{"k": "bundles", "tens": 2, "ones": 5}, {"k": "base10", "a": 25, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 25}],
        [{"k": "hundred", "window": [21, 50], "multiples": 5, "hide": [45, 50]}, {"k": "numbertrack", "from": 30, "to": 50}, {"k": "numberline", "from": 20, "to": 50, "step": 1, "labels": "ends", "marks": [45, 50]}],
        [{"k": "compare", "a": 45, "b": 54}, {"k": "bundles", "tens": 5, "ones": 4}, {"k": "base10", "a": 45, "b": 54, "op": "show", "cols": ["T", "O"]}],
    ],
    "prereq": [
        [{"k": "cube", "towers": [7, 4]}, {"k": "compare", "a": 7, "b": 4}, {"k": "numbertrack", "from": 0, "to": 10}],
        [{"k": "numbertrack", "from": 0, "to": 10}, {"k": "tenframe", "count": 5, "count2": 3}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[5, 8, "+3"]]}],
        [{"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["leaf"], "label": "Scale: heavy and light"}, {"k": "balance", "left": ["teddy"], "right": ["leaf"]}],
    ],
    "ido": [
        [{"k": "scale", "mode": "balance", "left": ["ball", "ball"], "right": ["apple"], "label": "Scale: melon and apple"}, {"k": "balance", "left": ["ball", "ball"], "right": ["apple"]}],
        [{"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["cube", "cube", "cube", "cube", "cube"], "label": "Scale: book and 5 cubes"}, {"k": "counters", "n": 5}, {"k": "tenframe", "count": 5}],
        [{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["cube", "cube"]}, {"k": "cube", "towers": [2, 4]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "can", "value": 4}, {"label": "cup", "value": 2}], "diff": "?", "unit": "cubes", "answer": 2}],
    ],
    "wedo": [
        [{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["leaf"], "label": "Scale: apple and pencil"}, {"k": "balance", "left": ["apple"], "right": ["leaf"]}],
        [{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["cube", "cube", "cube", "cube"]}, {"k": "counters", "n": 4}, {"k": "tenframe", "count": 4}],
        [{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["cube", "cube", "cube"], "label": "Scale: can and 3 cubes"}, {"k": "balance", "left": ["cup"], "right": ["cube", "cube", "cube"]}],
        [{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube", "cube", "cube"]}, {"k": "cube", "towers": [3, 5]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "apple", "value": 3}, {"label": "ball", "value": 5}], "diff": "?", "unit": "cubes", "answer": 2}],
    ],
    "youdo": [
        [{"k": "scale", "mode": "balance", "left": ["ball", "ball"], "right": ["leaf"], "label": "Scale: melon and spoon"}, {"k": "balance", "left": ["ball", "ball"], "right": ["leaf"]}],
        [{"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["leaf"], "label": "Scale: book and pencil"}, {"k": "balance", "left": ["teddy"], "right": ["leaf"]}],
        [{"k": "scale", "mode": "balance", "left": ["car"], "right": ["cube", "cube", "cube", "cube", "cube", "cube"]}, {"k": "counters", "n": 6}, {"k": "tenframe", "count": 6}],
        [{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["apple"]}, {"k": "balance", "left": ["cup"], "right": ["apple"]}],
        [{"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["cube", "cube", "cube", "cube", "cube", "cube"]}, {"k": "cube", "towers": [6, 2]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "bag", "value": 6}, {"label": "cup", "value": 2}], "diff": "?", "unit": "cubes", "answer": 4}],
        [{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["leaf"], "label": "Scale: bottle and pencil"}, {"k": "balance", "left": ["cup"], "right": ["leaf"]}],
        [{"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["cube", "cube", "cube", "cube", "cube", "cube", "cube"]}, {"k": "cube", "towers": [7, 4]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "bag", "value": 7}, {"label": "book", "value": 4}], "diff": "?", "unit": "cubes", "answer": 3}],
        [{"k": "scale", "mode": "balance", "left": ["ball"], "right": ["teddy"]}, {"k": "balance", "left": ["ball"], "right": ["teddy"]}],
    ],
    "exit": [
        [{"k": "scale", "mode": "balance", "left": ["ball"], "right": ["apple"], "label": "Scale: ball and apple"}, {"k": "balance", "left": ["ball"], "right": ["apple"]}],
        [{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube", "cube", "cube"]}, {"k": "cube", "towers": [3, 5]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "apple", "value": 3}, {"label": "melon", "value": 5}], "diff": "?", "unit": "cubes", "answer": 2}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 9, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}),
        ({"k": "base10", "a": 25, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 5}),
        ({"k": "hundred", "window": [21, 50], "multiples": 5, "hide": [45, 50]}, {"k": "numbertrack", "from": 30, "to": 50}),
        ({"k": "base10", "a": 45, "b": 54, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 40, "to": 60, "marks": [45, 54]}),
    ],
    "prereq": [
        ({"k": "cube", "towers": [7, 4]}, {"k": "numbertrack", "from": 0, "to": 10}),
        ({"k": "tenframe", "count": 5, "count2": 3}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[5, 8, "+3"]]}),
        ({"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["leaf"], "label": "Scale: heavy and light"}, {"k": "balance", "left": ["teddy"], "right": ["leaf"]}),
    ],
    "ido": [
        ({"k": "scale", "mode": "balance", "left": ["ball", "ball"], "right": ["apple"], "label": "Scale: melon and apple"}, {"k": "balance", "left": ["ball", "ball"], "right": ["apple"]}),
        ({"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["cube", "cube", "cube", "cube", "cube"], "label": "Scale: book and 5 cubes"}, {"k": "counters", "n": 5}),
        ({"k": "cube", "towers": [2, 4]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "cup", "value": 2}, {"label": "can", "value": 4}], "diff": "?", "unit": "cubes", "answer": 2}),
    ],
    "wedo": [
        ({"k": "scale", "mode": "balance", "left": ["apple"], "right": ["leaf"], "label": "Scale: apple and pencil"}, {"k": "balance", "left": ["apple"], "right": ["leaf"]}),
        ({"k": "scale", "mode": "balance", "left": ["cup"], "right": ["cube", "cube", "cube", "cube"]}, {"k": "counters", "n": 4}),
        ({"k": "scale", "mode": "balance", "left": ["cup"], "right": ["cube", "cube", "cube"], "label": "Scale: can and 3 cubes"}, {"k": "balance", "left": ["cup"], "right": ["cube", "cube", "cube"]}),
        ({"k": "cube", "towers": [3, 5]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "apple", "value": 3}, {"label": "ball", "value": 5}], "diff": "?", "unit": "cubes", "answer": 2}),
    ],
    "youdo": [
        ({"k": "scale", "mode": "balance", "left": ["ball", "ball"], "right": ["leaf"], "label": "Scale: melon and spoon"}, {"k": "balance", "left": ["ball", "ball"], "right": ["leaf"]}),
        ({"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["leaf"], "label": "Scale: book and pencil"}, {"k": "balance", "left": ["teddy"], "right": ["leaf"]}),
        ({"k": "scale", "mode": "balance", "left": ["car"], "right": ["cube", "cube", "cube", "cube", "cube", "cube"]}, {"k": "counters", "n": 6}),
        ({"k": "scale", "mode": "balance", "left": ["cup"], "right": ["apple"]}, {"k": "balance", "left": ["cup"], "right": ["apple"]}),
        ({"k": "cube", "towers": [6, 2]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "bag", "value": 6}, {"label": "cup", "value": 2}], "diff": "?", "unit": "cubes", "answer": 4}),
        ({"k": "scale", "mode": "balance", "left": ["cup"], "right": ["leaf"], "label": "Scale: bottle and pencil"}, {"k": "balance", "left": ["cup"], "right": ["leaf"]}),
        ({"k": "cube", "towers": [7, 4]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "bag", "value": 7}, {"label": "book", "value": 4}], "diff": "?", "unit": "cubes", "answer": 3}),
        ({"k": "scale", "mode": "balance", "left": ["ball"], "right": ["teddy"]}, {"k": "balance", "left": ["ball"], "right": ["teddy"]}),
    ],
    "exit": [
        ({"k": "scale", "mode": "balance", "left": ["ball"], "right": ["apple"], "label": "Scale: ball and apple"}, {"k": "balance", "left": ["ball"], "right": ["apple"]}),
        ({"k": "cube", "towers": [3, 5]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "apple", "value": 3}, {"label": "melon", "value": 5}], "diff": "?", "unit": "cubes", "answer": 2}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 6 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 9, 'count2': 6}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): 25', tool={'k': 'bundles', 'tens': 2, 'ones': 5}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [44, 45, 46], 'answer': 45, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}], correct_when='Says 45 and 50 (or holds up the cards): 45, 50', tool={'k': 'hundred', 'window': [21, 50], 'multiples': 5, 'hide': [45, 50]}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows <: <', tool={'k': 'compare', 'a': 45, 'b': 54}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[7, 4], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'cube', 'towers': [7, 4]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 5 + 3 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numbertrack', 'from': 0, 'to': 10}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['heavy', 'light'], answer='heavy', correct_when='Shows heavy: heavy', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['leaf'], 'label': 'Scale: heavy and light'}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to the heavier object.', choices=['melon', 'apple'], answer='melon', correct_when='Points to or taps melon: melon', tool={'k': 'scale', 'mode': 'balance', 'left': ['ball', 'ball'], 'right': ['apple'], 'label': 'Scale: melon and apple'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['cube', 'cube', 'cube', 'cube', 'cube'], 'label': 'Scale: book and 5 cubes'}),
        dict(mode='tap', card='word', prompt='Point to the heavier.', choices=['cup', 'can'], answer='can', correct_when='Points to or taps can: can', tool={'k': 'scale', 'mode': 'balance', 'left': ['cup'], 'right': ['cube', 'cube']}),
    ],
    "wedo": [
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['heavier', 'lighter'], answer='lighter', correct_when='Shows lighter: lighter', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['leaf'], 'label': 'Scale: apple and pencil'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'scale', 'mode': 'balance', 'left': ['cup'], 'right': ['cube', 'cube', 'cube', 'cube']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False (the cubes go down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['cup'], 'right': ['cube', 'cube', 'cube'], 'label': 'Scale: can and 3 cubes'}),
        dict(mode='tap', card='word', prompt='Point to the lighter.', choices=['apple', 'ball'], answer='apple', correct_when='Points to or taps apple: apple', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube', 'cube', 'cube']}),
    ],
    "youdo": [
        dict(mode='tap', card='word', prompt='Point to the heavier object.', choices=['melon', 'spoon'], answer='melon', correct_when='Points to or taps melon: melon', tool={'k': 'scale', 'mode': 'balance', 'left': ['ball', 'ball'], 'right': ['leaf'], 'label': 'Scale: melon and spoon'}),
        dict(mode='tap', card='word', prompt='Point to the lighter object.', choices=['book', 'pencil'], answer='pencil', correct_when='Points to or taps pencil: pencil', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['leaf'], 'label': 'Scale: book and pencil'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'scale', 'mode': 'balance', 'left': ['car'], 'right': ['cube', 'cube', 'cube', 'cube', 'cube', 'cube']}),
        dict(mode='tap', card='word', prompt='Point to the right word.', choices=['heavier', 'lighter', 'the same mass'], answer='the same mass', correct_when='Points to or taps the same mass: the same mass', tool={'k': 'scale', 'mode': 'balance', 'left': ['cup'], 'right': ['apple']}),
        dict(mode='tap', card='word', prompt='Point to the lighter.', choices=['bag', 'cup'], answer='cup', correct_when='Points to or taps cup: cup', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['cube', 'cube', 'cube', 'cube', 'cube', 'cube']}),
        dict(mode='tap', card='word', prompt='Point to all that are true.', choices=['The bottle is heavier.', 'The pencil is lighter.', 'The pencil is heavier.'], answers=['The bottle is heavier.', 'The pencil is lighter.'], correct_when='Points to The bottle is heavier. The pencil is lighter.'),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='The ___ is heavier. It is ___ more cubes.', correct_when='Says the bag and 3 (or holds up the cards): the bag; 3 more cubes (7 − 4 = 3)', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['cube', 'cube', 'cube', 'cube', 'cube', 'cube', 'cube']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Khawla right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No: the book side is down, so the book is heavier', tool={'k': 'scale', 'mode': 'balance', 'left': ['ball'], 'right': ['teddy']}),
    ],
    "exit": [
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['ball', 'apple'], answer='ball', correct_when='Points to or taps ball: ball: its side is down', tool={'k': 'scale', 'mode': 'balance', 'left': ['ball'], 'right': ['apple'], 'label': 'Scale: ball and apple'}),
        dict(mode='tap', card='word', prompt='Point to the heavier.', choices=['apple', 'melon'], answer='melon', correct_when='Points to or taps melon: melon (5 cubes is more than 3)', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube', 'cube', 'cube']}),
    ],
})
