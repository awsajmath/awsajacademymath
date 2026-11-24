"""Grade 2 · Fractions and scales.
Sources: WRM Y3 Spring Block 3 (Fractions A) Step 6 teaching slides, worksheet, answers, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). A scale is a whole (1) split into equal parts, so a reading is a fraction of 1: the
equal parts give the denominator, the parts up to the arrow or the water give the numerator. Number-line scales first,
then a 1 meter stick, a 1 liter jug and a 1 kg scale. Every reading stays a fraction of 1 (no 50 cm, no mL, no g).
A taller jug does not hold more if both are 1 liter. Support-block lesson: the site lists no CCSS code (fractions on a
number line are 3.NF.A.2). Test formats practised: label the marks, circle 1 answer (a, b, c), True / False with
Explain why. Pictures are our own (stacked fractions only). Year build yb57."""
from defs._yb47 import N, attach, finish_warm, guide, gd, wq, fr, frs, big, calc, Wm, TF, pick, trk
from defs._yb38 import mc
from defs._yb36 import finish, SF, bar_parts
from defs._yb57 import fline, ruler1, jug1, dial1, row

FB = lambda d, s=1: {"k": "fractionbar", "den": d, "shaded": s}
NL = lambda d, at=None: {"k": "numberline", "from": 0, "to": 1, "step": f"1/{d}", "labels": "all", **({"mark": f"{at}/{d}"} if at else {})}
JUG = lambda d, k: {"k": "jug", "max": 1, "unit": "L", "step": f"1/{d}", "value": f"{k}/{d}"}
SCALE = lambda d, k: {"k": "scale", "max": 1, "unit": "kg", "step": f"1/{d}", "value": f"{k}/{d}"}
RUL = {"k": "ruler", "unit": "m"}

WARM4 = [
    calc("5 × 4 =", "20", "Times tables", "fluency"),
    Wm(wq("Count in 3s.", trk([3, 6, 9, None], cell=70, h=62, fs=32)), "12", "3, 6, 9, ___", "Times tables", "last month"),
    Wm(wq("What fraction is shaded?", bar_parts(4, 1, w=260, h=70)) + fr("1/{S}"), "1/4", "What fraction is shaded?", "Fractions", "last week"),
    dict(q='<p class="big">63 − 28 =</p>', a="35", slide="63 − 28 = ___ (column method)", strand="Subtract 2-digit numbers",
         when="last term", calc=True),
]

L = dict(
    id="G2_Fractions_and_scales", warm_h=30, check_h=46,
    tools=["numberline", "fractionbar", "jug", "scale", "ruler"],
    grade="Grade 2",
    title="Fractions and scales",
    ican="I can read a scale as a fraction of 1.",
    ccss="",
    wrm="WRM Year 3 · Spring Block 3 · Step 6",
    prereq=[
        dict(q=wq("How many equal parts?", bar_parts(4, 0, w=260, h=70)) + big("{B}"), a="4", slide="How many equal parts?"),
        dict(q=wq("What fraction is shaded?", bar_parts(3, 2, w=260, h=70)) + fr("{B}"), a="2/3", slide="What fraction is shaded?"),
        dict(q=wq("Write the number at the arrow.", fline(1, labels="ends", w=10) if False else "") , a="", slide=""),
    ],
    intro=dict(
        vocab=[("equal parts", "parts of the whole that are the same size"), ("denominator", "the bottom number: how many equal parts"),
               ("numerator", "the top number: how many parts we count")],
        svg=fline(4, arrow=3, labels="all"),
        rule="The scale goes from 0 to 1. Count the equal parts: the denominator. Count the parts to the arrow: the numerator.",
        stem="The scale is split into ___ equal parts. The arrow is at the ___ mark. The fraction is ___.",
    ),
    ido=[
        dict(prompt="What fraction is the arrow pointing to?", svg=fline(4, arrow=3, labels="ends", hl=3),
             work=fr("{B} equal parts") + fr("The fraction is {B}."), a="4 equal parts. The fraction is 3/4.",
             notes="Point to 0 and 1: the whole. Count the gaps (not the lines): 4 equal parts, the denominator. Count the parts to the arrow: 3."),
        dict(prompt="How long is the ribbon?", svg=ruler1(2, 1), work=fr("The ribbon is {B} m long."), a="1/2",
             notes="The stick is 1 meter. It is split into 2 equal parts. The ribbon reaches the end of 1 part: 1 half of a meter. Say “1 half meter”, not 50 cm."),
    ],
    wedo=[
        dict(prompt="What fraction is the arrow pointing to?", svg=fline(3, arrow=1, labels="ends"), work=fr("The fraction is {B}."), a="1/3"),
        dict(prompt="How much water is in the jug?", svg=jug1(4, 3), work=fr("{B} liter"), a="3/4"),
        dict(prompt="How heavy is the bag?", svg=dial1(4, 1), work=fr("{B} kg"), a="1/4"),
        dict(prompt="Write the missing fractions.", svg=fline(4, labels="ends", boxes=(1, 2, 3)), work="",
             a="1/4, 2/4, 3/4", notes="4 equal parts, so every bottom number is 4. Count the parts to each mark for the top number: 1, 2, 3."),
    ],
    youdo=[
        dict(stars=1, prompt="What fraction is the arrow pointing to?", svg=fline(2, arrow=1, labels="ends"), work=fr("The fraction is {B}."), a="1/2"),
        dict(stars=1, prompt="How long is the ribbon?", svg=ruler1(4, 1), work=fr("{B} m"), a="1/4"),
        dict(stars=1, prompt="How much water is in the jug?", svg=jug1(3, 2), work=fr("{B} liter"), a="2/3"),
        dict(stars=2, prompt="How heavy is the box?", svg=dial1(4, 3), work=fr("{B} kg"), a="3/4"),
        dict(stars=2, prompt="Where is the arrow? Circle.", svg=fline(3, arrow=2, labels="ends"),
             work=mc([SF(1, 3), SF(2, 3), SF(3, 3)]), a="b) 2/3"),
        dict(stars=2, prompt=f"Draw an arrow at {SF(1, 4)}.", svg=fline(4, labels="ends").replace('<svg ', '<svg data-write="1" ', 1), work="",
             a="An arrow at the first mark after 0."),
        dict(stars=3, prompt="Both jugs hold 1 liter. Tiny says: “Jug A has more water.” Circle True or False. Explain why.",
             svg=row([jug1(2, 1, wd=110, ht=300, label="1 liter"), jug1(2, 1, wd=230, ht=150, label="1 liter")], gap=60),
             work=TF + fr(f"Both jugs have {SF(1, 2)} {pick('liter', 'meter')}."), a="False. Both have 1/2 liter. Choose liter."),
        dict(stars=3, prompt="Which bag is the heaviest? Circle.", svg=row([dial1(4, 1, r=100), dial1(4, 3, r=100), dial1(4, 2, r=100)], gap=30),
             work=mc(["A", "B", "C"]), a="b) B (3/4 kg)"),
    ],
    exit=[
        dict(wide=True, prompt="How heavy is the bag?", svg=dial1(4, 3), work=fr("{B} equal parts") + fr("{B} kg"), a="4 equal parts. 3/4 kg."),
        dict(wide=True, prompt="Both jugs hold 1 liter. Which has more water? Circle.",
             svg=row([jug1(2, 1, wd=230, ht=150), jug1(2, 1, wd=110, ht=300)], gap=60),
             work=f'<p class="frame">{pick("A", "B", "the same")}</p>', a="the same (both 1/2 liter)"),
    ],
)
L["prereq"][2] = dict(q=wq("Write the number at the arrow.", fline(5, arrow=3, labels="ends").replace(">1<", ">5<")) + big("{B}"), a="3",
                      slide="What number is the arrow pointing to? (0 to 5)")
L["student_intro"] = "In this lesson we will read scales as fractions. The whole scale is 1."
finish_warm(L, WARM4, "Make 5 groups of 4 with cubes; count in 3s on a hundred square; fold a paper strip into 4; subtract with base ten.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 3 · Step 6 · Fractions and scales"
L["guide_url"] = "https://drive.google.com/file/d/1Y28fbJy7U9CiIqNfUzbuFKhbd5Pi_DLM/view"
L["guide"] = guide(
    one="A scale is a whole (1) split into equal parts, so a reading is a fraction of 1: “The scale is split into ___ equal parts. The arrow is at the ___ mark. The fraction is ___.”",
    dnm="count the equal PARTS (the gaps), not the lines: that is the denominator. Count the parts up to the arrow or the water: that is the numerator. The whole is always 1 (1 m, 1 liter, 1 kg).",
    model="A 0 to 1 number line as a fraction strip, then a 1 meter stick, a 1 liter jug and a 1 kg scale beside the same strip.",
    avoid="Changing units (no 50 cm, no 500 g). Letting a tall jug decide the answer. Counting the lines for the denominator.",
    strands=["times tables (fluency)", "count in 3s (last month)", "fractions (last week)", "subtract 2-digit numbers (last term)"],
    checks=["A bar in 4 equal parts.", "2 of 3 equal parts shaded: 2 thirds.", "Reads a whole-number arrow on a 0 to 5 line."],
    gate="if students count the lines, not the parts, stay here: run the TA pre-teach (fold a 0 to 1 strip into thirds, count the 3 equal parts).",
    vocab=[("equal parts", "parts of the whole that are the same size"), ("denominator", "the bottom number: how many equal parts"),
           ("numerator", "the top number: how many parts we count")],
    words=["“Where does the scale start? Where does it end?”", "“How many equal parts? That is the denominator.”",
           "“How far along is the arrow? That is the numerator.”", "“Does the height of the jug matter?”"],
    routine="Read the 2 ends, count the equal parts, count to the arrow, say the stem, write the fraction.",
    route=["Mark the whole: 0 at the start, 1 at the end.", "Count the equal parts: the denominator.", "Count the parts to the arrow: the numerator.",
           "Say the stem together.", "Then a 1 meter stick, a 1 liter jug, a 1 kg scale: the same steps.", "Every reading is a fraction of 1."],
    ido_watch=["<b>Counts 5 lines, writes 5 parts:</b> “Count the gaps between the lines.”",
               "<b>Says 50 cm:</b> “The whole is 1 meter. Write it as a fraction of 1.”"],
    talk="Partner A points to each equal part and counts; partner B points to the arrow and says the fraction. Swap.",
    wedo_watch=["<b>Reads the water level as 3 liters:</b> “The top line is 1 liter. How many parts of it?”",
                "<b>Mixes up top and bottom:</b> “Bottom: all the equal parts. Top: the parts we count.”"],
    stuck="Cover the arrow and find the denominator first; then show the arrow and count to it. Start with halves.",
    indep="Check every student's first ★ problem within 2 minutes. A 0 to 1 fraction strip on each desk. Read each question aloud.",
    skip="Protect: equal parts give the bottom number, the arrow gives the top number. Leave the 2 jugs and the 3 bags until reading one scale is secure.",
    exits=["A 1 kg scale in 4 parts, arrow at the 3rd mark: 4 equal parts, 3 quarters kg.", "2 jugs of 1 liter, each half full: the same."],
    show="Show 2 jugs of different shapes, each 1 liter, both half full. “Do they have the same amount? How do you know?”",
    stems="“The scale is split into ___ equal parts.” “The arrow is at the ___ mark.” “The fraction is ___.” “The whole is 1, so it is ___ of 1 kg.”",
    support="Paper strips to fold, a 0 to 1 number line, a meter stick, measuring jugs, a kitchen scale.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: equal parts, denominator, numerator.",
                      point="A scale from 0 to 1 is a whole cut into equal parts, like a fraction strip, so each mark is a fraction of 1.",
                      ell="Point to the bottom number: “denominator, the equal parts”. Point to the top: “numerator, the parts we count”. Students echo and point.",
                      student="“The scale is split into 4 equal parts. The arrow is at the 3rd mark. The fraction is 3 quarters.”",
                      tier2="Lay a paper strip folded in 4 on the scale. Shade the parts up to the arrow, then count them.",
                      watch="Students who count the lines. Response: “Count the gaps: those are the equal parts.”")

T3 = "“Count the gaps, not the lines.”"
attach(L, {
    "prereq": [
        N("In this problem we count equal parts.", "The 3 lines make 4 equal parts.", ["Touch each part.", "Count: 1, 2, 3, 4.", "Write 4."],
          "Frame: “There are 4 equal parts.”", "Put a counter on each part.", "Writing 3 (the lines). Response: " + T3, tools=[FB(4, 0)],
          stuck="Gate: if students count lines, fold a strip into 4 and count the parts."),
        N("In this problem we name the shaded part.", "3 equal parts, 2 shaded: 2 thirds.", ["Count the equal parts: 3.", "Count the shaded parts: 2.", "Write 2 over 3."],
          "Frame: “2 of 3 equal parts are shaded.”", "Fraction bar in thirds; shade 2.", "Writing 3 over 2. Response: “Bottom: all the equal parts.”", tools=[FB(3, 2)]),
        N("In this problem we read an arrow on a scale.", "The marks go up in 1s from 0 to 5; the arrow is on the 3rd mark: 3.",
          ["Count the marks from 0.", "Stop at the arrow: 3."], "Frame: “The arrow is on 3.”", "Touch each mark and count aloud.",
          "Counting the 0 mark as 1. Response: “Start at 0.”", tools=[{"k": "numberline", "from": 0, "to": 5}]),
    ],
    "ido": [
        N("In this problem we read a fraction on a scale.", "The whole from 0 to 1 has 4 equal parts; the arrow is 3 parts along, so it shows 3 quarters.",
          ["Point to 0 and 1: the whole.", "Count the gaps: 4 equal parts.", "Count the parts to the arrow: 3.", "Write 3 over 4."],
          "Point first, then say the stem together.", "Lay a strip folded in 4 on the line; shade up to the arrow.",
          "Writing 5 equal parts (the lines). Response: " + T3, say="“How many equal parts? How far along is the arrow?”",
          student="“The scale is split into 4 equal parts. The fraction is 3 quarters.”", tools=[NL(4, 3)]),
        N("In this problem we read a length on a meter stick.", "The stick is 1 meter in 2 equal parts; the ribbon fills 1 part: 1 half meter.",
          ["The whole stick is 1 m.", "Count the equal parts: 2.", "The ribbon fills 1 part.", "Write 1 over 2."],
          "Frame: “The ribbon is 1 half meter long.”", "A real meter stick and a ribbon folded in half.",
          "Saying 50 cm. Response: “Write it as a fraction of 1 meter.”", tools=[RUL, FB(2)]),
    ],
    "wedo": [
        N("In this problem we read thirds.", "3 equal parts; the arrow is 1 part along: 1 third.", ["Count the gaps: 3.", "Count to the arrow: 1.", "Write 1 over 3."],
          "Partners: A counts the parts, B says the fraction.", "Strip folded in 3.", "Writing 1 over 2. Response: " + T3, tools=[NL(3, 1)]),
        N("In this problem we read a jug.", "The top line is 1 liter, cut into 4 equal parts; the water is 3 parts up: 3 quarters liter.",
          ["The top line is 1 liter.", "Count the parts: 4.", "Count up to the water: 3.", "Write 3 over 4."],
          "Frame: “The water is at the 3rd mark. It is 3 quarters of a liter.”", "Hold a fraction strip upright beside the jug.",
          "Writing 3 liters. Response: “The whole jug is 1 liter. How many parts of it?”", tools=[JUG(4, 3)]),
        N("In this problem we read a weighing scale.", "0 to 1 kg in 4 equal parts; the needle is 1 part along: 1 quarter kg.",
          ["Find 0 and 1 kg.", "Count the parts: 4.", "Count to the needle: 1.", "Write 1 over 4."],
          "Trace the curve from 0 with a finger.", "Lay a bendy strip in 4 parts on the dial.", "Counting from 1 kg. Response: “Start at 0.”", tools=[SCALE(4, 1)]),
        N("In this problem we label the marks.", "4 equal parts, so every denominator is 4; the numerators count up 1, 2, 3.",
          ["Count the parts: 4.", "Write 4 on every bottom.", "Count the parts to each mark: 1, 2, 3."],
          "Chorus: “1 quarter, 2 quarters, 3 quarters.”", "Shade the strip one part at a time.", "Writing 1 over 2 in the middle. Response: “Every part is a quarter here.”",
          tools=[NL(4)]),
    ],
    "youdo": [
        N("In this problem we read halves.", "2 equal parts; the arrow is 1 part along: 1 half.", ["1. Count the parts: 2.", "2. Count to the arrow: 1.", "3. Write 1 over 2."],
          "Frame: “The fraction is 1 half.”", "Fold a strip in 2.", "Writing 2 over 1. Response: “Bottom: the equal parts.”", tell=T3, tools=[NL(2, 1)]),
        N("In this problem we read a ribbon on a meter stick.", "1 m in 4 equal parts; the ribbon fills 1 part: 1 quarter meter.",
          ["1. Count the parts: 4.", "2. The ribbon fills 1.", "3. Write 1 over 4."], "Frame: “1 quarter meter.”", "Meter stick and a folded ribbon.",
          "Writing 25 cm. Response: “A fraction of 1 meter.”", tell="“The whole stick is 1 meter.”", tools=[RUL, FB(4)]),
        N("In this problem we read a jug in thirds.", "1 liter in 3 equal parts; water at 2 parts: 2 thirds liter.",
          ["1. Count the parts: 3.", "2. Count up to the water: 2.", "3. Write 2 over 3."], "Frame: “2 thirds of a liter.”", "Fraction strip upright beside the jug.",
          "Writing 1 over 3 (the empty part). Response: “Count the parts with water.”", tell="“Count from the bottom.”", tools=[JUG(3, 2)]),
        N("In this problem we read a kg scale.", "★★ 4 equal parts; the needle is 3 parts along: 3 quarters kg.",
          ["1. Start at 0.", "2. Count the parts: 4.", "3. Count to the needle: 3."], "Frame: “3 quarters of a kilogram.”", "Trace the dial with a finger.",
          "Writing 3 kg. Response: “The whole dial is 1 kg.”", tell="“The whole dial is 1 kg.”", tools=[SCALE(4, 3)]),
        N("In this problem we choose the fraction.", "★★ 3 equal parts; the arrow is 2 parts along: 2 thirds (a test format: circle 1 answer).",
          ["1. Count the parts: 3.", "2. Count to the arrow: 2.", "3. Circle b."], "Read the 3 choices aloud.", "Strip in thirds, shade to the arrow.",
          "Circling 1 third. Response: “Count all the parts up to the arrow.”", tell="“All the bottoms are 3. Look at the top.”", tools=[NL(3, 2)]),
        N("In this problem we draw an arrow.", "★★ 1 quarter is 1 of 4 equal parts from 0: the first mark.",
          ["1. Count the parts: 4.", "2. Count 1 part from 0.", "3. Draw the arrow."], "Frame: “1 quarter is 1 part from 0.”", "Shade the first part of a strip in 4.",
          "Arrow at 1. Response: “Start at 0. Count 1 part.”", tell="“Start at 0.”", tools=[NL(4, 1)]),
        N("In this problem we check Tiny's idea.", "★★★ Both jugs are 1 liter and both are half full, so both have 1 half liter; the shape does not change the amount.",
          ["1. Each jug: 2 equal parts.", "2. Each is filled to 1 part.", "3. Circle False. Circle liter."], "Frame: “Both jugs have 1 half liter.”",
          "Pour water between 2 real jugs.", "Agreeing because jug A is taller. Response: “Both wholes are 1 liter. What fraction is full?”",
          tell="“Look at the fraction, not the height.”", reveals="Container size is not the fraction. Skip if overloaded.", tools=[JUG(2, 1)]),
        N("In this problem we compare 3 bags.", "★★★ The scales read 1 quarter, 3 quarters and 2 quarters kg; 3 quarters is the most, so B is the heaviest.",
          ["1. Read each scale.", "2. Compare the numerators: 1, 3, 2.", "3. Circle B."], "Frame: “B is the heaviest. It is 3 quarters kg.”",
          "Line up 3 strips in quarters; shade each reading.", "Circling C. Response: “Read each needle first.”",
          tell="“Read every scale first.”", reveals="Compares fractions on a scale. Skip if overloaded.", tools=[SCALE(4, 3)]),
    ],
    "exit": [
        N("In this problem we read a kg scale.", "4 equal parts, needle at the 3rd mark: 3 quarters kg.", ["Count the parts.", "Count to the needle."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 5 parts or 3 kg. Note it for tomorrow.", reveals="Reads equal parts and the mark as a fraction of 1."),
        N("In this problem we compare 2 jugs.", "Both are 1 liter and half full: the same.", ["Check each jug: half full.", "Circle the same."],
          "Read the question aloud.", "Read aloud.", "Circling the taller jug. Note it for tomorrow.", reveals="Container size is not the fraction."),
    ],
})
finish(L)
