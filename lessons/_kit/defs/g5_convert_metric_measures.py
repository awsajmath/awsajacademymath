"""G5 · Convert metric measures.
Sources: WRM Y6 Autumn Block 5 (Converting units) Step 2 teaching slides, worksheet, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). State the fact first (“There are 1,000 m in 1 km”), then decide the direction: a big
unit to a smaller unit gives more units, so multiply; a small unit to a bigger unit gives fewer units, so divide, by 10,
100 or 1,000. Compare only in the same unit. A conversion ladder (km, m, cm, mm) shows × going down and ÷ going up.
CCSS test type added (gaps_by_lesson.md, MD test Q1): convert km to m and cm to m (2 km = 2,000 m, 600 cm = 6 m) in
You Do and the exit ticket. We never say "move the decimal point" or "add a zero": the digits move to a new place
value. US spelling (meter, liter). Test formats: compare with <, > or =, "circle all that apply", True / False,
"Explain why". Year build yb45 (24 Nov)."""
from defs._yb45 import (N, attach, finish_warm, guide, gd, fr, frs, big, calc, Wm, vis, sf, lines, yes_no, mc, tf_rows,
                        choices, pick, big_boxes, finish, ladder, mbar, bar_model, MS)
from lessons import BOX

CV = lambda pair, rows=None: {"k": "convert", "pair": pair, **({"rows": rows} if rows else {})}
PV = lambda d, cols=("Th", "H", "T", "O", "t", "h"): {"k": "pvchart", "cols": list(cols), "digits": d}
CMP = lambda a, b: f'<p class="frame">{a}&nbsp; {BOX} &nbsp;{b}</p>'
LEN = lambda **k: ladder(["km", "m", "cm", "mm"], [1000, 100, 10], **k)

WARM4 = [
    calc("7 × 12 =", "84", "Multiply facts", "fluency"),
    Wm(f'Circle the best unit for the mass of a bag of rice.{choices(["g", "kg", "t"])}', "kg", "Best unit for a bag of rice: g, kg or t?",
       "Metric units", "last week"),
    dict(calc("3/8 + 4/8 =", "7 eighths", "Add fractions", "last month"), slide="3 eighths + 4 eighths = ___"),
    calc("2,346 + 5,879 =", "8,225", "Add", "last term"),
]

L = dict(
    id="G5_Convert_metric_measures", warm_h=40, check_h=46,
    tools=["convert", "pvchart", "ruler", "scale", "jug"],
    grade="Grade 5",
    title="Convert metric measures",
    ican="I can convert between metric units by multiplying or dividing by 10, 100 or 1,000.",
    ccss="5.MD.A.1, 4.MD.A.1",
    wrm="WRM Year 6 · Autumn Block 5 · Step 2",
    prereq=[
        dict(q=f'{big("3.4 × 1,000 =")}Circle the answer.{choices(["340", "3,400", "34,000"])}', a="3,400", slide="3.4 × 1,000 = ___: 340, 3,400 or 34,000?"),
        dict(q=f'{big("2,500 ÷ 100 =")}Circle the answer.{choices(["2.5", "25", "250"])}', a="25", slide="2,500 ÷ 100 = ___: 2.5, 25 or 250?"),
        dict(q=f'Circle the longest one.{choices(["1 cm", "1 m", "1 mm"])}', a="1 m", slide="Which is longest: 1 cm, 1 m or 1 mm?"),
    ],
    intro=dict(
        vocab=[("convert", "change a measure to another unit"), ("kilogram", "1 kg = 1,000 g"), ("liter", "1 L = 1,000 mL")],
        svg=LEN(w=600),
        rule="Big unit to a smaller unit: there are more units, so multiply. Small unit to a bigger unit: there are fewer units, so divide. "
             "1 km = 1,000 m · 1 m = 100 cm · 1 cm = 10 mm · 1 kg = 1,000 g · 1 L = 1,000 mL.",
        stem="There are ___ ___ in 1 ___, so to go from ___ to ___ I ___ by ___.",
    ),
    ido=[
        dict(prompt="Use the ladder. Convert.", svg=LEN(w=620), wide=True, work=frs("4 km = {B} m", "4,000 m = {B} km", "3 m = {B} cm"),
             a="4,000 m (× 1,000). 4 km (÷ 1,000). 300 cm (× 100)."),
        MS(prompt="A bag of flour has a mass of 200 g. Ali buys 3 bags. Find the mass in kg.", svg=mbar("?", [(1, "200 g"), (1, "200 g"), (1, "200 g")]),
           work=frs("3 × 200 g = {B} g", "{B} g = {B} kg"), a="600 g. 600 ÷ 1,000 = 0.6 kg."),
    ],
    wedo=[
        dict(prompt="Complete the facts.", wide=True, work=fr("1 kg = {B} g&nbsp;&nbsp;&nbsp; 1 L = {B} mL") + fr("1 m = {B} cm&nbsp;&nbsp;&nbsp; 1 cm = {B} mm"),
             a="1,000 g. 1,000 mL. 100 cm. 10 mm."),
        dict(prompt="Convert. Say: big to small, multiply. Small to big, divide.", work=frs("3.4 km = {B} m", "250 cm = {B} m"),
             a="3,400 m (× 1,000). 2.5 m (÷ 100)."),
        dict(prompt="Write &lt;, &gt; or = in each box. Use the same unit first.", wide=True,
             work=CMP("15 cm", "1.5 m") + CMP("5.1 L", "5,100 mL") + CMP("101 cm", "1 m"), a="15 cm < 150 cm. 5,100 mL = 5,100 mL. 101 cm > 100 cm."),
        dict(prompt="Ebtisam says: “To change meters to kilometers, I multiply by 1,000.” Is Ebtisam right? Explain why.", work=yes_no() + lines(1),
             a="No. m to km is small to big, so there are fewer km: divide by 1,000 (3,000 m = 3 km)."),
    ],
    youdo=[
        dict(stars=1, prompt="Convert.", work=frs("2 km = {B} m", "600 cm = {B} m"), a="2,000 m. 6 m."),
        dict(stars=1, prompt="Convert.", work=frs("5 kg = {B} g", "3 L = {B} mL"), a="5,000 g. 3,000 mL."),
        dict(stars=1, prompt="Convert.", work=frs("6,000 g = {B} kg", "80 mm = {B} cm"), a="6 kg. 8 cm."),
        dict(stars=2, prompt="Convert.", work=frs("2.5 kg = {B} g", "0.5 L = {B} mL", "1.25 m = {B} cm"), a="2,500 g. 500 mL. 125 cm."),
        dict(stars=2, prompt="Write &lt;, &gt; or = in each box.", wide=True,
             work=CMP("300 m", "1 km") + CMP("4,200 g", "4.2 kg") + CMP("60 mm", "5 cm"), a="300 m < 1,000 m. 4,200 g = 4,200 g. 60 mm > 50 mm."),
        dict(stars=2, prompt="Circle all the measures that are equal to 1.5 m.", work=choices(["150 cm", "15 cm", "1,500 mm", "0.15 km"]),
             a="150 cm and 1,500 mm (0.15 km = 150 m)."),
        MS(stars=3, prompt="A car has a mass of 1.3 t. 1 t = 1,000 kg. Find the mass of the car in kg. Then find it in g.",
           work=frs("1.3 t = {B} kg", "{B} kg = {B} g"), a="1,300 kg. 1,300,000 g."),
        dict(stars=3, multistep=False, prompt="Dana converts 1.05 m to mm. Dana multiplies by 100, then by 10. Amir multiplies by 1,000. Who is right? Explain why.",
             work=choices(["Dana", "Amir", "Both"]) + lines(1), a="Both. × 100 then × 10 is the same as × 1,000. 1.05 m = 1,050 mm."),
    ],
    exit=[
        dict(wide=True, prompt="Convert.", work=fr("4 km = {B} m&nbsp;&nbsp;&nbsp; 900 cm = {B} m"), a="4,000 m. 9 m."),
        dict(wide=True, prompt="Which is greater: 15 cm or 1.5 m? Show how you know.", work=fr("1.5 m = {B} cm") + fr("{B} is greater."),
             a="1.5 m = 150 cm. 1.5 m is greater."),
    ],
)
L["student_intro"] = "In this lesson we will convert between metric units."
finish_warm(L, WARM4, "Multiplication chart for box 1; the unit chart for box 2; fraction strips in eighths for box 3; grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 5 · Step 2 · Convert metric measures"
L["guide_url"] = ""
L["guide"] = guide(
    one="We convert a metric measure by multiplying or dividing by 10, 100 or 1,000: “There are 1,000 m in 1 km, so to go from km to m I multiply by 1,000.”",
    dnm="decide the direction first. Big unit to small unit: more units, so multiply. Small unit to big unit: fewer units, so divide. Compare in one unit.",
    model="A conversion ladder (km, m, cm, mm): × going down to the smaller unit, ÷ going up; a place value chart to show the digits move.",
    avoid="Miles and customary units (later steps). “Move the decimal point” or “add a zero”: say the digits move to a new place value.",
    strands=["multiply facts (fluency)", "metric units (last week)", "add fractions (last month)", "add (last term)"],
    checks=["3.4 × 1,000 = 3,400.", "2,500 ÷ 100 = 25.", "1 m is the longest."],
    gate="if × and ÷ by 10, 100 and 1,000 are not secure, practice them on a place value chart before the lesson.",
    vocab=[("convert", "change a measure to another unit"), ("kilogram", "1 kg = 1,000 g"), ("liter", "1 L = 1,000 mL")],
    words=["“How many small units are in 1 big unit?”", "“Is the new unit bigger or smaller? So do you multiply or divide?”",
           "“Before you compare, put them in the same unit.”"],
    routine="State the fact → bigger or smaller unit? → × or ÷ → by 10, 100 or 1,000 → write the answer with its unit.",
    route=["Ladder: 4 km = 4,000 m (× 1,000); 4,000 m = 4 km (÷ 1,000); 3 m = 300 cm (× 100).",
           "Flour: 3 × 200 g = 600 g, then 600 ÷ 1,000 = 0.6 kg: answer in the unit asked for."],
    ido_watch=["<b>Multiplies to go to a bigger unit:</b> “Bigger unit, fewer of them. Divide.”",
               "<b>Writes 3.4 km = 3.400 m:</b> “Each digit is 1,000 times bigger: 3,400.”"],
    talk="A says a measure. B says the fact and “multiply” or “divide”, then converts. Swap.",
    wedo_watch=["<b>Compares 15 cm and 1.5 m by the digits:</b> “Same unit first: 1.5 m = 150 cm.”",
                "<b>Agrees with Ebtisam:</b> “m to km: is km bigger or smaller?”"],
    stuck="Go back to the fact with a real object: “1 m stick = 100 cm. So 3 sticks?”",
    indep="Check every student's first ★ problem within 2 minutes. The ladder and the facts stay on the board. Place value charts on every desk.",
    skip="Protect: the facts, multiply or divide, and km to m and m to cm. Leave the car and Dana and Amir (★★★) until direction is secure.",
    exits=["4 km = 4,000 m and 900 cm = 9 m: chooses × or ÷.", "1.5 m = 150 cm > 15 cm: same unit before comparing."],
    show="Show the flour problem. “3 bags of 200 g: how many kg? Why did we divide by 1,000 at the end?”",
    stems="“There are ___ in 1 ___, so to go from ___ to ___ I ___ by ___.” “Big to small, so I multiply.” “Small to big, so I divide.”",
    support="Conversion ladder, a place value chart, a meter stick (cm and mm), a 1 L pitcher, a 1 kg bag.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: convert, kilogram and liter.",
                      point="1 big unit holds many small units (1 m holds 100 cm), so changing to a smaller unit gives a bigger number: multiply. The amount does not change.",
                      ell="Teach kilo = 1,000, centi = 100 in 1, milli = 1,000 in 1. Say each fact with the stem.",
                      student="“There are 100 cm in 1 m, so to go from m to cm I multiply by 100.” Choral, partner, alone.",
                      tier2="A meter stick: count 100 cm along it. Point up the ladder for ÷, down for ×.",
                      watch="Students who always multiply. Response: “Is the new unit bigger or smaller?”")

attach(L, {
    "prereq": [
        N("In this problem we multiply by 1,000.", "Each digit becomes 1,000 times bigger: 3 ones become 3 thousands, 4 tenths become 4 hundreds.",
          "1. Write 3.4 on a place value chart. 2. Move each digit 3 places to the left. 3. Read 3,400. 4. Circle it.", "Frame: “3.4 × 1,000 = 3,400.”",
          "Use a place value chart.", "Writing 3.4000. Response: “Each digit moves to a bigger place value.”", tools=[PV("3.4")]),
        N("In this problem we divide by 100.", "Each digit becomes 100 times smaller: 2,500 ÷ 100 = 25.", "1. Write 2,500 on a chart. 2. Move each digit 2 places to the right.",
          "Frame: “2,500 ÷ 100 = 25.”", "Use a place value chart.", "Writing 250. Response: “÷ 100 is 2 places, not 1.”", tools=[PV("2500")]),
        N("In this problem we compare cm, m and mm.", "1 m = 100 cm = 1,000 mm: the meter is longest.", "1. Show each with your fingers or arms. 2. Circle 1 m.",
          "Frame: “1 m is longer than 1 cm.”", "Use a meter stick.", "Circling 1 mm. Response: “mm is the tiny marks.”",
          stuck="Gate: if × and ÷ by 10, 100, 1,000 are not secure, practice on a place value chart first.", tools=[{"k": "ruler", "unit": "cm", "mm": True}]),
    ],
    "ido": [
        N("In this problem we use the ladder.", "km to m: down the ladder, × 1,000. m to km: up, ÷ 1,000. m to cm: × 100.",
          "1. Find the 2 units on the ladder. 2. Down: ×. Up: ÷. 3. Read the number on the arrow.", "Frame: “There are 1,000 m in 1 km, so I multiply by 1,000.”",
          "Point to the arrows with a finger.", "Dividing for km to m. Response: “Smaller unit: more of them.”",
          say="“Is the new unit bigger or smaller? So do you multiply or divide?”", tools=[CV("km-m", [1, 2, 3, 4])]),
        N("In this problem we find a mass in kg.", "3 bags of 200 g = 600 g. g to kg is small to big, so ÷ 1,000: 0.6 kg.",
          "1. Multiply: 3 × 200 g. 2. Convert: g to kg, ÷ 1,000. 3. Write kg.", "Frame: “600 g is 0.6 kg.”",
          "Use a 1 kg bag and 200 g bags if you have them.", "Answering 600 kg. Response: “Which unit does the question ask for?”",
          say="“Why did we divide by 1,000 at the end?”", tools=[CV("kg-g", [0.2, 0.6, 1])]),
    ],
    "wedo": [
        N("In this problem we say the facts.", "1 kg = 1,000 g; 1 L = 1,000 mL; 1 m = 100 cm; 1 cm = 10 mm.", "1. Say each fact. 2. Write it.",
          "Choral: “There are 1,000 g in 1 kg.”", "Fact cards on the desk.", "Writing 100 g in 1 kg. Response: “Kilo means 1,000.”", tools=[CV("kg-g")]),
        N("In this problem we convert both ways.", "3.4 km to m: × 1,000 = 3,400 m. 250 cm to m: ÷ 100 = 2.5 m.",
          "1. Bigger or smaller unit? 2. × or ÷. 3. Use the place value chart.", "Frame: “Small to big, so I divide.”",
          "Use a place value chart for each.", "Writing 25,000 m. Response: “cm to m: fewer meters, divide.”", tools=[CV("m-cm", [1, 2, 2.5, 3])]),
        N("In this problem we compare.", "Same unit first: 1.5 m = 150 cm > 15 cm; 5.1 L = 5,100 mL; 101 cm > 100 cm.",
          "1. Convert one measure. 2. Compare the numbers. 3. Write the sign.", "Frame: “I put them in the same unit first.”",
          "Write both in cm under the box.", "15 cm > 1.5 m (15 > 1.5). Response: “Same unit first.”", tools=[CV("m-cm", [1, 1.5])]),
        N("In this problem we check Ebtisam.", "m to km is small to big: fewer km, so divide by 1,000 (3,000 m = 3 km).",
          "1. Is km bigger or smaller? 2. So × or ÷? 3. Write why.", "Frame: “Ebtisam is not right because ___.”",
          "Test it: 1,000 m × 1,000 = 1,000,000 km? Too big.", "Agreeing with Ebtisam. Response: “More or fewer km than m?”", tools=[CV("km-m")]),
    ],
    "youdo": [
        N("In this problem we convert km to m and cm to m.", "★ Big to small: multiply. 2 km = 2,000 m. Small to big: divide. 600 cm = 6 m.",
          "1. Say the fact. 2. Multiply by 1,000 or 100. 3. Write the unit.", "Frame: “There are 1,000 m in 1 km.”",
          "Use the ladder.", "Writing 60,000 m (multiplied both). Response: “A meter is bigger than a centimeter. Do we need more or fewer?”", tell="“Is the new unit smaller or bigger? Smaller: multiply. Bigger: divide.”", tools=[CV("km-m", [1, 2, 3])]),
        N("In this problem we convert kg and L.", "★ 5 kg = 5,000 g; 3 L = 3,000 mL.", "1. Say the fact. 2. Multiply by 1,000.",
          "Frame: “There are 1,000 g in 1 kg.”", "Use fact cards.", "Writing 500 g. Response: “1 kg is 1,000 g.”",
          tell="“Kilo means 1,000.”", tools=[CV("kg-g", [1, 5])]),
        N("In this problem we convert to a bigger unit.", "★ Small to big: divide. 6,000 g = 6 kg; 80 mm = 8 cm.", "1. Bigger unit: fewer. 2. Divide by 1,000 or 10.",
          "Frame: “Small to big, so I divide.”", "Use the ladder: point up.", "Writing 6,000,000 kg. Response: “Is kg bigger? Divide.”",
          tell="“Small unit to big unit: divide.”", tools=[CV("cm-mm", [8])]),
        N("In this problem we convert decimals.", "★★ 2.5 kg = 2,500 g; 0.5 L = 500 mL; 1.25 m = 125 cm.",
          "1. Say the fact. 2. Multiply. 3. Check on a place value chart.", "Frame: “2.5 × 1,000 = 2,500.”", "Use a place value chart.",
          "Writing 2.500 g. Response: “Each digit moves 3 places to a bigger value.”", tell="“The digits move; the point stays.”", tools=[PV("2.5")]),
        N("In this problem we compare.", "★★ Same unit first: 300 m < 1,000 m; 4.2 kg = 4,200 g; 5 cm = 50 mm < 60 mm.",
          "1. Convert one side. 2. Compare. 3. Write the sign.", "Frame: “___ is greater than ___.”", "Write the converted measure under the box.",
          "300 m > 1 km. Response: “1 km is 1,000 m.”", tell="“Same unit before you compare.”", tools=[CV("km-m")]),
        N("In this problem we find all measures equal to 1.5 m.", "★★ 1.5 m = 150 cm = 1,500 mm. 0.15 km = 150 m.",
          "1. Convert 1.5 m to cm and mm. 2. Check each choice. 3. Circle all that match.", "Frame: “150 cm is equal to 1.5 m.”",
          "Use a meter stick.", "Circling 15 cm. Response: “1.5 × 100 = 150.”", tell="“Circle all that apply.”", tools=[CV("m-cm", [1.5])]),
        N("In this problem we convert metric tons.", "★★★ 1 t = 1,000 kg: 1.3 t = 1,300 kg. 1 kg = 1,000 g: 1,300 kg = 1,300,000 g.",
          "1. × 1,000 for t to kg. 2. × 1,000 again for kg to g.", "Frame: “1.3 t = 1,300 kg.”", "Use a place value chart to millions.",
          "Writing 130 kg. Response: “× 1,000 moves 3 places.”", tell="“Two steps: t to kg, then kg to g.”", tools=[PV("1300", ("M", "HTh", "TTh", "Th", "H", "T", "O"))]),
        N("In this problem we check Dana and Amir.", "★★★ × 100 then × 10 is × 1,000, so both are right: 1,050 mm.",
          "1. Do Dana's way. 2. Do Amir's way. 3. Compare and explain.", "Frame: “Both are right because ___.”",
          "Work both on place value charts.", "Choosing only one. Response: “Do both. Same answer?”", tell="“Try both ways.”", tools=[CV("m-cm", [1.05])]),
    ],
    "exit": [
        N("In this problem we convert both ways.", "4,000 m; 9 m.", ["Big to small: × 1,000.", "Small to big: ÷ 100."], "Read it aloud.", "Allow the ladder.",
          "90,000 m (multiplied both). Response: “Is a meter bigger or smaller than a centimeter? So more or fewer?”", reveals="Chooses × or ÷ to convert km to m and cm to m."),
        N("In this problem we compare.", "1.5 m = 150 cm > 15 cm.", "1. Convert. 2. Compare.", "Read it aloud.", "Allow the ladder.",
          "Choosing 15 cm. Note it; reteach the same unit first.", reveals="Converts before comparing."),
    ],
})
big_boxes(L)
finish(L)


# ---- 26 Nov additions: support card on every problem, warm-up guides, tools pre-loaded with each problem's numbers ----
from lessons import _gd as _gdl


def SC(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards, warm):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = getattr(g, "kw", None)
            if kw is not None:
                kw = dict(kw, support=s); kw.setdefault("tools", s["tools"])
                g2 = type(g)(_gdl(**kw)); g2.kw = kw; p["guide"] = g2
            else:
                p["guide"] = ("" if "gtools" in g else _gdl(tools=s["tools"])) + g + _gdl(support=s)
    assert len(warm) == 4
    L["warm4_guides"] = [_gdl(**w) for w in warm]
    for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

OBJ = {"km": "walk 1 km on the school track (about 2 laps)", "m": "a meter stick", "cm": "a centimeter cube", "mm": "the tiny marks on a ruler",
       "kg": "a 1 kg bag of rice", "g": "a paper clip (about 1 g)", "L": "a 1 L bottle", "mL": "a 1 mL spoon", "t": "a small car (about 1 t)"}
def _cv(big, small, k, pairs, pair):
    """pairs: [(amount in big unit, amount in small unit)]"""
    ex = "; ".join(f"{a} {big} = {b} {small}" for a, b in pairs)
    return SC([f"Hold {OBJ[big]} and {OBJ[small]}.", f"1 {big} holds {k:,} {small}: count along or fill to see it.", f"So {ex}."],
              [f"Draw a bar for each {big}. Write {k:,} {small} under each one.", f"Ladder: {big} down to {small} is × {k:,}; back up is ÷ {k:,}.", ex + "."],
              f"“The amount stays the same. Smaller units, so more of them: multiply. Bigger units, so fewer: divide.”", [pair if isinstance(pair, dict) else CV(pair, sorted({p[0] for p in pairs if isinstance(p[0], (int, float))} | {1}))])
_support(L, {
    "prereq": [SC(["Put 3 ones and 4 tenths counters on a place value chart.", "Make each counter 1,000 times bigger: 3 thousands and 4 hundreds."],
                  ["Draw the chart. Draw arrows: each digit moves 3 places left.", "Read 3,400."], "“× 1,000: every digit is worth 1,000 times more.”", [PV("3.4")]),
               SC(["Put 2,500 on a place value chart with counters.", "Make each counter 100 times smaller: 2 thousands become 2 tens, 5 hundreds become 5 ones."],
                  ["Draw arrows: each digit moves 2 places right.", "Read 25."], "“÷ 100: every digit is worth 100 times less.”", [PV("2500")]),
               SC(["Hold a meter stick, a centimeter cube and point to 1 mm on a ruler.", "Line them up: the meter is longest."], ["Draw 1 m as a long bar with 100 small cm parts."],
                  "“1 m is 100 cm. 1 cm is 10 mm.”", [{"k": "ruler", "unit": "cm", "length": 30, "mm": True}])],
    "ido": [_cv("km", "m", 1000, [(4, "4,000")], "km-m"),
            SC(["Put 3 bags of 200 g (or 3 × 200 g of cubes) on a scale: 600 g.", "Compare with a 1 kg bag: 600 g is 6 tenths of 1 kg."],
               ["Bar: 3 parts of 200 g = 600 g.", "Bar of 1 kg split into 10 parts of 100 g: 600 g fills 6 parts = 0.6 kg."], "“1,000 g make 1 kg. 600 g is 6 tenths of a kilogram.”",
               [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 200, "total": "?", "unit": "g"}, {"k": "scale", "mode": "dial", "value": 600, "max": 1000, "step": 100}])],
    "wedo": [_cv("kg", "g", 1000, [(1, "1,000")], "kg-g"), _cv("km", "m", 1000, [(3.4, "3,400")], "km-m"),
             SC(["Lay 15 cm on a meter stick. Then 1.5 m (the stick and half again).", "Both in cm: 15 cm and 150 cm."], ["Draw two bars to scale: 15 cm is tiny next to 150 cm."],
                "“Same unit first, then compare the numbers.”", [CV("m-cm", [1, 1.5])]),
             _cv("km", "m", 1000, [(3, "3,000")], "km-m")],
    "youdo": [_cv("km", "m", 1000, [(2, "2,000")], "km-m"), _cv("kg", "g", 1000, [(5, "5,000")], "kg-g"), _cv("cm", "mm", 10, [(8, 80)], "cm-mm"),
              _cv("kg", "g", 1000, [(2.5, "2,500")], "kg-g"), _cv("km", "m", 1000, [(1, "1,000")], "km-m"), _cv("m", "cm", 100, [(1.5, 150)], "m-cm"),
              SC(["1 t is 1,000 kg: think of 1,000 bags of 1 kg rice.", "1.3 t = 1,300 bags of 1 kg. Each bag is 1,000 g."], ["Ladder: t → kg × 1,000 → g × 1,000.", "Place value chart: 1.3 → 1,300 → 1,300,000."],
                 "“Two steps down the ladder: multiply twice.”", [PV("1300", ("M", "HTh", "TTh", "Th", "H", "T", "O")), {"k": "convert", "from": "t", "to": "kg", "factor": 1000, "rows": [1, 1.3]}]),
              _cv("m", "mm", 1000, [(1.05, "1,050")], {"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 1.05]})],
    "exit": [_cv("km", "m", 1000, [(4, "4,000")], "km-m"), _cv("m", "cm", 100, [(1.5, 150)], "m-cm")],
}, [
    dict(intro="In this box we multiply 7 by 12.", point="7 × 12 is 7 tens and 7 twos: 70 + 14 = 84.", steps=["7 × 10 = 70.", "7 × 2 = 14.", "70 + 14 = 84."],
         ell="Frame: “7 times 12 is ___.”", tier2="Multiplication chart: the 12 column.", watch="Writing 74 or 82. Response: “7 tens and 7 twos.”",
         tools=[{"k": "array", "rows": 7, "cols": 12, "split": 10, "showTotal": True}],
         support=SC(["Make 7 rows of 12 cubes.", "Split each row into 10 and 2: 70 and 14."], ["Area model: 7 by 10 and 7 by 2.", "70 + 14 = 84."],
                    "“12 is 10 and 2, so 7 twelves is 7 tens and 7 twos.”", [{"k": "array", "rows": 7, "cols": 12, "split": 10, "showTotal": True}])),
    dict(intro="In this box we choose a unit of mass.", point="A bag of rice is a few kilograms: grams are too small, tons are too big.", steps=["Think: is it light like a paper clip?", "Heavy like a car?", "In between: kg."],
         ell="Frame: “A bag of rice is measured in ___.”", tier2="Hold a 1 kg bag.", watch="Choosing g. Response: “1 g is a paper clip.”", tools=[{"k": "scale", "mode": "dial", "value": 2, "max": 5, "step": 1}],
         support=SC(["Hold a paper clip (1 g) and a 1 kg bag.", "A bag of rice feels like the kg bag."], ["Draw a line: paper clip (g), rice bag (kg), car (t)."], "“Pick the unit that gives a sensible number.”",
                    [{"k": "scale", "mode": "dial", "value": 2, "max": 5, "step": 1}])),
    dict(intro="In this box we add eighths.", point="Same size parts: 3 eighths and 4 eighths make 7 eighths.", steps=["Both are eighths.", "3 + 4 = 7: 7 eighths."],
         ell="Frame: “3 eighths and 4 eighths is ___ eighths.”", tier2="Fraction strips in eighths.", watch="Writing 7/16. Response: “The parts stay eighths.”",
         tools=[{"k": "fractionbar", "den": 8, "shaded": 7}],
         support=SC(["Take 3 eighth strips and 4 eighth strips.", "Put them together: 7 eighths."], ["Draw a bar in 8 parts. Shade 3 red, 4 blue."], "“We count parts. The parts stay eighths.”",
                    [{"k": "fractionbar", "den": 8, "shaded": 7}])),
    dict(intro="In this box we add two 4-digit numbers.", point="Ones 6 + 9 = 15: regroup 1 ten. Tens 4 + 7 + 1 = 12: regroup 1 hundred. Hundreds 3 + 8 + 1 = 12: regroup 1 thousand. 8,225.",
         steps=["Ones: 15. Write 5, regroup 1.", "Tens: 12. Write 2, regroup 1.", "Hundreds: 12. Write 2, regroup 1.", "Thousands: 2 + 5 + 1 = 8."],
         ell="Frame: “The total is ___.”", tier2="Place value counters.", watch="Not regrouping. Response: “15 ones: more than 9?”",
         tools=[{"k": "column", "op": "+", "a": "2,346", "b": "5,879"}],
         support=SC(["Show both numbers with counters on a place value chart.", "Join each column. 10 of a place become 1 of the next place."], ["Column method with each regrouped 1 written above."],
                    "“10 ones make 1 ten, 10 tens make 1 hundred.”", [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "2,346"}, {"k": "column", "op": "+", "a": "2,346", "b": "5,879"}])),
])

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# doublenumberline convert pvchart ruler scale (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "array", "rows": 7, "cols": 12, "split": 10, "showTotal": True}, {"k": "multchart", "col": 12, "hit": [7, 12]}, {"k": "areamodel", "a": 7, "b": 12, "split": "place"}],
        [{"k": "scale", "mode": "dial", "value": 2, "max": 5, "step": 1}, {"k": "convert", "pair": "kg-g", "rows": [1, 2, 3, 4]}],
        [{"k": "fractionbar", "den": 8, "shaded": 7}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 7}}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "7/8", "show": "?", "answer": "7/8"}]}],
        [{"k": "column", "op": "+", "a": "2,346", "b": "5,879"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "2,346"}, {"k": "base10", "a": 2346, "b": 5879, "op": "+"}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O", "t", "h"], "digits": "3.4"}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [3.4]}, {"k": "base10", "a": "3.4", "op": "show", "whole": "flat"}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O", "t", "h"], "digits": "2500"}, {"k": "arrowcards", "n": "2500"}, {"k": "numberline", "from": 2000, "to": 3000, "step": 100, "labels": "ends", "marks": [2500]}],
        [{"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3, 4]}, {"k": "ruler", "unit": "cm", "mm": True}],
    ],
    "ido": [
        [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "m"}, "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}, {"k": "convert", "pair": "km-m", "rows": [1, 2, 3, 4]}, {"k": "ratiotable", "rows": ["km", "m"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]], "moves": True}],
        [{"k": "barbuilder", "story": "A bag of flour has a mass of 200 g. Ali buys 3 bags. Find the mass in kg.", "target": {"mode": "equal", "groups": 3, "each": 200, "total": "?", "unit": "g", "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 200, "total": "?", "unit": "g"}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 1000, "step": 1000, "label": "g"}, "pairs": [[0.2, 200], [0.6, 600], [1, 1000]]}],
    ],
    "wedo": [
        [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "g"}, "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}, {"k": "convert", "pair": "kg-g"}, {"k": "ratiotable", "rows": ["kg", "g"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200], [2.5, 250], [3, 300]]}, {"k": "convert", "pair": "m-cm", "rows": [1, 2, 2.5, 3]}, {"k": "ratiotable", "rows": ["m", "cm"], "pairs": [[1, 100], [2, 200], [2.5, 250], [3, 300]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [1.5, 150]]}, {"k": "convert", "pair": "m-cm", "rows": [1, 1.5]}, {"k": "ratiotable", "rows": ["m", "cm"], "pairs": [[1, 100], [1.5, 150]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "m"}, "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}, {"k": "convert", "pair": "km-m"}, {"k": "ratiotable", "rows": ["km", "m"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]], "moves": True}],
    ],
    "youdo": [
        [{"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "m"}, "pairs": [[1, 1000], [2, 2000], [3, 3000]]}, {"k": "convert", "pair": "km-m", "rows": [1, 2, 3]}, {"k": "ratiotable", "rows": ["km", "m"], "pairs": [[1, 1000], [2, 2000], [3, 3000]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 5000, "step": 1000, "label": "g"}, "pairs": [[1, 1000], [5, 5000]]}, {"k": "convert", "pair": "kg-g", "rows": [1, 5]}, {"k": "ratiotable", "rows": ["kg", "g"], "pairs": [[1, 1000], [5, 5000]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 8, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 80, "step": 10, "label": "mm"}, "pairs": [[8, 80]]}, {"k": "convert", "pair": "cm-mm", "rows": [8]}, {"k": "ratiotable", "rows": ["cm", "mm"], "pairs": [[8, 80]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "g"}, "pairs": [[1, 1000], [2.5, 2500]]}, {"k": "convert", "pair": "kg-g", "rows": [1, 2.5]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O", "t", "h"], "digits": "2.5"}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "m"}, "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}, {"k": "convert", "pair": "km-m"}, {"k": "ratiotable", "rows": ["km", "m"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1.5, 150]]}, {"k": "convert", "pair": "m-cm", "rows": [1.5]}, {"k": "ratiotable", "rows": ["m", "cm"], "pairs": [[1.5, 150]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "t"}, "bottom": {"from": 0, "to": 2000, "step": 1000, "label": "kg"}, "pairs": [[1, 1000], [1.3, 1300]]}, {"k": "convert", "from": "t", "to": "kg", "factor": 1000, "rows": [1, 1.3]}, {"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "1300"}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1.05, 105]]}, {"k": "convert", "pair": "m-cm", "rows": [1.05]}, {"k": "ratiotable", "rows": ["m", "cm"], "pairs": [[1.05, 105]], "moves": True}],
    ],
    "exit": [
        [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "m"}, "pairs": [[1, 1000], [4, 4000]]}, {"k": "convert", "pair": "km-m", "rows": [1, 4]}, {"k": "ratiotable", "rows": ["km", "m"], "pairs": [[1, 1000], [4, 4000]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [1.5, 150]]}, {"k": "convert", "pair": "m-cm", "rows": [1, 1.5]}, {"k": "ratiotable", "rows": ["m", "cm"], "pairs": [[1, 100], [1.5, 150]], "moves": True}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 84, "rows": 12}, {"k": "areamodel", "a": 7, "b": 12, "split": "place"}),
        ({"k": "scale", "mode": "dial", "value": 2, "max": 5, "step": 1}, {"k": "convert", "pair": "kg-g", "rows": [1, 2, 3, 4]}),
        ({"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 7}}, {"k": "fractionbar", "den": 8, "shaded": 7}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "2,346"}, {"k": "column", "op": "+", "a": "2,346", "b": "5,879"}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O", "t", "h"], "digits": "3.4"}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [3.4]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O", "t", "h"], "digits": "2500"}, {"k": "numberline", "from": 2000, "to": 3000, "step": 100, "labels": "ends", "marks": [2500]}),
        ({"k": "ruler", "unit": "cm", "length": 30, "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3, 4]}),
    ],
    "ido": [
        ({"k": "convert", "pair": "km-m", "rows": [1, 4]}, {"k": "convert", "pair": "km-m", "rows": [1, 2, 3, 4]}),
        ({"k": "scale", "mode": "dial", "value": 600, "max": 1000, "step": 100}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 200, "total": "?", "unit": "g"}),
    ],
    "wedo": [
        ({"k": "convert", "pair": "kg-g", "rows": [1]}, {"k": "convert", "pair": "kg-g"}),
        ({"k": "convert", "pair": "km-m", "rows": [1, 3.4]}, {"k": "convert", "pair": "m-cm", "rows": [1, 2, 2.5, 3]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 1.5]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [1.5, 150]]}),
        ({"k": "convert", "pair": "km-m", "rows": [1, 3]}, {"k": "convert", "pair": "km-m"}),
    ],
    "youdo": [
        ({"k": "convert", "pair": "km-m", "rows": [1, 2]}, {"k": "convert", "pair": "km-m", "rows": [1, 2, 3]}),
        ({"k": "convert", "pair": "kg-g", "rows": [1, 5]}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 5000, "step": 1000, "label": "g"}, "pairs": [[1, 1000], [5, 5000]]}),
        ({"k": "convert", "pair": "cm-mm", "rows": [1, 8]}, {"k": "convert", "pair": "cm-mm", "rows": [8]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O", "t", "h"], "digits": "2.5"}, {"k": "convert", "pair": "kg-g", "rows": [1, 2.5]}),
        ({"k": "convert", "pair": "km-m", "rows": [1]}, {"k": "convert", "pair": "km-m"}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 1.5]}, {"k": "convert", "pair": "m-cm", "rows": [1.5]}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "1300"}, {"k": "convert", "from": "t", "to": "kg", "factor": 1000, "rows": [1, 1.3]}),
        ({"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 1.05]}, {"k": "convert", "pair": "m-cm", "rows": [1.05]}),
    ],
    "exit": [
        ({"k": "convert", "pair": "km-m", "rows": [1, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "m"}, "pairs": [[1, 1000], [4, 4000]]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 1.5]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [1.5, 150]]}),
    ],
})
