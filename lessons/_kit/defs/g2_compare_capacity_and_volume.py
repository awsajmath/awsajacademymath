"""Grade 2 · Compare capacity and volume.
Sources: WRM Y3 Spring Block 4 (Mass and capacity) Step 10 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Capacity is how much a container can hold; volume is how much liquid is in it.
Read each jug scale, make the units the same (1 liter = 1,000 mL), then compare the numbers with <, > or = and order.
Simplified for Grade 2 (SPED / ELL): same-unit comparisons first, liters against milliliters at ★★ and ★★★ only.
CCSS: K.MD.A.2 (compare two objects by a measurable attribute) as listed on the site, plus 2.NBT.A.4 (compare
3-digit numbers). Test formats practised: multiple choice, true / false statements, "Explain why". Pictures are our
own: measuring jugs with scales in mL, glasses and everyday containers. US spelling (liter, milliliter). Year build yb38."""
from defs._yb38 import (N, attach, finish_warm, guide, gd, vis, big, fr, choices, pick, TF, wq, Wm, calc, nc, labeled,
                        mc, tf_rows, jug, glasses, rect_parts, svg)

SYM = lambda a, b: big(f'{a} {{B}} {b}')


def jugs(*specs, gap=30):
    """jugs side by side with letters A, B: specs = (value, maxv, major, minor)."""
    return labeled([jug(v, maxv=m, major=M, minor=n, h=200, w=130) for v, m, M, n in specs], gap=gap)


def rect(w, h, s=26):
    b = (f'<rect x="76" y="34" width="{w*s}" height="{h*s}" fill="#fdf0c8" stroke="#222" stroke-width="3"/>'
         f'<text x="{76+w*s/2}" y="26" font-family="Andika, sans-serif" font-size="26" font-weight="700" text-anchor="middle">{w} cm</text>'
         f'<text x="68" y="{34+h*s/2+9}" font-family="Andika, sans-serif" font-size="26" font-weight="700" text-anchor="end">{h} cm</text>')
    return nc(svg._svg(w * s + 86, h * s + 44, b))


WARM4 = [
    calc("5 × 3 =", "15", "Multiply", "fluency"),
    dict(q='<p class="big">256 + 132</p>', a="388", slide="256 + 132 = ___ (column method)", strand="Add 3-digit numbers", when="last term", calc=True),
    Wm(wq("Find the perimeter.", rect(5, 3), "{B} cm"), "16 cm", "A rectangle 5 cm by 3 cm. Perimeter = ___ cm", "Perimeter", "last month"),
    Wm(wq("Circle. 1 foot is the same as:", None, None) + choices(["10 inches", "12 inches"]), "12 inches",
       "1 foot is the same as 10 inches or 12 inches?", "Length", "last week"),
]

L = dict(
    id="G2_Compare_capacity_and_volume", warm_h=30, check_h=46,
    tools=["jug", "compare", "numberline"],
    grade="Grade 2",
    title="Compare capacity and volume",
    ican="I can read a jug in milliliters. I can compare volumes with <, > and =.",
    ccss="K.MD.A.2, 2.NBT.A.4",
    wrm="WRM Year 3 · Spring Block 4 · Step 10",
    prereq=[
        dict(q=wq("Write &lt;, &gt; or =.", None, "350 {B} 400"), a="<", slide="350 ___ 400"),
        dict(q=wq("Complete.", None, "1 L = {B} mL"), a="1,000", slide="1 liter = ___ milliliters"),
        dict(q=wq("How much water?", jug(300, maxv=500, major=100, minor=50, h=170, w=110), "{B} mL"), a="300 mL", slide="Read the jug. ___ mL"),
    ],
    intro=dict(
        vocab=[("capacity", "the most a container can hold"), ("volume", "how much liquid is in it now"), ("milliliter", "a small unit of liquid volume (mL)")],
        svg=jug(600, maxv=1000, major=200, minor=100, h=200, w=140),
        rule="Read each jug. Make the units the same: 1 L = 1,000 mL. Then compare the numbers.",
        stem="The volume in A is ___ than the volume in B because ___.",
    ),
    ido=[
        dict(prompt="Read the jug.", svg=jug(600, maxv=1000, major=200, minor=100, h=220, w=150),
             work=fr("The capacity is {B} mL.") + fr("The volume is {B} mL."), a="capacity 1,000 mL; volume 600 mL",
             notes="The top mark is the most it can hold: capacity 1,000 mL. The water is at 600 mL: the volume."),
        dict(prompt="Write &lt;, &gt; or =.", svg=jugs((400, 1000, 200, 100), (700, 1000, 200, 100)), work=SYM("400 mL", "700 mL"), a="400 mL < 700 mL",
             notes="Same unit (mL), so compare the numbers: 400 is less than 700."),
        dict(prompt="Write &lt;, &gt; or =.", svg=None, work=fr("3 L = {B} mL") + SYM("3 L", "300 mL"), a="3,000 mL. 3 L > 300 mL",
             notes="Make the units the same: 3 L is 3,000 mL. 3,000 mL is more than 300 mL."),
    ],
    wedo=[
        dict(prompt="Read the jug.", svg=jug(250, maxv=500, major=100, minor=50, h=220, w=150), work=fr("{B} mL"), a="250 mL"),
        dict(prompt="Write &lt;, &gt; or =.", svg=jugs((600, 1000, 200, 100), (400, 500, 100, 50)), work=SYM("A", "B"), a="A > B (600 mL > 400 mL)"),
        dict(prompt="Tiny says: “500 mL is more than 1 L because 500 is more than 1.” Circle True or False.", svg=None,
             work=TF + fr("1 L = {B} mL"), a="False. 1 L = 1,000 mL, so 1 L is more."),
        dict(prompt="Order the volumes. Start with the greatest.", svg=None, work=choices(["300 mL", "1 L", "750 mL"]) + fr("{B} {B} {B}"),
             a="1 L, 750 mL, 300 mL"),
    ],
    youdo=[
        dict(stars=1, prompt="Read the jug.", svg=jug(400, maxv=500, major=100, minor=50, h=220, w=150), work=fr("{B} mL"), a="400 mL"),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", svg=None, work=SYM("200 mL", "500 mL"), a="200 mL < 500 mL"),
        dict(stars=1, prompt="Read the jug.", svg=jug(300, maxv=500, major=100, minor=50, h=220, w=150), work=fr("The capacity is {B} mL."), a="500 mL"),
        dict(stars=2, prompt="Circle the jug with more water.", svg=jugs((700, 1000, 200, 100), (300, 500, 100, 50)), work=choices(["A", "B"]),
             a="A (700 mL > 300 mL)"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", svg=None, work=SYM("1 L", "900 mL"), a="1 L > 900 mL (1,000 mL > 900 mL)"),
        dict(stars=2, prompt="Which is the greatest volume? Circle it.", svg=None, work=mc(["450 mL", "1 L", "800 mL"]), a="b) 1 L"),
        dict(stars=3, prompt="Write &lt;, &gt; or =. Explain why.", svg=None,
             work=SYM("half a liter", "600 mL") + fr("Half a liter is {B} mL."), a="half a liter < 600 mL, because half a liter is 500 mL"),
        dict(stars=3, wide=True, prompt="Circle True or False for each.", svg=None, work=tf_rows("2 L = 2,000 mL", "4 L &lt; 400 mL"),
             a="True. False (4 L = 4,000 mL, so 4 L > 400 mL)."),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", svg=None, work=SYM("5 L", "200 mL"), a="5 L > 200 mL"),
        dict(wide=True, prompt="Which is more: half a liter or 600 mL? Explain why.", svg=None,
             work=choices(["half a liter", "600 mL"]) + fr("Half a liter is {B} mL."), a="600 mL, because half a liter is 500 mL"),
    ],
)
L["student_intro"] = "In this lesson we will read jugs and compare volumes. We make the units the same, then compare."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, grid paper for box 2, a ruler for box 3 and a foot ruler for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 4 · Step 10 · Compare capacity and volume"
L["guide_url"] = "https://drive.google.com/file/d/1G6c7ZZPGZQfuPZUThH7uf57w_PqPLmgs/view"
L["guide"] = guide(
    one="Capacity is how much a container can hold and volume is how much liquid is in it; read each scale, make the units the same, then compare with <, > or =.",
    dnm="compare the numbers, not the height of the jug or the water. 300 mL is NOT more than 3 L: 3 L = 3,000 mL.",
    model="Two jug scales read as number lines: find what each mark is worth, read the water, then compare the mL values.",
    avoid="Comparing liters and milliliters without changing to the same unit; adding volumes (next step).",
    strands=["multiply (fluency)", "add 3-digit numbers (last term)", "perimeter (last month)", "length (last week)"],
    checks=["350 < 400.", "1 L = 1,000 mL.", "Read a jug: 300 mL."],
    gate="if 1 L = 1,000 mL is not secure, stay with same-unit pairs (mL and mL) and label a real 1 L jug.",
    vocab=[("capacity", "the most a container can hold"), ("volume", "how much liquid is in it now"), ("milliliter", "a small unit of liquid volume (mL)")],
    words=["“Are we comparing capacity or volume?”", "“What is each mark worth on this scale?”", "“Are the units the same? What do we do first?”"],
    routine="Read it, mark the level, make the units the same, compare, explain.",
    route=["Capacity or volume?", "Read each scale: what is each mark worth?", "Check the units: same unit, compare the numbers.",
           "Different units: change liters to mL (1 L = 1,000 mL).", "Write <, > or =.", "Order a set and explain with the stem."],
    ido_watch=["<b>Says 300 mL > 3 L:</b> “3 L is 3,000 mL. Now which is more?”", "<b>Says the higher water is more:</b> “Different jugs, different marks: read the number.”"],
    talk="Partner A reads jug A. Partner B reads jug B. Together: “The volume in A is ___ than the volume in B because ___.”",
    wedo_watch=["<b>Agrees with Tiny:</b> “1 L = 1,000 mL. Is 500 more than 1,000?”", "<b>Misreads 250 as 300:</b> “Count the marks: each small mark is 50.”"],
    stuck="Forced choice: “1 L or 600 mL: which is more?” Then “How do you know?”",
    indep="Check every student's first ★ problem within 2 minutes. A 1 L jug and a 500 mL jug with water on the table. Read each question aloud.",
    skip="Protect: read a scale and compare same-unit amounts. Leave half a liter and True or False until same-unit comparing is secure.",
    exits=["5 L > 200 mL: changes 5 L to 5,000 mL.", "600 mL: half a liter is 500 mL."],
    show="Show Tiny: “500 mL is more than 1 L because 500 > 1.” “Do you agree? Why not?”",
    stems="“There are 1,000 mL in 1 L.” “I made the units the same first.” “3 L is 3,000 mL, so 3 L > 300 mL.”",
    support="A 1 liter jug, a 500 mL jug, water, a place value chart, sticky notes for the water line.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: capacity, volume, milliliter.",
                      point="The jug's top mark is its capacity; the water line is the volume. A jug scale is a number line standing up.",
                      ell="Point to the top mark: “capacity”. Point to the water line: “volume”. Students echo and point on their own jug picture.",
                      student="“The capacity is 1,000 mL. The volume is 600 mL.” Rehearse: choral, partner, on your own.",
                      tier2="Lay a number line beside the jug scale; count the marks in 100s.",
                      watch="Students who read the capacity as the volume. Response: “Where is the water?”")

JG = lambda v, m=1000, st=100: {"k": "jug", "value": v, "max": m, "step": st, "unit": "ml"}
CMP = lambda a, b: {"k": "compare", "a": a, "b": b, "towers": False}
attach(L, {
    "prereq": [
        N("In this problem we compare 350 and 400.", "Compare the hundreds first: 3 hundreds is less than 4 hundreds.", ["Look at the hundreds.", "3 < 4.", "Write <."],
          "Frame: “350 is less than 400.”", "Use a number line 300 to 400.", "Writing >. Response: “Compare the hundreds.”", tools=[CMP(350, 400)]),
        N("In this problem we recall liters and milliliters.", "1 liter is 1,000 milliliters.", ["Say “1 liter is 1,000 milliliters.”", "Write 1,000."],
          "Choral: “1 L = 1,000 mL.”", "Show a 1 L jug with its marks.", "Writing 100. Response: “Count the 100s to the top: 10 of them.”", tools=[JG(1000)]),
        N("In this problem we read a jug.", "Each long mark is 100 mL; the water is at 300.", ["Find the water line.", "Read the number.", "Write 300."],
          "Frame: “There are 300 mL.”", "Put a finger on the water line.", "Writing 3. Response: “What does each mark show?”", tools=[JG(300, 500)]),
    ],
    "ido": [
        N("In this problem we find capacity and volume in 1 jug.", "Capacity is the top mark (1,000 mL); volume is the water line (600 mL).",
          ["Find the top mark: 1,000.", "Find the water line: 600.", "Write both."], "Frame: “The capacity is 1,000 mL. The volume is 600 mL.”",
          "Use a real jug with water.", "Writing 600 for capacity. Response: “Is that the most it can hold?”", say="“Are we comparing capacity or volume?”", tools=[JG(600)]),
        N("In this problem the units are the same.", "Both are in mL, so we compare the numbers: 400 < 700.", ["Read A: 400 mL.", "Read B: 700 mL.", "Write <."],
          "Frame: “The volume in A is less than the volume in B.”", "Put sticky notes on the water lines.", "Writing >. Response: “Which number is greater?”", tools=[JG(400), JG(700)]),
        N("In this problem the units are different.", "Change liters to mL first: 3 L is 3,000 mL, so 3 L is more.", ["3 L = 3,000 mL.", "Compare 3,000 and 300.", "Write >."],
          "Frame: “3 L is 3,000 mL, so 3 L > 300 mL.”", "Use a place value chart for 3,000 and 300.", "Writing < (3 is less than 300). Response: “Make the units the same.”",
          student="“I made the units the same first.”", tools=[CMP(3000, 300)]),
    ],
    "wedo": [
        N("In this problem the water is between 2 labels.", "Each small mark is 50 mL; halfway between 200 and 300 is 250.", ["Find 200 and 300.", "The water is halfway.", "Write 250."],
          "Partner says the reading.", "Count the small marks: 200, 250, 300.", "Writing 200 or 300. Response: “What is each small mark worth?”", tools=[JG(250, 500, 50)]),
        N("In this problem the jugs have different scales.", "Read the numbers, not the height: A 600 mL, B 400 mL.", ["Read A: 600.", "Read B: 400.", "Write >."],
          "Frame: “The volume in A is more than the volume in B.”", "Read each jug with a finger.", "Writing < (B looks higher). Response: “Read the number.”", tools=[JG(600), JG(400, 500)]),
        N("In this problem we check Tiny's idea.", "1 L is 1,000 mL, and 1,000 is more than 500.", ["1 L = 1,000 mL.", "Compare 500 and 1,000.", "Circle False."],
          "Frame: “False. 1 L is 1,000 mL.”", "Pour 500 mL into a 1 L jug.", "Circling True. Response: “Are the units the same?”", tools=[CMP(500, 1000)]),
        N("In this problem we order 3 volumes.", "Make all mL: 300, 1,000, 750. Greatest first.", ["1 L = 1,000 mL.", "Order 1,000, 750, 300.", "Write them."],
          "Frame: “1 L is the greatest.”", "Write each in mL on a sticky note.", "Putting 300 mL last as 1 L. Response: “Change 1 L to mL.”",
          tools=[{"k": "numberline", "from": 0, "to": 1000, "step": 250, "marks": [300, 750, 1000]}]),
    ],
    "youdo": [
        N("In this problem we read a jug.", "The water is at 400 mL.", ["Find the water line.", "Write 400."], "Frame: “There are 400 mL.”",
          "Put a finger on the line.", "Writing 500 (the top). Response: “Where is the water?”", tell="“Read the water line, not the top.”", tools=[JG(400, 500)]),
        N("In this problem the units are the same.", "200 < 500.", ["Same unit.", "Compare: 200 < 500.", "Write <."], "Frame: “200 mL is less than 500 mL.”",
          "Use a number line.", "Writing >. Response: “Open side to the greater amount.”", tell="“Same unit: compare the numbers.”", tools=[CMP(200, 500)]),
        N("In this problem we find capacity.", "The top mark is the capacity: 500 mL.", ["Find the top mark.", "Write 500."], "Frame: “The capacity is 500 mL.”",
          "Point to the top mark.", "Writing 300 (the water). Response: “Capacity is the most it can hold.”", tell="“Capacity is the top mark.”", tools=[JG(300, 500)]),
        N("In this problem the jugs have different scales.", "Read the numbers: A 700 mL, B 300 mL.", ["Read A.", "Read B.", "Circle A."],
          "Frame: “Jug A has more water.”", "Read each with a finger.", "Circling the jug that looks fuller. Response: “Read the number.”",
          tell="“Read the numbers, not the height.”", tools=[JG(700), JG(300, 500)]),
        N("In this problem the units are different.", "1 L = 1,000 mL, and 1,000 > 900.", ["1 L = 1,000 mL.", "Compare 1,000 and 900.", "Write >."],
          "Frame: “1 L is more than 900 mL.”", "Use a place value chart.", "Writing <. Response: “Make the units the same.”",
          tell="“Change liters to mL first.”", tools=[CMP(1000, 900)]),
        N("In this problem we find the greatest.", "In mL: 450, 1,000, 800. The greatest is 1 L.", ["Change 1 L to 1,000 mL.", "Compare.", "Circle b)."],
          "Frame: “1 L is the greatest.”", "Write each in mL.", "Circling 800 mL. Response: “What is 1 L in mL?”",
          tell="“Make all the units the same.”", tools=[CMP(800, 1000)]),
        N("In this problem we compare half a liter.", "Half of 1,000 mL is 500 mL, and 500 < 600.", ["Half a liter = 500 mL.", "Compare 500 and 600.", "Write <."],
          "Frame: “Half a liter is 500 mL, so it is less than 600 mL.”", "Pour half of a 1 L jug.", "Writing > (half sounds big). Response: “What is half of 1,000?”",
          tell="“Change half a liter to mL.”", reveals="Explains with units. Skip if overloaded.", tools=[JG(500)]),
        N("In this problem we check 2 statements.", "2 L = 2,000 mL is true. 4 L is 4,000 mL, so 4 L < 400 mL is false.",
          ["Change liters to mL.", "Check each one.", "Circle True, then False."], "Frame: “4 L is 4,000 mL.”",
          "Use a place value chart.", "Circling True for 4 L < 400 mL. Response: “Make the units the same.”",
          tell="“Check each line on its own.”", reveals="True or false with units. Skip if overloaded.", tools=[CMP(4000, 400)]),
    ],
    "exit": [
        N("In this problem the units are different.", "5 L = 5,000 mL > 200 mL.", ["Change 5 L to mL.", "Write >."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing <. Note it.", reveals="Changes units before comparing."),
        N("In this problem we compare half a liter.", "500 mL < 600 mL.", ["Half a liter = 500 mL.", "Circle 600 mL."], "Read the question aloud.",
          "Read aloud.", "Circling half a liter. Note it.", reveals="Explains with units."),
    ],
})
