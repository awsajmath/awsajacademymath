"""Grade 1 · Measure in kilograms (support block).
Sources: WRM Y2 Spring Block 4 (Mass, capacity and temperature) Step 3 teaching slides, worksheet, answers and its
Guide D teaching guide (Curriculum Hub). Heavy things need too many gram weights, so we use a bigger unit: the
kilogram (kg). A kilogram is heavier than a gram. Total kilogram weights that balance an object, fill number line
intervals (2s, 10s) and read a dial scale on a mark, between marks and by estimating. Whole kilograms only; no
1,000 g = 1 kg yet. Pictures are our own: balances with kg weights, dial scales. Test formats: multiple choice, true or
false, "Explain why". Year build yb46 (24 Nov)."""
from defs._yb46 import (N, attach, finish_warm, guide, gd, wq, Wm, calc, fr, frs, big, choices, TF, mc, labeled,
                        balance, wbal, dial2, weights)
from defs._k_w09 import trk

K20 = lambda v, r=120: dial2(v, maxv=20, major=2, minor=1, label_every=2, unit="kg", r=r)
K50 = lambda v, r=120: dial2(v, maxv=50, major=10, minor=2, label_every=10, unit="kg", r=r)
MASS = fr("{B} kg")
DL = lambda v, m=20, st=2: {"k": "scale", "mode": "dial", "value": v, "max": m, "step": st, "minor": 1, "unit": "kg"}
SC = lambda l, r: {"k": "scale", "mode": "balance", "left": l, "right": r}

WARM4 = [
    calc("14 − 6 =", "8", "Subtract within 20", "fluency"),
    Wm(wq("Read the scale.", dial2(30, maxv=100, major=10, minor=2, label_every=10, r=110), "{B} g"), "30 g", "Read the scale in grams.",
       "Mass", "last week"),
    Wm(wq("Count in 10s.", trk([20, 30, 40, None], cell=64, h=60, fs=30)), "50", "Count in 10s: 20, 30, 40, ___", "Counting", "last month"),
    dict(q='<p class="big">47 − 25</p>', a="22", slide="47 − 25 = ___ (column method)", strand="Subtract 2-digit numbers", when="last term", calc=True),
]

L = dict(
    id="G1_Measure_in_kilograms", warm_h=30, check_h=46,
    tools=["scale", "numberline", "compare"],
    grade="Grade 1",
    title="Measure in kilograms",
    ican="I can measure mass in kilograms. I can read a scale in kilograms.",
    ccss="K.MD.A.2, 2.MD.A.1 (readiness)",
    wrm="WRM Year 2 · Spring Block 4 · Step 3",
    prereq=[
        dict(q=wq("Read the scale.", dial2(60, maxv=100, major=10, minor=2, label_every=10, r=100), "{B} g"), a="60 g",
             slide="Where does the pointer point?"),
        dict(q=big("10 + 5 = {B}"), a="15", slide="10 + 5 = ___"),
        dict(q=wq("Count in 2s.", None, "12, 14, 16, {B}"), a="18", slide="Count in 2s: 12, 14, 16, ___"),
    ],
    intro=dict(
        vocab=[("mass", "how heavy something is"), ("kilogram", "a big unit of mass. We write kg."), ("interval", "the gap between 2 marks")],
        svg=weights(["1 g", "1 kg"]),
        rule="Heavy things are measured in kilograms (kg). A kilogram is much heavier than a gram.",
        stem="The pointer points to ___, so the mass is ___ kg.",
    ),
    ido=[
        dict(prompt="Add the weights. Write the mass.", svg=wbal("bag", ["10 kg", "5 kg", "2 kg", "1 kg"]),
             work=frs("10 + 5 + 2 + 1 = {B}", "{B} kg"), a="18; 18 kg", multistep=False,
             notes="The scale is level. 10 + 5 = 15, then 2 more is 17, then 1 more is 18. The bag is 18 kg."),
        dict(prompt="Read the scale.", svg=K20(12), work=MASS, a="12 kg",
             notes="The numbers go up in 2. Each mark is 1 kg. The pointer is on 12."),
        dict(prompt="Read the scale.", svg=K20(15), work=MASS, a="15 kg",
             notes="The pointer is between 14 and 16. Halfway between 14 and 16 is 15. The dog is 15 kg."),
    ],
    wedo=[
        dict(prompt="Add the weights. Write the mass.", svg=wbal("chair", ["5 kg", "2 kg", "1 kg"]), work=MASS, a="8 kg", multistep=False),
        dict(prompt="Complete the number line.", svg=None, work=big("20, 30, {B}, 50, {B}"), a="40; 60"),
        dict(prompt="Read the scale.", svg=K50(30), work=MASS, a="30 kg"),
        dict(prompt="Tiny says: “1 g is heavier than 1 kg.” Circle True or False.", svg=weights(["1 g", "1 kg"]), work=TF, a="False. 1 kg is heavier."),
    ],
    youdo=[
        dict(stars=1, prompt="Add the weights. Write the mass.", svg=wbal("bucket", ["10 kg", "2 kg"]), work=MASS, a="12 kg", multistep=False),
        dict(stars=1, prompt="Read the scale.", svg=K20(8), work=MASS, a="8 kg"),
        dict(stars=1, prompt="Circle the thing we measure in kilograms.", svg=None, work=mc(["a paper clip", "a pencil", "a child"]), a="c) a child"),
        dict(stars=2, prompt="Read the scale.", svg=K20(17), work=MASS, a="17 kg"),
        dict(stars=2, prompt="Complete the number line.", svg=None, work=big("10, 12, {B}, 16, {B}"), a="14; 18"),
        dict(stars=2, prompt="Read the scale. Circle the mass.", svg=K50(40), work=mc(["4 kg", "40 kg", "14 kg", "45 kg"]), a="b) 40 kg"),
        dict(stars=3, prompt="Show 9 kg 2 ways. Use 5 kg, 2 kg and 1 kg weights.", svg=None,
             work=frs("{B} + {B} + {B} = 9", "{B} + {B} + {B} + {B} = 9"), a="5 + 2 + 2 = 9; 5 + 2 + 1 + 1 = 9 (and other ways)"),
        dict(stars=3, wide=True, prompt="Explain why we use kilograms for a dog, not grams.", svg=None,
             work=frs("A dog is very {B}.", "We need too many {B} weights."), a="heavy; gram"),
    ],
    exit=[
        dict(wide=True, prompt="Read the scale.", svg=K20(6), work=MASS, a="6 kg"),
        dict(wide=True, prompt="Add the weights. Write the mass.", svg=wbal("melon", ["2 kg", "1 kg"]), work=MASS, a="3 kg", multistep=False),
    ],
)
L["student_intro"] = "In this lesson we will measure heavy things in kilograms. We add weights and read a scale."
finish_warm(L, WARM4, "Give cubes for box 1, a gram scale for box 2, a number line for box 3 and base ten for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 4 · Step 3 · Measure in kilograms"
L["guide_url"] = "https://drive.google.com/file/d/17SLxNeUEKNwvt6eTaStcC1HKGpJRknmO/view"
L["guide"] = guide(
    one="Heavy things are measured in kilograms (kg), a bigger unit than grams: total the kilogram weights, or read the pointer: “The pointer points to ___, so the mass is ___ kg.”",
    dnm="a kilogram is much heavier than a gram. Find the interval first: on a scale that counts in 2s, the mark between 14 and 16 is 15.",
    model="kg weights (1, 2, 5, 10, 20, 50) on a balance, then number lines in 2s and 10s, then a round dial scale.",
    avoid="1,000 g = 1 kg (later); mixing g and kg; writing the number with no unit.",
    strands=["subtract within 20 (fluency)", "mass in grams (last week)", "counting in 10s (last month)", "subtract 2-digit numbers (last term)"],
    checks=["Read a gram scale.", "10 + 5 + 2 = 17.", "Count in 2s."],
    gate="if reading a gram scale is not secure, repeat the gram dial with the pointer on a number first.",
    vocab=[("mass", "how heavy something is"), ("kilogram", "a big unit of mass. We write kg."), ("interval", "the gap between 2 marks")],
    words=["“Would we need many gram weights for a dog? What could we use instead?”", "“Which is heavier: 1 g or 1 kg?”",
           "“What is each mark worth?”"],
    routine="Find 0. Find the interval. Read the pointer. Say the unit: kg.",
    route=["Heavy things need too many gram weights.", "Meet the kilogram: a melon is about 1 kg, a dog about 15 kg.",
           "kg is heavier than g.", "Add kg weights on a level balance.", "Number lines in 2s and 10s: start in the middle.",
           "Read a dial: on a mark, between marks, halfway."],
    ido_watch=["<b>Writes 14 for 15:</b> “The pointer is between 14 and 16. What is halfway?”",
               "<b>Writes g:</b> “Is this a heavy thing? Which unit?”"],
    talk="Partner A says the interval. Partner B reads the pointer: “The pointer points to ___, so the mass is ___ kg.” Swap.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Hold a clip and a bag of rice. Which is heavier?”", "<b>Counts in 1s on a 10s line:</b> “What is each jump?”"],
    stuck="Give a number line strip that matches the dial. Count the marks aloud first.",
    indep="Check every student's first ★ problem within 2 minutes. A balance and kg weights (or 1 kg bags of rice) at a station.",
    skip="Protect: add the weights and read a pointer on a mark. Leave 2 ways and Explain why until reading is secure.",
    exits=["6 kg: reads a mark on a 2s scale.", "3 kg: totals 2 kg + 1 kg."],
    show="Show the dial at 15 kg. “Is it 14 or 16? How do you know?”",
    stems="“The pointer points to ___, so the mass is ___ kg.” “Each mark is worth ___.” “1 kg is heavier than 1 g.”",
    support="A balance, kg weights or 1 kg bags of rice, a bathroom scale, number line strips in 2s and 10s.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: mass, kilogram, interval.",
                      point="A kilogram is a big unit, so heavy things need only a few kg weights; the interval tells us what each mark is worth.",
                      ell="Hold a 1 kg bag of rice: “1 kilogram, kg”. Hold a clip: “1 gram”. Students echo and feel both.",
                      student="“1 kg is heavier than 1 g.” Rehearse: choral, partner, on your own.",
                      tier2="Students hold a clip and a 1 kg bag, then sort picture cards: grams or kilograms.",
                      watch="Students who think 1 g is more because g and kg look alike. Response: “Feel them. Which is heavier?”")

attach(L, {
    "prereq": [
        N("In this problem we read a gram scale.", "The pointer is on 60.", ["Find the pointer.", "Write 60 g."], "Frame: “The mass is 60 g.”",
          "Trace the pointer.", "Writing 6. Response: “Read the whole number.”", tools=[{"k": "scale", "mode": "dial", "value": 60, "max": 100, "step": 10, "minor": 4, "unit": "g"}]),
        N("In this problem we add 2 numbers.", "Start with the bigger number, 10, and count on 5: 15.", ["Start at 10.", "Count on 5.", "Write 15."],
          "Frame: “10 and 5 is 15.”", "Use a number line.", "Answer 14. Response: “Count on 5 jumps.”", tools=[{"k": "numberline", "from": 0, "to": 20}]),
        N("In this problem we count in 2s.", "Each jump is 2, like a scale that counts in 2s.", ["Say 12, 14, 16.", "Jump 2: 18."],
          "Choral count.", "Use a number line.", "Writing 17. Response: “Jump 2.”", tools=[{"k": "numberline", "from": 10, "to": 20}]),
    ],
    "ido": [
        N("In this problem we add kg weights.", "The scale is level, so the bag has the same mass as the weights: 18 kg.", ["Start with 10.", "Add 5, then 2, then 1.", "Write 18 kg."],
          "Frame: “The bag is 18 kg.”", "Use 1 kg bags of rice.", "Missing a weight. Response: “Touch each weight.”",
          say="“The scale is level. What does that tell us?”", tools=[SC(["teddy"], ["cube", "cube"])]),
        N("In this problem we find the interval.", "The numbers go up in 2, and there is 1 mark between, so each mark is 1 kg.", ["Find 10 and 12.", "Each mark is 1.", "Write 12 kg."],
          "Frame: “Each mark is 1 kg.”", "Trace the marks.", "Writing 6 (counting numbers). Response: “Read the number at the pointer.”",
          say="“What is each mark worth?”", tools=[DL(12)]),
        N("In this problem the pointer is between numbers.", "Halfway between 14 and 16 is 15.", ["Find 14 and 16.", "The pointer is halfway.", "Write 15 kg."],
          "Frame: “Halfway between 14 and 16 is 15.”", "Use a number line from 14 to 16.", "Writing 14. Response: “Is it on 14 or past it?”", tools=[DL(15)]),
    ],
    "wedo": [
        N("In this problem we add 3 kg weights.", "5 + 2 + 1 = 8.", ["Add 5 + 2.", "Add 1.", "Write 8 kg."], "Partner touches each weight.",
          "Use cubes for kilograms.", "Writing 7. Response: “Did you add the 1 kg?”", tools=[SC(["teddy"], ["cube"])]),
        N("In this problem we count in 10s.", "The jumps are 10: 20, 30, 40, 50, 60.", ["Find the jump: 10.", "Write 40.", "Write 60."],
          "Choral count in 10s.", "Use ten rods.", "Writing 31. Response: “Each jump is 10.”", tools=[{"k": "numberline", "from": 0, "to": 60}]),
        N("In this problem the scale counts in 10s.", "The pointer is on 30.", ["Find 0.", "Count 10, 20, 30.", "Write 30 kg."],
          "Frame: “The mass is 30 kg.”", "Trace the numbers.", "Writing 3. Response: “Read the number.”", tools=[DL(30, 50, 10)]),
        N("In this problem we check Tiny.", "A kilogram is much heavier than a gram.", ["Think of a clip and a bag of rice.", "Circle False."],
          "Frame: “False. 1 kg is heavier.”", "Hold a clip and a 1 kg bag.", "Agreeing with Tiny. Response: “Feel them both.”", tools=[{"k": "compare", "a": 1, "b": 1000}]),
    ],
    "youdo": [
        N("In this problem we add 2 weights.", "10 + 2 = 12.", ["Add the weights.", "Write 12 kg."], "Frame: “The bucket is 12 kg.”",
          "Use a ten rod and 2 cubes.", "Writing 10. Response: “Add every weight.”", tell="“Add every weight. Write kg.”", tools=[SC(["cup"], ["cube"])]),
        N("In this problem the pointer is on a number.", "The pointer is on 8.", ["Find the pointer.", "Write 8 kg."], "Frame: “The mass is 8 kg.”",
          "Trace the pointer.", "Writing 4 (count of numbers). Response: “Read the number.”", tell="“Read the number the pointer is on.”", tools=[DL(8)]),
        N("In this problem we choose the unit.", "A child is heavy, so we use kilograms. A clip and a pencil are light: grams.", ["Think: heavy or light?", "Heavy: kilograms.", "Circle c."],
          "Frame: “A child is heavy.”", "Show the 3 real things or pictures.", "Circling the pencil. Response: “Is a pencil heavy?”", tell="“Heavy things: kilograms.”"),
        N("In this problem we count the marks.", "Past 16, 1 mark: 17.", ["Find 16.", "Count 1 mark.", "Write 17 kg."], "Frame: “Each mark is 1 kg.”",
          "Cover the rest of the dial.", "Writing 18. Response: “Is it on 18?”", tell="“Each mark is 1 kg.”", tools=[DL(17)]),
        N("In this problem we count in 2s.", "10, 12, 14, 16, 18.", ["Find the jump: 2.", "Write 14.", "Write 18."], "Choral count in 2s.",
          "Use a number line.", "Writing 13. Response: “Jump 2.”", tell="“Find the jump first.”", tools=[{"k": "numberline", "from": 10, "to": 20}]),
        N("In this problem the scale counts in 10s.", "The pointer is on 40, so 40 kg.", ["Count 10, 20, 30, 40.", "Circle b."], "Frame: “The mass is 40 kg.”",
          "Trace the numbers.", "Circling 4 kg. Response: “Read the whole number.”", tell="“Read the number on the scale.”", tools=[DL(40, 50, 10)]),
        N("In this problem we make 9 kg 2 ways.", "Different weights can make the same mass: 5 + 2 + 2 or 5 + 2 + 1 + 1.", ["Start with 5.", "Add weights to make 9.", "Try another way."],
          "Frame: “5 and 2 and 2 make 9.”", "Give cubes: 5, 2 and 1 sticks.", "Using 3 + 6. Response: “Use only 5, 2 and 1.”",
          tell="“Start with 5 kg.”", reveals="Totals in different ways. Skip if overloaded.", tools=[SC(["teddy"], ["cube"])]),
        N("In this problem we explain why.", "A dog is heavy, so we would need too many gram weights. Kilograms are bigger.", ["Think: heavy.", "Write heavy.", "Write gram."],
          "Frame: “A dog is very heavy.”", "Show a pile of gram weights.", "Writing “dog”. Response: “Is a dog heavy or light?”",
          tell="“Think: heavy or light?”", reveals="Explains why a bigger unit. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we read a dial.", "The pointer is on 6.", ["Find the pointer.", "Write 6 kg."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 3. Note it.", reveals="Reads a kg scale."),
        N("In this problem we add 2 weights.", "2 + 1 = 3.", ["Add.", "Write 3 kg."], "Read the question aloud.",
          "Read aloud.", "Writing 2. Note it.", reveals="Totals kg weights."),
    ],
})


# ---- 27 Nov (content gaps): Visual / concrete support and tools on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, HUND, COL, CMP, SCALE, BAL  # noqa: E402


def _dial(v):
    return SCALE(v, 20, "kg", 2, 1) if v <= 20 else SCALE(v, 50, "kg", 10, 1)


def _read(v, say=None):
    step = 2 if v <= 20 else 10
    lo = v // step * step
    if v == lo:
        return S(["Stand on a bathroom scale, or put a bag on it.", f"Follow the pointer to the number: {v}.", f"Write the unit: {v} kg."],
                 [f"Draw the dial. Write the numbers in {step}s.", f"Color from 0 to the pointer. It stops at {v}."],
                 say or f"“The pointer is on {v}: {v} kg.”", [_dial(v), NL(0, v + step, step=step, marks=[v])])
    return S(["Stand on a bathroom scale, or put a bag on it.", f"Find the number just before the pointer: {lo}.", f"Count on the marks to the pointer: {v} kg."],
             [f"Draw the dial. Write the numbers in {step}s.", f"Color from 0 to the pointer. It stops at {v}."],
             say or f"“Count on from {lo}: {v} kg.”", [_dial(v), NL(lo, lo + step, marks=[v]) if v != lo else NL(0, v + step, step=step, marks=[v])])


def _add(obj, ws, say=None):
    t = sum(ws); run = []
    for i in range(len(ws)): run.append(str(sum(ws[:i + 1])))
    return S([f"Put the {obj} on one side of a balance.", f"Add weights to the other side: {', '.join(f'{w} kg' for w in ws)}.", "Level? Count on: " + ", ".join(run) + " kg."],
             [f"Draw the weights in a row: {' + '.join(str(w) for w in ws)}.", f"Count on from the biggest: {t} kg."],
             say or f"“The {obj} balances {t} kg. Its mass is {t} kg.”",
             [BAL(["teddy"], ["cube"] * len(ws)), NL(0, max(t + 2, 10), *[[sum(ws[:i]), sum(ws[:i + 1]), f"+{ws[i]}"] for i in range(len(ws))])])


add_support(L, {
    "prereq": [
        S(["Put a toy on a kitchen scale.", "Find where the pointer stops: 60."], ["Draw the dial. Write 0, 10, 20 ... 100.", "Color from 0 to 60."], "“The pointer is on 60: 60 g.”",
          [SCALE(60, 100, "g", 10, 4)]),
        S(["Put a full ten frame and 5 counters.", "Say 10, then count on: 11 to 15."], ["Draw 1 rod and 5 dots."], "“10 and 5 is 15.”", [TF(10, 5), NL(0, 20, [10, 15, "+5"])]),
        S(["Put out pairs of cubes.", "Count on in 2s from 12: 14, 16, 18."], ["Draw jumps of 2 on a number line."], "“2 more each time.”", [NL(10, 20, [12, 14, "+2"], [14, 16, "+2"], [16, 18, "+2"])]),
    ],
    "ido": [
        _add("bag", [10, 5, 2, 1]),
        _read(12),
        _read(15),
    ],
    "wedo": [
        _add("chair", [5, 2, 1]),
        S(["Make a floor number line in 10s.", "Hop 10 at a time: 20, 30, 40, 50, 60."], ["Draw jumps of 10.", "Fill the gaps: 40 and 60."], "“10 more each time.”",
          [NL(0, 60, [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], step=10, labels="all"), HUND([20, 30, 40, 50, 60])]),
        _read(30),
        S(["Hold a 1 g paper clip and a 1 kg bag of rice.", "Which pulls your hand down? The 1 kg."], ["Draw a tiny clip and a big bag.", "Write 1 g and 1 kg."],
          "“1 kg is much heavier than 1 g.”", [BAL(["cube"], ["teddy"]), CMP(1, 1000)]),
    ],
    "youdo": [
        _add("bucket", [10, 2]),
        _read(8),
        S(["Hold a paper clip, a pencil and lift a big bag.", "Which is heavy? We use kg for heavy things."], ["Draw the 3 things.", "Circle the heavy one: the child."],
          "“Heavy things are measured in kilograms.”", [SCALE(20, 50, "kg", 10, 1)]),
        _read(17),
        S(["Make a floor number line.", "Hop 2 at a time: 10, 12, 14, 16, 18."], ["Draw jumps of 2.", "Fill the gaps: 14 and 18."], "“2 more each time.”",
          [NL(10, 20, [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"], [16, 18, "+2"], labels="all")]),
        _read(40, "“The pointer is on 40: 40 kg.”"),
        S(["Use weight cards: 5 kg, 2 kg, 2 kg, 1 kg, 1 kg.", "Make 9: 5 + 2 + 2.", "Make 9 another way: 5 + 2 + 1 + 1."], ["Draw a number line 0 to 9.", "Jump 5, then 2, then 2."],
          "“Different weights can make the same 9 kg.”", [NL(0, 10, [0, 5, "+5"], [5, 7, "+2"], [7, 9, "+2"]), BAL(["teddy"], ["cube", "cube", "cube"])]),
        S(["Put 1 g clips on a toy dog: so many!", "Use 1 kg weights instead: only a few."], ["Draw many tiny clips and a few big weights.", "Kilograms are easier."],
          "“A dog is heavy. Grams would need too many weights.”", [SCALE(12, 20, "kg", 2, 1)]),
    ],
    "exit": [
        _read(6),
        _add("melon", [2, 1]),
    ],
})

warm_guides(L, [
    W("In this box we take 6 from 14.", ["Show 14: a full ten frame and 4.", "Take away 4 to get to 10.", "Take away 2 more: 8."], "14 − 6: take 4 to get to 10, then 2 more.",
      "Frame: “14 − 6 = ___.”", "Use two ten frames.", "Writing 20 (added). Response: “Take away means fewer.”", [TF(10, 4), NL(0, 20, [14, 10, "−4"], [10, 8, "−2"])],
      S(["Put 14 counters on two ten frames.", "Take 4 off the small frame, then 2 off the full one.", "Count: 8."], ["Draw a number line 0 to 20.", "Jump back 4 to 10, then 2 to 8."],
        "“6 is 4 and 2. Back to 10, then 2 more.”", [TF(10, 4), NL(0, 20, [14, 10, "−4"], [10, 8, "−2"])])),
    W("In this box we read a scale in grams.", ["Find the pointer.", "Read the number it points to.", "Write 30 g."], "Read the number at the pointer. Write the unit.",
      "Frame: “The mass is ___ g.”", "Use a real kitchen scale.", "Writing 3. Response: “Read the whole number: 30.”", [SCALE(30, 100, "g", 10, 4)],
      S(["Put a toy on a kitchen scale.", "Read the pointer: 30 g."], ["Draw the dial. Color from 0 to 30."], "“The pointer is on 30: 30 g.”", [SCALE(30, 100, "g", 10, 4)])),
    W("In this box we count in 10s.", ["Say 20, 30, 40.", "Add 1 ten each time.", "Next is 50."], "Counting in 10s: the tens digit goes up 1.",
      "Frame: “After 40 comes ___.”", "Count rods: 2, 3, 4, 5 tens.", "Writing 41. Response: “10 more, not 1 more.”", [HUND([20, 30, 40, 50]), NL(0, 60, step=10, labels="all", marks=[50])],
      S(["Put out rods one at a time: 20, 30, 40, 50."], ["Draw a number line in 10s.", "Jump 10 from 40: 50."], "“10 more each time.”", [HUND([20, 30, 40, 50])])),
    W("In this box we subtract 25 from 47.", ["Ones: 7 − 5 = 2.", "Tens: 4 − 2 = 2.", "Write 22."], "Subtract the ones, then the tens.",
      "Frame: “47 − 25 = ___.”", "Build 47 with base ten.", "Writing 72 (added). Response: “Take away. The answer is less.”", [COL("-", 47, 25), BUN(47)],
      S(["Build 47 with rods and cubes.", "Take away 5 cubes, then 2 rods.", "Count: 22."], ["Draw 4 sticks and 7 dots.", "Cross out 5 dots and 2 sticks."], "“Ones first, then tens.”",
        [BUN(47), COL("-", 47, 25)])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Measuring mass in kilograms is Grade 3 (3.MD.A.2)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 14 − 6 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30 g', tool={'k': 'scale', 'mode': 'dial', 'value': 30, 'max': 100, 'step': 10, 'minor': 4, 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[40, 50, 60], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'hundred', 'shade': [20, 30, 40, 50]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[21, 22, 23], answer=22, correct_when='Shows 22 (the number cards): 22', tool={'k': 'bundles', 'tens': 4, 'ones': 7}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[59, 60, 61], answer=60, correct_when='Shows 60 (the number cards): 60 g', tool={'k': 'scale', 'mode': 'dial', 'value': 60, 'max': 100, 'step': 10, 'minor': 4, 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 10 + 5 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'numberline', 'from': 0, 'to': 20}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[16, 18, 20], answer=18, correct_when='Shows 18 (the number cards): 18', tool={'k': 'numberline', 'from': 10, 'to': 20}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '10 + 5 + 2 + 1 = ___.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}, {'prompt': '___ kg.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}], correct_when='Says 18 and 18 (or holds up the cards): 18; 18 kg', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['cube', 'cube']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12 kg', tool={'k': 'scale', 'mode': 'dial', 'value': 12, 'max': 20, 'step': 2, 'minor': 1, 'unit': 'kg'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15 kg', tool={'k': 'scale', 'mode': 'dial', 'value': 15, 'max': 20, 'step': 2, 'minor': 1, 'unit': 'kg'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8 kg', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['cube']}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}], correct_when='Says 40 and 60 (or holds up the cards): 40; 60', tool={'k': 'numberline', 'from': 0, 'to': 60}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30 kg', tool={'k': 'scale', 'mode': 'dial', 'value': 30, 'max': 50, 'step': 10, 'minor': 1, 'unit': 'kg'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 1 kg is heavier.', tool={'k': 'compare', 'a': 1, 'b': 1000}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12 kg', tool={'k': 'scale', 'mode': 'balance', 'left': ['cup'], 'right': ['cube']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8 kg', tool={'k': 'scale', 'mode': 'dial', 'value': 8, 'max': 20, 'step': 2, 'minor': 1, 'unit': 'kg'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['a paper clip', 'a pencil', 'a child'], answer='a child', correct_when='Points to or taps a child: c) a child', tool={'k': 'scale', 'mode': 'dial', 'value': 20, 'max': 50, 'step': 10, 'minor': 1, 'unit': 'kg'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[16, 17, 18], answer=17, correct_when='Shows 17 (the number cards): 17 kg', tool={'k': 'scale', 'mode': 'dial', 'value': 17, 'max': 20, 'step': 2, 'minor': 1, 'unit': 'kg'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}], correct_when='Says 14 and 18 (or holds up the cards): 14; 18', tool={'k': 'numberline', 'from': 10, 'to': 20}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['4 kg', '40 kg', '14 kg', '45 kg'], answer='40 kg', correct_when='Points to or taps 40 kg: b) 40 kg', tool={'k': 'scale', 'mode': 'dial', 'value': 40, 'max': 50, 'step': 10, 'minor': 1, 'unit': 'kg'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ + ... + ... = 9.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 + ___ + ... = 9.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '5 + 2 + ___ = 9.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '___ + ... + ... + ... = 9.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 + ___ + ... + ... = 9.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '5 + 2 + ___ + ... = 9.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '5 + 2 + 1 + ___ = 9.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}], correct_when='Says 5 + 2 + 2 = 9; 5 + 2 + 1 + 1 = 9 (and other ways) (or holds up the cards): 5 + 2 + 2 = 9; 5 + 2 + 1 + 1 ...', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['cube']}),
        dict(mode='say', prompt='Tell me the answer and how you know.', frame='A dog is very ___., We need too many ___ weights.', correct_when='Says it (or points while the adult says it): heavy; gram', tool={'k': 'scale', 'mode': 'dial', 'value': 12, 'max': 20, 'step': 2, 'minor': 1, 'unit': 'kg'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 kg', tool={'k': 'scale', 'mode': 'dial', 'value': 6, 'max': 20, 'step': 2, 'minor': 1, 'unit': 'kg'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 kg', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['cube', 'cube']}),
    ],
})
