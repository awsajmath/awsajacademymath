"""Grade 2 · Compare mass.
Sources: WRM Y3 Spring Block 4 (Mass and capacity) Step 5 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Read a balance (heavier side down), then compare masses with <, > and =: look
at the unit first (kilograms are heavier than grams); for kilograms and grams, compare the kilograms first, then the
grams; read scale dials and order masses. No converting between kg and g (WRM: later). Simplified for Grade 2
(SPED / ELL). CCSS: K.MD.A.2 as listed on the site, plus 2.NBT.A.4. Test formats practised: multiple choice, ordering,
"Explain why". Pictures are our own: a balance scale, weights in g and kg, dial and digital kitchen scales. Year build yb38."""
from defs._yb38 import (N, attach, finish_warm, guide, gd, vis, big, fr, choices, pick, TF, wq, Wm, calc, nc, labeled,
                        mc, balance, weights, digital, dial2, svg)
from defs._k_w09 import trk

SYM = lambda a, b: big(f'{a} {{B}} {b}')


def dials(*vals, maxv=1000, major=100, minor=50):
    return labeled([dial2(v, maxv=maxv, major=major, minor=minor, r=100, label_every=200) for v in vals], gap=30)


WARM4 = [
    calc("4 × 5 =", "20", "Multiply", "fluency"),
    dict(q='<p class="big">75 − 32 =</p>', a="43", slide="75 − 32 = ___", strand="Subtract", when="last term", calc=True),
    Wm(wq("Count in 3s.", trk([3, 6, 9, None], cell=64, h=60, fs=30)), "12", "3, 6, 9, ___", "Times tables", "last month"),
    Wm(wq("Complete.", None, "1 yard = {B} feet"), "3", "1 yard = ___ feet", "Length", "last week"),
]

L = dict(
    id="G2_Compare_mass", warm_h=30, check_h=46,
    tools=["scale", "compare", "numberline"],
    grade="Grade 2",
    title="Compare mass",
    ican="I can compare masses in grams and kilograms with <, > and =.",
    ccss="K.MD.A.2, 2.NBT.A.4",
    wrm="WRM Year 3 · Spring Block 4 · Step 5",
    prereq=[
        dict(q=wq("Circle the heavier one.", balance("melon", "apple", "left", s=70, W=280)) + choices(["melon", "apple"]), a="melon",
             slide="Which side went down? Which is heavier?"),
        dict(q=wq("Circle the heavier one.", None, None) + choices(["1 kg", "100 g"]), a="1 kg", slide="Which is heavier: 1 kg or 100 g?"),
        dict(q=wq("Write &lt;, &gt; or =.", None, "300 {B} 100"), a=">", slide="300 ___ 100"),
    ],
    intro=dict(
        vocab=[("mass", "how heavy something is"), ("gram", "a small unit of mass (g)"), ("kilogram", "a big unit of mass (kg): 1 kg = 1,000 g")],
        svg=weights(["5 g", "5 kg"]),
        rule="Look at the unit first: kilograms are heavier than grams. Same unit: compare the numbers.",
        stem="___ is heavier / lighter than ___. The kilograms are the same, so I compare the grams.",
    ),
    ido=[
        dict(prompt="Circle the word.", svg=balance("book", "can", "left"),
             work='<p class="frame">The book is ' + pick("heavier", "lighter") + ' than the can.</p>', a="heavier",
             notes="The book side went down, so the book is heavier."),
        dict(prompt="Write &lt;, &gt; or =.", svg=None, work=SYM("3 kg", "6 kg"), a="3 kg < 6 kg",
             notes="Same unit (kg): compare the numbers. 3 is less than 6."),
        dict(prompt="Write &lt;, &gt; or =.", svg=weights(["100 g", "100 kg"]), work=SYM("100 g", "100 kg"), a="100 g < 100 kg",
             notes="Same number, different units. A kilogram is heavier than a gram, so 100 kg is heavier."),
    ],
    wedo=[
        dict(prompt="Read the scale.", svg=dial2(400, r=120), work=fr("The mass is {B} g."), a="400 g"),
        dict(prompt="Write &lt;, &gt; or =.", svg=None, work=SYM("750 g", "50 kg"), a="750 g < 50 kg"),
        dict(prompt="Write &lt;, &gt; or =.", svg=labeled([digital("12 kg 750 g", w=240, fs=30), digital("12 kg 600 g", w=240, fs=30)], gap=30),
             work=SYM("12 kg 750 g", "12 kg 600 g"), a="12 kg 750 g > 12 kg 600 g"),
        dict(prompt="Luay says: “900 g is heavier than 1 kg.” Circle True or False.", svg=None, work=TF + fr("1 kg = {B} g"),
             a="False. 1 kg = 1,000 g, so 1 kg is heavier."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the lighter one.", svg=balance("apple", "melon", "right"), work=choices(["apple", "melon"]), a="the apple"),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", svg=None, work=SYM("5 kg", "2 kg"), a="5 kg > 2 kg"),
        dict(stars=1, prompt="Read the scale.", svg=dial2(600, r=120), work=fr("The mass is {B} g."), a="600 g"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", svg=weights(["300 g", "3 kg"]), work=SYM("300 g", "3 kg"), a="300 g < 3 kg"),
        dict(stars=2, prompt="Circle the heavier package.", svg=dials(300, 700), work=choices(["A", "B"]), a="B (700 g)"),
        dict(stars=2, wide=True, prompt="Write &lt;, &gt; or =.", svg=None, work=SYM("2 kg 400 g", "2 kg 900 g"), a="2 kg 400 g < 2 kg 900 g"),
        dict(stars=3, prompt="Order the masses. Start with the lightest.", svg=None, work=choices(["1 kg", "400 g", "3 kg"]) + fr("{B} {B} {B}"),
             a="400 g, 1 kg, 3 kg"),
        dict(stars=3, prompt="Eman says: “750 g is heavier than 50 kg because 750 is bigger.” Explain why Eman is wrong.", svg=None,
             work=fr("Kilograms are {B} than grams.") + fr("So 50 kg is {B} than 750 g."), a="heavier; heavier"),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", svg=None, work=SYM("900 g", "1 kg"), a="900 g < 1 kg"),
        dict(wide=True, prompt="Write &lt;, &gt; or =.", svg=None, work=SYM("1 kg 300 g", "3 kg 300 g"), a="1 kg 300 g < 3 kg 300 g"),
    ],
)
L["student_intro"] = "In this lesson we will compare masses. We look at the unit first, then the numbers."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, base 10 for box 2, a hundred square for box 3 and a yardstick for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 4 · Step 5 · Compare mass"
L["guide_url"] = "https://drive.google.com/file/d/19Jr2HxrBpd5Hqpp8_KATJWd4rU6oGZOv/view"
L["guide"] = guide(
    one="Kilograms are heavier than grams, so to compare masses we look at the unit first, then the amount: “___ is heavier than ___.”",
    dnm="a bigger number is not always a bigger mass: 750 g is lighter than 50 kg. For kg and g, compare the kilograms first; if they match, compare the grams.",
    model="A balance scale and labeled weights (5 g and 5 kg); then masses lined up kg under kg, g under g.",
    avoid="Converting kg to g to compare (later); comparing digits without the units; judging a dial by how far the pointer turns.",
    strands=["multiply (fluency)", "subtract (last term)", "times tables (last month)", "length (last week)"],
    checks=["Heavier on a balance.", "1 kg is heavier than 100 g.", "300 > 100."],
    gate="if “kg is heavier than g” is not secure, stay with real items on a balance and a 1 kg bag against a 1 g paper clip.",
    vocab=[("mass", "how heavy something is"), ("gram", "a small unit of mass (g)"), ("kilogram", "a big unit of mass (kg): 1 kg = 1,000 g")],
    words=["“Which object is heavier? How do you know?”", "“Which is heavier: 1 kg or 100 g?”",
           "“The kilograms are the same, so what do we compare next?”"],
    routine="Read it, line it up (kg | g), say heavier or lighter, write < > =, explain.",
    route=["Read a balance: heavier goes down.", "Same unit: compare the numbers (3 kg < 6 kg).", "Different units: kg is heavier (100 g < 100 kg).",
           "kg and g: compare the kilograms first.", "Kilograms the same: compare the grams.", "Read scale dials and order the masses."],
    ido_watch=["<b>Says 750 g > 50 kg:</b> “Which unit is heavier, g or kg? Compare the unit first.”",
               "<b>Compares grams first:</b> “Look at the kilograms first.”"],
    talk="Partner A reads mass A, partner B reads mass B. Together say “___ is heavier than ___” and write the symbol.",
    wedo_watch=["<b>Agrees with Luay (900 g heavier):</b> “1 kg is 1,000 g. Is 900 more than 1,000?”",
                "<b>Reads the dial wrong:</b> “What is each mark worth? Count the marks between the numbers.”"],
    stuck="Forced choice: “heavier or lighter?” before “How do you know?” Compare kg only first, add the grams after.",
    indep="Check every student's first ★ problem within 2 minutes. A balance and weights at a station. Read each question aloud.",
    skip="Protect: heavier and lighter, the unit first, kilograms before grams. Leave ordering and Explain why until the symbol work is secure.",
    exits=["900 g < 1 kg: compares the unit first.", "1 kg 300 g < 3 kg 300 g: compares the kilograms first."],
    show="Show 3 kg 300 g and 1 kg 300 g. “Which is heavier? What did you compare first?”",
    stems="“___ is heavier than ___.” “kg is heavier than g, so I compare the kilograms first.” “The kilograms are the same, so I compare the grams.”",
    support="A balance scale, 1 kg and 100 g weights, a kitchen scale, a kg | g chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: mass, gram, kilogram.",
                      point="A kilogram is 1,000 grams, so any number of kilograms is heavier than the same number of grams; the unit tells us how big each 1 is.",
                      ell="Hold a paper clip: “1 gram”. Hold a bag of sugar: “1 kilogram”. Students echo and feel the difference.",
                      student="“100 kg is heavier than 100 g.” Rehearse: choral, partner, on your own.",
                      tier2="Students hold a 1 g clip and a 1 kg bag, then sort mass cards into g and kg.",
                      watch="Students who compare only the numbers. Response: “Look at the unit first.”")

SC = lambda l, r: {"k": "scale", "mode": "balance", "left": l, "right": r}
DL = lambda v, m=1000: {"k": "scale", "mode": "dial", "value": v, "max": m, "step": 100, "minor": 2, "unit": "g"}
CMP = lambda a, b: {"k": "compare", "a": a, "b": b, "towers": False}
attach(L, {
    "prereq": [
        N("In this problem we read a balance.", "The side that goes down is heavier.", ["Find the lower side.", "Circle melon."], "Frame: “The melon is heavier.”",
          "Use a real balance.", "Circling apple. Response: “Which side went down?”", tools=[SC(["apple", "apple"], ["apple"])]),
        N("In this problem we compare 1 kg and 100 g.", "A kilogram is much heavier than a gram.", ["kg is the big unit.", "Circle 1 kg."], "Frame: “1 kg is heavier than 100 g.”",
          "Hold a 1 kg bag and a 100 g weight.", "Circling 100 g (bigger number). Response: “Which unit is heavier?”", tools=[CMP(1000, 100)]),
        N("In this problem we compare 300 and 100.", "3 hundreds is more than 1 hundred.", ["Compare the hundreds.", "Write >."], "Frame: “300 is greater than 100.”",
          "Use a number line.", "Writing <. Response: “Open side to the greater number.”", tools=[CMP(300, 100)]),
    ],
    "ido": [
        N("In this problem we read a balance.", "The book side went down: the book is heavier.", ["Find the lower side.", "Circle heavier."],
          "Frame: “The book is heavier than the can.”", "Arms as a balance.", "Circling lighter. Response: “Heavier goes down.”",
          say="“Which object is heavier? How do you know?”", tools=[SC(["apple", "apple"], ["apple"])]),
        N("In this problem the units are the same.", "Both kg: compare the numbers. 3 < 6.", ["Same unit: kg.", "Compare 3 and 6.", "Write <."],
          "Frame: “3 kg is lighter than 6 kg.”", "Use 3 and 6 cube towers.", "Writing >. Response: “Which number is greater?”", tools=[CMP(3, 6)]),
        N("In this problem the numbers are the same.", "The units are different: kg is heavier than g, so 100 g < 100 kg.", ["Same number.", "Check the units.", "kg is heavier: write <."],
          "Frame: “100 g is lighter than 100 kg.”", "Hold a clip and a heavy bag.", "Writing =. Response: “Look at the unit.”",
          student="“kg is heavier than g.”", tools=[CMP(100, 100000)]),
    ],
    "wedo": [
        N("In this problem we read a dial.", "Each long mark is 100 g; the pointer is at 400.", ["Find 0.", "Count the long marks.", "Write 400."],
          "Partner reads the dial.", "Trace the dial with a finger.", "Writing 4. Response: “What is each mark worth?”", tools=[DL(400)]),
        N("In this problem the units are different.", "kg is heavier than g, so 50 kg is heavier than 750 g.", ["Check the units.", "kg is heavier.", "Write <."],
          "Frame: “750 g is lighter than 50 kg.”", "Hold up a clip and a heavy bag.", "Writing > (750 is bigger). Response: “Compare the unit first.”", tools=[CMP(750, 50000)]),
        N("In this problem the kilograms are the same.", "12 kg = 12 kg, so compare the grams: 750 > 600.", ["Compare kg: the same.", "Compare g: 750 > 600.", "Write >."],
          "Frame: “The kilograms are the same, so I compare the grams.”", "Use a kg | g chart.", "Writing =. Response: “Look at the grams.”", tools=[CMP(750, 600)]),
        N("In this problem we check Luay's idea.", "1 kg is 1,000 g, so 1 kg is heavier than 900 g.", ["1 kg = 1,000 g.", "Compare 900 and 1,000.", "Circle False."],
          "Frame: “False. 1 kg is heavier.”", "Use a number line to 1,000.", "Circling True. Response: “Is 900 more than 1,000?”", tools=[CMP(900, 1000)]),
    ],
    "youdo": [
        N("In this problem we read a balance.", "The apple side is up: lighter.", ["Find the higher side.", "Circle apple."], "Frame: “The apple is lighter.”",
          "Point up for lighter.", "Circling melon. Response: “Lighter goes up.”", tell="“Lighter goes up.”", tools=[SC(["apple"], ["apple", "apple"])]),
        N("In this problem the units are the same.", "5 > 2.", ["Same unit.", "Write >."], "Frame: “5 kg is heavier than 2 kg.”",
          "Use cube towers.", "Writing <. Response: “Open side to the greater mass.”", tell="“Same unit: compare the numbers.”", tools=[CMP(5, 2)]),
        N("In this problem we read a dial.", "The pointer is at 600 g.", ["Count the long marks.", "Write 600."], "Frame: “The mass is 600 g.”",
          "Trace the dial.", "Writing 6. Response: “Each long mark is 100 g.”", tell="“Each long mark is 100 g.”", tools=[DL(600)]),
        N("In this problem the units are different.", "3 kg is heavier than 300 g.", ["Check the units.", "kg is heavier.", "Write <."],
          "Frame: “300 g is lighter than 3 kg.”", "Hold a clip and a bag.", "Writing > (300 is bigger). Response: “Unit first.”",
          tell="“Look at the unit first.”", tools=[CMP(300, 3000)]),
        N("In this problem we read 2 dials.", "A is 300 g, B is 700 g: B is heavier.", ["Read A.", "Read B.", "Circle B."], "Frame: “B is heavier than A.”",
          "Trace each dial.", "Circling A. Response: “Read each number.”", tell="“Read the numbers.”", tools=[DL(300), DL(700)]),
        N("In this problem the kilograms are the same.", "2 kg = 2 kg; 400 g < 900 g.", ["Compare kg: same.", "Compare g.", "Write <."],
          "Frame: “The kilograms are the same, so I compare the grams.”", "Use a kg | g chart.", "Writing =. Response: “Look at the grams.”",
          tell="“Kilograms first, then grams.”", tools=[CMP(400, 900)]),
        N("In this problem we order 3 masses.", "400 g is the lightest; then 1 kg; then 3 kg.", ["Grams are lightest: 400 g.", "Then 1 kg.", "Then 3 kg."],
          "Frame: “400 g is the lightest.”", "Write each on a card and order.", "Putting 400 g last. Response: “Unit first.”",
          tell="“Look at the units first.”", reveals="Orders masses with units. Skip if overloaded.", tools=[CMP(400, 1000)]),
        N("In this problem Eman is wrong.", "Kilograms are heavier than grams; 50 kg is much heavier than 750 g.", ["Check the units.", "Write heavier.", "Write heavier."],
          "Frame: “Kilograms are heavier than grams.”", "Hold a clip and a bag.", "Agreeing with Eman. Response: “Which unit is heavier?”",
          tell="“Explain with the units.”", reveals="Explains why. Skip if overloaded.", tools=[CMP(750, 50000)]),
    ],
    "exit": [
        N("In this problem the units are different.", "900 g < 1 kg.", ["kg is heavier.", "Write <."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing >. Note it.", reveals="Compares the unit first."),
        N("In this problem the grams are the same.", "Compare the kilograms: 1 < 3.", ["Compare kg.", "Write <."], "Read the question aloud.",
          "Read aloud.", "Writing =. Note it.", reveals="Compares kilograms first."),
    ],
})


# ---------- 26 Nov: Visual / concrete support card on every problem; warm-up wording and tools ----------
from lessons import _gd as _gdl
def _sup(p, concrete, visual, say, tools, ideas=None):
    s = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: s["ideas"] = ideas
    p["guide"] = str(p.get("guide", "")) + _gdl(support=s)
KG = ["Hold a 1 g paper clip in one hand and a 1 kg bag of sugar in the other.", "Feel which is heavier: the kilogram."]
CHART = lambda a, b: ["Draw a kg | g chart.", f"Write {a} on the top row and {b} under it.", "Compare the kg column first, then the g column."]
for p, s in zip(L["prereq"] + L["ido"] + L["wedo"] + L["youdo"] + L["exit"], [
    (["Put a big ball and a small apple on a real balance.", "Watch which side goes down: that one is heavier."],
     ["Draw the balance.", "Draw an arrow down on the lower side.", "Label it heavier."], "“The heavier side goes down. The melon is heavier.”", [SC(["ball", "ball"], ["apple"])]),
    (KG, ["Draw 1 kg as a big bag and 100 g as a small block.", "1 kg is 1,000 g: 10 blocks of 100 g fill the bag."], "“1 kg is 1,000 g. 100 g is less.”", [CMP(1000, 100)]),
    (["Build 300 with 3 flats and 100 with 1 flat.", "Compare the flats: 3 is more than 1."],
     ["Number line 0 to 400.", "Mark 100 and 300. 300 is further along."], "“300 is greater than 100.”", [CMP(300, 100), {"k": "numberline", "from": 0, "to": 400, "step": 100, "labels": "all", "marks": [100, 300]}]),
    (["Put a book and a can on a real balance.", "The lower side is heavier: the book."],
     ["Draw the balance.", "Arrow down on the book side. Write heavier."], "“The book went down, so the book is heavier.”", [SC(["teddy", "teddy"], ["cup"])]),
    (["Build a tower of 3 cubes and a tower of 6 cubes.", "Each cube is 1 kg. The 6 tower is taller, so 6 kg is heavier."],
     ["Number line 0 to 10. Mark 3 and 6.", "3 comes first: 3 kg < 6 kg."], "“Same unit, so compare the numbers.”", [CMP(3, 6), {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [3, 6]}]),
    (KG + ["100 kilograms is 100 heavy bags; 100 grams is 100 paper clips."],
     ["Draw 1 small block for g and 1 big block for kg.", "Same number 100, but each kg block is much bigger."], "“The unit tells how big each 1 is.”", [CMP(100, 100000)]),
    (["Put a 400 g bag on a kitchen scale.", "Watch the pointer stop at the 4th long mark."],
     ["Draw the dial.", "Count the long marks in 100s: 100, 200, 300, 400."], "“Each long mark is 100 g.”", [DL(400)]),
    (KG + ["Say: 50 kg is 50 bags of sugar. 750 g is less than 1 bag."],
     ["Draw a kg | g chart.", "750 g goes in the g column. 50 kg goes in the kg column.", "Any kg is heavier: 750 g < 50 kg."], "“Unit first: kilograms are heavier than grams.”", [CMP(750, 50000)]),
    (["Two bags: 12 kg and 750 g, 12 kg and 600 g.", "Put 12 one-kilogram blocks with each: the same.", "Then compare 750 g and 600 g."],
     CHART("12 kg 750 g", "12 kg 600 g"), "“The kilograms are the same, so I compare the grams.”", [CMP(750, 600), {"k": "numberline", "from": 500, "to": 800, "step": 50, "labels": "all", "marks": [600, 750]}]),
    (["Put a 1 kg bag on one side of a balance and 900 g of rice on the other.", "The 1 kg side goes down."],
     ["Number line 0 to 1,000 g.", "Mark 900. 1 kg is at 1,000, further along."], "“1 kg is 1,000 g. 900 g is lighter.”", [CMP(900, 1000), {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [900, 1000]}]),
    (["Put an apple and a melon on a balance.", "The higher side is lighter: the apple."],
     ["Draw the balance.", "Arrow up on the apple side. Write lighter."], "“The lighter side goes up.”", [SC(["apple"], ["ball", "ball"])]),
    (["Build cube towers of 5 and 2.", "The 5 tower is taller: 5 kg is heavier."],
     ["Number line 0 to 10. Mark 2 and 5.", "5 is further along: 5 kg > 2 kg."], "“Same unit, compare the numbers.”", [CMP(5, 2)]),
    (["Put a 600 g bag on a kitchen scale.", "Count the long marks to the pointer: 6."],
     ["Draw the dial.", "Count in 100s to the pointer: 600."], "“Each long mark is 100 g: 600 g.”", [DL(600)]),
    (KG, ["Draw a kg | g chart.", "300 g goes in the g column, 3 kg in the kg column.", "3 kg is 3,000 g: heavier."], "“Unit first: 300 g < 3 kg.”", [CMP(300, 3000)]),
    (["Put two packages on kitchen scales: 300 g and 700 g.", "Hold one in each hand. B feels heavier."],
     ["Draw 2 dials.", "Count the long marks: A is 300 g, B is 700 g.", "700 > 300: circle B."], "“B shows more grams, so B is heavier.”", [DL(300), DL(700)]),
    (["Two bags: 2 kg and 400 g, 2 kg and 900 g.", "The kilograms match: 2 and 2.", "900 g is more than 400 g."],
     CHART("2 kg 400 g", "2 kg 900 g"), "“The kilograms are the same, so I compare the grams.”", [CMP(400, 900)]),
    (["Write 1 kg, 400 g, 3 kg on cards.", "Hold the 400 g card: grams, so lightest.", "Then 1 kg, then 3 kg."],
     ["Draw a line from light to heavy.", "Put 400 g first, then 1 kg, then 3 kg."], "“Grams first, then the kilograms in order.”", [CMP(400, 1000), CMP(1000, 3000)]),
    (KG + ["50 kg is 50 bags; 750 g is less than 1 bag."],
     ["Draw a kg | g chart.", "Write 750 in the g column, 50 in the kg column.", "kg is heavier, so 50 kg is heavier."], "“The unit matters more than the number.”", [CMP(750, 50000)]),
    (["Put 1 kg and 900 g on a balance.", "The 1 kg side goes down."],
     ["Number line 0 to 1,000. Mark 900 and 1,000.", "900 comes first: 900 g < 1 kg."], "“1 kg is 1,000 g.”", [CMP(900, 1000)]),
    (["Two bags: 1 kg 300 g and 3 kg 300 g.", "Count the kilogram blocks: 1 and 3."],
     CHART("1 kg 300 g", "3 kg 300 g"), "“Compare the kilograms first: 1 kg < 3 kg.”", [CMP(1, 3)]),
]):
    _sup(p, *s)

L["warm4_guides"] = [
    _gdl(intro="In this box we find 4 × 5.", steps=["4 groups of 5.", "Count in 5s: 5, 10, 15, 20.", "Write 20."],
         point="4 × 5 means 4 groups of 5; counting in 5s 4 times gives 20.", ell="Frame: “4 groups of 5 is ___.”",
         tier2="Show 4 hands of 5 fingers.", watch="Writing 9 (adds). Response: “4 groups of 5. Count in 5s.”",
         tools=[{"k": "array", "rows": 4, "cols": 5, "showTotal": True}],
         support=dict(concrete=["Make 4 rows of 5 counters.", "Count in 5s: 20."], visual=["Draw a 4 by 5 array.", "Count in 5s down the rows."],
                      say="“4 fives is 20.”", tools=[{"k": "array", "rows": 4, "cols": 5}])),
    _gdl(intro="In this box we find 75 − 32.", steps=["Subtract the tens: 70 − 30 = 40.", "Subtract the ones: 5 − 2 = 3.", "Write 43."],
         point="Take tens from tens and ones from ones: 4 tens and 3 ones is 43.", ell="Frame: “75 − 32 = ___.”",
         tier2="Build 75 with base 10 and take away 3 rods and 2 cubes.", watch="Writing 47 (5 − 2 the wrong way). Response: “Tens from tens, ones from ones.”",
         tools=[{"k": "bundles", "tens": 7, "ones": 5}, {"k": "numberline", "from": 40, "to": 80, "step": 10, "labels": "all", "open": True, "jumps": [[75, 45, "−30"], [45, 43, "−2"]]}],
         support=dict(concrete=["Build 75: 7 rods, 5 cubes.", "Take away 3 rods and 2 cubes.", "4 rods, 3 cubes: 43."], visual=["Open number line.", "Jump back 30 from 75 to 45, then 2 to 43."],
                      say="“75 take away 32 is 43.”", tools=[{"k": "bundles", "tens": 7, "ones": 5}])),
    _gdl(intro="In this box we count in 3s.", steps=["Say 3, 6, 9.", "Add 3 more.", "Write 12."],
         point="Counting in 3s adds 3 each time: 9 + 3 = 12.", ell="Frame: “After 9 comes ___.”",
         tier2="Jump in 3s on a number line.", watch="Writing 10 (counts in 1s). Response: “Add 3 each time.”",
         tools=[{"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"]]}],
         support=dict(concrete=["Make towers of 3 cubes.", "Add one tower at a time: 3, 6, 9, 12."], visual=["Number line 0 to 15.", "Jump in 3s to 12."],
                      say="“9 and 3 more is 12.”", tools=[{"k": "hundred", "multiples": 3, "window": [1, 20]}])),
    _gdl(intro="In this box we write how many feet are in 1 yard.", steps=["Hold a yardstick.", "Lay 3 one-foot rulers along it.", "Write 3."],
         point="3 rulers of 1 foot fit along 1 yardstick, so 1 yard = 3 feet.", ell="Frame: “1 yard is ___ feet.”",
         tier2="Lay 3 foot rulers next to a yardstick.", watch="Writing 12 (inches in a foot). Response: “Feet, not inches. Count the rulers.”",
         tools=[{"k": "convert", "pair": "yd-ft", "rows": [1, 2, 3]}],
         support=dict(concrete=["Lay 3 one-foot rulers along a yardstick.", "Count the rulers: 3."], visual=["Draw a long bar for 1 yard.", "Split it into 3 equal feet."],
                      say="“1 yard is 3 feet.”", tools=[{"k": "convert", "pair": "yd-ft", "rows": [1, 2, 3]}])),
]

# every problem gets a Tools row: problems without one take the pre-loaded tools of their support card
import re as _re
for _k in ("prereq", "ido", "wedo", "youdo", "exit"):
    for _p in L[_k]:
        _g = str(_p.get("guide", ""))
        if "data-tools" not in _g.split("<details")[0]:
            _m = _re.search(r'<details class="gsupport"><summary>[^<]*</summary><div class="gtools" data-tools="([^"]*)"', _g)
            if _m: _p["guide"] = f'<div class="gtools" data-tools="{_m.group(1)}"></div>' + _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Masses in grams and kilograms on scales (750 g < 50 kg, 900 g < 1 kg) are Grade 3 (3.MD.A.2) with kg/g conversion Grade 4 (4.MD.A.1); Grade 2 measures length only (2.MD.A)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 5 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'array', 'rows': 4, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 75 − 32 with your number cards.', choices=[42, 43, 44], answer=43, correct_when='Shows 43 (the number cards): 43', tool={'k': 'bundles', 'tens': 7, 'ones': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'numberline', 'from': 0, 'to': 15, 'step': 1, 'labels': 'all', 'jumps': [[0, 3, '+3'], [3, 6, '+3'], [6, 9, '+3'], [9, 12, '+3']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'convert', 'pair': 'yd-ft', 'rows': [1, 2, 3]}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the one: which is heavier?', correct_when='Points to melon', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple', 'apple'], 'right': ['apple']}),
        dict(mode='hold_up', card='word', prompt='Show the card: 1 kg or 100 g?', choices=['1 kg', '100 g'], answer='1 kg', correct_when='Shows 1 kg: 1 kg', tool={'k': 'compare', 'a': 1000, 'b': 100, 'towers': False}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): >', tool={'k': 'compare', 'a': 300, 'b': 100, 'towers': False}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the word.', correct_when='Points to heavier', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple', 'apple'], 'right': ['apple']}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): 3 kg < 6 kg', tool={'k': 'compare', 'a': 3, 'b': 6, 'towers': False}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): 100 g < 100 kg', tool={'k': 'compare', 'a': 100, 'b': 100000, 'towers': False}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[300, 400, 500], answer=400, correct_when='Shows 400 g (number cards, arrow cards or base ten): 400 g', tool={'k': 'scale', 'mode': 'dial', 'value': 400, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'g'}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): 750 g < 50 kg', tool={'k': 'compare', 'a': 750, 'b': 50000, 'towers': False}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): 12 kg 750 g > 12 kg 600 g', tool={'k': 'compare', 'a': 750, 'b': 600, 'towers': False}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 1 kg = 1,000 g, so 1 kg is heavier.', tool={'k': 'compare', 'a': 900, 'b': 1000, 'towers': False}),
    ],
    "youdo": [
        dict(mode='tap', card='picture', prompt='The balance goes down on the melon side, so point to the lighter one.', choices=['apple', 'melon'], answer='apple', correct_when='Points to the apple', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['apple', 'apple']}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): 5 kg > 2 kg', tool={'k': 'compare', 'a': 5, 'b': 2, 'towers': False}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[500, 600, 700], answer=600, correct_when='Shows 600 g (number cards, arrow cards or base ten): 600 g', tool={'k': 'scale', 'mode': 'dial', 'value': 600, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'g'}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): 300 g < 3 kg', tool={'k': 'compare', 'a': 300, 'b': 3000, 'towers': False}),
        dict(mode='tap', card='word', prompt='Package A is 300 g and package B is 700 g, so point to the heavier package.', choices=['A', 'B'], answer='B', correct_when='Points to B (700 g)', tool={'k': 'scale', 'mode': 'dial', 'value': 300, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'g'}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): 2 kg 400 g < 2 kg 900 g', tool={'k': 'compare', 'a': 400, 'b': 900, 'towers': False}),
        dict(mode='tap', card='word', prompt='Order 1 kg, 400 g and 3 kg from the lightest, one at a time.', steps=[{'prompt': 'The lightest is ___.', 'choices': ['1 kg', '400 g', '3 kg'], 'answer': '400 g', 'card': 'word'}, {'prompt': 'Then ___.', 'choices': ['1 kg', '400 g', '3 kg'], 'answer': '1 kg', 'card': 'word'}, {'prompt': 'Then ___.', 'choices': ['1 kg', '400 g', '3 kg'], 'answer': '3 kg', 'card': 'word'}], correct_when='Points to 400 g, then 1 kg, then 3 kg (1 kg = 1,000 g)', tool={'k': 'compare', 'a': 400, 'b': 1000, 'towers': False}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): heavier; heavier', tool={'k': 'compare', 'a': 750, 'b': 50000, 'towers': False}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): 900 g < 1 kg', tool={'k': 'compare', 'a': 900, 'b': 1000, 'towers': False}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): 1 kg 300 g < 3 kg 300 g', tool={'k': 'compare', 'a': 1, 'b': 3, 'towers': False}),
    ],
})
