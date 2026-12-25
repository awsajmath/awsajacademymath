"""Kindergarten · Measure capacity (support block).
Sources: WRM Y1 Spring Block 5 (Mass and volume) Step 6 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). The capacity of a container is how many full cups of water fill it to the
top: “4 cups fill the pitcher. The capacity of the pitcher is 4 cups.” Every cup must be full, and we use the same cup every
time. Scale up: 4 cups fill 1 pitcher, so 8 cups fill 2 pitchers. No mL or L yet. Pictures are our own: a container, "=" and
a row of cups. Test formats: True / False, "circle all that apply". At most 2 number lines per problem (K). Year
build yb45 (24 Nov)."""
from defs._yb45 import (N, attach, finish_warm, guide, gd, wq, Wm, TF, choices, fr, big_boxes, finish, glass, glasses,
                        cups_fill, cupline, labeled, pics, MS)
from defs._yb01 import group, domino
from defs._k_w09 import trk
from defs._yb38 import balance

YN = choices(["Yes", "No"])
JUG = lambda jugs: {"k": "jug", "scale": False, "jugs": jugs}
CT = lambda n: {"k": "objects", "kind": "cup", "n": n}

WARM4 = [
    Wm(wq("How many apples?", group("apple", 6, s=46, per=3), "{B}"), "6", "Count the apples.", "Count", "fluency"),
    Wm(wq("Count the cubes.", balance("apple", ["cube"] * 3, "level", s=70, W=300), "{B} cubes"), "3", "The scale is level. How many cubes?",
       "Measure mass", "last week"),
    Wm(wq("What comes next?", trk([17, 18, 19, None], cell=64, h=60, fs=30)), "20", "17, 18, 19, ___", "Count to 20", "last month"),
    Wm(wq("Add.", group("ball", 8, s=40, per=5), "5 + 3 = {B}"), "8", "5 + 3 = ___", "Add within 10", "last term"),
]

L = dict(
    id="K_Measure_capacity", warm_h=30, check_h=48,
    tools=["jug", "counters", "cube"],
    grade="Kindergarten",
    title="Measure capacity",
    ican="I can count how many cups fill a container.",
    ccss="K.MD.A.1, K.MD.A.2 (readiness)",
    wrm="WRM Year 1 · Spring Block 5 · Step 6",
    prereq=[
        dict(q=wq("Is the glass full?", glass(1.0, "glass", s=0.7)) + YN, a="Yes", slide="Is the glass full?"),
        dict(q=wq("How many cups?", cupline(5, s=0.6), "{B}"), a="5", slide="Count the cups."),
        dict(q=wq("Which holds more?", glasses([0, 0], kinds=["bucket", "cup"], s=0.6, labels=None)) + choices(["bucket", "cup"]), a="the bucket",
             slide="Which holds more: the bucket or the cup?"),
    ],
    intro=dict(
        vocab=[("capacity", "how much a container holds when it is full"), ("full", "filled to the top"),
               ("unit", "the same cup we use each time")],
        svg=cups_fill("jug", 4),
        rule="Fill the cup to the top each time. Pour it in. Count the full cups. That is the capacity.",
        stem="___ cups fill the ___. The capacity is ___ cups.",
    ),
    ido=[
        dict(prompt="Count the full cups that fill the pitcher.", svg=cups_fill("jug", 4), wide=True, work=fr("{B} cups fill the pitcher."), a="4"),
        dict(prompt="Count the full cups that fill the bucket.", svg=cups_fill("bucket", 6), wide=True, work=fr("{B} cups fill the bucket."), a="6"),
    ],
    wedo=[
        dict(prompt="Count the full cups that fill the bottle.", svg=cups_fill("bottle", 3), wide=True, work=fr("The capacity is {B} cups."), a="3"),
        dict(prompt="Rashid says: “The capacity of the pitcher is 3 cups.” Look at the cups. Circle True or False.",
             svg=cups_fill("jug", 3, full=False), wide=True, work=TF, a="False. The cups are not full."),
        dict(prompt="4 cups fill 1 pitcher. How many cups fill 2 pitchers?", svg=cups_fill("jug", 4, s=0.7), wide=True, work=fr("{B} cups"),
             a="8 (4 and 4 more)"),
        dict(prompt="Which has the greater capacity? Circle it.", svg=labeled([cups_fill("jug", 4, s=0.6), cups_fill("bottle", 2, s=0.6)], gap=40),
             wide=True, work=choices(["A", "B"]), a="A (4 cups is more than 2 cups)"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the full cups.", svg=cups_fill("pot", 5, s=0.7), wide=True, work=fr("The capacity is {B} cups."), a="5"),
        dict(stars=1, prompt="Count the full cups.", svg=cups_fill("tall", 2, s=0.8), wide=True, work=fr("The capacity is {B} cups."), a="2"),
        dict(stars=1, prompt="Count the full cups.", svg=cups_fill("bucket", 7, s=0.7), wide=True, work=fr("The capacity is {B} cups."), a="7"),
        dict(stars=2, prompt="Rashid says: “The capacity of the bottle is 6 cups.” Look at the cups. Circle True or False.",
             svg=cups_fill("bottle", 6, full=False, s=0.7), wide=True, work=TF, a="False. The cups are not full."),
        dict(stars=2, prompt="3 cups fill 1 bottle. How many cups fill 2 bottles?", svg=cups_fill("bottle", 3, s=0.7), wide=True, work=fr("{B} cups"), a="6"),
        dict(stars=2, prompt="Which has the greater capacity? Circle it.", svg=labeled([cups_fill("tank", 9, s=0.55), cups_fill("jug", 4, s=0.55)], gap=40),
             wide=True, work=choices(["A", "B"]), a="A (9 cups)"),
        dict(stars=3, prompt="Circle all the rows of full cups.",
             svg=labeled([cupline(3, True, s=0.7), cupline(3, False, s=0.7), cupline(3, True, s=0.7)], gap=50), wide=True,
             work=choices(["A", "B", "C"]), a="A and C"),
        MS(stars=3, prompt="5 cups fill a pitcher. 3 pitchers fill a bucket. How many cups fill the bucket?", work=fr("{B} cups"),
           a="15 (5, 10, 15)"),
    ],
    exit=[
        dict(wide=True, prompt="2 cups fill 1 glass. How many cups fill 2 glasses?", svg=cups_fill("tall", 2, s=0.6), work=fr("{B} cups"), a="4"),
        dict(wide=True, prompt="Rashid says: “The capacity of the bucket is 4 cups.” The cups are not full. Is Rashid right?",
             svg=cups_fill("bucket", 4, full=False, s=0.6), work=YN, a="No. Each cup must be full."),
    ],
)
L["student_intro"] = "In this lesson we will count how many cups fill a container."
finish_warm(L, WARM4, "Give cups or counters for box 1, a balance scale and cubes for box 2, a number track for box 3 and counters for box 4.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 5 · Step 6 · Measure capacity"
L["guide_url"] = ""
L["guide"] = guide(
    one="The capacity of a container is how many full cups fill it to the top: “4 cups fill the pitcher. The capacity of the pitcher is 4 cups.”",
    dnm="every cup must be full, and we use the same cup every time. A cup that is not full does not count as 1 cup.",
    model="Pour real cups of water (or sand or rice) into a pitcher and count them; the same cup each time.",
    avoid="mL, L and measuring pitchers with numbers: cups only.",
    strands=["count (fluency)", "measure mass (last week)", "count to 20 (last month)", "add within 10 (last term)"],
    checks=["The full glass is A.", "5 cups.", "The bucket holds more."],
    gate="if full and empty are not secure, stop: pour into a container and ask “Is it full? Is it full to the top?” first.",
    vocab=[("capacity", "how much a container holds when it is full"), ("full", "filled to the top"), ("unit", "the same cup we use each time")],
    words=["“How many cups fill it?”", "“Is the cup full? Fill it to the top.”", "“3 for 1 pitcher, and 3 more for the next: count them all.”"],
    routine="Fill the cup to the top → pour it in → count 1 → repeat until the container is full → say the stem.",
    route=["Pitcher: pour 4 full cups: 4 cups fill the pitcher.", "Bucket: 6 full cups: the capacity is 6 cups."],
    ido_watch=["<b>Counts cups that are not full:</b> “Is the cup full? Fill it to the top.”",
               "<b>Loses count:</b> “Put a cube in a pot for each cup you pour.”"],
    talk="A pours, B counts. B says the stem: “___ cups fill the pitcher.” Swap.",
    wedo_watch=["<b>Agrees with Rashid (cups not full):</b> “Look at each cup. Is it full to the top?”",
                "<b>Says 4 for 2 pitchers:</b> “4 for 1 pitcher and 4 more for the next. Count them all.”"],
    stuck="Use real cups and a pitcher. Pour one cup at a time and put a cube aside for each cup.",
    indep="Check every student's first ★ problem within 2 minutes. Cups, a pitcher and water or rice on a tray. Read each problem aloud.",
    skip="Protect: count full cups and say the stem. Leave the ★★★ problems until counting full cups is secure.",
    exits=["2 cups for 1 glass, 4 for 2 glasses: scales up.", "Bucket, cups not full: Rashid is not right (every cup must be full)."],
    show="Pour 3 cups that are not full into a pitcher. “Is the capacity 3 cups? How do you know?” (No: the cups are not full.)",
    stems="“___ cups fill the ___.” “The capacity of the ___ is ___ cups.”",
    support="Plastic cups (all the same), a pitcher, a bucket, a bottle, water or rice, a tray, cubes to tally.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: capacity, full and unit.",
                      point="Capacity is how much a container holds. We measure it with the same full cup each time, so every cup counts the same.",
                      ell="Act it out: “fill” (pour), “full” (hand flat at the top). Students say “full to the top”.",
                      student="“4 cups fill the pitcher. The capacity of the pitcher is 4 cups.” Choral, partner, on your own.",
                      tier2="Pour real cups into a pitcher; drop a cube in a pot for each cup and count the cubes.",
                      watch="Students who count cups that are not full. Response: “Is it full to the top?”")

attach(L, {
    "prereq": [
        N("In this problem we look for a full glass.", "Full means water to the top: yes.", ["Look at the top of the glass.", "Circle Yes."],
          "Frame: “The glass is full.”", "Show a real full and half full glass.", "Circling No. Response: “Is the water at the top?”", tools=[JUG([1.0, 0.35])]),
        N("In this problem we count cups.", "Touch each cup once: 5.", ["Touch and count.", "Write 5."], "Frame: “There are 5 cups.”",
          "Cross off each cup.", "Counting a cup twice. Response: “Touch, count, cross off.”", tools=[CT(5)]),
        N("In this problem we find which holds more.", "A bucket holds more than a cup.", ["Look at both.", "Circle the bucket."],
          "Frame: “The bucket holds more.”", "Pour a cup into a bucket.", "Circling the cup. Response: “Which is bigger inside?”",
          stuck="Gate: if full is not secure, pour and ask “Is it full to the top?” first.", tools=[JUG([0.9, 0.3])]),
    ],
    "ido": [
        N("In this problem 4 full cups fill the pitcher.", "Each full cup is 1 unit. 4 full cups fill the pitcher, so the capacity is 4 cups.",
          ["Check each cup is full.", "Count: 1, 2, 3, 4.", "Say the stem."], "Frame: “4 cups fill the pitcher.”", "Pour real cups.",
          "Counting the pitcher too. Response: “Count only the cups.”", say="“How many cups fill it?”", tools=[CT(4)]),
        N("In this problem 6 full cups fill the bucket.", "6 full cups: the capacity is 6 cups.", ["Count the cups.", "Write 6."],
          "Frame: “6 cups fill the bucket.”", "Cross off each cup.", "Writing 5. Response: “Count the second row too.”", tools=[CT(6)]),
    ],
    "wedo": [
        N("In this problem 3 cups fill the bottle.", "3 full cups: capacity 3 cups.", ["Count the full cups.", "Write 3."], "Partner says the stem.",
          "Point and count.", "Writing 4. Response: “Touch each cup.”", tools=[CT(3)]),
        N("In this problem we check Rashid.", "The cups are not full, so they do not count as 3 full cups. Rashid is not right.",
          ["Look at each cup.", "Full? No.", "Circle False."], "Frame: “False. The cups are not full.”", "Pour 3 half cups into a real pitcher.",
          "Circling True. Response: “Is each cup full to the top?”", tools=[JUG([1.0, 0.5])]),
        N("In this problem we fill 2 pitchers.", "4 cups for 1 pitcher and 4 more for the next: 8 cups.", ["4 for the first pitcher.", "Count on 4 more: 5, 6, 7, 8."],
          "Frame: “8 cups fill 2 pitchers.”", "Use 8 counters in 2 groups of 4.", "Saying 4. Response: “There are 2 pitchers. Count them all.”", tools=[CT(8)]),
        N("In this problem we compare capacity.", "The pitcher holds 4 cups, the bottle 2 cups: the pitcher has the greater capacity.",
          ["Count the cups for each.", "Circle the one with more cups."], "Frame: “The pitcher holds more. 4 is more than 2.”",
          "Build cube towers of 4 and 2.", "Circling B. Response: “Which needs more cups?”", tools=[JUG([0.9, 0.45])]),
    ],
    "youdo": [
        N("In this problem 5 cups fill the pot.", "★ 5 full cups: capacity 5 cups.", ["Count the cups.", "Write 5."], "Frame: “The capacity is 5 cups.”",
          "Cross off each cup.", "Writing 4. Response: “Count again slowly.”", tell="“Count only full cups.”", tools=[CT(5)]),
        N("In this problem 2 cups fill the tall glass.", "★ 2 full cups: capacity 2 cups.", ["Count the cups.", "Write 2."],
          "Frame: “The capacity is 2 cups.”", "Point and count.", "Writing 1. Response: “Touch each cup.”", tell="“Touch each cup.”", tools=[CT(2)]),
        N("In this problem 7 cups fill the bucket.", "★ 7 full cups: capacity 7 cups.", ["Count the top row: 5.", "Count on: 6, 7."],
          "Frame: “The capacity is 7 cups.”", "Cross off each cup.", "Writing 5. Response: “Count the second row too.”", tell="“Count both rows.”", tools=[CT(7)]),
        N("In this problem we check Rashid.", "★★ The cups are not full: Rashid is not right.", ["Is each cup full?", "Circle False."],
          "Frame: “False. The cups are not full.”", "Show half cups with real water.", "Circling True. Response: “Look at the top of each cup.”",
          tell="“Every cup must be full.”", tools=[JUG([1.0, 0.55])]),
        N("In this problem we fill 2 bottles.", "★★ 3 cups fill 1 bottle, and 3 more fill the next: 6 cups.", ["3 for 1 bottle.", "3 more for the next.", "Count all: 6."],
          "Frame: “6 cups fill 2 bottles.”", "6 counters in 2 groups of 3.", "Writing 3. Response: “2 bottles. Count them all.”", tell="“Count the cups for each bottle.”", tools=[CT(6)]),
        N("In this problem we compare capacity.", "★★ The tank holds 9 cups, the pitcher 4 cups: A.", ["Count the cups for each.", "Circle the one with more."],
          "Frame: “A holds more. 9 is more than 4.”", "Cube towers of 9 and 4.", "Circling B. Response: “Which needs more cups?”",
          tell="“More cups means more capacity.”", tools=[JUG([0.9, 0.4])]),
        N("In this problem we find full cups.", "★★★ A and C are full to the top. B is not full.", ["Look at each row.", "Full to the top?", "Circle all the full rows."],
          "Frame: “Row A is full.”", "Cover the other rows.", "Circling B. Response: “Is the water at the top?”", tell="“Circle all that apply.”",
          reveals="Knows every unit must be full. Skip if overloaded.", tools=[JUG([1.0, 0.55])]),
        N("In this problem we fill a bucket with pitchers.", "★★★ 1 pitcher is 5 cups. 3 pitchers: 5, 10, 15 cups.", ["Draw 3 pitchers.", "Write 5 cups in each.", "Count in 5s: 15."],
          "Frame: “15 cups fill the bucket.”", "15 counters in 3 groups of 5.", "Writing 8 (5 + 3). Response: “Each pitcher is 5 cups. Count them all.”",
          tell="“Draw it first.”", reveals="Scales up. Skip if overloaded.", tools=[CT(15)]),
    ],
    "exit": [
        N("In this problem we fill 2 glasses.", "2 cups for 1 glass and 2 more for the next: 4.", ["2 for 1 glass.", "2 more for the next.", "Write 4."], "Read it aloud.", "Read aloud; allow counters.",
          "Writing 2. Note it.", reveals="Scales the unit count up.", tools=[CT(4)]),
        N("In this problem we check Rashid.", "The cups are not full, so 4 cups that are not full are not 4 cups: Rashid is not right.", ["Look at the cups.", "Full? No.", "Circle No."], "Read it aloud.",
          "Read aloud.", "Circling Yes. Note it; reteach full cups.", reveals="Knows every unit must be full.", tools=[JUG([1.0, 0.5])]),
    ],
})
big_boxes(L)
finish(L)

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw1)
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


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)

def FILL(n, what):
    return [f"Fill a cup to the top with rice or water.", f"Pour it into the {what}. Drop 1 cube in a pot.", f"Repeat until the {what} is full. Count the cubes: {n}."]


def FV(n, what):
    return [f"Draw the {what} and {n} cups.", "Check each cup is full to the top.", f"Check off each cup as you count: {n}."]


add_support(L, {
    "prereq": [
        S(["Pour water into a clear glass to the top.", "Put a hand flat on the top: full."], ["Draw a glass.", "Color it to the top line."], "“Full means filled to the top.”", [JUG([1.0, 0.35])]),
        S(["Put 5 plastic cups in a row.", "Touch each cup as you count: 5."], ["Draw 5 cups.", "Check off each cup as you count."], "“The last number tells how many: 5.”", [CT(5)]),
        S(["Pour 1 cup of rice into a bucket.", "See: the bucket is far from full."], ["Draw a big bucket and a small cup.", "Ring the bigger one."], "“The bucket is bigger inside, so it holds more.”", [JUG([0.9, 0.3])]),
    ],
    "ido": [
        S(FILL(4, "jug"), FV(4, "jug"), "“Each full cup is 1 unit. 4 full cups fill the pitcher: the capacity is 4 cups.”", [CT(4), {"k": "jug", "value": 4, "max": 8, "step": 1, "unit": "cups"}]),
        S(FILL(6, "bucket"), FV(6, "bucket"), "“6 full cups fill the bucket: the capacity is 6 cups.”", [CT(6), {"k": "jug", "value": 6, "max": 8, "step": 1, "unit": "cups"}]),
    ],
    "wedo": [
        S(FILL(3, "bottle"), FV(3, "bottle"), "“3 full cups fill the bottle.”", [CT(3)]),
        S(["Pour 3 half cups into a pitcher.", "Is the pitcher full? No.", "Now pour full cups."], ["Draw 3 cups that are half full.", "Draw the top line on each. They do not reach it."], "“A cup that is not full does not count as 1 cup.”", [JUG([1.0, 0.5])]),
        S(["Put 4 cups by 1 pitcher and 4 cups by a second pitcher.", "Count all the cups: 8."], ["Draw 2 pitchers.", "Draw 4 cups under each. Count all: 8."], "“4 for 1 pitcher and 4 more for the next: 8.”", [CT(8), {"k": "equalgroups", "groups": 2, "each": 4, "total": 8, "item": "cups"}]),
        S(["Build a tower of 4 cubes for the pitcher and 2 cubes for the bottle.", "The taller tower holds more."], ["Draw 4 cups and 2 cups in rows.", "Match them. 4 has more."], "“4 cups is more than 2 cups, so the pitcher has the greater capacity.”", [{"k": "compare", "a": 4, "b": 2}]),
    ],
    "youdo": [
        S(FILL(5, "pot"), FV(5, "pot"), "“5 full cups: the capacity is 5 cups.”", [CT(5)]),
        S(FILL(2, "tall glass"), FV(2, "tall glass"), "“2 full cups fill the tall glass.”", [CT(2)]),
        S(FILL(7, "bucket"), FV(7, "bucket"), "“5 and 2 more: 7 cups.”", [CT(7)]),
        S(["Pour 6 half cups into a bottle.", "Look at each cup: not full."], ["Draw 6 half cups.", "Mark the top line on each."], "“The cups are not full, so they are not 6 cups.”", [JUG([1.0, 0.55])]),
        S(["Put 3 cups by 1 bottle and 3 cups by a second bottle.", "Count all: 6."], ["Draw 2 bottles.", "Draw 3 cups under each. Count all: 6."], "“3 and 3 more: 6 cups.”", [CT(6), {"k": "equalgroups", "groups": 2, "each": 3, "total": 6, "item": "cups"}]),
        S(["Build towers of 9 and 4 cubes.", "The taller tower is the tank."], ["Draw 9 cups and 4 cups in rows.", "Match them. 9 has more."], "“9 cups is more than 4 cups.”", [{"k": "compare", "a": 9, "b": 4}]),
        S(["Fill 3 cups to the top and 3 cups half way.", "Sort them: full and not full."], ["Draw a line at the top of each cup.", "Ring the rows that reach the line."], "“Full means to the top. Circle every full row.”", [JUG([1.0, 0.55])]),
        S(["Put 5 cups by each of 3 pitchers.", "Count all the cups: 5, 10, 15."], ["Draw 3 pitchers with 5 cups under each.", "Count in 5s: 15."], "“Each pitcher is 5 cups. 3 pitchers: 15 cups.”", [CT(15), {"k": "equalgroups", "groups": 3, "each": 5, "total": 15, "item": "cups"}]),
    ],
    "exit": [
        S(["Put 2 cups by 1 glass and 2 cups by a second glass.", "Count all: 4."], ["Draw 2 glasses.", "Draw 2 cups under each. Count all: 4."], "“2 and 2 more: 4 cups.”", [CT(4), {"k": "equalgroups", "groups": 2, "each": 2, "total": 4, "item": "cups"}]),
        S(["Pour 4 half cups into a bucket.", "Look: the cups are not full."], ["Draw 4 half cups.", "Mark the top line on each."], "“Every cup must be full to count.”", [JUG([1.0, 0.5])]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we count apples.", ["Touch each apple.", "Say one number for each.", "Write 6."], "The last number we say is how many: 6.",
       "Frame: “There are 6 apples.”", "Put a counter on each apple.", "Counting an apple twice. Response: “Touch each one once.”", [{"k": "objects", "kind": "apple", "n": 6}],
       S(["Put 6 counters in 2 rows of 3.", "Touch each one: 1 to 6."], ["Draw 6 dots.", "Check off each dot."], "“3 and 3 is 6.”", [{"k": "tenframe", "count": 6}])),
    WG("In this box we read a balance scale.", ["The scale is level.", "Count the cubes: 3.", "Write 3."], "Level means the same mass: the apple balances 3 cubes.",
       "Frame: “The apple is the same as 3 cubes.”", "Use a real balance, an apple and cubes.", "Writing 1. Response: “Count the cubes, not the apple.”",
       [{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube", "cube", "cube"]}],
       S(["Put an apple on one pan.", "Add cubes to the other pan until it is level. Count: 3."], ["Draw the scale level.", "Draw 3 cubes on one side."], "“Level means the same.”", [{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube", "cube", "cube"]}])),
    WG("In this box we count on to 20.", ["Say 17, 18, 19.", "The next number is 20.", "Write 20."], "After 19 comes 20: 2 full tens.",
       "Frame: “After 19 comes 20.”", "Point along a number track.", "Writing 110. Response: “After 19 comes twenty.”", [{"k": "numbertrack", "from": 15, "to": 20, "hide": [20]}],
       S(["Fill 2 ten frames to 19.", "Add 1 counter: 20."], ["Draw the track 17 to 20.", "Jump 1 box after 19."], "“19 and 1 more is 20.”", [{"k": "tenframe", "count": 19, "frames": 2}])),
    WG("In this box we add 5 and 3.", ["Count the top row: 5.", "Count on the bottom row: 6, 7, 8.", "Write 8."], "Add means put together: 5 and 3 make 8.",
       "Frame: “5 and 3 make 8.”", "Use 5 red and 3 yellow counters.", "Writing 53. Response: “Put them together and count.”", [{"k": "tenframe", "count": 8}],
       S(["Put 5 red and 3 yellow counters on a ten frame.", "Count all: 8."], ["Draw 5 dots and 3 dots.", "Count on from 5: 6, 7, 8."], "“5 and 3 make 8.”", [{"k": "partwhole", "whole": "?", "parts": [5, 3], "answer": 8}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Capacity as "how many full cups fill it": pouring full cups and counting each pour (planned pourfill) is the structure;
# the measuring pitcher read in cups is the built picture of the same fill; the cups themselves (picture counters) are the
# count. Rashid's half cups: the half-full non-example. "2 pitchers?": equal groups of cups. Warm-ups: their own skill.
from lessons import set_best, set_support_tools  # noqa: E402
PF = lambda cont, n, **k: dict({"k": "pourfill", "container": cont, "cups": n, "unit": "cup", "answer": n}, **k)
JC = lambda n: {"k": "jug", "value": n, "max": max(8, n), "step": 1, "unit": "cups"}
CUPS = lambda n: {"k": "objects", "kind": "cup", "n": n}
HALF = lambda cont, n: {"k": "pourfill", "container": cont, "cups": n, "unit": "cup", "half": True}
EGC = lambda g, e: {"k": "equalgroups", "groups": g, "each": e, "total": "?", "answer": g * e, "item": "cups"}
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 6, "kind": "apple", "layout": "line"}, {"k": "objects", "kind": "apple", "n": 6}, {"k": "tenframe", "count": 6}],
        [{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube", "cube", "cube"]}, {"k": "cube", "n": 3}],
        [{"k": "numbertrack", "from": 15, "to": 20, "hide": [20], "marker": 19}, {"k": "tenframe", "count": 19, "frames": 2}, {"k": "numcards", "from": 15, "to": 20, "hide": [20]}],
        [{"k": "tenframe", "count": 5, "count2": 3}, {"k": "partwhole", "whole": "?", "parts": [5, 3], "answer": 8}, {"k": "fingers", "n": 8}],
    ],
    "prereq": [
        [{"k": "jug", "scale": False, "jugs": [1.0, 0.35]}, PF("glass", 1)],
        [{"k": "countmat", "n": 5, "kind": "cup", "layout": "line"}, CUPS(5), {"k": "dotcards", "n": 5, "layout": "dice"}],
        [{"k": "jug", "scale": False, "jugs": [0.9, 0.3]}, PF("bucket", 8, compare={"container": "cup", "cups": 1})],
    ],
    "ido": [[PF("jug", 4), JC(4), CUPS(4)], [PF("bucket", 6), JC(6), CUPS(6)]],
    "wedo": [
        [PF("bottle", 3), JC(3), CUPS(3)],
        [HALF("jug", 3), {"k": "jug", "scale": False, "jugs": [1.0, 0.5]}, CUPS(3)],
        [EGC(2, 4), PF("jug", 4, repeat=2), {"k": "cube", "towers": [4, 4]}],
        [PF("jug", 4, compare={"container": "bottle", "cups": 2}), {"k": "cube", "towers": [4, 2]}, {"k": "compare", "a": 4, "b": 2}],
    ],
    "youdo": [
        [PF("pot", 5), JC(5), CUPS(5)],
        [PF("glass", 2), JC(2), CUPS(2)],
        [PF("bucket", 7), JC(7), CUPS(7)],
        [HALF("bottle", 6), {"k": "jug", "scale": False, "jugs": [1.0, 0.55]}, CUPS(6)],
        [EGC(2, 3), PF("bottle", 3, repeat=2), {"k": "cube", "towers": [3, 3]}],
        [PF("tank", 9, compare={"container": "bucket", "cups": 4}), {"k": "cube", "towers": [9, 4]}, {"k": "compare", "a": 9, "b": 4}],
        [{"k": "jug", "scale": False, "jugs": [1.0, 0.55]}, HALF("jug", 3), {"k": "sorter", "items": ["full", "half", "full"], "groups": ["full", "not full"]}],
        [EGC(3, 5), {"k": "numberline", "from": 0, "to": 15, "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"]]}, PF("jug", 5, repeat=3)],
    ],
    "exit": [
        [EGC(2, 2), PF("glass", 2, repeat=2), {"k": "cube", "towers": [2, 2]}],
        [HALF("bucket", 4), {"k": "jug", "scale": False, "jugs": [1.0, 0.5]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "counters", "n": 6, "rows": 3}, {"k": "countmat", "n": 6, "kind": "apple", "layout": "line"}),
        ({"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube", "cube", "cube"]}, {"k": "cube", "n": 3}),
        ({"k": "tenframe", "count": 19, "frames": 2}, {"k": "numbertrack", "from": 17, "to": 20, "marker": 19}),
        ({"k": "tenframe", "count": 5, "count2": 3}, {"k": "dotcards", "n": 8, "layout": "line", "parts": [5, 3]}),
    ],
    "prereq": [(PF("glass", 1), {"k": "jug", "scale": False, "jugs": [1.0, 0.35]}),
               (CUPS(5), {"k": "countmat", "n": 5, "kind": "cup", "layout": "line"}),
               (PF("bucket", 8, compare={"container": "cup", "cups": 1}), {"k": "jug", "scale": False, "jugs": [0.9, 0.3]})],
    "ido": [(PF("jug", 4), JC(4)), (PF("bucket", 6), JC(6))],
    "wedo": [(PF("bottle", 3), JC(3)), (HALF("jug", 3), {"k": "jug", "scale": False, "jugs": [1.0, 0.5]}),
             (PF("jug", 4, repeat=2), EGC(2, 4)), ({"k": "cube", "towers": [4, 2]}, {"k": "matchline", "a": 4, "b": 2, "kind_a": "cup", "kind_b": "cup", "spread": "even"})],
    "youdo": [(PF("pot", 5), JC(5)), (PF("glass", 2), JC(2)), (PF("bucket", 7), JC(7)),
              (HALF("bottle", 6), {"k": "jug", "scale": False, "jugs": [1.0, 0.55]}),
              (PF("bottle", 3, repeat=2), EGC(2, 3)),
              ({"k": "cube", "towers": [9, 4]}, {"k": "matchline", "a": 9, "b": 4, "kind_a": "cup", "kind_b": "cup", "spread": "even"}),
              (HALF("jug", 3), {"k": "jug", "scale": False, "jugs": [1.0, 0.55]}),
              (PF("jug", 5, repeat=3), EGC(3, 5))],
    "exit": [(PF("glass", 2, repeat=2), EGC(2, 2)), (HALF("bucket", 4), {"k": "jug", "scale": False, "jugs": [1.0, 0.5]})],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'apple', 'layout': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube', 'cube', 'cube']}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[19, 20, 21], answer=20, correct_when='Points to or taps 20: 20', tool={'k': 'numbertrack', 'from': 15, 'to': 20, 'hide': [20], 'marker': 19}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 5, 'count2': 3}),
    ],
    "prereq": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the glass full?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes', tool={'k': 'jug', 'scale': False, 'jugs': [1.0, 0.35]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cups with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'countmat', 'n': 5, 'kind': 'cup', 'layout': 'line'}),
        dict(mode='hold_up', card='word', prompt='Show the bucket card or the cup card.', choices=['bucket', 'cup'], answer='bucket', correct_when='Shows bucket: the bucket', tool={'k': 'jug', 'scale': False, 'jugs': [0.9, 0.3]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'jug', 'value': 4, 'max': 8, 'step': 1, 'unit': 'cups'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'jug', 'value': 6, 'max': 8, 'step': 1, 'unit': 'cups'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'jug', 'value': 3, 'max': 8, 'step': 1, 'unit': 'cups'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Rashid right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. The cups are not full.', tool={'k': 'jug', 'scale': False, 'jugs': [1.0, 0.5]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cups with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8 (4 and 4 more)', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'total': '?', 'answer': 8, 'item': 'cups'}),
        dict(mode='point', prompt='Point to the one that has the greater capacity.', at=1, correct_when='Points to A (4 cups is more than 2 cups)', tool={'k': 'cube', 'towers': [4, 2]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'jug', 'value': 5, 'max': 8, 'step': 1, 'unit': 'cups'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'jug', 'value': 2, 'max': 8, 'step': 1, 'unit': 'cups'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'jug', 'value': 7, 'max': 8, 'step': 1, 'unit': 'cups'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Rashid right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. The cups are not full.', tool={'k': 'jug', 'scale': False, 'jugs': [1.0, 0.55]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cups with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': '?', 'answer': 6, 'item': 'cups'}),
        dict(mode='point', prompt='Point to the one that has the greater capacity.', at=1, correct_when='Points to A (9 cups)', tool={'k': 'cube', 'towers': [9, 4]}),
        dict(mode='point', prompt='Point to all the rows of full cups.', correct_when='Points to A and C', tool={'k': 'jug', 'scale': False, 'jugs': [1.0, 0.55]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many cups.', choices=[14, 15, 16], answer=15, correct_when='Shows the 15 card: 15 (5, 10, 15)', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': '?', 'answer': 15, 'item': 'cups'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cups with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': 2, 'each': 2, 'total': '?', 'answer': 4, 'item': 'cups'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Rashid right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. Each cup must be full.', tool={'k': 'jug', 'scale': False, 'jugs': [1.0, 0.5]}),
    ],
})
