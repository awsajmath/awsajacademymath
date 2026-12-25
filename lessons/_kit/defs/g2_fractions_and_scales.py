"""Grade 2 · Fractions and scales.
Sources: WRM Y3 Spring Block 3 (Fractions A) Step 6 teaching slides, worksheet, answers, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). A scale is a whole (1) split into equal parts, so a reading is a fraction of 1: the
equal parts give the denominator, the parts up to the arrow or the water give the numerator. Number-line scales first,
then a 1 meter stick, a 1 liter pitcher and a 1 kg scale. Every reading stays a fraction of 1 (no 50 cm, no mL, no g).
A taller pitcher does not hold more if both are 1 liter. Support-block lesson: the site lists no CCSS code (fractions on a
number line are 3.NF.A.2). Test formats practised: label the marks, circle 1 answer (a, b, c), True / False with
Explain why. Pictures are our own (stacked fractions only). Year build yb57."""
from defs._yb47 import N, attach, finish_warm, guide, gd, wq, fr, frs, big, calc, Wm, TF, pick, trk
from defs._yb38 import mc
from defs._yb36 import finish, SF, bar_parts
from defs._yb57 import fline, ruler1, jug1, dial1, row

FB = lambda d, s=1: {"k": "fractionbar", "den": d, "shaded": s}
NL = lambda d, at=None: {"k": "numberline", "from": 0, "to": 1, "den": d, "labels": "all", **({"marks": [f"{at}/{d}"]} if at else {})}
JUG = lambda d, k: {"k": "jug", "max": 1, "unit": "liter", "step": round(1 / d, 4), "minor": 1, "value": round(k / d, 4)}
SCALE = lambda d, k: {"k": "scale", "mode": "dial", "max": 1, "unit": "kg", "step": round(1 / d, 4), "minor": 1, "value": round(k / d, 4)}

WARM4 = [
    calc("5 × 4 =", "20", "Times tables", "fluency"),
    Wm(wq("Count in 5s.", trk([5, 10, 15, None], cell=70, h=62, fs=32)), "20", "5, 10, 15, ___", "Count in 5s", "last month"),
    Wm(wq("What fraction is shaded?", bar_parts(4, 1, w=260, h=70)) + fr("{B}"), "1/4", "What fraction is shaded?", "Fractions", "last week"),
    dict(q='<p class="big">68 − 23 =</p>', a="45", slide="68 − 23 = ___", strand="Subtract 2-digit numbers",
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
        dict(q=wq("Write the number at the arrow.", fline(5, arrow=3, labels="ends").replace(">1<", ">5<")) + big("{B}"), a="3",
             slide="What number is the arrow pointing to? (0 to 5)"),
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
             work=fr("The fraction is {B}."), a="3/4",
             notes="Point to 0 and 1: the whole. Count the gaps (not the lines): 4 equal parts, the denominator. Count the parts to the arrow: 3."),
        dict(prompt="How long is the ribbon?", svg=ruler1(2, 1), work=fr("The ribbon is {B} m long."), a="1/2",
             notes="The stick is 1 meter. It is split into 2 equal parts. The ribbon reaches the end of 1 part: 1 half of a meter. Say “1 half meter”, not 50 cm."),
    ],
    wedo=[
        dict(prompt="What fraction is the arrow pointing to?", svg=fline(3, arrow=1, labels="ends"), work=fr("The fraction is {B}."), a="1/3"),
        dict(prompt="How much water is in the pitcher?", svg=jug1(4, 3), work=fr("{B} liter"), a="3/4"),
        dict(prompt="How heavy is the bag?", svg=dial1(4, 1), work=fr("{B} kg"), a="1/4"),
        dict(prompt="Write the missing fractions.", svg=fline(4, labels="ends", boxes=(1, 2, 3)), work="",
             a="1/4, 2/4, 3/4", notes="4 equal parts, so every bottom number is 4. Count the parts to each mark for the top number: 1, 2, 3."),
    ],
    youdo=[
        dict(stars=1, prompt="What fraction is the arrow pointing to?", svg=fline(2, arrow=1, labels="ends"), work=fr("The fraction is {B}."), a="1/2"),
        dict(stars=1, prompt="How long is the ribbon?", svg=ruler1(4, 1), work=fr("{B} m"), a="1/4"),
        dict(stars=1, prompt="How much water is in the pitcher?", svg=jug1(3, 2), work=fr("{B} liter"), a="2/3"),
        dict(stars=2, prompt="How heavy is the box?", svg=dial1(4, 3), work=fr("{B} kg"), a="3/4"),
        dict(stars=2, prompt="Where is the arrow? Circle.", svg=fline(3, arrow=2, labels="ends"),
             work=mc([SF(1, 3), SF(2, 3), SF(3, 3)]), a="b) 2/3"),
        dict(stars=2, prompt="Draw an arrow at 1 quarter.", svg=fline(4, labels="ends").replace('<svg ', '<svg data-write="1" ', 1), work="",
             a="An arrow at the first mark after 0."),
        dict(stars=3, prompt="Both pitchers hold 1 liter. Lulwa says: “Pitcher A has more water.” Circle True or False. Explain why.",
             svg=row([jug1(2, 1, wd=110, ht=300, label="1 liter"), jug1(2, 1, wd=230, ht=150, label="1 liter")], gap=60),
             work=TF + fr(f"Both pitchers have {SF(1, 2)} {pick('liter', 'meter')}."), a="False. Both have 1/2 liter."),
        dict(stars=3, prompt="Which bag is the heaviest? Circle.", svg=row([dial1(4, 1, r=100), dial1(4, 3, r=100), dial1(4, 2, r=100)], gap=30),
             work=mc(["A", "B", "C"]), a="b) B (3/4 kg)"),
    ],
    exit=[
        dict(wide=True, prompt="How heavy is the bag?", svg=dial1(4, 3), work=fr("{B} kg"), a="3/4"),
        dict(wide=True, prompt="Both pitchers hold 1 liter. Which has more water? Circle.",
             svg=row([jug1(2, 1, wd=230, ht=150), jug1(2, 1, wd=110, ht=300)], gap=60),
             work=f'<p class="frame">{pick("A", "B", "the same")}</p>', a="the same (both 1/2 liter)"),
    ],
)
L["student_intro"] = "In this lesson we will read scales as fractions. The whole scale is 1."
finish_warm(L, WARM4, "Make 5 groups of 4 with cubes; count in 5s on a hundred square; fold a paper strip into 4; subtract with base ten.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 3 · Step 6 · Fractions and scales"
L["guide_url"] = "https://drive.google.com/file/d/1Y28fbJy7U9CiIqNfUzbuFKhbd5Pi_DLM/view"
L["guide"] = guide(
    one="A scale is a whole (1) split into equal parts, so a reading is a fraction of 1: “The scale is split into ___ equal parts. The arrow is at the ___ mark. The fraction is ___.”",
    dnm="count the equal PARTS (the gaps), not the lines: that is the denominator. Count the parts up to the arrow or the water: that is the numerator. The whole is always 1 (1 m, 1 liter, 1 kg).",
    model="A 0 to 1 number line as a fraction strip, then a 1 meter stick, a 1 liter pitcher and a 1 kg scale beside the same strip.",
    avoid="Changing units (no 50 cm, no 500 g). Letting a tall pitcher decide the answer. Counting the lines for the denominator.",
    strands=["times tables (fluency)", "count in 5s (last month)", "fractions (last week)", "subtract 2-digit numbers (last term)"],
    checks=["A bar in 4 equal parts.", "2 of 3 equal parts shaded: 2 thirds.", "Reads a whole-number arrow on a 0 to 5 line."],
    gate="if students count the lines, not the parts, stay here: run the instructional assistant pre-teach (fold a 0 to 1 strip into thirds, count the 3 equal parts).",
    vocab=[("equal parts", "parts of the whole that are the same size"), ("denominator", "the bottom number: how many equal parts"),
           ("numerator", "the top number: how many parts we count")],
    words=["“Where does the scale start? Where does it end?”", "“How many equal parts? That is the denominator.”",
           "“How far along is the arrow? That is the numerator.”", "“Does the height of the pitcher matter?”"],
    routine="Read the 2 ends, count the equal parts, count to the arrow, say the stem, write the fraction.",
    route=["Mark the whole: 0 at the start, 1 at the end.", "Count the equal parts: the denominator.", "Count the parts to the arrow: the numerator.",
           "Say the stem together.", "Then a 1 meter stick, a 1 liter pitcher, a 1 kg scale: the same steps.", "Every reading is a fraction of 1."],
    ido_watch=["<b>Counts 5 lines, writes 5 parts:</b> “Count the gaps between the lines.”",
               "<b>Says 50 cm:</b> “The whole is 1 meter. Write it as a fraction of 1.”"],
    talk="Partner A points to each equal part and counts; partner B points to the arrow and says the fraction. Swap.",
    wedo_watch=["<b>Reads the water level as 3 liters:</b> “The top line is 1 liter. How many parts of it?”",
                "<b>Mixes up top and bottom:</b> “Bottom: all the equal parts. Top: the parts we count.”"],
    stuck="Cover the arrow and find the denominator first; then show the arrow and count to it. Start with halves.",
    indep="Check every student's first ★ problem within 2 minutes. A 0 to 1 fraction strip on each desk. Read each question aloud.",
    skip="Protect: equal parts give the bottom number, the arrow gives the top number. Leave the 2 pitchers and the 3 bags until reading one scale is secure.",
    exits=["A 1 kg scale in 4 parts, arrow at the 3rd mark: 4 equal parts, 3 quarters kg.", "2 pitchers of 1 liter, each half full: the same."],
    show="Show 2 pitchers of different shapes, each 1 liter, both half full. “Do they have the same amount? How do you know?”",
    stems="“The scale is split into ___ equal parts.” “The arrow is at the ___ mark.” “The fraction is ___.” “The whole is 1, so it is ___ of 1 kg.”",
    support="Paper strips to fold, a 0 to 1 number line, a meter stick, measuring pitchers, a kitchen scale.",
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
          "Saying 50 cm. Response: “Write it as a fraction of 1 meter.”", tools=[NL(2, 1), FB(2, 1)]),
    ],
    "wedo": [
        N("In this problem we read thirds.", "3 equal parts; the arrow is 1 part along: 1 third.", ["Count the gaps: 3.", "Count to the arrow: 1.", "Write 1 over 3."],
          "Partners: A counts the parts, B says the fraction.", "Strip folded in 3.", "Writing 1 over 2. Response: " + T3, tools=[NL(3, 1)]),
        N("In this problem we read a pitcher.", "The top line is 1 liter, cut into 4 equal parts; the water is 3 parts up: 3 quarters liter.",
          ["The top line is 1 liter.", "Count the parts: 4.", "Count up to the water: 3.", "Write 3 over 4."],
          "Frame: “The water is at the 3rd mark. It is 3 quarters of a liter.”", "Hold a fraction strip upright beside the pitcher.",
          "Writing 3 liters. Response: “The whole pitcher is 1 liter. How many parts of it?”", tools=[JUG(4, 3)]),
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
          "Writing 25 cm. Response: “A fraction of 1 meter.”", tell="“The whole stick is 1 meter.”", tools=[NL(4, 1), FB(4, 1)]),
        N("In this problem we read a pitcher in thirds.", "1 liter in 3 equal parts; water at 2 parts: 2 thirds liter.",
          ["1. Count the parts: 3.", "2. Count up to the water: 2.", "3. Write 2 over 3."], "Frame: “2 thirds of a liter.”", "Fraction strip upright beside the pitcher.",
          "Writing 1 over 3 (the empty part). Response: “Count the parts with water.”", tell="“Count from the bottom.”", tools=[JUG(3, 2)]),
        N("In this problem we read a kg scale.", "★★ 4 equal parts; the needle is 3 parts along: 3 quarters kg.",
          ["1. Start at 0.", "2. Count the parts: 4.", "3. Count to the needle: 3."], "Frame: “3 quarters of a kilogram.”", "Trace the dial with a finger.",
          "Writing 3 kg. Response: “The whole dial is 1 kg.”", tell="“The whole dial is 1 kg.”", tools=[SCALE(4, 3)]),
        N("In this problem we choose the fraction.", "★★ 3 equal parts; the arrow is 2 parts along: 2 thirds (an assessment format: circle 1 answer).",
          ["1. Count the parts: 3.", "2. Count to the arrow: 2.", "3. Circle b."], "Read the 3 choices aloud.", "Strip in thirds, shade to the arrow.",
          "Circling 1 third. Response: “Count all the parts up to the arrow.”", tell="“All the bottoms are 3. Look at the top.”", tools=[NL(3, 2)]),
        N("In this problem we draw an arrow.", "★★ 1 quarter is 1 of 4 equal parts from 0: the first mark.",
          ["1. Count the parts: 4.", "2. Count 1 part from 0.", "3. Draw the arrow."], "Frame: “1 quarter is 1 part from 0.”", "Shade the first part of a strip in 4.",
          "Arrow at 1. Response: “Start at 0. Count 1 part.”", tell="“Start at 0.”", tools=[NL(4, 1)]),
        N("In this problem we check Lulwa's idea.", "★★★ Both pitchers are 1 liter and both are half full, so both have 1 half liter; the shape does not change the amount.",
          ["1. Each pitcher: 2 equal parts.", "2. Each is filled to 1 part.", "3. Circle False. Circle liter."], "Frame: “Both pitchers have 1 half liter.”",
          "Pour water between 2 real pitchers.", "Agreeing because pitcher A is taller. Response: “Both wholes are 1 liter. What fraction is full?”",
          tell="“Look at the fraction, not the height.”", reveals="Container size is not the fraction. Skip if overloaded.", tools=[JUG(2, 1)]),
        N("In this problem we compare 3 bags.", "★★★ The scales read 1 quarter, 3 quarters and 2 quarters kg; 3 quarters is the most, so B is the heaviest.",
          ["1. Read each scale.", "2. Compare the numerators: 1, 3, 2.", "3. Circle B."], "Frame: “B is the heaviest. It is 3 quarters kg.”",
          "Line up 3 strips in quarters; shade each reading.", "Circling C. Response: “Read each needle first.”",
          tell="“Read every scale first.”", reveals="Compares fractions on a scale. Skip if overloaded.", tools=[SCALE(4, 3)]),
    ],
    "exit": [
        N("In this problem we read a kg scale.", "4 equal parts, needle at the 3rd mark: 3 quarters kg.", ["Count the parts.", "Count to the needle."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 3 kg or 3 over 5. Note it for tomorrow.", reveals="3 quarters kg. Reads equal parts and the mark as a fraction of 1."),
        N("In this problem we compare 2 pitchers.", "Both are 1 liter and half full: the same.", ["Check each pitcher: half full.", "Circle the same."],
          "Read the question aloud.", "Read aloud.", "Circling the taller pitcher. Note it for tomorrow.", reveals="Container size is not the fraction."),
    ],
})
finish(L)

# ---------- qw3 (27 Nov): visual / concrete support card on every problem, warm-up guides, tools preloaded ----------
from lessons import _gd as _g0  # noqa: E402


def _S(c, v, s, *t, i=None):
    d = dict(concrete=c, visual=v, say=s, tools=list(t))
    if i: d["ideas"] = i
    return d


def _sup(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = getattr(p.get("guide"), "kw", None)
            if kw is not None:
                kw = dict(kw); kw.setdefault("tools", s["tools"])
                p["guide"] = _g0(**{**kw, "support": s})
            else:
                p["guide"] = p.get("guide", "") + _g0(support=s)


NAME = {2: "half", 3: "third", 4: "quarter"}


def _rd(d, k, what="the arrow", whole="1", tool=None):
    """support card: read k/d on a 0 to 1 scale"""
    nm = NAME[d] + ("s" if k > 1 else "")
    return _S([f"Fold a paper strip into {d} equal parts. It is the whole: {whole}.", f"Lay it on the scale. Shade the parts up to {what}: {k}.",
               f"Count: {k} of {d} equal parts."],
              [f"Draw a bar from 0 to 1. Split it into {d} equal parts.", f"Shade {k} part{'s' if k > 1 else ''}. Write {k} over {d}."],
              f"“{d} equal parts, so each part is 1 {NAME[d]}. {k} {nm}.”", tool or NL(d, k), FB(d, k))


_sup(L, {
    "prereq": [_S(["Fold a strip into 4 equal parts.", "Put a cube on each part. Count the cubes."], ["Draw the bar. Number each part 1, 2, 3, 4."],
                  "“We count the parts, not the lines.”", FB(4, 0)),
               _S(["Fold a strip into 3. Color 2 parts.", "Count all the parts, then the colored parts."], ["Draw a bar in 3 parts. Shade 2."],
                  "“2 of 3 equal parts: 2 thirds.”", FB(3, 2)),
               _S(["Walk a finger along a 0 to 5 number track, 1 step a mark.", "Stop at the arrow."], ["Draw the line. Write 1, 2, 3, 4 under the marks."],
                  "“Each step is 1. We start at 0.”", {"k": "numberline", "from": 0, "to": 5, "labels": "ends", "marks": [3]})],
    "ido": [_rd(4, 3), _rd(2, 1, "the end of the ribbon", "1 meter")],
    "wedo": [_rd(3, 1), _rd(4, 3, "the water", "1 liter", JUG(4, 3)), _rd(4, 1, "the needle", "1 kg", SCALE(4, 1)),
             _S(["Fold a strip into 4. Lay it on the line.", "Shade 1 part, then 2, then 3. Say each fraction."], ["Write 4 on the bottom of every box.", "Count the parts to each mark for the top: 1, 2, 3."],
                "“Every part is 1 quarter: 1 quarter, 2 quarters, 3 quarters.”", NL(4), FB(4, 3))],
    "youdo": [_rd(2, 1), _rd(4, 1, "the end of the ribbon", "1 meter"), _rd(3, 2, "the water", "1 liter", JUG(3, 2)), _rd(4, 3, "the needle", "1 kg", SCALE(4, 3)),
              _rd(3, 2), _S(["Fold a strip into 4. Lay it on the line from 0.", "Put your finger at the end of the first part. Draw the arrow there."],
                            ["Draw the 4 parts. Shade the first part."], "“1 quarter is 1 part of 4, counted from 0.”", NL(4, 1), FB(4, 1)),
              _S(["Pour 1 liter of water into a tall pitcher. Fill a wide pitcher to half.", "Pour each into 2 cups of the same size: both fill 1 cup."],
                 ["Draw 2 bars of the same length (1 liter each).", "Shade half of each bar."], "“Both wholes are 1 liter. Half of 1 liter is the same, tall or wide.”",
                 JUG(2, 1), FB(2, 1)),
              _S(["Fold 3 strips into 4. Shade 1, 3 and 2 parts.", "Line them up. Which has the most shaded?"], ["Draw 3 bars in quarters under each other.", "Shade 1, 3 and 2 parts. Compare."],
                 "“Same size parts, so more parts is heavier: 3 quarters is the most.”", SCALE(4, 3), {"k": "fractionlines", "dens": [4], "marks": ["1/4", "3/4", "2/4"]})],
    "exit": [_rd(4, 3, "the needle", "1 kg", SCALE(4, 3)),
             _S(["Fill 2 different pitchers with half a liter each.", "Pour each into the same cup. Compare."], ["Draw 2 bars of 1 liter. Shade half of each."],
                "“The pitcher's shape does not change the amount.”", JUG(2, 1), FB(2, 1))],
})

L["warm4_guides"] = [
    gd(intro="We multiply by 5.", steps=["5 × 4 is 5 groups of 4, or 4 groups of 5.", "Count in 5s: 5, 10, 15, 20.", "Write 20."],
       point="Multiplying counts equal groups: 4 fives make 20.", ell="Frame: “4 groups of 5 is ___.”", tier2="Count in 5s on a hand.",
       watch="Writing 9 (added). Response: “× means groups.”", tools=[{"k": "array", "rows": 4, "cols": 5, "showTotal": True}],
       support=_S(["Make 4 towers of 5 cubes.", "Count in 5s."], ["Draw 4 rows of 5 dots.", "Count in 5s."], "“4 groups of 5 is 20.”", {"k": "equalgroups", "groups": 4, "each": 5, "total": 20})),
    gd(intro="We count in 5s.", steps=["Say 5, 10, 15.", "Add 5 more: 20.", "Write 20."],
       point="Counting in 5s adds the same 5 each time, so the next number is 5 more.", ell="Frame: “After 15 comes ___.”", tier2="Use a hundred square: shade the 5s.",
       watch="Writing 16. Response: “We count in 5s, not 1s.”", tools=[{"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": "all", "marks": [5, 10, 15, 20]}],
       support=_S(["Make towers of 5 cubes. Add 1 tower at a time.", "Count all the cubes in 5s."], ["Draw jumps of 5 on a number line.", "Write the number at each jump."],
                  "“Each jump is 5 more.”", {"k": "hundred", "multiples": 5, "window": [1, 30]})),
    gd(intro="We name the shaded part.", steps=["Count the equal parts: 4.", "Count the shaded part: 1.", "Write 1 over 4."],
       point="The bottom number says how many equal parts make the whole; the top says how many are shaded.", ell="Frame: “1 of 4 equal parts is 1 ___.”",
       tier2="Fold a strip into 4 and color 1.", watch="Writing 1 over 3 (the white parts). Response: “Count all the equal parts.”", tools=[FB(4, 1)],
       support=_S(["Fold a strip into 4. Color 1 part.", "Count all the parts: 4. Count the colored part: 1."], ["Draw the bar. Number the parts 1 to 4."],
                  "“1 of 4 equal parts is 1 quarter.”", FB(4, 1))),
    gd(intro="We subtract 23 from 68.", steps=["Ones: 8 − 3 = 5.", "Tens: 6 − 2 = 4.", "Write 45."],
       point="We take ones from ones and tens from tens because they are different sizes.", ell="Frame: “68 take away 23 is ___.”",
       tier2="Build 68 with rods and cubes.", watch="Writing 91 (added). Response: “Take away means subtract.”", tools=[{"k": "column", "op": "-", "a": 68, "b": 23}],
       support=_S(["Build 68: 6 rods, 8 cubes.", "Take away 2 rods and 3 cubes. Count what is left."], ["Draw 6 sticks and 8 dots.", "Cross out 2 sticks and 3 dots."],
                  "“Ones from ones, tens from tens.”", {"k": "bundles", "tens": 6, "ones": 8})),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Reading a scale as a fraction (3/4) uses fraction notation and fractions on a number line, Grade 3 (3.NF.A.1-2); Grade 2 uses halves, thirds, fourths of shapes (2.G.A.3)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 4 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'array', 'rows': 4, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'numberline', 'from': 0, 'to': 25, 'step': 5, 'labels': 'all', 'marks': [5, 10, 15, 20]}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='1 quarter', correct_when='Points to or taps 1 quarter: 1 quarter', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 68 − 23 with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 45'),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many equal parts on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'fractionbar', 'den': 4, 'shaded': 0}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 third', '2 thirds', '3 thirds'], answer='2 thirds', correct_when='Points to or taps 2 thirds: 2 thirds', tool={'k': 'fractionbar', 'den': 3, 'shaded': 2}),
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'numberline', 'from': 0, 'to': 5}),
    ],
    "ido": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['2 quarters', '3 quarters', '4 quarters'], answer='3 quarters', correct_when='Points to or taps 3 quarters: 3 quarters', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 4, 'labels': 'all', 'marks': ['3/4']}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 half', '2 halves'], answer='1 half', correct_when='Points to or taps 1 half: 1 half', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 2, 'labels': 'all', 'marks': ['1/2']}),
    ],
    "wedo": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 third', '2 thirds', '3 thirds'], answer='1 third', correct_when='Points to or taps 1 third: 1 third', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 3, 'labels': 'all', 'marks': ['1/3']}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['2 quarters', '3 quarters', '4 quarters'], answer='3 quarters', correct_when='Points to or taps 3 quarters: 3 quarters', tool={'k': 'jug', 'max': 1, 'unit': 'liter', 'step': 0.25, 'minor': 1, 'value': 0.75}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='1 quarter', correct_when='Points to or taps 1 quarter: 1 quarter', tool={'k': 'scale', 'mode': 'dial', 'max': 1, 'unit': 'kg', 'step': 0.25, 'minor': 1, 'value': 0.25}),
        dict(mode='say', prompt='Tell me the fractions.', frame='___, ___, ___.', correct_when='Says them (or points to them on the line): 1 quarter, 2 quarters, 3 quarters', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 4, 'labels': 'all'}),
    ],
    "youdo": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 half', '2 halves'], answer='1 half', correct_when='Points to or taps 1 half: 1 half', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 2, 'labels': 'all', 'marks': ['1/2']}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='1 quarter', correct_when='Points to or taps 1 quarter: 1 quarter', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 4, 'labels': 'all', 'marks': ['1/4']}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 third', '2 thirds', '3 thirds'], answer='2 thirds', correct_when='Points to or taps 2 thirds: 2 thirds', tool={'k': 'jug', 'max': 1, 'unit': 'liter', 'step': 0.3333, 'minor': 1, 'value': 0.6667}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['2 quarters', '3 quarters', '4 quarters'], answer='3 quarters', correct_when='Points to or taps 3 quarters: 3 quarters', tool={'k': 'scale', 'mode': 'dial', 'max': 1, 'unit': 'kg', 'step': 0.25, 'minor': 1, 'value': 0.75}),
        dict(mode='tap', card='word', prompt='Point to the right answer.', choices=['1 3', '2 3', '3 3'], answer='2 3', correct_when='Points to or taps 2 3: b) 2 thirds', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 3, 'labels': 'all', 'marks': ['2/3']}),
        dict(mode='build', prompt='Use the number line to show an arrow at 1 quarter.', correct_when='Builds it: An arrow at the first mark after 0.', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 4, 'labels': 'all', 'marks': ['1/4']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. Both have 1 half liter.', tool={'k': 'jug', 'max': 1, 'unit': 'liter', 'step': 0.5, 'minor': 1, 'value': 0.5}),
        dict(mode='point', prompt='Point to the one: which bag is the heaviest?', correct_when='Points to b) B (3 quarters kg)', tool={'k': 'scale', 'mode': 'dial', 'max': 1, 'unit': 'kg', 'step': 0.25, 'minor': 1, 'value': 0.75}),
    ],
    "exit": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['2 quarters', '3 quarters', '4 quarters'], answer='3 quarters', correct_when='Points to or taps 3 quarters: 3 quarters', tool={'k': 'scale', 'mode': 'dial', 'max': 1, 'unit': 'kg', 'step': 0.25, 'minor': 1, 'value': 0.75}),
        dict(mode='point', prompt='Point to the one: which has more water?', correct_when='Points to the same (both 1 half liter)', tool={'k': 'jug', 'max': 1, 'unit': 'liter', 'step': 0.5, 'minor': 1, 'value': 0.5}),
    ],
})
