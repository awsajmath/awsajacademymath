"""Grade 5 · Circles (G5 W37).
Sources: WRM Year 6 Summer Block 1 (Shape) Step 9 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Name the parts of a circle: center, radius (center to the edge), diameter
(edge to edge through the center), circumference (the distance around the edge). The diameter is 2 radii, so
diameter = 2 × radius and radius = diameter ÷ 2. No π and no circumference calculations (not taught in this step).
Pictures are our own: big circles with a red radius and a green diameter, lettered parts, example and non-example
lines, two circles with the same center. Simplified for Grade 5
(SPED / ELL). Test formats practised: 4-option multiple choice, circle all that apply, True / False rows,
"Explain why", multi-step problems with their own working grid. Year build yb70."""
from lessons import lines
from defs._yb70 import raw_row, N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, tf_rows
from defs._yb24 import finish
from defs._yb70_geo import circ, on, radius, diameter, rings2, tab, tabh, pie, fixed, label_parts, RED, GRN, BLU

RUL = lambda: {"k": "ruler", "unit": "cm", "length": 15, "mm": True}
SH = {"k": "shapes2d", "shape": "circle"}
GRID_T = {"k": "grid", "cols": 12, "rows": 8}
TAB_T = lambda rows, data: {"k": "datatable", "cols": ["Radius", "Diameter"], "rows": rows, "data": data}


def cr(lns=(), labs=(), r=120, **k):
    """a circle with the given lines (each a (lines, labels) pair from radius() / diameter())."""
    L_, B_ = [], list(labs)
    for ln, lb in lns:
        L_ += ln
        B_ += lb
    return circ(r=r, lines=L_, labels=B_, **k)


LEARN = cr([radius(100, RED, "radius"), diameter(30, GRN)], labs=[(-0.72, -0.98, "circumference", BLU), (0.2, -0.13, "center"), (-0.62, 0.25, "diameter", GRN)],
           r=150, fs=30, edge=BLU)
R5 = cr([radius(90, RED, "5 cm")], r=130, fs=40)
D8 = cr([diameter(90, GRN, "8 cm", off=-0.3)], r=130, fs=40)
R4 = cr([radius(60, RED, "4 cm")], r=120, fs=40)
D12 = cr([diameter(120, GRN, "12 m", off=0.3)], r=120, fs=40)
R9 = cr([radius(45, RED, "9 cm")], r=110, fs=40)
D7 = cr([diameter(90, GRN, "7 m", off=-0.3)], r=110, fs=40)
# is it a radius? A yes, B starts at the edge (no), C yes
ISR = raw_row([circ(r=80, lines=[dict(p1=(0, 0), p2=on(50), col=RED)], fs=30, pad=30),
               circ(r=80, lines=[dict(p1=on(220, 0.5), p2=on(150), col=RED)], fs=30, pad=30),
               circ(r=80, lines=[dict(p1=(0, 0), p2=on(300), col=RED)], fs=30, pad=30)])
# which shows a diameter? A no (chord), B yes, C no (chord)
ISD = raw_row([circ(r=80, lines=[dict(p1=on(230), p2=on(20), col=GRN)], fs=30, pad=30),
               circ(r=80, lines=[dict(p1=on(315), p2=on(135), col=GRN)], fs=30, pad=30),
               circ(r=80, lines=[dict(p1=on(170), p2=on(30), col=GRN)], fs=30, pad=30)])
TAB1 = fixed(tab(["Radius", "Diameter"], [["8 cm", None], [None, "8.4 m"], ["16 km", None], [None, "14 mm"]], rh=62, fs=32), 72)
TAB2 = fixed(tab(["Radius", "Diameter"], [["3.5 km", None], [None, "9 mm"], [None, "12.6 cm"], ["4 cm", None]], rh=62, fs=32), 72)

WARM4 = [
    calc("8 × 12 =", "96", "Multiplication", "fluency"),
    Wm(wq("40 children. Half chose red. How many chose red?", pie([1, 1], None, r=70, shade=["#ef7f6c", "white"]), "{B}"), "20",
       "Half of 40 children chose red. How many?", "Pie charts", "last week"),
    Wm(wq("Find 1/5 of 40.", None, "{B}"), "8", "1/5 of 40 = ___", "Fractions", "last month"),
    Wm(wq("Round 3.47 to 1 decimal place.", None, "{B}"), "3.5", "Round 3.47 to 1 decimal place.", "Decimals", "last term"),
]

L = dict(
    id="G5_Circles", warm_h=30, check_h=46,
    tools=["shapes2d", "ruler", "datatable", "grid"],
    grade="Grade 5",
    title="Circles",
    ican="I can name the parts of a circle. The diameter is 2 times the radius.",
    ccss="",
    wrm="WRM Year 6 · Summer Block 1 · Step 9",
    prereq=[
        calc("154 × 2 =", "308", "Double", "check"),
        calc("74 ÷ 2 =", "37", "Halve", "check"),
        dict(q=wq("Eva ran 2 times as far as Ali. Ali ran 5 km. How far did Eva run?", None, "{B} km"), a="10",
             slide="Eva ran 2 times as far as Ali. Ali ran 5 km. How far did Eva run?"),
    ],
    intro=dict(
        vocab=[("radius", "a line from the center to the edge of a circle"), ("diameter", "a line from edge to edge through the center"),
               ("circumference", "the distance all the way around the edge")],
        svg=LEARN,
        rule="The center is the middle point. The diameter is 2 radii: diameter = 2 × radius. radius = diameter ÷ 2.",
        stem="The radius is ___. The diameter is 2 × ___ = ___.",
    ),
    ido=[
        dict(wide=True, prompt="Label the circle. Use the words: center, radius, diameter, circumference.", work=fixed(label_parts(), 150),
             a="top left: circumference; bottom left: diameter; top right: center; bottom right: radius",
             notes="Touch the dot: center. The red line from the center to the edge: radius. The green line through the center: diameter. The edge: circumference."),
        dict(prompt="The radius is 5 cm. Find the diameter.", svg=R5, work=fr("2 × 5 cm = {B} cm"), a="10",
             notes="The diameter is 2 radii, end to end through the center: 5 + 5 = 10 cm."),
        dict(prompt="The diameter is 8 cm. Find the radius.", svg=D8, work=fr("8 cm ÷ 2 = {B} cm"), a="4",
             notes="The radius is half the diameter: 8 ÷ 2 = 4 cm."),
    ],
    wedo=[
        dict(wide=True, prompt="The red line must go from the center to the edge. Circle ALL the circles that show a radius.", svg=ISR,
             work=fr(pick("A", "B", "C")), a="A and C", notes="A and C start at the center and stop at the edge. B does not start at the center."),
        dict(prompt="Complete the table.", work=TAB1, a="16 cm; 4.2 m; 32 km; 7 mm",
             notes="Radius to diameter: × 2. Diameter to radius: ÷ 2."),
        dict(prompt="Max says: “The radius is 12 cm, so the diameter is 6 cm.” Circle True or False. Find the diameter.",
             work=TF + fr("diameter = {B} cm"), a="False. 2 × 12 = 24 cm.", notes="Max halved. The diameter is 2 radii, so it is bigger: 24 cm."),
    ],
    youdo=[
        dict(stars=1, prompt="The radius is 4 cm. Find the diameter.", svg=R4, work=fr("diameter = {B} cm"), a="8"),
        dict(stars=1, prompt="The diameter is 12 m. Find the radius.", svg=D12, work=fr("radius = {B} m"), a="6"),
        dict(stars=1, wide=True, prompt="The green line must go through the center. Which circle shows a diameter? Circle.", svg=ISD,
             work=fr(pick("A", "B", "C")), a="B"),
        dict(stars=2, prompt="Complete the table.", work=TAB2, a="7 km; 4.5 mm; 6.3 cm; 8 cm"),
        dict(stars=2, prompt="A circle has a radius of 15 cm. What is the diameter? Circle.", work=mc(["7.5 cm", "15 cm", "30 cm", "45 cm"]), a="c) 30 cm"),
        dict(stars=2, wide=True, prompt="Circle True or False.",
             work=tf_rows("The diameter is 2 times the radius.", "Every line across a circle is a diameter.", "The radius goes from the center to the edge."),
             a="True; False; True"),
        dict(stars=3, wide=True, prompt="Dana says: “The diameter of a circle is always longer than the radius.” Is Dana right? Explain why.",
             work=fr(pick("Yes", "No") + ", because") + lines(1), a="Yes. The diameter is 2 radii, so it is 2 times as long as the radius."),
        dict(stars=3, wide=True, prompt="The 2 circles have the same center. Find the radius and the diameter of the big circle.",
             svg=rings2(5, 2, scale=22, fs=30), work=frs("Big circle radius: {B} cm", "Big circle diameter: {B} cm"), a="7 cm; 14 cm", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="The radius is 9 cm. Find the diameter.", svg=R9, work=fr("diameter = {B} cm"), a="18"),
        dict(wide=True, prompt="The diameter is 7 m. Find the radius.", svg=D7, work=fr("radius = {B} m"), a="3.5"),
    ],
)
FIXW = {"ido": [None, 40, 40], "wedo": [100, None, None], "youdo": [44, 44, 120, None, None, None, None, 56], "exit": [44, 44]}
for _sec, _ws in FIXW.items():
    for _p, _w in zip(L[_sec], _ws):
        if _w and _p.get("svg"):
            _p["work"] = fixed(_p.pop("svg"), _w) + _p.get("work", "")
L["student_intro"] = "In this lesson we will name the parts of a circle. The diameter is 2 times the radius."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a paper circle folded in half for box 2, a fraction bar for box 3 and a number line for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Summer · Block 1 · Step 9 · Circles"
L["guide_url"] = "https://drive.google.com/file/d/10Zz12e7nsGzwmvuzGMaz1Xonin_AcW69/view"
L["guide"] = guide(
    one="A circle's radius goes from the center to the edge and the diameter goes edge to edge through the center, so “the diameter is 2 times the radius: d = 2 × r, r = d ÷ 2.”",
    dnm="a diameter must go THROUGH the center; a radius must START at the center. Not every line across a circle is a diameter.",
    model="One big circle: center dot, a red radius and a green diameter meeting at the center, circumference traced in blue.",
    avoid="π and working out the circumference (later); swapping the words radius and diameter.",
    strands=["multiplication (fluency)", "pie charts (last week)", "fractions of amounts (last month)", "decimals (last term)"],
    checks=["Double 154 = 308.", "74 ÷ 2 = 37.", "2 times 5 km = 10 km."],
    gate="if double and half are not secure, practice them first (d = 2 × r rests on doubling).",
    vocab=[("radius", "center to the edge"), ("diameter", "edge to edge through the center"), ("circumference", "the distance around the edge")],
    words=["“Where is the center? Is it the same distance to every point on the edge?”", "“Does this line go through the center? Then it is a diameter.”",
           "“The diameter is 2 radii. So radius = diameter ÷ 2.”", "“Is this a radius or a diameter? How do you know?”"],
    routine="Touch the center, trace the edge, run a finger along each line and name it; then double or halve.",
    route=["Mark the center of a circle.", "Trace the edge: circumference.", "Center to edge: radius; measure 5 cm.",
           "Edge to edge through the center: diameter; measure 10 cm.", "d = 2 × r and r = d ÷ 2.", "Examples and non-examples; the table."],
    ido_watch=["<b>Swaps radius and diameter:</b> “Does it go all the way across? Then it is the diameter.”", "<b>Halves to find the diameter:</b> “The diameter is bigger: 2 radii.”"],
    talk="Partner A points to a line on a paper circle. Partner B names it and says why: “It goes through the center.”",
    wedo_watch=["<b>Circles B as a radius:</b> “Where does it start? A radius starts at the center.”", "<b>Agrees with Max:</b> “Is the diameter bigger or smaller than the radius?”"],
    stuck="Fold a paper circle in half: the fold is a diameter. Fold again: the 2 folds cross at the center. Each half of a fold is a radius.",
    indep="Check every student's first ★ problem within 2 minutes. Paper circles, rulers and the 2D shapes tool on the tables.",
    skip="Protect: name the parts and double or halve (★, ★★ table). Leave Dana and the 2 circles (★★★) until d = 2 × r is secure.",
    exits=["18 cm. Shows: diameter = 2 × radius.", "3.5 m. Shows: radius = diameter ÷ 2 with a decimal."],
    show="Show a line across a circle that misses the center. “Is this a diameter? How do you know?” (No: it does not go through the center.)",
    stems="“The radius goes from the center to the edge.” “The diameter goes through the center.” “The diameter is 2 × ___ = ___.” “The radius is ___ ÷ 2 = ___.”",
    support="Paper circles to fold, a ruler, string for the circumference, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: radius, diameter, circumference.",
                      point="The center is the same distance from every point on the edge. A diameter is 2 radii end to end through the center, so it is 2 times as long.",
                      ell="Touch the center: “center”. Trace the red line: “radius”. Trace the green line: “diameter”. Trace the edge: “circumference”. Students echo.",
                      student="“The radius goes from the center to the edge. The diameter goes through the center. The diameter is 2 times the radius.” Choral, partner, alone.",
                      tier2="Fold a paper circle in half and open it: the fold is a diameter. Point to each half of the fold: 2 radii.",
                      watch="Students who call any line across a diameter. Response: “Does it go through the center?”")

attach(L, {
    "prereq": [
        N("In this problem we double.", "Double means 2 times: 154 + 154 = 308.", ["Double 150 = 300.", "Double 4 = 8.", "300 + 8 = 308."],
          "Frame: “Double 154 is ___.”", "Place value counters.", "Writing 208. Response: “Double the hundreds too.”", tools=[GRID_T]),
        N("In this problem we halve.", "Half of 74: half of 70 = 35, half of 4 = 2, so 37.", ["Half of 70 = 35.", "Half of 4 = 2.", "35 + 2 = 37."],
          "Frame: “Half of 74 is ___.”", "Share 74 counters into 2 groups.", "Writing 32. Response: “Half of 70 is 35.”",
          stuck="Gate: if double and half are not secure, practice them before d = 2 × r.", tools=[GRID_T]),
        N("In this problem we find 2 times as far.", "2 times as far as 5 km is 2 × 5 = 10 km.", ["Ali: 5 km.", "Eva: 2 × 5 = 10 km."],
          "Pre-teach “2 times as far”. Frame: “Eva ran ___ km.”", "Draw 2 bars of 5.", "Writing 7 (5 + 2). Response: “2 times, not 2 more.”", tools=[GRID_T]),
    ],
    "ido": [
        N("In this problem we name the parts.", "Each part has its own job: the center is the middle, a radius starts at the center, a diameter crosses through it, the circumference goes around.",
          ["Touch the dot: center.", "Trace the red line: center to edge, radius.", "Trace the green line: through the center, diameter.", "Trace the edge: circumference."],
          "Point and say each word. Students echo. Frame: “___ is the ___.”", "A paper circle with the same lines; word cards to place on it.",
          "Calling the red line the diameter. Response: “Does it go all the way across?”", say="“Does it go through the center?”", tools=[SH]),
        N("In this problem we find the diameter.", "The diameter is 2 radii end to end through the center: 5 + 5 = 10 cm.", ["Radius: 5 cm.", "2 × 5 = 10 cm."],
          "Frame: “The diameter is 2 × 5 = 10 cm.”", "Draw a second radius to make the diameter.", "Writing 2.5 cm. Response: “The diameter is bigger.”",
          tools=[RUL(), SH]),
        N("In this problem we find the radius.", "The diameter is 2 radii, so 1 radius is half: 8 ÷ 2 = 4 cm.", ["Diameter: 8 cm.", "8 ÷ 2 = 4 cm."],
          "Frame: “The radius is 8 ÷ 2 = 4 cm.”", "Fold the diameter in half at the center.", "Writing 16 cm. Response: “The radius is smaller.”",
          tools=[RUL(), SH]),
    ],
    "wedo": [
        N("In this problem we check each line.", "A radius starts at the center and ends at the edge. A and C do; B starts away from the center.",
          ["Find the center dot.", "Does the line start there?", "Does it stop at the edge?", "Circle A and C."], "Frame: “It is a radius because it starts at the center.”",
          "Put a finger on the center, then slide along the line.", "Circling B. Response: “Where does B start?”", tools=[SH]),
        N("In this problem we complete a table.", "Radius to diameter is × 2, diameter to radius is ÷ 2, because 1 diameter = 2 radii.",
          ["8 × 2 = 16 cm.", "8.4 ÷ 2 = 4.2 m.", "16 × 2 = 32 km.", "14 ÷ 2 = 7 mm."], "Frame: “The diameter is 2 times the radius.”",
          "Write × 2 and ÷ 2 arrows beside the table.", "Doubling 8.4. Response: “We know the diameter. Find the smaller one: ÷ 2.”",
          tools=[TAB_T(["1", "2", "3", "4"], [["8 cm", "16 cm"], ["4.2 m", "8.4 m"], ["16 km", "32 km"], ["7 mm", "14 mm"]])]),
        N("In this problem we check Max.", "The diameter is 2 radii, so it must be bigger than 12 cm: 2 × 12 = 24 cm. Max halved.",
          ["Radius: 12 cm.", "Diameter: 2 × 12 = 24 cm.", "Circle False."], "Frame: “Max is wrong because the diameter is 2 times the radius.”",
          "Draw 2 radii of 12 end to end.", "Circling True. Response: “Is the diameter bigger or smaller?”", tools=[SH]),
    ],
    "youdo": [
        N("In this problem we find the diameter.", "2 radii make a diameter: 2 × 4 = 8 cm.", ["Radius 4 cm.", "2 × 4 = 8 cm."],
          "Frame: “The diameter is 2 × 4 = ___ cm.”", "Draw the second radius.", "Writing 2. Response: “The diameter is bigger.”", tell="“Diameter: 2 times the radius.”",
          tools=[SH]),
        N("In this problem we find the radius.", "The radius is half the diameter: 12 ÷ 2 = 6 m.", ["Diameter 12 m.", "12 ÷ 2 = 6 m."],
          "Frame: “The radius is 12 ÷ 2 = ___ m.”", "Fold a paper circle in half.", "Writing 24. Response: “The radius is smaller.”", tell="“Radius: half the diameter.”",
          tools=[SH]),
        N("In this problem we find the diameter.", "A diameter goes edge to edge THROUGH the center: only B.", ["Find the center dot.", "Does the line go through it?", "Circle B."],
          "Frame: “B is a diameter because it goes through the center.”", "Lay a ruler on each line: does it cover the dot?", "Circling A. Response: “Does it go through the center?”",
          tell="“Look for the line that crosses the center dot.”", tools=[SH]),
        N("In this problem we complete a table.", "× 2 for the diameter, ÷ 2 for the radius.", ["3.5 × 2 = 7 km.", "9 ÷ 2 = 4.5 mm.", "12.6 ÷ 2 = 6.3 cm.", "4 × 2 = 8 cm."],
          "Frame: “The radius is ___ ÷ 2 = ___.”", "Write × 2 and ÷ 2 arrows beside the table.", "Writing 4 r 1 for 9 ÷ 2. Response: “Half of 9 is 4.5.”",
          tell="“Which column is empty? Bigger: × 2. Smaller: ÷ 2.”",
          tools=[TAB_T(["1", "2", "3", "4"], [["3.5 km", "7 km"], ["4.5 mm", "9 mm"], ["6.3 cm", "12.6 cm"], ["4 cm", "8 cm"]])]),
        N("In this problem we choose the diameter.", "Diameter = 2 × radius = 2 × 15 = 30 cm.", ["2 × 15 = 30.", "Circle c)."], "Frame: “2 × 15 = ___.”",
          "Multiplication chart.", "Circling 7.5 cm. Response: “That is half. The diameter is bigger.”", tell="“Diameter: 2 times.”", tools=[SH]),
        N("In this problem we check 3 sentences.", "A diameter needs the center; a line across that misses the center is not a diameter.",
          ["Sentence 1: True.", "Sentence 2: False (it must go through the center).", "Sentence 3: True."], "Frame: “It is false because ___.”",
          "Draw a line across a circle that misses the center.", "Circling True for sentence 2. Response: “Does every line go through the center?”",
          tell="“Read each sentence. Draw it if you are not sure.”", tools=[SH]),
        N("In this problem we explain.", "A diameter is made of 2 radii end to end, so it is always 2 times as long as the radius.",
          ["Draw a circle with a radius.", "Draw the diameter: 2 radii.", "Circle Yes. Explain."], "Frame: “Yes, because the diameter is 2 radii.”",
          "Fold a paper circle: compare the fold (diameter) with half of it (radius).", "Saying “No, they can be the same.” Response: “How many radii make a diameter?”",
          tell="“Use the words radius, diameter and 2 times.”", reveals="Explains d = 2 × r. Skip if overloaded.", tools=[SH]),
        N("In this problem we use 2 circles.", "The big radius is the small radius plus the gap: 5 + 2 = 7 cm. Diameter 2 × 7 = 14 cm.",
          ["Big radius: 5 + 2 = 7 cm.", "Big diameter: 2 × 7 = 14 cm."], "Frame: “The big radius is ___ + ___ = ___ cm.”",
          "Trace the red line and the blue line together.", "Answering 10 cm. Response: “That is the small diameter.”", tell="“2 steps: radius first, then diameter.”",
          reveals="Builds a radius from 2 parts. Skip if overloaded.", tools=[GRID_T]),
    ],
    "exit": [
        N("In this problem we find the diameter.", "2 × 9 = 18 cm.", ["2 × the radius."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 4.5. Note it.", reveals="Diameter = 2 × radius."),
        N("In this problem we find the radius.", "7 ÷ 2 = 3.5 m.", ["Half the diameter."], "Read the question aloud.", "Read aloud.", "Writing 14 or 3 r 1. Note it.",
          reveals="Radius = diameter ÷ 2 with a decimal."),
    ],
})
finish(L)
